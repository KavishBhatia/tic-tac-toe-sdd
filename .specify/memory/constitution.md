<!--
Sync Impact Report
==================
Version change: [TEMPLATE] → 1.0.0 (initial ratification)
Modified principles: N/A (initial adoption)
Added sections:
  - Core Principles: I. Python Version & Dependency Management, II. PEP8 Code Style,
    III. Feature-Branch Workflow (NON-NEGOTIABLE)
  - Governance
Removed sections:
  - Generic [SECTION_2_NAME] / [SECTION_3_NAME] placeholders removed — no additional
    constraints beyond the three Core Principles were specified for this project.
Templates requiring updates:
  - .specify/templates/plan-template.md — ✅ no change needed (Technical Context /
    Constitution Check fields are filled per-feature and already accommodate a
    Python + uv stack)
  - .specify/templates/spec-template.md — ✅ no change needed (language-agnostic)
  - .specify/templates/tasks-template.md — ✅ no change needed (language-agnostic,
    setup phase already includes a linting/formatting configuration task)
  - .claude/skills/speckit-*/SKILL.md — ✅ no outdated agent-specific references found
Follow-up TODOs: None
-->

# Tic-Tac-Toe Constitution

## Core Principles

### I. Python Version & Dependency Management

All code MUST target Python 3.13 or newer. Dependency management, virtual
environment creation, package installation, and script execution MUST use
`uv` exclusively — no `pip`, `poetry`, `pipenv`, or `conda` workflows are
permitted. All dependencies MUST be declared in `pyproject.toml` and locked
via `uv.lock`, which MUST be committed to version control.

**Rationale**: Standardizing on a single, modern toolchain eliminates
environment drift between contributors and CI, and `uv` provides
significantly faster, more reproducible installs than the legacy `pip`
workflow.

### II. PEP8 Code Style

All Python code MUST conform to PEP8 formatting and style conventions.
Code MUST be run through an automated formatter/linter (e.g., `ruff` or
`black`) before being committed; a PR with lint or format violations MUST
NOT be merged.

**Rationale**: Consistent style removes bikeshedding from code review and
keeps a small codebase easy to read for contributors of any experience
level.

### III. Feature-Branch Workflow (NON-NEGOTIABLE)

Direct commits to `main` are PROHIBITED. All changes, without exception,
MUST be made on a dedicated feature branch and merged into `main` only via
pull request. `main` MUST always remain in a working, deployable state.

**Rationale**: Isolating work in feature branches protects `main` from
half-finished or breaking changes and gives every change a natural point
for review before it lands.

## Governance

This constitution supersedes any conflicting practice, tooling default, or
prior convention. Amendments require a documented rationale, an update to
this file, and a version bump following semantic versioning:

- **MAJOR**: Backward-incompatible removal or redefinition of a principle.
- **MINOR**: A new principle is added or an existing one materially expands.
- **PATCH**: Wording, clarification, or non-semantic fixes.

Every pull request MUST be checked against these principles before merge,
including verification that the change did not land via a direct commit to
`main`. Any deviation MUST be justified in the PR description and, if
adopted, MUST be followed by a corresponding constitution amendment rather
than left as undocumented practice.

**Version**: 1.0.0 | **Ratified**: 2026-07-16 | **Last Amended**: 2026-07-16
