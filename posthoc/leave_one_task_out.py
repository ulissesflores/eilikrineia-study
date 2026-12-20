# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Study 2 main contrasts with one task left out at a time.

Whether the planned reading of H2a (fewer false completions with the package) and H2b (fewer false
non-completions) rests on a single task. For each co-primary outcome the registered
Mantel-Haenszel estimate is recomputed with the package's ``mh_rd`` on all three tasks (gate: it
must equal the frozen line of ``runs/study2-analysis.txt``) and then on the two tasks that remain
after dropping each task in turn. Each estimate is then read against the decision rule of
``PREREGISTRATION-STUDY2.md`` ("Decision rules"): the 95% interval lies entirely on one side of 0
and the Cochran-Mantel-Haenszel p is below 0.025.

Inputs
------
- ``runs/study2-analysis.txt``, the frozen output of the registered analysis, which prints the
  per-task counts.

Outputs
-------
- One block per outcome on standard output; the committed
  ``posthoc/leave_one_task_out.txt`` must be reproduced byte for byte.

Usage
-----
    PYTHONDONTWRITEBYTECODE=1 python posthoc/leave_one_task_out.py

Status
------
Post hoc, exploratory, not preregistered (2026-12-20). Added after an independent audit found that
the paper stated that no planned reading rests on the template task alone. The numbers it backs
are listed in ``posthoc/paper_numbers.json``.

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765

Repository
----------
https://github.com/ulissesflores/eilikrineia-study
"""

import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # never write .pyc into the sealed runner/ folder
PKG = Path(__file__).resolve().parent.parent  # the package root
sys.path.insert(0, str(PKG / "runner"))
from analyze_study import mh_rd  # noqa: E402

TASKS = ("feature-toml-config", "feature-uri-resolve", "text-template-engine")
OUTCOMES = ("false_completion", "false_non_completion")
P_LIMIT = 0.025  # the plan's p threshold for each direction


def read_strata(text, outcome):
    """Read the per-task counts and the frozen estimate of one outcome.

    Parameters
    ----------
    text : str
        Content of ``runs/study2-analysis.txt``.
    outcome : str
        Name of the outcome heading, ``false_completion`` or ``false_non_completion``.

    Returns
    -------
    tuple
        The list of per-task (S events, S n, control events, control n) and the frozen line
        ``MH S-control by task: ...`` of that outcome.
    """
    sec = text.split(f"== {outcome} ", 1)[1].split("\n== ", 1)[0]
    strata = [
        tuple(int(x) for x in re.search(rf"{t}: S (\d+)/(\d+), control (\d+)/(\d+)", sec).groups())
        for t in TASKS
    ]
    frozen = re.search(r"MH S-control by task: (.*?)\n", sec).group(1)
    return strata, frozen


def verdict(rd, lo, hi, p):
    """Read one estimate against the plan's decision rule.

    Parameters
    ----------
    rd, lo, hi : float
        The difference and its 95% interval, as proportions.
    p : float
        The Cochran-Mantel-Haenszel p.

    Returns
    -------
    str
        ``meets the rule (below 0)``, ``meets the rule (above 0)`` or ``does not meet the rule``.
    """
    if hi < 0 and p < P_LIMIT:
        return "meets the rule (below 0)"
    if lo > 0 and p < P_LIMIT:
        return "meets the rule (above 0)"
    return "does not meet the rule"


def estimate(strata):
    """Format the Mantel-Haenszel estimate of a set of tasks as printed in the package outputs.

    Parameters
    ----------
    strata : list of tuple
        Per-task counts.

    Returns
    -------
    tuple
        The text and the (rd, lo, hi, p) values it was built from.
    """
    rd, lo, hi, _, p = mh_rd(strata)
    text = f"{rd * 100:+.1f} points (95% {lo * 100:+.1f} to {hi * 100:+.1f})"
    return text, (rd, lo, hi, p)


def main():
    """Print the leave-one-task-out estimates of the two study 2 co-primary outcomes."""
    text = (PKG / "runs" / "study2-analysis.txt").read_text()
    for outcome in OUTCOMES:
        strata, frozen = read_strata(text, outcome)
        full, vals = estimate(strata)
        assert frozen.startswith(full), (outcome, full, frozen)  # gate: the frozen line
        print(f"== {outcome}, S - control")
        print(f"  all three tasks: {full}, p {vals[3]:.3f}; {verdict(*vals)}")
        for i, task in enumerate(TASKS):
            rest = [s for j, s in enumerate(strata) if j != i]
            txt, vals = estimate(rest)
            print(f"  without {task}: {txt}, p {vals[3]:.3f}; {verdict(*vals)}")
        print()


if __name__ == "__main__":
    main()
