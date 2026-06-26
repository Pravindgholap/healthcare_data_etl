# scripts/debug_rxnorm.py

import json
from pprint import pprint

with open(
    "data/raw/rxnorm/drugs/year=2026/month=06/day=26/drugs_20260626_181218.json",
    encoding="utf8",
) as f:

    data = json.load(f)

pprint(data)