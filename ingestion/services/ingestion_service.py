from ingestion.api_clients.openfda import OpenFDAClient
from ingestion.api_clients.clinical_trials import ClinicalTrialsClient
from ingestion.api_clients.rxnorm import RxNormClient
from storage.local_storage import LocalStorage


class IngestionService:

    def __init__(self):
        self.openfda = OpenFDAClient()
        self.clinical = ClinicalTrialsClient()
        self.rxnorm = RxNormClient()
        self.storage = LocalStorage()

    def ingest_openfda(self):
        events = self.openfda.get_adverse_events(limit=100)

        return self.storage.save_json(
            "openfda",
            "adverse_events",
            events,
        )

    def ingest_clinical_trials(self):
        studies = self.clinical.get_studies()

        return self.storage.save_json(
            "clinical_trials",
            "studies",
            studies,
        )

    def ingest_rxnorm(self):
        drugs = self.rxnorm.search_drug("aspirin")

        return self.storage.save_json(
            "rxnorm",
            "drugs",
            [drugs],
        )

    def run(self):
        self.ingest_openfda()
        self.ingest_clinical_trials()
        self.ingest_rxnorm()