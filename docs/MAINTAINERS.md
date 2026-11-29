# Maintainers

Who decides each part of RAR, and who checks it stays true. This page is non-normative: the rules live in
[CONSTITUTION.md](../CONSTITUTION.md) and [CONTRIBUTING.md](../CONTRIBUTING.md), the review gate in
[.github/CODEOWNERS](../.github/CODEOWNERS), and the checks in [.github/workflows/](../.github/workflows/).
When they and this page disagree, they win.

Kody Wildfeuer (`@kody-w`, the only owner named in CODEOWNERS) has the final say on everything here. The
day-to-day work in each area is done by the AI maintainer lane, which opens proposals; a proposal merges only
when the product owner accepts it and the repo's checks are green. Critical areas have two owners: a change
there needs the human owner, never the lane alone. Agent files never travel as proposals: they go through the
notary (an issue), whoever sends them.

| Area | What it covers | Who decides | Who checks it stays true |
|---|---|---|---|
| Governance (critical) | `CONSTITUTION.md`, `CONTRIBUTING.md`, `SECURITY.md`, `CODEOWNERS`, `rar.config.json` | Two owners: a change needs the human owner (Kody Wildfeuer) | CODEOWNERS review by `@kody-w` |
| Registry build (critical) | `build_registry.py`, `registry.json` (generated, never hand-edited) | Two owners: a change needs the human owner (Kody Wildfeuer) | `Build Agent Registry` workflow and the `url-stability` job of the `Test Suite` |
| Agent files | `agents/` (each publisher owns its namespace) | The notary: `Notarize Agent Mutation` and `Notarize Agent Mutation Batch` workflows, from an issue | `Notary Policy` workflow, the `notary` and `contract` jobs of the `Test Suite` |
| Skills catalog | `skills/`, `skill.md`, `api/v1/skills.json` | The notary: `Notarize Skill Catalog Mutation` workflow, from an issue | `scripts/check_skill_url_stability.py` and `scripts/build_skills_catalog.py --check` (the `url-stability` job) |
| Stacks and staging | `stacks/`, `staging/` (new things start here, marked staging) | AI maintainer lane (proposals gated by the product owner) | The `full` job of the `Test Suite` |
| Scripts and tests | `scripts/`, `tests/`, `tools/` | AI maintainer lane (proposals gated by the product owner) | The `smoke`, `pipeline` and `full` jobs of the `Test Suite` |
| Published API and pages | `api/`, the top-level pages, `llms.txt` | AI maintainer lane (proposals gated by the product owner) | The `reporting` job and the clutter ratchet (`scripts/check_ratchet.py`, limits only go down) |
| Retiring names | `aliases.json` | AI maintainer lane; a new alias records a ruling by Kody Wildfeuer | `tests/test_alias_drift.py`: no new file may mention a retiring name |
| Releases | `.github/workflows/release.yml`, `releases.html` | Kody Wildfeuer | The release path tests in the `reporting` job |
| Scheduled upkeep | `.github/workflows/` (aggregate, metrics, nightly, ratings, heartbeat, audits) | AI maintainer lane (proposals gated by the product owner) | `Nightly Health Check`; `rapp-scan-budget` keeps RAR inside the rapp/1 checker's bounded scan |
| This page | `docs/MAINTAINERS.md` | AI maintainer lane (proposals gated by the product owner) | Review of each proposal against the four questions: what gap it fills, the right layer, the first hour, who checks it |

A change to this table travels as a proposal like any other.
