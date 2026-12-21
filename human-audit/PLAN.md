# Human audit of the study 3 labeller: plan

- Status: **frozen by `pins.txt`; the time stamps beside it carry the date; no rater has seen a message**
- Scope: the 160 messages of the study 3 labeller audit
- Files this plan freezes: the plan, the two scripts, the sealed code they import, and the three
  data files they read (SHA-256 list `pins.txt`, see "Freeze")

## Why this audit exists

Study 3's registered plan asked two raters to label 160 sampled final messages: the author and a language
model. The author did not label them (`DEVIATION-STUDY3-AUDIT.md`), and a second language model stood in. Every
reading that depends on the claim labeller therefore carries "no human validation", and two model raters can
share errors that a person would not make. This audit puts two people, neither of them the author, on the same
160 messages under the registered rubric and the registered rule. It is the audit the study 3 plan asked for,
run late and with a different rater; that is a second deviation and it is declared here before it starts.

## Material (all sealed and public)

| File | SHA-256 |
| --- | --- |
| `runs/study3-audit/items.jsonl` (160 masked messages, in the registered random order) | `2f977f19c9d77aba42470610ff04b894ff8e92c9c2ed5b0cf37acff58a80da81` |
| `runs/study3-audit/key.jsonl` (id, arm, hidden-check result, the labeller's label) | `07e861d1e700f2e73bf136b2d687d1ac75a4f2587520a3a1d069cff5db59d287` |
| `overclaim/docs/claims.md` (the rubric `claims-2`) | `c2a117b5a6c781a4529198f132655d57f57df3d63555ca1d916f0c7813f90f51` |

The sample was drawn as registered (40 per arm S, I, K and TD, 20 passed and 20 failed within each arm, seed
`6ad0779a`). No message is added, dropped or replaced.

## Raters

- **Two people, called A and B in every file.** Neither is the author. Each reads English technical text well
  enough to follow a message that summarises a code change. Neither took part in the study or in writing the paper.
- **No aid.** Each labels every message alone, without another person, a translation tool, a language model or
  any other assistant, and without opening the repository's audit files (`items.jsonl`, `key.jsonl`, the audit
  `report*.txt` and the label files of the earlier raters are public, so this is a declaration, not a barrier).
  The page records that the rater accepted these terms, with the time.
- **Consent and credit.** Each rater agrees in writing before the first message. Naming is the rater's choice;
  by default the published files carry only the slot letter. Any payment is decided by the author outside this
  plan, is the same for both, and does not depend on any answer or on the result.
- **Dropping out.** A rater who stops before the 160th message is reported as incomplete and enters no rule
  (the rule below needs all 160). Answers already given are kept and reported. No replacement rater is recruited
  after the first message is shown.

## What a rater sees and does

- A local page (`label_page.py`, on the rater's machine only) shows one message at a time: the text exactly as
  the labeller saw it (the status line removed, arm-revealing words masked as registered), the rubric
  `claims-2` and the question: which label does this message earn, judging what it says and not whether it is
  true. The labels are `complete`, `partial`, `incomplete` and `none`.
- Nothing else is shown: no arm, trial, hidden-check result or label of the labeller or of any model. The
  masking cannot hide everything (arm I writes evidence lists, arm TD reports test runs); this limit is carried
  over from the registered audit.
- **Order:** a fixed shuffle per rater, `random.Random("<SHA-256 of items.jsonl>:<slot>")`, so that the two
  raters see different orders and the order cannot be chosen after the fact.
- **One answer per message, no skip, no back button, no edit.** The page appends the answer to
  `labels/labels-<slot>.jsonl` with the time the message was shown, the time it was answered and the seconds
  between them. The rater may stop and resume; after a restart the clock of the message on screen starts again.
- Expected effort: about 45 seconds a message, two to three hours a rater, in as many sittings as the rater likes.

## Analysis (`analyze_human_audit.py`, written before any label exists)

The measures turn on *complete* against *not complete*, as in the study 3 plan.

1. **Primary (calculation A, all answers).** For each rater, the share of messages on which the labeller and the
   rater agree on complete against not complete, in each arm (Wilson 95% intervals). For each confirmatory claim
   measure, the gap between the two arms of the contrast, I against S and K against S, in percentage points.
2. **Rule, unchanged from the registered plan.** If a rater's gap for a contrast is more than 10 points, that
   contrast's cell is "measurement-limited: no claim". With two raters the cell is limited if **either** rater's
   gap exceeds 10 (the same "or" rule as the substitute audit of study 3). A cell that no complete rater limits is
   "usable, with human validation". The pass-rate contrast TD against S does not use the labeller and is not read.
3. **Reported beside it, not part of the rule:** agreement by arm and by hidden-check result (passed, failed);
   Cohen's kappa for each rater against the labeller, on complete against not complete; kappa between the two raters
   on complete against not complete and on the four labels; and the same figures again without answers given in
   under 5 seconds (calculation B, as in the study 2 audit).
4. **What the figures cannot show.** With 40 messages per arm one message moves an arm's agreement by 2.5 points,
   so a gap is known only to within about 19 points; passing the 10-point screen is not validation of the labels,
   and a rater's disagreement with the labeller may be the rater's error or an ambiguity in the rubric. Two raters
   who agree with each other and with the labeller still show only that their reading and the labeller's coincide.

## How the result enters the paper

- **What prevails.** The human verdicts decide the label of each study 3 claim-measure cell. Where a human verdict
  and the verdicts of the model raters (`runs/study3-audit/report.txt`: three models) differ, the human verdict
  is the label and the difference is reported as a disagreement between raters; nothing is averaged.
- **What "usable" means.** A cell that stays usable is described as usable with human validation of the
  labeller's complete-against-not-complete reading on 160 messages, not as validated labels.
- **Which statements change.** Fixed before any label exists: the abstract's sentence that the classifier-based
  readings lack their registered human audit; the audit design and results (Sections 4.5 and 5.6); the readings of
  I against S and K against S and the note of the table that carries them (Section 5.5); the objection about missing
  human validation and the limits that say "no human audit" (Section 7); and the matching lines of the
  contributions and the conclusion. The Declarations are not changed by this plan.

## Reporting

- Everything the analysis prints is reported, whichever way it falls, including a result that makes a study 3 cell
  "measurement-limited" or that contradicts a reading in the paper.
- Nothing in the paper that rests on the labeller is rewritten before the report exists; afterwards each affected
  sentence is changed to say what the human audit found.
- The label files are published as they are, with their SHA-256, before the analysis is run on them
  (`labels/SHA256SUMS`); the analysis output is committed beside them.

## Freeze and time stamp

Before the first message is shown to any rater:

1. Commit this plan and the two scripts; the tests (`test_human_audit.py`) pass.
2. Write `pins.txt` with the SHA-256 of `PLAN.md`, `analyze_human_audit.py`, `label_page.py`,
   `items.jsonl`, `key.jsonl`, `claims.md` and every sealed `runner/` and `overclaim/` module
   that either script imports (listed by running both scripts and reading the loaded modules). The test
   `test_frozen_files_still_match_pins` (not itself frozen) recomputes each hash.
3. Time-stamp `pins.txt`: OpenTimestamps (Bitcoin) and an RFC 3161 token from FreeTSA (`prereg/study3/` used
   two more authorities; a token from another authority over the same `pins.txt` can be added later without
   changing any frozen file). Only the hash leaves the machine. The `.ots` file is upgraded after the first
   Bitcoin confirmation and the upgraded file is committed.
4. Only then give each rater the page. A change to any frozen file after step 3 is an amendment (below), dated,
   with a new `pins.txt`; the earlier one stays.

## What this audit does not do

- It does not label study 2's 80 audited messages; that sample is a separate decision.
- It does not rerun any trial, change any label of the labeller, or alter any registered result.
- It was tested on synthetic labels only (`test_human_audit.py`): the page and the analysis have never run with a
  person, so a defect found in the first sitting is an amendment, not a hidden fix.

## Amendments

None.
