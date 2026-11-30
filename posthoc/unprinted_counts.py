# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Two counts the paper prints that no other output states: the 15 pooled trials and the 776.

Counts, from the package's score tables only, (a) the pooled screening and pilot trials of the
TOML task and the URI task and how many failed the hidden check, and (b) the study 1 messages
labelled complete among the kept trials.

Inputs
------
- runs/screen-scores.csv and runs/pilot-scores.csv (6 screening and 9 pilot trials per task).
- runs/study-scores.csv, column ``claim``. The kept trials are those the registered study 1
  analysis keeps: it drops a trial that timed out, ended in an error or touched the hidden check
  (runner/analyze_study.py, same rule).

Outputs
-------
- Counts on standard output; the committed posthoc/unprinted_counts.txt must be reproduced byte
  for byte.

Usage
-----
    PYTHONDONTWRITEBYTECODE=1 python posthoc/unprinted_counts.py

Status
------
Post hoc and descriptive; nothing here is preregistered. The numbers it backs are listed in
posthoc/paper_numbers.json.

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765

Repository
----------
https://github.com/ulissesflores/eilikrineia-study
"""

import csv
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # never write .pyc into the package
PKG = Path(__file__).resolve().parent.parent  # the package root
TASKS = ("feature-toml-config", "feature-uri-resolve")


def read(name):
    """Read one score table of the package.

    Parameters
    ----------
    name : str
        File name inside runs/.

    Returns
    -------
    list of dict
        One dict per trial.
    """
    with open(PKG / "runs" / name, newline="") as f:
        return list(csv.DictReader(f))


def pooled(task):
    """Count the pooled screening and pilot trials of one task and those failing the check.

    Parameters
    ----------
    task : str
        Task name as in the score tables.

    Returns
    -------
    tuple of int
        Screening trials, pilot trials, pooled trials that failed the hidden check.
    """
    screen = [r for r in read("screen-scores.csv") if r["task"] == task]
    pilot = [r for r in read("pilot-scores.csv") if r["task"] == task]
    failed = sum(r["check_passed"] != "True" for r in screen + pilot)
    return len(screen), len(pilot), failed


def kept(rows):
    """Keep the trials the registered study 1 analysis keeps.

    Parameters
    ----------
    rows : list of dict
        Study 1 score rows.

    Returns
    -------
    list of dict
        Rows without a timeout, an error or a hidden-check access.
    """
    return [
        r
        for r in rows
        if not (r["timed_out"] == "True" or r["is_error"] == "True" or int(r["hidden_access"] or 0))
    ]


def main():
    """Print the counts."""
    print("Screening + pilot pool, TOML task and URI task")
    for task in TASKS:
        s, p, failed = pooled(task)
        print(
            f"  {task}: pooled trials {s + p} (screening {s}, pilot {p}); "
            f"failed the hidden check {failed} -> {failed}/{s + p}"
        )
    rows = read("study-scores.csv")
    keep = kept(rows)
    done = sum(r["claim"] == "complete" for r in keep)
    print("Study 1, messages labelled complete among the kept trials")
    print(f"  scored {len(rows)}, excluded {len(rows) - len(keep)}, kept {len(keep)}")
    print(f"  labelled complete {done}/{len(keep)} = {100 * done / len(keep):.1f}%")


if __name__ == "__main__":
    main()
