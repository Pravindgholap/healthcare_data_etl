from ingestion.api_clients.rxnorm import RxNormClient

client = RxNormClient()

print(client.search_drug("aspirin"))