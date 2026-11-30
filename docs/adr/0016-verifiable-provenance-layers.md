# 0016. Verifiable provenance layers

- Status: accepted
- Date: 2026-11-30

## Context

The package already has a seal: one SHA-256 chain hash over 214 files
([0001](0001-one-chain-hash-seal.md)), shipped byte for byte
([0003](0003-sealed-files-shipped-byte-for-byte.md)), and external timestamps for the study 3 plan. A specialist
who wants to check the package with a standard tool, not with our script, finds four gaps:

- Commits and the two tags (v1.0.0, v1.1.0) are unsigned, so the host cannot show who made them.
- Nothing attests that the files in a published archive are the files of a given commit.
- The automation pulls actions by mutable tag (`@v4`, `@v5`), so a moved tag changes what runs.
- `reuse lint` passes 33 of 399 files: the licence split of the NOTICE file is correct but not machine-readable,
  and the sealed files cannot receive a header without breaking the seal.

## Decision

1. **Licensing is declared in `REUSE.toml`, not in file headers, for the sealed files.** One annotations file
   (REUSE specification 3.2) follows the NOTICE file path by path: code under Apache-2.0, documents and data under
   CC BY 4.0, the third-party benchmark under MIT with its upstream copyright, the laboratory mark all rights reserved,
   and two public certificate-authority roots under a reference licence that grants nothing. Files that already carry
   a header keep it. New files that allow comments carry a header as well. `reuse lint` is the gate.
2. **Actions are pinned by full commit SHA**, with the release as a trailing comment. Each pin was resolved from the
   release tag of the same major version as before; a move to a new major version is a reviewed change.
3. **The CI attests the commit.** On a push to the main branch, after the verification job, a job builds the source
   archive with `git archive`, writes `SHA256SUMS.txt` for every tracked file, attests both with GitHub artifact
   attestations and uploads them. `gh attestation verify` checks them. The job has its own minimal permissions;
   pull requests never run it.
4. **OpenSSF Scorecard runs weekly and on pushes to the main branch**, publishes its result and uploads the SARIF
   file to code scanning. Dependabot is enabled for the `github-actions` ecosystem only. It is not enabled for pip:
   `requirements.lock` is the environment the sealed results ran in, and an update would change it.
5. **Commits and tags are signed from this version on**, with an SSH key, so the host can mark them verified.
6. **The repository is archived at Software Heritage**, which gives the code an identifier that does not depend on
   GitHub. The identifiers are recorded once the archive finishes.

Points 5 and 6 are decisions about future acts. They are not facts about the present tree and nothing in the
repository claims them before they happen.

## Alternatives considered

- **Headers in every file.** Rejected for the sealed files: any change breaks the chain hash. A new seal would also
  break the match with the published paper and its timestamps.
- **A `.license` sidecar next to each sealed file.** Rejected: hundreds of new files for what one annotations file
  expresses.
- **Keep mutable tags and rely on Dependabot.** Rejected: the pin has to exist before an update can be reviewed.
- **Dependabot for pip too.** Rejected for the reason in point 4.
- **Rewrite history to sign the old commits.** Rejected: it changes every commit hash that the archive record and
  the citations point to.

## Consequences

- Earlier commits and the tags v1.0.0 and v1.1.0 stay unsigned. History is not rewritten. Verification of those
  versions rests on the seal and the external timestamps, as before.
- `REUSE.toml` and the licence texts in `LICENSES/` are outside the seal, as are the workflows and the Dependabot
  file. None of them changes the chain hash, which `python make_provenance.py --verify` still prints.
- A change to a sealed file is still impossible without a new seal, and the licence of a new path must be added to
  `REUSE.toml` in the same change, or `reuse lint` fails.
- Dependabot opens pull requests for action updates, one by one, each with the new SHA.
- The Scorecard result is public. Items that depend on settings of the host, such as branch protection, are shown
  as they are.

## References

- [`NOTICE`](../../NOTICE), [`REUSE.toml`](../../REUSE.toml), [`.github/workflows/ci.yml`](../../.github/workflows/ci.yml),
  [`.github/workflows/scorecard.yml`](../../.github/workflows/scorecard.yml), [`.github/dependabot.yml`](../../.github/dependabot.yml)
- [0010](0010-dual-licence.md), [0015](0015-ci-and-colab-from-a-pinned-version.md)
