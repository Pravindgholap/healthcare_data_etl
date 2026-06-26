import requests

from tenacity import (
    retry,
    stop_after_attempt,
    wait_exponential,
    retry_if_exception_type,
)
from ingestion.config import settings
from ingestion.logger import logger

class BaseAPIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()

        self.session.headers.update(
            {
                "Accept": "application/json",
                "User-Agent": "HealthcareDataPlatform/1.0"
            }
        )

    def get(self, endpoint: str = "", params: dict | None = None) -> dict:
        url = f"{self.base_url}{endpoint}"
        logger.info(f"Making GET request to: {url}")
        response = self.session.get(
            url,
            params=params,
            timeout=settings.timeout,
        )
        response.raise_for_status()
        logger.info(f"Request successful: {response.status_code}")
        return response.json()
