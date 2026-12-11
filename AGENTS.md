# Agent governance

The controlling specification is `docs/BUILD_PROMPT_R01.md`. Read it in full at the start of every session, then inspect the Git state and run `python3 scripts/verify_spec.py` and `python3 scripts/run_spec_tests.py` before changing anything and before submitting a PR.

The owner is `Richard-Gnitnub`. Every substantive change must use a feature branch and a pull request; only the owner may approve it unless the owner explicitly grants scoped permission in chat. Chat permission does not override GitHub protections. Never approve or merge your own work, impersonate the owner, bypass protections, or enable auto-merge. Do not publish private project assets, secrets, machine paths, or private chat contents.

Treat the R01 manifest as a locked candidate baseline until the owner approves the initial PR. Never regenerate it automatically. Changes to the specification, protected files, tolerances, tests, CI or verification gates require explicit owner authorisation and independent review. A consistent candidate hash is not independent evidence of approval. Compare changes to the trusted base. A blocked check is not a pass. Do not claim an implementation, simulation, GitHub configuration, or release is verified without evidence.

The present repository is a specification bootstrap, not the implemented engineering framework. The owner must review and approve the initial PR. The complete R01 implementation must satisfy all 19 sections of the specification.
