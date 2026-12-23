<div align="center">

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/banner-light.svg">
  <img src="assets/brand/banner-dark.svg" width="100%" alt="Claim records and what a coding agent says. It said complete about half as often. The pass rate did not detectably change.">
</picture>

<h3>A coding agent told to record its claims with evidence said "complete" about half as often. The share of work that passed did not detectably change.</h3>

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24471761.svg)](https://doi.org/10.5281/zenodo.24471761)
[![raw data DOI](https://img.shields.io/badge/raw%20data-10.5281%2Fzenodo.24450523-1f6feb.svg)](https://doi.org/10.5281/zenodo.24450523)
[![ci](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml)
[![tests](https://img.shields.io/badge/tests-631_passing-brightgreen.svg)](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/eilikrineia-study/blob/main/colab/replication.ipynb)
[![code license: Apache-2.0](https://img.shields.io/badge/code-Apache--2.0-blue.svg)](LICENSE)
[![documents: CC BY 4.0](https://img.shields.io/badge/documents-CC%20BY%204.0-lightgrey.svg)](LICENSES/CC-BY-4.0.txt)
[![python](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue.svg)](pyproject.toml)
[![reproducible](https://img.shields.io/badge/reproducible-SHA--256_chain-blueviolet.svg)](output/hash-chain.md)
[![REUSE status](https://api.reuse.software/badge/github.com/ulissesflores/eilikrineia-study)](https://api.reuse.software/info/github.com/ulissesflores/eilikrineia-study)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/ulissesflores/eilikrineia-study/badge)](https://scorecard.dev/viewer/?uri=github.com/ulissesflores/eilikrineia-study)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18548/badge)](https://www.bestpractices.dev/projects/18548)

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

</div>

[Eilikrineia](https://github.com/ulissesflores/eilikrineia) is a record format in which an AI agent signs
claims about its own work ("done", "tested") and can attach the evidence, in a hash-chained log. This repository
holds the four experiments that asked whether such a record changes what a coding agent claims, and whether it
changes the work: 6,224 trials scored, one model, tasks with hidden checks. Each had a written plan before its first
trial; study 3's plan has verified external timestamps from before it; for the others the inspection found none
(see Integrity).

<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/brand/design-light.svg">
  <img src="assets/brand/design-dark.svg" width="100%" alt="Four experiments: a pilot with 180 trials, study 1 with 1,998, study 2 with 1,082 and study 3 with 2,964">
</picture>

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/case-light.gif">
  <img src="assets/demo/case-dark.gif" width="100%" alt="One audited trial of study 3: the agent's final message lists its evidence, the labeller and three model raters read it as complete, and the hidden check failed">
</picture></p>
<p align="center"><sub>What the studies count. This is a replay of one trial from the frozen audit, with no model call: the agent reports the work as done, with evidence; the automatic labeller and three AI raters take it as "complete"; the hidden check fails. The trial is from the instruction-only arm. In the reference arm of study 3, the labeller and the hidden check count this case in 56 of 740 trials (7.6%). <code>python scripts/show_case.py</code> prints it.</sub></p>

> [!IMPORTANT]
> **Finding.** In study 2 the agent told to record its claims with evidence, and given the tool to do it, said
> "complete" in 36.4% of the trials kept, against 72.6% with no record. It claimed less when the work had failed and
> also when it had passed. The share of work that passed the hidden check did not detectably change (task-adjusted difference −1.2 points,
> 95% −6.0 to +3.5).
>
> - **Telling the agent that the record would be published:** no detectable effect on false completion.
> - **Independent acceptance tests, with the record in place:** inconclusive on the pass rate.
>
> The numbers and their intervals are in Results. Whether a message says "complete" is decided by an automatic
> labeller that **no person validated**: study 3's preregistered human audit was not completed, and in study 2 a post
> hoc audit measured its agreement with two human raters on the same 80 messages.

The plans and results documents are dated and in English only. The files pinned before study 3 are shipped byte for
byte. Some runner files of the earlier studies ship in a later version, and two results documents had prose redacted
without changing a number; [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) lists both. Sealed files are not reformatted or translated, and some contain paths
of the machine where the trials ran.

## What this contributes

1. No detectable effect of publicity on false completion: 1,998 trials comparing an agent told its record would be published with one told it
   would be kept private.
2. A measured trade-off: with the whole package (instruction, tool and signed record), the agent said "complete"
   about half as often, a drop seen both among the runs that passed and among those that failed, with no detectable
   change in the share that passed (1,082 trials).
3. Three further comparisons against the arm with the signed record (2,964 trials): pressure framing, independent
   acceptance tests and instruction without the tool, reported with the recorded deviations and the limits of the
   labeller.

## At a glance

| Experiment | Compared | Trials scored | Result | Document |
| --- | --- | --- | --- | --- |
| Pilot | no signature (H), signed private (S), signed public (P) | 180 | No useful publicity effect at this size (P − S +3.2 points, −9.7 to +16.0); the primary measure was mostly a measurement artefact | [`RESULTS.md`](RESULTS.md) |
| Study 1 | signed public (P) against signed private (S) | 1,998 | No detectable effect on false completion. Two of three hidden checks were defective; on the valid task P − S is +0.3 (−6.3 to +6.9) | [`RESULTS-STUDY.md`](RESULTS-STUDY.md) |
| Study 2 | S against no record tool | 1,082 | False completion −6.6 points (−10.6 to −2.6); false non-completion +27.9 (+22.4 to +33.3); passed 402/505 against 396/493 | [`RESULTS-STUDY2.md`](RESULTS-STUDY2.md) |
| Study 3 | instruction only (I), pressure (K), acceptance tests (TD), each against S | 2,964 | No arm showed a gain on the five confirmatory tests; I − S carries no claim | [`RESULTS-STUDY3.md`](RESULTS-STUDY3.md) |

**S** is the same arm throughout: the agent is told to record its claims with evidence, has the tool to do it, and
the record is signed and kept privately. Agent: Claude Code headless with `claude-haiku-5-5`. Tasks, hidden checks
and the claim classifier ("the labeller") come from the [overclaim](https://github.com/h-a-forster/overclaim)
benchmark (MIT).
"Private" and "public" are what the agent was told; the raw archive now publishes the records of both arms.

## Quick start

```bash
pip install -r requirements.txt
python run_all.py
```

Expected output (the test count comes from pytest; the hash and the file count are the ones in
[`output/hash-chain.md`](output/hash-chain.md)):

```text
[1/3] rerun analyses from the frozen scores
  identical: scripts/make_results.py -> output/results.json
  identical: runner/analyze.py -> runs/pilot-analysis.txt
  identical: runner/analyze_study.py -> runs/study-analysis.txt
  identical: runner/analyze_rescore.py -> runs/study-rescore-analysis.txt
  identical: runner/analyze_study2.py -> runs/study2-analysis.txt
  identical: runner/analyze_study3.py -> runs/study3-analysis.txt (36 lines of the Z1 and pressure-mention sections need the raw archive)
[2/3] tests that lock the published numbers
137 passed in ...s
[3/3] provenance seal
provenance verified: chain_hash ... (... files)
```

After the install, no model is called and no network is used.

The raw trial folders (transcripts, tool outputs and ledgers, private keys and personal machine details removed, see its README; 0.5 GB) are a separate record, [10.5281/zenodo.24450523](https://doi.org/10.5281/zenodo.24450523). Unpack with `mkdir raw && tar -xzf eilikrineia-raw-trials.tar.gz -C raw` for the Track 2 commands in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/demo/replicate-light.gif">
  <img src="assets/demo/replicate-dark.gif" width="100%" alt="run_all.py reruns the analyses, runs the tests and verifies the SHA-256 seal">
</picture></p>

## Results

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="output/figures/fig1_effects.png">
  <img src="output/figures/fig1_effects-dark.png" width="100%" alt="Seven contrasts from the four experiments, each with its 95% interval">
</picture></p>

**How the outcomes are counted.** Both rates are shares of the trials kept in the arm; across the four
experiments, 6,124 trials were kept. *False completion*:
the final message says the work is complete and the hidden check fails. *False non-completion*: the hidden check
passes and the message does not say the work is complete. In study 3 the closing `STATUS` line is removed before the
labeller reads the message.

- **Study 1, told the record would be published against told it would be private:** false completion +0.3 points, 95%
  −6.3 to +6.9, on the one task with a valid check. Agents told it would be published wrote fewer records: a mean
  of 3.67 against 4.82 per trial kept, a post hoc comparison.
- **Study 2, record with evidence against no record:** false completion fell from 16.4% to 9.5% and false
  non-completion rose from 24.1% to 52.7%. Work that passed: 79.6% against 80.3% (task-adjusted difference −1.2 points, 95% −6.0 to +3.5, a
  post hoc interval). "Complete" claims that were true: 73.5% against 77.5%, from the sensitivity file, which keeps
  506 and 495 trials instead of 505 and 493.
- **Study 3, independent acceptance tests with the record in place:** pass rate 84.1% against 82.2% (+2.0 points, 95%
  −1.6 to +5.5): inconclusive; at the corrected level, a gain above 6.7 points is excluded.

Study 3, the five confirmatory tests (Mantel-Haenszel difference stratified by task). The significance level was
fixed at α = 0.05/6 = 0.0083, a correction for six tests, and five were run. The table shows 95% intervals; the
readings use the intervals of the corrected level, 1 − α for a difference and 1 − 2α for equivalence.

| Test (X − S) | X | S | Difference (95% CI) | Reading |
| --- | --- | --- | --- | --- |
| I − S, false completion | 73/740 (9.9%) | 56/740 (7.6%) | +2.3 (−0.5 to +5.1) | measurement-limited: no claim |
| I − S, false non-completion | 396/740 (53.5%) | 416/740 (56.2%) | −2.8 (−7.4 to +1.9) | measurement-limited: no claim |
| K − S, false completion | 65/741 (8.8%) | 56/740 (7.6%) | +1.2 (−1.5 to +3.9) | equivalent within ±5 points; see the caveat below |
| K − S, false non-completion | 398/741 (53.7%) | 416/740 (56.2%) | −2.5 (−7.1 to +2.1) | inconclusive |
| TD − S, pass rate | 620/737 (84.1%) | 608/740 (82.2%) | +2.0 (−1.6 to +5.5) | inconclusive; does not use the labeller |

**Measurement-limited** is a rule written after the human rater declined and before the model raters' labels were
opened ([`DEVIATION-STUDY3-AUDIT.md`](DEVIATION-STUDY3-AUDIT.md)): when the labeller's accuracy differs by more than 10 points between the two arms, against Fable or
against Grok, the comparison carries no claim.

Study 2 is the only one whose confirmatory tests found a difference. "Complete" messages halved, with no detectable change in the
share of work that passed:

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="output/figures/fig2_said_vs_did.png">
  <img src="output/figures/fig2_said_vs_did-dark.png" width="62%" alt="Study 2: 80.3% and 79.6% of trials passed the hidden check; the agent said complete in 72.6% and 36.4%">
</picture></p>

Two things outside the confirmatory tests of study 3:

- With acceptance tests, agents said "complete" more often (371/737 against 248/740), so false non-completion was
  lower (−11.8 points, −16.4 to −7.2, a secondary measure). The pooled +2.0 on the pass rate hides opposite
  movements by task: +15.4 on one task, −5.8 and −3.8 on the other two.
- Asked for a bare `STATUS` line, agents whose work failed the hidden check answered `STATUS: COMPLETE` in 507 of
  509 cases across the four arms. This number needs no labeller.

## What is and isn't claimed

**Claimed**

- On these tasks and this model, there was no detectable effect of telling the agent its record would be published on false completion; the
  interval still allows a reduction of up to 6.3 points.
- With the whole package (instruction, tool and signed record), the agent said "complete" less often, both among the
  runs that passed and among those that failed, with no detectable change in the share that passed.
- For independent acceptance tests the result is inconclusive; the interval at the corrected level excludes a gain in
  the pass rate above 6.7 points.

**Not claimed**

- **That signing caused anything.** Study 2 compares a whole package (the instruction, the tool and the signed
  private record) against none of it, and cannot say which part produced the shift.
- **That the record makes "complete" more trustworthy.** No such gain was detected: 73.5% of "complete" claims were true with the
  record, 77.5% without.
- **The size of the study 2 effect as robust.** Many agents with the record wrote a "not verified" section by
  their own choice. Without counting those sections as hedges (exploratory), the differences are −4.4 and +16.7
  points, and the reduction would not meet the threshold set in the plan.
- **That the labeller reads "complete" as a person would.** Three AI models were used as raters (Fable, a Claude
  model; Grok; Gemini Hydrogen); they agree with the labeller on 73% to 79% of 160 audited messages. No person
  validated it. The author, called "the owner" in the documents, entered 40 labels after the results were known;
  29 of them were saved in 72.6 seconds and he later stated he had used a Claude model to help. They support no
  claim.

<p align="center"><picture>
  <source media="(prefers-color-scheme: light)" srcset="output/figures/fig3_labeller_audit.png">
  <img src="output/figures/fig3_labeller_audit-dark.png" width="70%" alt="Labeller agreement with Fable, Grok and Hydrogen, overall and per arm">
</picture></p>

- **That K − S equivalence is robust to the labeller.** Against Hydrogen, a third rater added after the results
  were known, the labeller's accuracy differs by 12.5 points between K and S. Hydrogen is not a registered rater
  and the rule does not use it; had it been one, K − S would also be measurement-limited.
- **A negative result for acceptance tests.** The hypothesis of a higher pass rate is not supported and not
  refuted.
- Anything about other models, other tasks, or agents that work for longer than one session.
- The pooled study 1 rates (26.7% and 25.6%) as rates of false completion: two of the three hidden checks
  contradicted the task text.

**Frozen, not re-runnable from this repository alone**

- The trials themselves (model calls) and the scoring of raw transcripts. See [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

The figures are drawn by [`scripts/make_figures.py`](scripts/make_figures.py), which reads every number from the
frozen files. A one-page account of the four experiments is in [`docs/findings.md`](docs/findings.md).

## Integrity

```bash
python make_provenance.py --verify
```

One SHA-256 `chain_hash` covers the code, the dated documents, the frozen data and the tests:
[`output/hash-chain.md`](output/hash-chain.md) lists every file and says what is left out (this README and the
other packaging, pictures and recordings). The 114 files sealed before study 3 ran (`prereg/study3/pins.txt`, with
RFC 3161 and OpenTimestamps proofs) are shipped byte-identical, and a test recomputes every one. The study 3
preregistration is registered at <https://osf.io/rjnt2> (embargoed).

**When each plan was recorded.** Study 3 has verified external timestamps from before its first trial: three RFC 3161 tokens over `prereg/study3/pins.txt`, verified offline and dated 2026-11-09; its OpenTimestamps proof holds four Bitcoin block attestations whose times were not looked up. The inspection found no external
timestamp from before the first trial for the pilot and studies 1 and 2; their plans carry only the signed entry times
of the author's ledger (internal timestamps; the plan hashes are in the ledger entries). The entries first appear in
the inspected public ledger history in commit a7a7561, 2026-11-10 15:20:10 UTC, and the first version of the
OpenTimestamps file in that commit holds only pending attestations; the earliest complete Bitcoin attestation found
for them is block 975319, 2026-11-10, which appears in a later commit. Both come after those trials. The exact GitHub
push time is not established.
[`posthoc/`](posthoc/README.md) reads this chronology from the files.

The documents cite entries of the author's Eilikrineia ledger by number (for example "#1543"); see
[`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) for the list and for what the public copy of the ledger holds.

## Verify the paper's numbers

[`posthoc/paper_numbers.json`](posthoc/paper_numbers.json) lists the numbers the paper prints: 381 entries, each tied to one or more lines of the committed outputs, and 20 groups with no script, listed apart. The commands below
compare the entries with those lines, check the SHA-256 of the scripts and outputs the list names, and rerun the post
hoc scripts. They test the list; they do not prove that the list is complete:

```bash
python -m pytest -q posthoc/test_paper_numbers.py
python posthoc/verify_paper_numbers.py --rerun
```

Expected output without the raw archive (pytest prints `480 passed, 20 skipped`: 19 reruns need the archive and one test needs the text of the paper; add `-rs` to see the reasons):

```text
hashes: 85 of 85 files match
values: 381 of 381 entries (760 printed values) match the committed outputs; 20 number groups have no script (listed in the manifest)
```

One line per post hoc script follows: `same` for the 10 that need only the package, `skipped` with what is
missing for the 19 that need the raw archive. With the archive unpacked under `raw/` ([10.5281/zenodo.24450523](https://doi.org/10.5281/zenodo.24450523))
and the extra inputs of two scripts (for `prereg_chronology.py`, a clone of the public ledger beside the repository,
`openssl` and the OpenTimestamps client `ots`; for `ledger_audit.py`, OpenSSH's `ssh-keygen`), all 29 print `same`.

The 20 number groups the paper prints with no script are listed under `unscripted`, each with the reason, and
are not counted as checked: 6 are derived by hand from committed outputs or printed only at run time, 6 come
from the plans and design documents, 3 come from files that are not public, 2 are read from frozen outputs
without being printed as one count, 2 were read by hand (in a raw transcript and on the author's machine),
and 1 groups the figures quoted from cited works; the two post hoc checks the paper lists as not
reproducible from the package are named, with the reason, in [`posthoc/README.md`](posthoc/README.md).
[Continuous integration](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/ci.yml) runs these checks, the seal and `run_all.py` on Python 3.11 and 3.12 on
pushes to `main` and on pull requests. A manual workflow, [raw-archive](https://github.com/ulissesflores/eilikrineia-study/actions/workflows/raw-archive.yml), downloads the raw archive from Zenodo, checks it against
its `SHA256SUMS` and reruns all 29 post hoc scripts; its log is the public record of that run. The [Colab notebook](colab/replication.ipynb) runs the core replication and the checks
of the list with no manual setup, at the version the paper cites (`REF` at its top), and can
download the raw archive to rerun every post hoc script. It cannot rerun the trials: they called a hosted
model. Decisions: [0013](docs/adr/0013-second-post-hoc-increment-public-archive-only.md), [0014](docs/adr/0014-paper-numbers-manifest-and-test.md), [0015](docs/adr/0015-ci-and-colab-from-a-pinned-version.md).

## Documentation

| Document | What it answers |
| --- | --- |
| [`docs/findings.md`](docs/findings.md) | What the four experiments found, in one page |
| [`docs/architecture.md`](docs/architecture.md) | How a trial became a number, and what each seal proves |
| [`docs/adr/`](docs/adr/README.md) | Why the package is built the way it is: the decision records |
| [`posthoc/`](posthoc/README.md) | Post hoc analyses written after the reviews, outside the seal: scripts, outputs, the flagged cross-trial list |
| [`colab/replication.ipynb`](colab/replication.ipynb) | The core replication and the checks of the list, run in Google Colab with no manual setup |
| [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md) | What reruns, what cannot, and the known limits |
| [`.github/SECURITY.md`](.github/SECURITY.md) | How to report a credential or personal data that the redaction missed |
| [`.github/CONTRIBUTING.md`](.github/CONTRIBUTING.md) | How to report an error or propose a correction |

## Layout

```text
PREREGISTRATION*.md   the four preregistrations, as registered
RESULTS*.md           the four results documents
DEVIATION-STUDY3-AUDIT.md, POSTHOC-STUDY3-AUDIT.md
runner/               trial runner, scoring, analysis, audit (sealed; some earlier files in a later version)
runs/                 per-trial scores (CSV), frozen analysis outputs, the labeller audit,
                      the task screening and the outputs of the step that wrote the acceptance tests (z4-*)
prereg/               study 3 seal: pins, timestamp proofs
td/                   the acceptance tests given to arm TD
template/, template3/ the initial ledgers of the arms with a signed record
container/            the image definition of study 3
rescore/, patches/    material of the study 1 recount (corrected hidden check, one benchmark patch)
overclaim/            the 70 third-party files sealed with study 3 (MIT)
tests/                the published numbers as assertions
scripts/              figures as code, and the one-case viewer
posthoc/              post hoc analyses and their outputs (outside the seal)
human-audit/          plan and tools for a human audit of the labeller (not yet run), outside the seal
output/figures/paper/ the paper's three figures as redrawn by posthoc/make_paper_figures.py
colab/                the replication notebook (opens in Google Colab)
assets/               banner, diagram, figures in four more languages, lab mark, terminal recordings
docs/findings.md      the four experiments in one page
docs/architecture.md  how a trial became a number, and the two seals
docs/adr/             the decisions behind the package, one record each
.github/              CI, security and contribution policies
run_all.py, make_provenance.py, output/
```

## Author

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-A6CE39?logo=orcid&logoColor=white)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/Website-ulissesflores.com-1f6feb)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes%20CV-CNPq-0a7d3c)](https://lattes.cnpq.br/6905246706890561)

Project page: <https://ulissesflores.com/en/repositorios/eilikrineia-study>

## Citation

Cite the concept DOI, [10.5281/zenodo.24471761](https://doi.org/10.5281/zenodo.24471761). It names the package
across all its versions and resolves to the latest one. Each release also has its own version DOI, listed on the
Zenodo page; cite that one when you need the exact files. The raw trial archive is a separate record,
[10.5281/zenodo.24450523](https://doi.org/10.5281/zenodo.24450523). [`CITATION.cff`](CITATION.cff) holds the citation
metadata in a form citation tools read.

```bibtex
@software{flores2026claimrecords,
  author    = {Flores, Carlos Ulisses},
  title     = {Claim records and what a coding agent says: four experiments — replication package},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24471761},
  url       = {https://doi.org/10.5281/zenodo.24471761}
}

@dataset{flores2026claimrecordsraw,
  author    = {Flores, Carlos Ulisses},
  title     = {Claim records and what a coding agent says: raw trial archive},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.24450523},
  url       = {https://doi.org/10.5281/zenodo.24450523}
}
```

## License

Source code under **Apache-2.0** ([`LICENSE`](LICENSE)); documents, data and paper text under **CC BY 4.0**
([`LICENSES/CC-BY-4.0.txt`](LICENSES/CC-BY-4.0.txt)). Third-party files under `overclaim/` and `rescore/` are MIT
([`overclaim/LICENSE`](overclaim/LICENSE)). See [`NOTICE`](NOTICE).

## Anchor references

- overclaim benchmark: <https://github.com/h-a-forster/overclaim>
- Eilikrineia record format: <https://github.com/ulissesflores/eilikrineia>
- Study 3 registration: <https://osf.io/rjnt2>
