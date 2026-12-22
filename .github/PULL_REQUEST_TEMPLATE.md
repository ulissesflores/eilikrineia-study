## What changes, and why

<!-- Two or three lines. Link the issue if there is one. -->

## Checks

- [ ] `python run_all.py   # must end with: provenance verified`
- [ ] `ruff format --check . && ruff check . && interrogate -c pyproject.toml .`
- [ ] I did not edit a sealed file in place (anything listed in `output/hash-chain.md`); a correction goes in a new dated `DEVIATION*.md` or `POSTHOC*.md`
- [ ] New functionality has a test, added or updated in this pull request
- [ ] A number, a claim or a behaviour changed: the test that locks it changed too
- [ ] No secret, token, personal path or e-mail address in the diff

By contributing you agree that your contribution is licensed under the terms in `NOTICE`.
