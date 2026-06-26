from ingestion.api_clients.openfda import OpenFDAClient


def main():
    client = OpenFDAClient()

    data = client.get_adverse_events(limit=10)

    print(data)


if __name__ == "__main__":
    main()