# Repository decisions

## D-001 — The English Markdown file is canonical

- **Status:** accepted
- **Decision:** `manifesto.md` owns the canonical sentences. HTML renders them and may add navigation, metadata, evidence apparatus, and colophon material, but not alternate canonical prose.
- **Proof:** `python3 tools/check-parity.py --verbose` compares both surfaces.

## D-002 — Canonical changes are versioned; site corrections are not

- **Status:** accepted
- **Decision:** every canonical sentence change creates a changelog entry and annotated version tag. Presentation, tooling, governance, and evidence corrections do not.
- **Proof:** `CHANGELOG.md` states the rule and `python3 tools/check-version.py --verbose` enforces the current version surfaces.

## D-003 — Public proof has three levels

- **Status:** accepted
- **Decision:** focused repository checks prove individual invariants; the `validate` CI context proves the whole pull request; the live workflow proves the deployed subject.
- **Proof:** `.github/workflows/checks.yml`, `.github/workflows/live.yml`, and `tools/check-live.py`.

## D-004 — Integrations are documented by their owner

- **Status:** accepted
- **Decision:** DeepSeek Harness and other agent-runtime support belongs in the author's own tooling and its documentation. This repository names the reference implementation, which is the author's own tooling and not public, and does not duplicate its compatibility matrix.
- **Proof:** recorded under REQ-009 in `docs/evidence/verification.md`.

## D-005: The canonical file is the file of its tag

- **Status:** accepted (2026-12-13, v1.2)
- **Decision:** `manifesto.md` must be byte-identical to `manifesto.md` at the newest `v*` tag. A canonical edit therefore cannot merge without a new version, a changelog entry and the tag. The tag is pushed on the commit that carries the final canonical text, before the pull request's checks run, so the check can see it; later commits in the same pull request may not touch `manifesto.md` (the check refuses them), and the pull request merges with a merge commit so the tagged commit stays on `main`. The citable address `blob/v<version>` resolves only after the mirror carries the tag to GitHub, so `check-links.py` is red until then and the checks are run again after it.
- **Why:** on 2026-12-07 two merges changed the canonical text under v1.1, and every check stayed green for six days because the version check compared only the stated version with the tag.
- **Proof:** `python3 tools/check-version.py --verbose`; the planted case "version: a canonical sentence moves and the version does not" in `tools/negatives.py`.

## D-006: No em dash in reader-facing text

- **Status:** accepted (2026-12-13, v1.2)
- **Decision:** the reader-facing files carry no em dash (U+2014) in any spelling. Code comments are out of scope.
- **Why:** the author's voice rule; 113 had accumulated across the reader-facing files with nothing counting them.
- **Proof:** `python3 tools/check-dashes.py` and its `--self-test`; the planted case "dashes: an em dash written into the page as an entity".
