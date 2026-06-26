from ingestion.api_clients.base import BaseAPIClient
from ingestion.config import settings


class ClinicalTrialsClient(BaseAPIClient):

    def __init__(self):
        super().__init__(settings.clinical_trials_base_url)

    def get_studies(
        self,
        query: str = "heart disease",
        page_size: int = 10,
    ):

        response = self.get(
            endpoint="/studies",
            params={
                "query.cond": query,
                "pageSize": page_size,
            },
        )

        return response.get("studies", [])