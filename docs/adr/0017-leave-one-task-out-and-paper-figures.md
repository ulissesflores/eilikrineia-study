# 0017. Leave-one-task-out reading of study 2, and the paper's figures as public code

- Status: accepted
- Date: 2026-12-20

## Context

An independent audit of the package against the paper found one statement that the package could not support. The
paper said that no planned reading rests on the template task alone. Recomputing study 2's co-primary contrasts
with one task left out at a time, with the package's own Mantel-Haenszel function, shows that the reading of H2a
(fewer false completions with the package) does not meet the preregistered rule without the template task: the
estimate is -3.4 points (95% interval -7.3 to +0.5, *p* = .124), while the reading of H2b holds under every
removal. The same audit found two smaller gaps: the paper's Figures 1 and 2 had no public script (the package's
figure script numbers them the other way round and words one bar by what the agent said, not by what the
classifier labelled), and the sealed test layer cannot grow without changing the `chain_hash`.

## Decision

- Add `posthoc/leave_one_task_out.py` and its committed output. It reads the per-task counts printed in
  `runs/study2-analysis.txt`, gates on reproducing the frozen all-task estimate, and reads every estimate against
  the plan's rule. The paper states the three removals, and the manifest maps each printed number to the line that
  prints it.
- Add `posthoc/make_paper_figures.py`, which redraws the three figures of the paper into `output/figures/paper/`
  (sealed drawing code reused for Figures 2 and 3, a copy of the Figure 1 drawing with the paper's wording). The PNG
  files are byte-identical to those in the paper.
- Keep both outside the seal, as in [0012](0012-post-hoc-supplement-outside-the-seal.md): the `chain_hash` of
  version 1.0.0 is unchanged.
- Report the result as it came, including that it weakens one reading; the paper's conclusion and abstract say so.

## Alternatives considered

- **Leave the sentence and add a footnote.** The sentence was false for the reading it described; a footnote does not
  repair a false statement, and the number would still have no script.
- **Edit `scripts/make_figures.py` to match the paper.** It is sealed; editing it breaks the seal and the published
  version's provenance.
- **Drop the task from the analysis.** It is the only task whose hidden check was valid from the start; dropping it
  is a post hoc choice made after seeing the result.

## Consequences

- The package's manifest grows from 373 to 381 entries; the post hoc scripts from 28 to 29.
- A reader can reproduce every number added to the paper in this change with one command each.
- The figure script needs matplotlib 3.11 or newer; continuous integration does not run it.
