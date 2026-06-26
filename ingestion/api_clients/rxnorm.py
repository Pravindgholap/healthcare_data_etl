from ingestion.api_clients.base import BaseAPIClient
from ingestion.config import settings


class RxNormClient(BaseAPIClient):
    """Client for RxNorm API."""

    def __init__(self):
        super().__init__(settings.rxnorm_base_url)

    def search_drug(self, drug_name: str):
        response = self.get(
            endpoint="/drugs.json",
            params={"name": drug_name},
        )

        return response.get("drugGroup", {})