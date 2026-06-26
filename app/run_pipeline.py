from pathlib import Path

from ingestion.services.ingestion_service import IngestionService
from warehouse.warehouse_service import WarehouseService
from warehouse.export import WarehouseExporter


def latest_file(folder: str):

    files = sorted(
        Path(folder).rglob("*.json"),
        key=lambda p: p.stat().st_mtime,
        reverse=True,
    )

    if not files:
        raise FileNotFoundError(folder)

    return str(files[0])


def main():

    # -------------------------------
    # STEP 1
    # Ingest APIs
    # -------------------------------

    ingestion = IngestionService()

    ingestion.run()

    # -------------------------------
    # STEP 2
    # Locate newest JSON files
    # -------------------------------

    openfda = latest_file(
        "data/raw/openfda/adverse_events"
    )

    clinical = latest_file(
        "data/raw/clinical_trials/studies"
    )

    rxnorm = latest_file(
        "data/raw/rxnorm/drugs"
    )

    # -------------------------------
    # STEP 3
    # Warehouse
    # -------------------------------

    warehouse = WarehouseService()

    warehouse.run_pipeline(
        openfda_file=openfda,
        clinical_file=clinical,
        rxnorm_file=rxnorm,
    )

    warehouse.close()

    # -------------------------------
    # STEP 4
    # Export
    # -------------------------------

    exporter = WarehouseExporter()

    exporter.export_all()

    exporter.close()

    print("=" * 50)
    print("Healthcare Data Pipeline Completed!")
    print("=" * 50)


if __name__ == "__main__":
    main()