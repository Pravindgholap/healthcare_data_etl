from __future__ import annotations

from pathlib import Path
import duckdb

from ingestion.logger import logger


class WarehouseExporter:

    def __init__(
        self,
        db_path: str = "data/warehouse.db",
        export_dir: str = "analytics/exports",
    ):

        self.conn = duckdb.connect(db_path)

        self.export_dir = Path(export_dir)

        self.export_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

    # --------------------------------------------------

    def export_csv(self, table_name: str):

        output = self.export_dir / f"{table_name}.csv"

        logger.info(f"Exporting {table_name} -> CSV")

        self.conn.execute(
            f"""
            COPY (
                SELECT *
                FROM {table_name}
            )
            TO '{output}'
            (HEADER, DELIMITER ',');
            """
        )

        logger.info(f"CSV exported: {output}")

    # --------------------------------------------------

    def export_parquet(self, table_name: str):

        output = self.export_dir / f"{table_name}.parquet"

        logger.info(f"Exporting {table_name} -> Parquet")

        self.conn.execute(
            f"""
            COPY (
                SELECT *
                FROM {table_name}
            )
            TO '{output}'
            (FORMAT PARQUET);
            """
        )

        logger.info(f"Parquet exported: {output}")

    # --------------------------------------------------

    def export_all(self):

        tables = [

            "landing_openfda",

            "landing_clinical_trials",

            "landing_rxnorm",

            "dim_drug",

            "dim_condition",

            "fact_adverse_events",

        ]

        for table in tables:

            try:

                self.export_csv(table)

                self.export_parquet(table)

            except Exception as e:

                logger.error(f"{table}: {e}")

    # --------------------------------------------------

    def close(self):

        self.conn.close()