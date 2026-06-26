from ingestion.api_clients.clinical_trials import ClinicalTrialsClient

client = ClinicalTrialsClient()

studies = client.get_studies()

print(len(studies))
print(studies[0])