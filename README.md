# Engineering Regression Framework — R01 specification bootstrap

**Status:** candidate specification, awaiting repository owner review. This package is not the implemented engineering framework and is not a verified R01 engineering release.

The framework's objective is to preserve approved engineering requirements and detect regressions across iterative CAD, CAM, manufacturing and assembly projects. The complete Codex/ChatGPT Work build prompt is [docs/BUILD_PROMPT_R01.md](docs/BUILD_PROMPT_R01.md), including PyCharm development and specification/framework self-regression.

## Local verification

Python 3.12 or later is the intended bootstrap environment; the supplied integrity tests were run on Python 3.13.5. No third-party Python packages are required for these bootstrap checks. Open the repository root in PyCharm, configure a project interpreter (preferably a `.venv`), and use the shared `.run/` configurations or run the same commands in the terminal:

```bash
python3 scripts/verify_spec.py
python3 scripts/run_spec_tests.py
```

The lock records SHA-256 digests for the exact prompt, 19 section-level identities and protected bootstrap files. The negative tests deliberately remove requirements, tamper with the owner-approval rules, change the release gate, remove tests, weaken the verifier, alter the workflow and attempt to reseal a changed candidate. A passing result establishes integrity of the locked candidate, not implementation of the engineering framework. The local runner rejects zero-test discovery, skipped tests and expected failures. The full framework must extend fail-closed checks to all mandatory verification categories as required by section 19.

## GitHub setup and owner review

Target: `Richard-Gnitnub/Engineering-Regression-Framework` (public, GPL-3.0-only). The owner has created the repository and local PyCharm project. Repository visibility, the initial `main` branch and the matching licence were checked before submission. Branch protection was not enabled at that point; repository administration is not available through the connection.

1. Use an independent authorised contributor identity to open the bootstrap PR so the owner can provide an independent GitHub review. If the connection attributes the PR to the owner, independent review is blocked until a separate contributor identity is available. Never bypass review requirements.
2. Review the proposed `bootstrap/r01-specification` branch, including the specification, regression suite, lock and workflow. Run both local verification commands above and confirm the Actions result. Do not approve or merge on the owner's behalf.
3. Before further development, configure and verify a ruleset/branch protection for `main`: require PRs, an owner/code-owner review (CODEOWNERS must be present on the protected base branch), stale approval dismissal, approval of the latest reviewable changes, resolved conversations, the `specification-integrity` status check, no force pushes or deletion, and no agent bypass. Disable auto-merge by default. If a GitHub setting cannot be enforced or verified, report BLOCKED rather than claiming protection. The initial bootstrap PR must be manually reviewed by the owner; the candidate workflow and CODEOWNERS file are not independently enforced from the base until bootstrap is approved and protection is configured.
4. Open the cloned repository in PyCharm. Continue implementation according to the master prompt on a new feature branch after the bootstrap has been approved and merged. Keep the specification integrity gate active.

On subsequent PRs the supplied workflow loads the verifier and manifest from the base revision when they exist, so changing the candidate lock does not by itself authorise changes. The bootstrap intentionally blocks changes to locked R01 files against that trusted base. Future specification revisions need a separately designed, owner-approved successor-baseline procedure; do not disable, rename or bypass the required check to make changes pass. A candidate-controlled workflow alone is not a complete tamper-resistant policy: the owner must independently review any workflow, baseline or verifier change, and the eventual implementation must establish independently controlled verification policy. This bootstrap does not implement that advanced policy or GitHub administration.

## Licence

GPL-3.0-only. See [LICENSE](LICENSE). The starter contains no private engineering models or third-party reference assets.
