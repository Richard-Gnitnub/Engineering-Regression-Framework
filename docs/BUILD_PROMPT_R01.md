# Engineering Regression Framework — R01

## 1. Mission

Create a new public GitHub repository within my authenticated GitHub account named `Engineering-Regression-Framework`, licensed under GNU GPL v3 (GPL-3.0-only).

Create a corresponding local PyCharm project, connected to the GitHub repository, which becomes the primary development environment for the framework.

Develop a modular, open-source engineering regression-testing framework that preserves engineering requirements, approved features, design intent and manufacturing functionality throughout the iterative development of engineering projects.

The framework must address context degradation during AI-assisted engineering, particularly where previously approved features disappear, change or become non-functional during subsequent design iterations.

The repository must become a persistent, version-controlled source of engineering truth, independent of individual conversations, AI models, context windows and development environments.

**Core principle: once an engineering feature has been approved, its continued presence and functionality must be verified unless I explicitly authorise its modification or removal.**

## 2. Development principles

- Modular, object-oriented and extensible architecture.
- Python-based core with clearly defined adapter interfaces.
- Platform-independent wherever practicable, with Linux Mint as the initial reference environment.
- Machine-readable engineering requirements.
- Deterministic and reproducible testing.
- Native parametric engineering models wherever supported.
- Evidence-based verification rather than subjective AI assessments.
- No mandatory dependency on an AI provider.
- No unnecessary duplication or monolithic scripts.
- GPL-compatible dependencies.
- Comprehensive documentation and automated testing.
- Compatibility with PyCharm, Codex, ChatGPT Work and command-line development.

Inspect available development tools and verify dependency compatibility before implementation.

## 3. PyCharm project and development environment

Create a fully functional PyCharm project named `Engineering-Regression-Framework`.

The PyCharm project root must be the local Git repository root. Do not establish separate local and remote codebases.

### Environment discovery

Inspect my existing development environment before making changes:

- Linux Mint installation.
- Installed PyCharm version.
- Available Python interpreters.
- Existing development directories.
- Git configuration.
- GitHub authentication.
- Installed FreeCAD version and Python environment.
- Existing Codex development environment.

Reuse compatible installed tools rather than unnecessarily reinstalling or duplicating them.

Do not modify unrelated projects or system-wide configurations without permission.

Where working through ChatGPT Work or another hosted environment, distinguish the hosted workspace from my local computer. If local filesystem or PyCharm access is unavailable, prepare a reproducible project setup and provide the exact commands required to initialise it locally. Do not claim that a local project has been created unless this has been verified.

### Python environment

- Create a project-specific `.venv`.
- Prefer Python 3.12 initially, subject to verified dependency compatibility.
- Configure PyCharm to use the project interpreter.
- Establish dependency management through `pyproject.toml`.
- Maintain reproducible dependency versions.
- Separate core, development and optional adapter dependencies.
- Install the framework locally in editable mode.
- Configure Pytest as the default test runner.
- Configure Ruff for linting and formatting.
- Configure static type checking.
- Provide dependency installation and environment recovery procedures.

FreeCAD may require a separate Python runtime. Do not force incompatible FreeCAD libraries into the main virtual environment. Implement a documented adapter or subprocess interface where necessary.

### PyCharm run configurations

Create portable, version-controlled run configurations for:

1. Run all regression tests.
2. Run framework unit tests.
3. Run integration tests.
4. Run FreeCAD regression tests.
5. Validate engineering requirements.
6. Generate requirements traceability reports.
7. Compare candidate and approved baselines.
8. Execute negative and mutation tests.
9. Run manufacturing verification.
10. Run CAM simulation verification where supported.
11. Generate engineering release reports.
12. Execute full release verification.
13. Debug the framework.
14. Run linting and static analysis.
15. Generate test coverage reports.

Every configuration must use project-relative paths wherever practicable.

Run configurations must execute the same underlying commands used by GitHub Actions and the command-line interface.

PyCharm must not become a mandatory dependency for other developers using the public framework.

### Git integration

- Configure the project to use the authenticated GitHub repository.
- Verify the remote repository URL.
- Protect the default branch.
- Configure feature-branch development.
- Ensure PyCharm, Codex and other development tools recognise the same Git repository.
- Prevent accidental commits of credentials, virtual environments, caches, private assets and machine-specific settings.
- Share useful portable IDE configurations through `.run/` or another supported configuration mechanism.
- Exclude personal workspace settings and absolute machine-specific paths.

Do not overwrite existing uncommitted work or reset a repository destructively.

### Development experience

Provide a documented and repeatable workflow for:

- Opening the project in PyCharm.
- Installing dependencies.
- Creating feature branches.
- Developing new adapters.
- Writing regression tests.
- Debugging failed tests.
- Inspecting engineering verification reports.
- Submitting pull requests.
- Reviewing GitHub Actions results.
- Updating the local project after approved merges.

Where appropriate, configure pre-commit checks that mirror CI requirements.

## 4. Persistent engineering memory

Create a version-controlled engineering knowledge structure that records:

- Approved requirements and features.
- Dimensional constraints and tolerances.
- Engineering decisions and their rationale.
- Component interfaces and dependencies.
- Manufacturing constraints.
- Assembly requirements.
- Known limitations.
- Approved reference geometry.
- Previous defects and their resolutions.
- Verification methods and acceptance criteria.

Assign each requirement a permanent, unique identifier.

Each requirement must include:

- Requirement ID and description.
- Approval status and provenance.
- Revision introduced.
- Applicable components.
- Engineering rationale.
- Acceptance criteria.
- Verification method.
- Associated regression tests.
- Dependencies.
- Change history.
- Supporting evidence.

Distinguish between proposed, approved, implemented, verified, failed, superseded and retired requirements.

Never infer owner approval from successful implementation or AI-generated content.

Approved requirements must not silently expire, disappear or lose their verification coverage.

## 5. Requirements traceability

Develop a requirements traceability matrix connecting:

**Requirement → Design feature → Component → Regression test → Verification evidence → Release**

Automatically identify:

- Approved requirements without tests.
- Tests without associated requirements.
- Missing components or features.
- Broken dependencies.
- Unverified engineering changes.
- Requirements removed without approval.
- Tests disabled, weakened or removed without authorisation.

Provide both machine-readable and human-readable reports.

Where a requirement cannot be verified automatically, identify the necessary manual inspection and retain its outstanding verification status.

## 6. Baseline management

Establish immutable, versioned engineering baselines against approved project revisions.

Each baseline must record:

- Source commit and release revision.
- Engineering parameters.
- Component inventory.
- Approved requirements.
- Geometric measurements.
- Test results.
- Manufacturing configuration.
- Toolchain and dependency versions.
- Reference artefacts and checksums.

Compare every candidate revision against its approved baseline.

Classify changes as intentional, unexpected, defective or awaiting approval.

Do not automatically replace approved baselines with current output. Updating a baseline must require explicit owner approval.

Support historical baseline comparison and rollback.

## 7. Engineering regression testing

Implement a common testing interface supporting the following verification categories.

### Geometry

- Component presence and feature retention.
- Dimensions, tolerances and units.
- Bounding boxes, volumes and surface areas.
- Valid solids and closed geometry.
- Unintended intersections and discontinuities.
- Holes, counterbores, recesses and apertures.
- Fillets, chamfers and wall thicknesses.
- Surface continuity and curvature.
- Geometric alignment.
- Mating profiles.
- Minimum clearances.
- Semantic feature identity rather than reliance solely on unstable CAD face or edge numbering.

### Parametric design

- Parameter integrity.
- Constraint preservation.
- Expression and dependency integrity.
- Successful model recomputation.
- Behaviour across approved parameter ranges.
- Preservation of editable native geometry.
- Assembly and component relationships.

### Mechanical assemblies

- Component inventory.
- Mating interfaces.
- Fastener locations.
- Assembly clearances.
- Range of movement.
- Collision detection.
- Assembly sequence.
- Interchangeability.
- Fit and tolerance requirements.

Distinguish geometric verification from physical validation. Do not claim structural strength, load capacity or operational reliability without appropriate analysis or physical testing.

### Manufacturing

Support modular verification of:

- CNC manufacturability.
- FDM printing.
- Resin printing.
- Tool accessibility.
- Minimum feature sizes.
- Minimum wall thickness.
- Material thickness.
- Machining allowances.
- Print orientation.
- Support requirements.
- Assembly and post-processing requirements.

### CAM and CNC

Provide interfaces for:

- Toolpath validation.
- Stock dimensions.
- Cutter geometry and compensation.
- Depth of cut.
- Holding tabs.
- Fixing-hole machining sequence.
- Tool changes and controlled pauses.
- Closed-profile integrity.
- Internal and external machining operations.
- Collision and interference checks.
- Material removal simulation.
- Comparison between intended and simulated finished geometry.

A successful CAM export must not be treated as proof of successful machining simulation.

## 8. Initial FreeCAD integration

Develop a working FreeCAD adapter capable of inspecting and testing native FreeCAD documents.

Use the supported FreeCAD Python API and native geometry interrogation.

Support headless operation wherever the installed FreeCAD environment permits.

The adapter must verify model validity, document objects, parameters, dependencies, geometry, dimensions, component interfaces and recomputation.

Create original, synthetic engineering demonstration models covering:

- A parametric mounting bracket.
- A finger-jointed frame.
- A multipart mechanical assembly.
- A curved perimeter structure.

Introduce deliberate defects to prove that the framework detects:

- Deleted fixing holes.
- Missing finger joints.
- Lost chamfers.
- Incorrect material thickness.
- Broken parameter expressions.
- Infilled perimeter openings.
- Missing assembly components.
- Reduced mechanical clearance.

Use isolated fixtures. Do not publish my existing private engineering projects or third-party reference assets.

Provide a documented PyCharm workflow for running and debugging FreeCAD adapter tests.

## 9. Regression integrity

The framework must itself undergo regression testing.

Demonstrate that deliberately introduced defects cause appropriate test failures. Use negative testing, mutation testing and controlled failure fixtures where appropriate.

Prohibit the following practices:

- Deleting tests to obtain a passing result.
- Increasing tolerances to conceal defects.
- Automatically accepting changed geometry.
- Replacing approved baselines without authorisation.
- Reporting skipped tests as passes.
- Fabricating simulation or verification evidence.
- Silently removing previously approved requirements.
- Claiming unsupported verification capabilities.

Changes to the verification framework must not weaken existing engineering protections without explicit owner approval.

Every confirmed engineering defect should generate a permanent regression test wherever technically practicable.

## 10. Visual verification

Develop optional visual regression capabilities supporting:

- Consistent model orientation and camera positions.
- Orthographic engineering views.
- Exploded assemblies.
- Before-and-after comparisons.
- Geometry difference overlays.
- Highlighting missing and added features.

Visual verification must complement numerical and geometric checks, not replace them.

## 11. Release verification

Provide a configurable release gate that evaluates all applicable requirements.

A candidate release must fail verification when:

- An approved feature disappears.
- An engineering tolerance is exceeded.
- A required test fails or cannot run.
- A required simulation remains outstanding.
- An unapproved baseline change occurs.
- An approved requirement loses verification coverage.
- A manufacturing or assembly constraint is violated.

Use explicit PASS, FAIL, BLOCKED, NOT RUN and NOT APPLICABLE states.

A release is verified only when all mandatory requirements have passed.

Generate a release report containing the exact tested source revision, environment, test coverage, dimensional deviations, outstanding defects and supporting evidence.

The release verifier must operate consistently from PyCharm, the command line and GitHub Actions.

## 12. Repository architecture

Establish a clean repository structure containing:

- `src/` — framework core.
- `adapters/` — engineering application integrations.
- `schemas/` — requirement and configuration schemas.
- `tests/` — automated framework tests.
- `fixtures/` — synthetic engineering models.
- `examples/` — demonstration projects.
- `templates/` — reusable engineering project templates.
- `docs/` — user and developer documentation.
- `scripts/` — reproducible setup and maintenance scripts.
- `.run/` — portable PyCharm run configurations.
- `.github/` — workflows, ownership and contribution policies.

Include:

- `README.md`
- `LICENSE`
- `AGENTS.md`
- `CONTRIBUTING.md`
- `SECURITY.md`
- `CHANGELOG.md`
- `ROADMAP.md`
- `pyproject.toml`
- `.gitignore`
- `.editorconfig`
- `.pre-commit-config.yaml`

Define a documented command-line interface supporting project initialisation, requirement validation, baseline comparison, regression execution, report generation and release verification.

Keep the package structure suitable for future distribution through PyPI, but do not publish a package without my approval.

## 13. AI development governance

Create an `AGENTS.md` defining mandatory engineering behaviours for all AI coding and design agents.

The same governance must apply to Codex, ChatGPT Work and any future AI development tools.

Before modifying an existing engineering project, an agent must:

1. Read the approved requirements.
2. Read the engineering decision records.
3. Identify the current approved baseline.
4. Establish the permitted scope of change.
5. Identify affected components and dependencies.
6. Run the existing regression suite.
7. Implement the requested change.
8. Add verification coverage for new requirements.
9. Run all applicable regression tests.
10. Report unexpected changes and outstanding verification.
11. Submit the work for owner review.

Conversation summaries must never supersede approved repository requirements.

If an instruction conflicts with an existing approved requirement, identify the conflict and obtain explicit authorisation before changing that requirement.

### Session continuity

Maintain a version-controlled project state record containing:

- Current development objectives.
- Latest approved baseline.
- Active development branch.
- Outstanding engineering tasks.
- Known defects.
- Open architectural decisions.
- Verification status.
- Next development steps.

At the beginning of every new AI development session, inspect the current repository state and relevant governance documents.

Before concluding a development session, update the project state record with completed work, verification evidence and outstanding tasks.

Do not rely on the previous conversation remaining available.

## 14. GitHub governance and owner authority

I retain ultimate approval authority over the repository.

Configure GitHub branch protection or rulesets, using my actual authenticated GitHub username as the sole required code owner.

Require:

- Pull requests for all changes to protected branches.
- Owner approval.
- Passing mandatory status checks.
- Dismissal of stale approvals following substantive changes.
- Approval of the latest reviewable changes.
- Resolution of outstanding review conversations.
- Protection against force pushes and branch deletion.
- Protection of CODEOWNERS, governance files, test definitions, baselines and CI configuration.
- No automated merging by default.

AI agents must never approve their own work, impersonate me, bypass repository protections or merge unapproved pull requests.

All pull requests require my approval unless I provide explicit, scoped permission in a chat.

Any such permission must identify the applicable pull request or change and must not be interpreted as permanent approval authority. Record the authorised scope without publishing private conversation contents.

Chat authorisation does not override GitHub's technical protection requirements. If GitHub requires an owner review, obtain that review rather than disabling the protection.

Use a separate contributor or authorised agent identity where necessary to preserve independent owner review.

Bootstrap only the minimum repository infrastructure required to establish the protected development workflow. Submit substantive implementation through pull requests.

These requirements apply equally to changes made through PyCharm, Codex, ChatGPT Work, GitHub and the command line.

## 15. Continuous integration

Implement GitHub Actions workflows for:

- Unit testing.
- Integration testing.
- Schema validation.
- Requirements traceability.
- Regression testing.
- Static analysis.
- Dependency and licence checks.
- Documentation verification.
- Release verification.

Pin dependencies and record execution environments.

Use least-privilege workflow permissions. Treat external contributions as untrusted and prevent access to repository secrets during untrusted test execution.

Where FreeCAD or manufacturing integrations cannot execute in hosted CI, provide documented local or isolated runner procedures. Report unavailable mandatory checks as BLOCKED rather than PASS.

### Local and CI parity

PyCharm, Codex, ChatGPT Work and GitHub Actions must execute the same underlying verification logic.

Do not maintain separate implementations of the same regression test for different development environments.

Verify that identical source revisions, inputs and compatible environments produce equivalent regression results.

## 16. Project integration

Make the framework straightforward to integrate into existing engineering repositories without restructuring their native CAD source files.

Support project-specific requirement manifests, adapters, tolerances, approved baselines and regression profiles.

Allow projects to define different verification requirements while retaining the common framework.

Provide a reusable engineering project starter template.

The initial implementation must establish a functional, tested FreeCAD integration while leaving clear extension points for additional CAD, CAM and manufacturing systems.

Support integration into existing PyCharm projects as a Python dependency.

Individual engineering repositories must pin an approved framework version. Framework updates must not automatically change their engineering verification behaviour.

## 17. Development environment regression testing

Treat the development environment itself as a verifiable component.

Establish automated checks for:

- Python interpreter compatibility.
- Dependency installation.
- Package imports.
- Framework installation.
- Pytest discovery.
- CLI execution.
- FreeCAD adapter availability.
- Portable run configuration integrity.
- Git configuration.
- GitHub remote configuration.
- Local and CI verification consistency.
- Clean installation from a fresh repository clone.

Provide a diagnostic command that reports environment readiness and identifies missing or incompatible dependencies.

Document which checks require local PyCharm inspection rather than automated testing.

A successful installation must not be reported unless the relevant checks have passed.

## 18. Initial delivery and acceptance

Do not deliver an empty repository or documentation-only framework.

Deliver a functional R01 implementation including:

- Working Python framework.
- Public GPLv3 GitHub repository.
- Configured local PyCharm project where local access permits.
- Reproducible project setup scripts.
- Project-specific virtual environment.
- Portable PyCharm run configurations.
- Requirement schema and validation.
- Approved baseline comparison.
- Traceability reporting.
- FreeCAD integration.
- Synthetic engineering fixtures.
- Automated positive and negative tests.
- Regression integrity checks.
- GitHub CI workflows.
- Owner-controlled repository governance.
- Installation and integration documentation.
- A demonstration of deliberately introduced engineering defects being detected.

Provide a final delivery report identifying:

- GitHub repository URL.
- Verified local project location or outstanding local setup requirements.
- Python interpreter and dependency versions.
- Completed functionality.
- Test results and supporting evidence.
- Local and CI verification status.
- Remaining limitations.
- Architecture decisions.
- Repository protection settings.
- The pull request awaiting my review.

Do not claim functionality that has not been implemented and tested.

The overriding objective is engineering continuity: **every approved revision must retain the engineering functionality established by its predecessors unless I explicitly approve a change.**

## 19. Specification and framework self-regression

Treat this master build specification, the regression engine, its verification policy, and its development environment as engineering products in their own right. Preserve this R01 specification in version control; record its exact content digest and the immutable approved source revision. All 18 preceding sections remain in scope.

- Assign persistent IDs to the specification's requirements and maintain traceability from each requirement to its implementation and tests. The bootstrap section-level digest checks are an initial integrity guard, not proof of implementation coverage.
- Verify the specification and governance files before every development session, before opening a pull request, and at release verification.
- Compare candidate specifications, manifests, test definitions, tolerances, CI workflows and verification policies with the trusted base revision. Prevent agents from making their own changed baselines authoritative.
- Prove the verification suite rejects deliberately removed sections, missing requirements, weakened owner-approval controls, disabled tests, altered tolerances, falsified results and absent verification evidence.
- Test the framework against independently defined positive, negative and boundary fixtures. Include mutation tests that deliberately break the verifier, adapters, requirements tracking and release gates; demonstrate that the verification suite detects the mutations.
- Keep mandatory checks fail-closed: skipped, unavailable, errored, or unverified mandatory checks cannot become successful releases. Protect against a test runner that discovers zero tests or a workflow that silently omits an entire verification category.
- Record exact commit IDs, environment and tool versions, requirement coverage, passed and failed tests, mutation results, and outstanding manual or external checks. Reproduce the same checks from PyCharm, the CLI and CI.
- Require my explicit, scoped approval for intentional changes to the specification, baseline, regression suite or mandatory checks. Preserve change history and previous baselines. Require independent owner review through GitHub; never allow an agent to approve or merge its own work or to bypass repository protections.
- A later framework release must retain the bootstrap specification-regression checks (or an owner-approved, demonstrably equivalent replacement), and it must include regression tests for the regression framework itself.

The starter package is only the specification and its initial integrity guard. It does not fulfil the R01 implementation acceptance criteria in section 18. If the repository already exists, inspect and reuse it rather than recreating it. If a local clone or repository administration is inaccessible, report the blocker and do not claim a verified upload, protection setting or local installation.
