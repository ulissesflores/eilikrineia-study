# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Count the tool outputs the raw archive's redaction record replaced.

Counts the data rows of raw/REDACTIONS.tsv and the distinct tool_use_id values in it; one tool
output can span two rows, so the second number is the count of tool outputs replaced.

Inputs
------
- <RAW>/REDACTIONS.tsv from the raw trial archive (environment variable EILIKRINEIA_RAW, default
  raw/).

Outputs
-------
- Counts on standard output; the committed posthoc/redaction_rows.txt must be reproduced byte for
  byte.

Usage
-----
    PYTHONDONTWRITEBYTECODE=1 python posthoc/redaction_rows.py

Status
------
Post hoc and descriptive; nothing here is preregistered. The number it backs is listed in
posthoc/paper_numbers.json.

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765

Repository
----------
https://github.com/ulissesflores/eilikrineia-study
"""

import csv
import os
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # never write .pyc into the package
PKG = Path(__file__).resolve().parent.parent  # the package root
RAW = Path(os.environ.get("EILIKRINEIA_RAW", PKG / "raw"))


def main():
    """Print the row count and the distinct tool_use_id count."""
    with open(RAW / "REDACTIONS.tsv", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    print("Redaction record REDACTIONS.tsv")
    print(f"  data rows {len(rows)}")
    print(f"  distinct tool_use_id {len({r['tool_use_id'] for r in rows})}")


if __name__ == "__main__":
    main()
