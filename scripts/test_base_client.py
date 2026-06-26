from ingestion.api_clients.base import BaseAPIClient
from ingestion.config import settings


def main():
    client = BaseAPIClient(settings.openfda_base_url)

    response = client.get(
        endpoint="/drug/event.json",
        params={"limit": 1},
    )

    print(response)


if __name__ == "__main__":
    main()