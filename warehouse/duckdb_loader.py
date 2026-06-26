from __future__ import annotations

import json
from pathlib import Path

import duckdb

from ingestion.logger import logger


class DuckDBLoader:
    """
    Loads raw JSON files into DuckDB landing tables.
    """

    def __init__(self, db_path: str = "data/warehouse.db"):
        self.db_path = db_path
        self.conn = duckdb.connect(database=db_path)

    def initialize(self):

        logger.info("Initializing warehouse...")

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS landing_openfda(
            safetyreportid VARCHAR,
            receivedate VARCHAR,
            seriousness VARCHAR,
            medicinalproduct VARCHAR,
            reaction VARCHAR,
            patientsex VARCHAR,
            patientage VARCHAR
        )
        """)

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS landing_clinical_trials(
            nctid VARCHAR,
            title VARCHAR,
            condition VARCHAR,
            phase VARCHAR,
            enrollment INTEGER
        )
        """)

        self.conn.execute("""
        CREATE TABLE IF NOT EXISTS landing_rxnorm(
            drug_name VARCHAR,
            rxcui VARCHAR,
            synonym VARCHAR
        )
        """)

        logger.info("Warehouse initialized.")

    def load_openfda(self, json_file: str):
        self.conn.execute("DELETE FROM landing_openfda")

        logger.info(f"Loading {json_file}")

        with open(json_file, encoding="utf8") as f:
            records = json.load(f)

        rows = []

        for record in records:

            patient = record.get("patient", {})

            drugs = patient.get("drug", [])
            reactions = patient.get("reaction", [])

            medicinal_product = ""
            if drugs:
                medicinal_product = drugs[0].get("medicinalproduct", "")

            reaction = ""
            if reactions:
                reaction = reactions[0].get("reactionmeddrapt", "")

            rows.append(
                (
                    record.get("safetyreportid"),
                    record.get("receivedate"),
                    record.get("serious"),
                    medicinal_product,
                    reaction,
                    patient.get("patientsex"),
                    patient.get("patientonsetage"),
                )
            )

        self.conn.executemany(
            """
            INSERT INTO landing_openfda
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            rows,
        )

        logger.info(f"Inserted {len(rows)} OpenFDA rows")

    def load_clinical_trials(self, json_file: str):
        self.conn.execute("DELETE FROM landing_clinical_trials")

        with open(json_file, encoding="utf8") as f:
            records = json.load(f)

        rows = []

        for record in records:

            protocol = record.get("protocolSection", {})

            identification = protocol.get(
                "identificationModule",
                {},
            )

            conditions = protocol.get(
                "conditionsModule",
                {},
            )

            design = protocol.get(
                "designModule",
                {},
            )

            status = protocol.get(
                "statusModule",
                {},
            )

            enrollment = 0

            if "enrollmentInfo" in design:
                enrollment = design["enrollmentInfo"].get(
                    "count",
                    0,
                )

            rows.append(
                (
                    identification.get("nctId"),
                    identification.get("briefTitle"),
                    ",".join(
                        conditions.get("conditions", [])
                    ),
                    ",".join(
                        design.get("phases", [])
                    ),
                    enrollment,
                )
            )

        self.conn.executemany(
            """
            INSERT INTO landing_clinical_trials
            VALUES (?, ?, ?, ?, ?)
            """,
            rows,
        )

        logger.info(f"Inserted {len(rows)} Clinical Trial rows")

    def load_rxnorm(self, json_file: str):
        self.conn.execute("DELETE FROM landing_rxnorm")

        logger.info(f"Loading {json_file}")

        with open(json_file, encoding="utf8") as f:
            data = json.load(f)

        rows = []

        # Your saved JSON is a list containing one drugGroup object
        if isinstance(data, list):
            drug_group = data[0] if data else {}
        else:
            drug_group = data

        concept_groups = drug_group.get("conceptGroup", [])

        for group in concept_groups:

            for concept in group.get("conceptProperties", []):

                rows.append(
                    (
                        concept.get("name"),
                        concept.get("rxcui"),
                        concept.get("synonym"),
                    )
                )

        if rows:

            self.conn.executemany(
                """
                INSERT INTO landing_rxnorm
                VALUES (?, ?, ?)
                """,
                rows,
            )

            logger.info(f"Inserted {len(rows)} RxNorm rows")

        else:

            logger.warning("No RxNorm concepts found.")

    def query(self, sql: str):

        return self.conn.execute(sql).fetchdf()

    def close(self):

        self.conn.close()