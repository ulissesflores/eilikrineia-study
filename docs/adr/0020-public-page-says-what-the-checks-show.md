# 0020. The public page says what each check shows, and no more

- Status: accepted
- Date: 2026-12-23

## Context

The README opened with "It did not change the work". The data support less: in study 2 the task-adjusted pass rate differed by −1.2 points, with a 95% interval of −6.0 to +3.5 (`posthoc/study2_preoutage.txt`). Other sentences were wider than their
checks: the public and private records of study 1 (the arms differ in what the agent was told), a "null result on publicity"
(agents told of publication wrote fewer records, `posthoc/claim_counts.txt`), the byte identity of
every file, a list of the paper's numbers described as complete, and four translations that turned "half as often"
into "half of the time".

## Decision

1. The opening states the measured change in what the agent said and that no change in the pass rate was detected,
   with the interval beside it. The other numbers sit in Results, next to their definitions.
2. The rates 73.5% and 77.5% are named as coming from the sensitivity file, which keeps 506 and 495 trials. On the 505
   and 493 trials of the main analysis they are 73.9% and 77.4%.
3. The list of the paper's numbers is described as a list that is tested, not as proof that it is complete.
4. The sealed tests fix some sentences of the README and of `docs/findings.md`. Those stay, with the qualification in
   the same sentence or the next one.
5. No sealed file changes. The post hoc scripts, cited by the paper, do not change either.

## Known limits left in place

- `posthoc/verify_paper_numbers.py` does not compare the printed value of the few entries that only ask whether a text
  is present in the output, and nothing detects a printed value missing from the list. Both belong in the next release.
- The headline of Figure 1, drawn by the sealed `scripts/make_figures.py`, says "What each treatment changed"; the
  figure shows seven contrasts and leaves out two of the five confirmatory tests of study 3, which the table gives.

## Alternatives considered

- Keep the short opening and qualify it further down: rejected, many readers see only the opening.
- Change the sealed test to use 73.9% and 77.4%: rejected, the seal of a published version is not remade for wording.
