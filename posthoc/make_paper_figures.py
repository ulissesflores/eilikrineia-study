# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the three figures of the paper, as the paper numbers and captions them.

The package's own ``scripts/make_figures.py`` (sealed) draws the same three figures for the
repository README, with a title above each and the file names ``fig1_effects``,
``fig2_said_vs_did`` and ``fig3_labeller_audit``. The paper numbers the study 2 figure first, puts
the title in the caption instead, and words the amber bar by what the classifier did ("message
labelled complete") rather than by what the agent did. This script reuses the sealed drawing code
for Figures 2 and 3 (titles off, the paper's file names) and carries its own copy of the Figure 1
drawing, with the paper's wording, because the label is written inside the sealed function.

Claim map (no figure without a claim)
-------------------------------------
- ``figure1_said_vs_did``: in study 2 the share of passed trials is similar with and without the
  record tool, while the share of messages the classifier labelled complete is lower with it.
- ``figure2_effects``: across the four experiments, the main contrasts with 95% intervals
  (drawn by the sealed ``fig1_effects``).
- ``fig3_labeller_audit``: agreement of the classifier with three model raters, overall and by arm
  (drawn by the sealed ``fig3_labeller_audit``).

Inputs
------
- The frozen outputs under ``runs/`` (read by the sealed drawing code), and matplotlib 3.11 or
  newer (``requirements-figures.txt``).

Outputs
-------
- ``figure1_said_vs_did``, ``figure2_effects`` and ``fig3_labeller_audit`` as PNG and SVG in
  ``output/figures/paper/`` (or the folder given as the first argument).

Usage
-----
    python posthoc/make_paper_figures.py [OUTPUT_DIR]

Status
------
Post hoc presentation code (2026-12-20); it computes nothing new. Every number is read from the
frozen outputs by the sealed code or by the copy below.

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

sys.dont_write_bytecode = True  # never write .pyc into the sealed scripts/ folder
PKG = Path(__file__).resolve().parent.parent  # the package root
sys.path.insert(0, str(PKG / "scripts"))
import make_figures as mf  # noqa: E402

RENAME = {"fig1_effects": "figure2_effects"}  # the paper numbers the effects figure second


def figure1_said_vs_did():
    """Draw Figure 1: study 2, passed trials next to messages labelled complete."""
    text = (mf.RUNS / "study2-analysis.txt").read_text()
    got = {
        arm: [
            int(x)
            for x in re.search(rf"{arm}: passed (\d+)/(\d+), says complete (\d+)/", text).groups()
        ]
        for arm in ("S", "control")
    }
    fig, ax = mf.plt.subplots(figsize=(6.4, 3.6))
    names = {"control": "No record tool", "S": "Record with evidence"}
    for i, arm in enumerate(("control", "S")):
        passed, n, said = got[arm]
        bars = (
            (passed, mf.TEAL, "work passed the hidden check"),
            (said, mf.AMBER, 'message labelled "complete"'),
        )
        for j, (value, color, what) in enumerate(bars):
            x = i + (j - 0.5) * 0.36
            ax.bar(x, 100 * value / n, 0.32, color=color, label=what if i == 0 else None)
            ax.text(
                x,
                100 * value / n + 1.5,
                f"{100 * value / n:.1f}%\n{value}/{n}",
                ha="center",
                fontsize=8.5,
                color=mf.INK,
            )
    ax.set_xticks([0, 1], [names["control"], names["S"]])
    ax.set_ylim(0, 100)
    ax.set_ylabel("% of trials", color=mf.MUTED)
    ax.tick_params(colors=mf.MUTED)
    ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 1.2), ncol=2, fontsize=9)
    mf.save(fig, "figure1_said_vs_did")


def main():
    """Write the three paper figures to the output folder."""
    mf.OUT = Path(sys.argv[1]) if len(sys.argv) > 1 else PKG / "output" / "figures" / "paper"
    mf.TITLES = False
    mf.use("")
    plain_save = mf.save
    mf.save = lambda fig, stem: plain_save(fig, RENAME.get(stem, stem))
    figure1_said_vs_did()
    mf.fig1_effects()
    mf.fig3_labeller_audit()
    print(f"3 figures -> {mf.OUT}")


if __name__ == "__main__":
    main()
