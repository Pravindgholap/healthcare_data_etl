from dataclasses import dataclass
import os

from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    clinical_trials_base_url: str = os.getenv(
        "CLINICAL_TRIALS_BASE_URL"
    )
    openfda_base_url: str = os.getenv(
        "OPENFDA_BASE_URL"
    )

    rxnorm_base_url: str = os.getenv(
        "RXNORM_BASE_URL"
    )

    timeout: int = int(os.getenv("REQUEST_TIMEOUT"))
    max_retries: int = int(os.getenv("MAX_RETRIES"))
    log_level: str = os.getenv("LOG_LEVEL")


settings = Settings()