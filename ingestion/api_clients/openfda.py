from ingestion.api_clients.base import BaseAPIClient
from ingestion.config import settings

class OpenFDAClient(BaseAPIClient):
    def __init__(self):
        super().__init__(settings.openfda_base_url)


    def get_adverse_events(self, limit: int=10) -> list[dict]:
        
        response = self.get(
            endpoint="/drug/event.json",
            params={"limit": limit},
        )
        return response.get("results", [])
    