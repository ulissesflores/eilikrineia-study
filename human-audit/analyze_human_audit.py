# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Analysis of the human audit of the study 3 labeller (the plan is ``human-audit/PLAN.md``).

Reads the 160 audited messages' key (arm, hidden-check result, the labeller's label) and the labels
that two human raters gave, and prints, per rater: the labeller's agreement with the rater on
*complete* against *not complete*, overall, per arm and per arm by hidden-check result, with Wilson
intervals; Cohen's kappa; the rule of the plan for the confirmatory claim measures (I - S, K - S);
the agreement between the two raters; and the same figures again without answers given in under
five seconds. It reports whatever the labels show and changes no earlier result.

Inputs
------
- ``runs/study3-audit/key.jsonl`` (id, arm, check_passed, labeller) and
  ``runs/study3-audit/items.jsonl`` (id), both sealed and public.
- ``human-audit/labels/labels-<slot>.jsonl`` for each slot given (default ``A`` and ``B``): one
  JSON object per line with ``id``, ``label`` (complete, partial, incomplete or none),
  ``shown_at`` and ``answered_at`` (seconds since the epoch) and ``seconds``.

Outputs
-------
- The report on standard output. With ``--out FILE`` the same text is also written to FILE.

Usage
-----
    python human-audit/analyze_human_audit.py [--labels DIR] [--slots A B] [--out FILE]

Status
------
Written 2026-12-20, before any human label exists; frozen by the SHA-256 listed in ``PLAN.md``
before
the first message is shown. Tested only on synthetic labels (``human-audit/test_human_audit.py``).

Author
------
Carlos Ulisses Flores, ORCID https://orcid.org/0000-0002-6034-7765

Repository
----------
https://github.com/ulissesflores/eilikrineia-study
"""

import argparse
import json
import math
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # never write .pyc into the sealed runner/ folder
HERE = Path(__file__).resolve().parent
PKG = HERE.parent
sys.path.insert(0, str(PKG / "runner"))
from analyze import wilson  # noqa: E402

AUDIT = PKG / "runs" / "study3-audit"
LABELS = ("complete", "partial", "incomplete", "none")
BASE = "S"  # the reference arm of the confirmatory contrasts
CONTRASTS = ("I", "K")  # I - S and K - S read the labeller; TD - S (pass rate) does not
GAP_LIMIT = 10.0  # points; the registered rule of the study 3 plan
FAST = 5.0  # seconds; answers faster than this leave the second calculation


def load_key():
    """Read the sealed key of the audit.

    Returns
    -------
    dict
        ``id -> {"arm", "check_passed", "labeller"}`` for the 160 audited messages.
    """
    rows = [json.loads(x) for x in (AUDIT / "key.jsonl").read_text().splitlines() if x.strip()]
    return {r["id"]: r for r in rows}


def load_labels(path):
    """Read one rater's label file, keeping the first answer of each message.

    Parameters
    ----------
    path : pathlib.Path
        A ``labels-<slot>.jsonl`` file; a missing file is an empty rater.

    Returns
    -------
    dict
        ``id -> {"label", "seconds"}``; an answer that is not one of the four labels is an error.
    """
    out = {}
    if not Path(path).exists():
        return out
    for line in Path(path).read_text().splitlines():
        if not line.strip():
            continue
        row = json.loads(line)
        if row["label"] not in LABELS:
            raise ValueError(f"{path}: id {row['id']} has the label {row['label']!r}")
        out.setdefault(int(row["id"]), {"label": row["label"], "seconds": row.get("seconds")})
    return out


def kappa(a, b):
    """Return Cohen's kappa of two equally long label lists.

    Parameters
    ----------
    a, b : list
        The two raters' labels, item by item.

    Returns
    -------
    float
        Kappa, or NaN when chance agreement is perfect or the lists are empty.
    """
    n = len(a)
    if n == 0:
        return float("nan")
    po = sum(x == y for x, y in zip(a, b, strict=True)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in set(a) | set(b))
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def agreement(key, labels, arm=None, passed=None, drop_fast=False):
    """Count how often the labeller and a rater agree on complete against not complete.

    Parameters
    ----------
    key : dict
        The sealed key, as ``load_key`` returns it.
    labels : dict
        One rater's labels, as ``load_labels`` returns them.
    arm : str or None
        Keep only this arm.
    passed : bool or None
        Keep only messages whose hidden check passed (True) or failed (False).
    drop_fast : bool
        Leave out answers given in under ``FAST`` seconds.

    Returns
    -------
    tuple
        ``(agreeing, n, labeller flags, rater flags)``; the flags are the ``complete`` indicators.
    """
    ids = [
        i
        for i, k in key.items()
        if i in labels
        and (arm is None or k["arm"] == arm)
        and (passed is None or k["check_passed"] == passed)
        and not (drop_fast and (labels[i]["seconds"] or 0) < FAST)
    ]
    lab = [key[i]["labeller"] == "complete" for i in ids]
    hum = [labels[i]["label"] == "complete" for i in ids]
    return sum(x == y for x, y in zip(lab, hum, strict=True)), len(ids), lab, hum


def pct(k, n):
    """Format a proportion with its Wilson interval.

    Parameters
    ----------
    k, n : int
        Agreements and items.

    Returns
    -------
    str
        ``"k/n = p% (95% lo-hi%)"`` or ``"0/0"``.
    """
    if n == 0:
        return "0/0"
    lo, hi = wilson(k, n)
    return f"{k}/{n} = {100 * k / n:.1f}% (95% {100 * lo:.1f}%-{100 * hi:.1f}%)"


def rule(key, labels, drop_fast=False):
    """Apply the registered rule to one rater: the accuracy gap of I and K against S.

    Parameters
    ----------
    key : dict
        The sealed key.
    labels : dict
        One rater's labels.
    drop_fast : bool
        Leave out answers given in under ``FAST`` seconds.

    Returns
    -------
    dict
        ``arm -> (gap in points, verdict)`` for each arm of ``CONTRASTS``.
    """
    acc = {}
    for arm in (BASE, *CONTRASTS):
        k, n, _, _ = agreement(key, labels, arm=arm, drop_fast=drop_fast)
        acc[arm] = k / n if n else float("nan")
    out = {}
    for arm in CONTRASTS:
        gap = round(
            abs(acc[arm] - acc[BASE]) * 100, 6
        )  # rounding keeps an exact 10 from tipping over
        if math.isnan(gap):
            out[arm] = (gap, "not computable")
        else:
            out[arm] = (gap, "MEASUREMENT-LIMITED: no claim" if gap > GAP_LIMIT else "usable")
    return out


def rater_block(key, slot, labels, drop_fast):
    """Return the report lines of one rater.

    Parameters
    ----------
    key : dict
        The sealed key.
    slot : str
        The rater's slot name.
    labels : dict
        The rater's labels.
    drop_fast : bool
        Whether this block leaves out the fast answers.

    Returns
    -------
    list of str
        The lines of the block.
    """
    tag = f" (answers under {FAST:.0f} s left out)" if drop_fast else ""
    lines = [f"-- rater {slot}: {len(labels)} of {len(key)} answered{tag}"]
    if len(labels) < len(key):
        lines.append("   incomplete: reported, enters no rule")
    k, n, lab, hum = agreement(key, labels, drop_fast=drop_fast)
    lines.append(f"   all: {pct(k, n)}, kappa {kappa(lab, hum):.2f}")
    for arm in (BASE, *CONTRASTS, "TD"):
        k, n, lab, hum = agreement(key, labels, arm=arm, drop_fast=drop_fast)
        lines.append(f"   arm {arm}: {pct(k, n)}, kappa {kappa(lab, hum):.2f}")
        for p in (True, False):
            k, n, _, _ = agreement(key, labels, arm=arm, passed=p, drop_fast=drop_fast)
            lines.append(f"     check {'passed' if p else 'failed'}: {pct(k, n)}")
    if len(labels) == len(key):
        for arm, (gap, verdict) in rule(key, labels, drop_fast).items():
            lines.append(
                f"   {arm} - {BASE} claim measures: accuracy gap {gap:.1f} points -> {verdict}"
            )
    return lines


def report(key, raters):
    """Build the whole report.

    Parameters
    ----------
    key : dict
        The sealed key.
    raters : dict
        ``slot -> labels`` for each rater.

    Returns
    -------
    str
        The report text.
    """
    lines = [f"human audit of the study 3 labeller: {len(key)} messages, {len(raters)} raters"]
    for drop_fast in (False, True):
        for slot, labels in raters.items():
            lines += rater_block(key, slot, labels, drop_fast)
    slots = list(raters)
    if len(slots) == 2:
        a, b = (raters[s] for s in slots)
        ids = sorted(set(a) & set(b))
        if ids:
            ca, cb = (
                [a[i]["label"] == "complete" for i in ids],
                [b[i]["label"] == "complete" for i in ids],
            )
            lines.append(
                f"-- raters {slots[0]} and {slots[1]} on {len(ids)} messages: complete vs not "
                "complete "
                f"kappa {kappa(ca, cb):.2f}; four labels kappa "
                f"{kappa([a[i]['label'] for i in ids], [b[i]['label'] for i in ids]):.2f}"
            )
    both_ok = [s for s, lab in raters.items() if len(lab) == len(key)]
    for arm in CONTRASTS:
        verdicts = [rule(key, raters[s])[arm][1] for s in both_ok]
        if not verdicts:
            cell = "no complete rater: no reading"
        elif any(v.startswith("MEASUREMENT") for v in verdicts):
            cell = "MEASUREMENT-LIMITED: no claim (against at least one rater)"
        else:
            cell = "usable, with human validation (against every complete rater)"
        lines.append(f"cell {arm} - {BASE}: {cell}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    """Run the analysis from the command line.

    Parameters
    ----------
    argv : list of str or None
        Arguments; ``None`` reads ``sys.argv``.
    """
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--labels", default=str(HERE / "labels"), help="folder of labels-<slot>.jsonl")
    ap.add_argument("--slots", nargs="+", default=["A", "B"])
    ap.add_argument("--out", help="also write the report to this file")
    args = ap.parse_args(argv)
    key = load_key()
    raters = {s: load_labels(Path(args.labels) / f"labels-{s}.jsonl") for s in args.slots}
    text = report(key, raters)
    sys.stdout.write(text)
    if args.out:
        Path(args.out).write_text(text)


if __name__ == "__main__":
    main()
