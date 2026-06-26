from __future__ import annotations

from pathlib import Path
import duckdb

from ingestion.logger import logger
from warehouse.duckdb_loader import DuckDBLoader


class WarehouseService:
    """
    Orchestrates the complete warehouse workflow.

    Steps:
    1. Initialize warehouse
    2. Load landing tables
    3. Execute schema SQL
    4. Execute transformation SQL
    5. Export curated datasets
    """

    def __init__(
        self,
        db_path: str = "data/warehouse.db",
        warehouse_dir: str = "warehouse",
        export_dir: str = "analytics/exports",
    ):
        self.loader = DuckDBLoader(db_path=db_path)
        self.conn = self.loader.conn

        self.warehouse_dir = Path(warehouse_dir)
        self.export_dir = Path(export_dir)

        self.export_dir.mkdir(parents=True, exist_ok=True)

    # -------------------------------------------------------
    # Initialization
    # -------------------------------------------------------

    def initialize(self) -> None:
        logger.info("Initializing warehouse...")
        self.loader.initialize()

    # -------------------------------------------------------
    # Load Raw JSON
    # -------------------------------------------------------

    def load_raw_data(
        self,
        openfda_file: str | None = None,
        clinical_file: str | None = None,
        rxnorm_file: str | None = None,
    ) -> None:

        if openfda_file:
            logger.info("Loading OpenFDA dataset...")
            self.loader.load_openfda(openfda_file)

        if clinical_file:
            logger.info("Loading ClinicalTrials dataset...")
            self.loader.load_clinical_trials(clinical_file)

        if rxnorm_file:
            logger.info("Loading RxNorm dataset...")
            self.loader.load_rxnorm(rxnorm_file)

    # -------------------------------------------------------
    # Execute SQL File
    # -------------------------------------------------------

    def execute_sql_file(self, sql_file: str) -> None:

        sql_path = self.warehouse_dir / sql_file

        logger.info(f"Executing SQL: {sql_path}")

        with open(sql_path, encoding="utf-8") as f:
            sql = f.read()

        self.conn.execute(sql)

    # -------------------------------------------------------
    # Build Warehouse
    # -------------------------------------------------------

    def build_star_schema(self):

        logger.info("Creating warehouse schema...")

        self.execute_sql_file("schema.sql")

        logger.info("Running transformations...")

        self.execute_sql_file("transform.sql")

        logger.info("Warehouse build completed.")

    # -------------------------------------------------------
    # Export Tables
    # -------------------------------------------------------

    def export_table(self, table_name: str):

        output = self.export_dir / f"{table_name}.csv"

        logger.info(f"Exporting {table_name}")

        query = f"""
        COPY (
            SELECT *
            FROM {table_name}
        )
        TO '{output}'
        (HEADER, DELIMITER ',');
        """

        self.conn.execute(query)

        logger.info(f"Exported {table_name} -> {output}")

    def export_all(self):

        tables = [
            "fact_adverse_events",
            "dim_drug",
            "dim_condition",
        ]

        for table in tables:
            self.export_table(table)

    # -------------------------------------------------------
    # Utility
    # -------------------------------------------------------

    def query(self, sql: str):
        """
        Execute SQL and return a Pandas DataFrame.
        """
        return self.conn.execute(sql).fetchdf()

    def show_tables(self):
        return self.query(
            """
            SHOW TABLES
            """
        )

    def row_count(self, table_name: str) -> int:

        result = self.conn.execute(
            f"""
            SELECT COUNT(*)
            FROM {table_name}
            """
        ).fetchone()

        return result[0]

    def warehouse_summary(self):

        logger.info("=" * 50)
        logger.info("WAREHOUSE SUMMARY")
        logger.info("=" * 50)

        tables = self.show_tables()["name"].tolist()

        for table in tables:

            count = self.row_count(table)

            logger.info(f"{table:<30} {count:>8} rows")

    # -------------------------------------------------------
    # Complete Pipeline
    # -------------------------------------------------------

    def run_pipeline(
        self,
        openfda_file: str | None = None,
        clinical_file: str | None = None,
        rxnorm_file: str | None = None,
    ):

        self.initialize()

        self.load_raw_data(
            openfda_file=openfda_file,
            clinical_file=clinical_file,
            rxnorm_file=rxnorm_file,
        )

        self.build_star_schema()

        self.export_all()

        self.warehouse_summary()

        logger.info("Warehouse pipeline completed successfully.")

    # -------------------------------------------------------

    def close(self):
        self.loader.close()