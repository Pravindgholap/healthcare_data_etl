from ingestion.api_clients.openfda import OpenFDAClient
from storage.local_storage import LocalStorage

client = OpenFDAClient()
storage = LocalStorage()

events = client.get_adverse_events(limit=5)

path = storage.save_json(
    source="openfda",
    dataset="adverse_events",
    records=events,
)

print(path)