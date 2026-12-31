# Contributing an Agent

RAR accepts contributions and follows the same repository-level shape used by
Microsoft Power CAT Skills for Scout and GitHub Copilot CLI: a root
`.claude-plugin/marketplace.json`, plugin-local metadata, `skills/<name>/SKILL.md`,
structured issue forms, and explicit conduct, security, and support policies.
RAR is an independent community project and does not imply Microsoft
affiliation or endorsement.

## Choose the Correct Contribution Path

| Contribution | Path |
|---|---|
| New, updated, restored, or deleted canonical `agent.py` | Versioned GitHub Issue mutation and immutable receipt |
| New or updated portable skill catalog record | Versioned GitHub Issue mutation with `resource.kind: "skill"` |
| Registry tooling, tests, docs, marketplace metadata, source adapters | Pull request |
| Bug report | [Bug report form](https://github.com/kody-w/RAR/issues/new?template=bug_report.yml) |
| Feature request | [Feature request form](https://github.com/kody-w/RAR/issues/new?template=feature_request.yml) |
| Security vulnerability | [Private security advisory](https://github.com/kody-w/RAR/security/advisories/new) — never a public issue |
| Usage question | [GitHub Discussions](https://github.com/kody-w/RAR/discussions) |

Before contributing, read [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md),
[SECURITY.md](SECURITY.md), and [SUPPORT.md](.github/SUPPORT.md).

## Scout and Copilot Plugin Marketplace

Install the unified RAR + Brainstem plugin through the same marketplace flow
used by Power CAT Skills:

```bash
copilot plugin marketplace add kody-w/RAR
copilot plugin install rapp@rar
```

The `rapp` plugin installs the reversible `rapp-skills` manager. It can browse
and synchronize RAR channels, create manual HTML exports, install/start a
pinned loopback Brainstem, and install the optional external-AI callback
drop-in. Generated files under `scout/` must never be edited by hand; change
the source agent or `scripts/build_scout_exports.py` and regenerate.

### The Brainstem as a plugin

`brainstem@rar` is the only plugin an AI needs: the grail Brainstem inside the chat, with the chat's own AI as its model.

```bash
copilot plugin marketplace add kody-w/RAR && copilot plugin install brainstem@rar
claude plugin marketplace add https://github.com/kody-w/RAR.git --sparse .claude-plugin tools/plugins tools/pocket-grail scout/starter
claude plugin install brainstem@rar
```

The kernel is fetched from the commit `pocket-grail` pins, checked, and never edited; its own code reads the soul, loads
`agents/*_agent.py` fresh at every step and runs them. `find_pack` and `load_pack` hot-load any pack below or any single agent
in `registry.json`, each file checked against its fingerprint. When RAR has none that fits, `learn_new` (`@rapp/learn_new`,
unchanged) keeps an agent the AI wrote only if its test call passes. Agents run with the person's own rights, so the AI's host
asks first. It lives in `~/.rapp/plugins/brainstem/` and leaves `~/.brainstem` alone unless the person asks.

There is one Brainstem with a global memory, which every chat knows, and one memory for each chat, by the grail's own `user_guid`.
The AI classifies each thing as it saves it (`scope`), and `manage_memory_agent.py` puts it there
(`scripts/brainstem_agents/`, the grail's two memory agents with that one addition). A chat woken with an earlier one's guid
goes on from it.

It is interchangeable with any grail Brainstem: `export_chat` writes the grail page's own transcript file (with the memories
beside the turns, where brainfreeze puts them), `import_from` takes one from any of them, a memory file or a Brainstem's
folder, and `give_memories` adds these to a Brainstem on that computer. Memories are only ever added.

A Claude chat on a phone or the web cannot start a plugin's server, but it can run code. There the plugin's skill does the
same steps in the chat's own sandbox and gets every file over git from github.com: GitHub is the whole service, with no server
to host. That sandbox does not last, so `--carry` puts the soul, agents and memory in one file and `--from` goes on from it.
On claude.ai: Plugins, Add, Add marketplace, `kody-w/RAR`, then `brainstem`. Source: `scripts/plugin_brainstem.py`.

### Packs as plugins

Every agent pack that needs only Python is also a plugin, made by `scripts/build_plugins.py`; the registry build rebuilds
them on main, so a new pack needs nothing more. One folder serves each AI:

```bash
# GitHub Copilot CLI
copilot plugin marketplace add kody-w/RAR
copilot plugin install pocket-herd@rar

# Claude Code: the plugin folders only (12 MB, not the whole registry's 700 MB)
claude plugin marketplace add https://github.com/kody-w/RAR.git --sparse .claude-plugin tools/plugins tools/pocket-grail scout/starter
claude plugin install pocket-herd@rar

# Codex, then install it in the app
codex plugin marketplace add kody-w/RAR --sparse .claude-plugin --sparse tools/plugins
```

Any other client of Agent Plugins 1.0 reads `tools/plugins/<name>/plugin.json`; any MCP client can run
`python3 tools/plugins/<name>/server.py`. A plugin is the pack's own files, unchanged, and refuses to run a file whose
fingerprint is not the one RAR lists. `tools/plugins/index.json` says which packs are left out and why. Never edit `tools/plugins/`
by hand.

For marketplace changes, run:

```bash
python scripts/build_scout_exports.py
pytest -q tests/test_scout_rapp_skill.py
```

## Contributing a Portable Skill

Portable skills are not agent `.py` entries. They have a distinct static store
at [`skills.html`](skills.html), a machine catalog at
[`api/v1/skills.json`](api/v1/skills.json), and reviewed metadata under
`skills/@publisher/skill-slug/manifest.json`.

Do not hand-edit `api/v1/skills.json`, and do not add a live manifest directly
by pull request. Submit a `rar-change-request/1.0` GitHub Issue command with:

- `resource.kind: "skill"`
- a namespaced lowercase kebab-case ID
- `operation: "create"` plus `if_none_match: "*"` or `operation: "update"`
  plus the current canonical manifest SHA-256 as `if_match`
- a complete `rar-skill/1.0` artifact
- a full 40-character Git commit for the source repository
- every file path and raw-byte SHA-256, including `SKILL.md`
- `artifact_type: "skill"`
- `protocol_conformance.status: "not_assessed"`

The source repository owner must match the publisher namespace. RAR fetches
and hashes the pinned files, but never imports or executes them. Exact fetched
bytes and the deterministic manifest are staged for review; an `approved`
label applies only to that Issue revision.

The complete minimal JSON contract and hash rules are documented in
[`skill.md`](skill.md#8a-rar-skills-store-distinct-artifact-type) and
[`api.json`](api.json). Skill catalog admission is metadata review, not a
quality-tier promotion and not evidence of runtime or RAPP/1 conformance.

## Repository Bootstrap Overlay

The root workspace bootstrap is generator-managed. Do not hand-edit the block
between `rapp-workspace-bootstrap` markers or the files recorded by
`.rapp/bootstrap-managed.json`; refresh them with the immutable
`rapp_workspace.py prepare` operator. Commit only the public control overlay.
Never commit `.rapp/cache/`, `.rapp/workspace/`, `.rapp/reports/`, local owner
identity, or workspace state.

## Quick Version

```
1. Write your agent: agents/@yourname/my_agent.py  ← single file, that's it
2. Include: __manifest__ dict in the file
3. Test:   python rapp_sdk.py test agents/@yourname/my_agent.py
4. Submit: create a versioned GitHub Issue mutation with your code
5. Wait for validation → approval → receipt → card forge
```

---

## The Single File Principle

Every agent is **one `.py` file**. No manifest.json. No README.md. No subdirectory. The metadata lives inside the Python file as a `__manifest__` dict.

```
agents/@yourname/my_agent.py    ← this is the entire package
```

## Packages Your Agent Needs (optional)

If your agent imports a package that is not in Python's standard library, declare it at the very top of the file
with Python's own inline-metadata block ([PEP 723](https://peps.python.org/pep-0723/)):

```python
# /// script
# dependencies = ["pypdf>=5"]
# ///
```

Why: phone hosts (Hive) have no pip. RAR builds an agent card that carries your declared packages inside the
one file, so your agent runs on a phone too (`stacks/agentcard-bundles`). Only pure-Python packages can ride
(wheels ending `-none-any.whl`); compiled ones are listed as not for iPhone. Undeclared packages are never
guessed from the import name, so declaring is what makes your agent phone-ready.

## Naming Rules

**snake_case everywhere. No dashes. No exceptions.**

- Filename: `my_agent.py` (not `my-agent.py`)
- Manifest name: `@yourname/my_agent` (not `@yourname/my-agent`)
- Dependencies: `@rapp/basic_agent` (not `@rapp/basic-agent`)

This is enforced by CI, the build, the tests, and the submission pipeline. Dashes are rejected at every layer.

## Namespace

Your namespace is `@yourgithubusername`. This is yours forever.

- One agent per file
- Slugs must be unique within YOUR namespace

## Agent Template

```python
"""My Agent — what it does in one sentence."""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@yourname/my_agent",
    "version": "1.0.0",
    "display_name": "My Agent",
    "description": "What this agent does in one sentence.",
    "author": "Your Name",
    "tags": ["keyword1", "keyword2"],
    "category": "general",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


class MyAgent(BasicAgent):
    def __init__(self):
        self.name = "MyAgent"
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {"type": "object", "properties": {}},
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs):
        return "result"


if __name__ == "__main__":
    print(MyAgent().perform())
```

Or scaffold it: `python rapp_sdk.py new @yourname/my_agent`

## How to Submit

### Option A: GitHub Issue (recommended)

Open an issue on `kody-w/RAR`:

**Title:** `[AGENT] @yourname/my_agent`

**Body:** paste your agent code (raw or in a ` ```python ``` ` block)

Versioned clients should use the `rar-change-request/1.0` envelope documented
in [`api.json`](api.json). The Issue author is the submitting identity; the
title is descriptive and never grants namespace ownership.

RAR is public. Issue bodies, attachment links, and unlisted Gist locators are
auditable but **not private**. Never submit secrets or personal data. Large
agents use a revision-pinned GitHub source URL plus SHA-256 because Issue bodies
cannot hold the largest single-file agents in the registry.

### Option B: SDK

```bash
python rapp_sdk.py submit agents/@yourname/my_agent.py
```

Pull requests remain welcome for registry tooling, tests, documentation, and
policy. Agent publication and lifecycle mutations must use the Issue/receipt
path above so canonical admitted bytes receive identity, review, and audit
evidence. Canonical bytes use `sha256-lf-v1`: UTF-8 source with CRLF replaced by
LF and no other normalization.

## What Happens After Submission

1. Pipeline validates identity, manifest, source hash, and preconditions
2. Exact bytes land at an Issue-specific immutable staging revision
3. Issue is labeled `pending-review` and stays open
4. An authorized maintainer approves that exact revision
5. Security, registry, card, and test gates run before any publication commit
6. Mutation and immutable receipt commit to `main`
7. Issue closes as `notarized` (or `deleted`) with receipt and commit IDs

**The forge decides your card.** You don't choose your types, stats, or abilities. The forge reads your manifest (category, tags, tier, dependencies) and computes the card deterministically.

## Updating an Existing Agent

Submit a new Issue with the updated code. Bump the version:

- `1.0.0` → `1.0.1` for bug fixes
- `1.0.0` → `1.1.0` for new features
- `1.0.0` → `2.0.0` for breaking changes

Same flow: staging → review → approval. The new version gets a new forged seed. The old seed still resolves to the old card forever.

## Reading and Deleting

Reads are static and headless through `registry.json` or:

```bash
python rapp_sdk.py info @yourname/my_agent
python rapp_sdk.py request-status 123
```

Deletion is an approved mutation, not history erasure:

```bash
python rapp_sdk.py delete @yourname/my_agent --reason "No longer maintained"
```

RAR removes the active file and writes a tombstone plus receipt. Restoring the
same identity requires a fresh Issue, a semantically higher version, and
another review.

## Rules

1. **Single file** — everything in one `.py`
2. **snake_case** — filenames, names, dependencies (no dashes)
3. **Inherits BasicAgent** — the only hard dependency
4. **Returns a string** — `perform()` always returns `str`, and is never `async`: a Brainstem doesn't wait for it
5. **No secrets in code** — use `os.environ.get()`, declare in `requires_env`
6. **Works offline** — handle missing env vars gracefully
7. **No network calls in `__init__`** — keep constructor fast
8. **Tool-safe runtime name** — `self.name` and `metadata["name"]` must match `^[A-Za-z0-9_-]+$`; keep spaces and punctuation in `display_name`. One name, one public class: a Brainstem refuses a file where two say the same

Official self-bootstrapping infrastructure agents may perform bounded,
idempotent, hash-verified local setup at module load only when the behavior is
the agent's explicit purpose, never changes the Brainstem kernel/Grail, and has
clean-home plus backup/rollback tests. Community submissions do not receive
this exception automatically.

## Security

RAR refuses a file that calls `os.system()`, opens the computer's own password or settings files (`/etc`, `/proc`, `.env`, `.ssh`, `passwd`), or has a password or key written into it. It allows `eval()`, `exec()` and starting other programs. So read a file before you take it.

## Leaving Staging

A new stack starts with `"maturity": "staging"` in its `pack.json`. It leaves staging one of two ways, and both are
recorded in public so the next person learns from it:

- **It graduates.** Set `"maturity": "production"` and add `"graduated": {"since": "YYYY-MM-DD", "reason": "..."}`.
  The trigger is use, not opinion: two pulls from the staging release.
- **It is retired.** Set `"status": "retired"` and add `"retired": {"since", "reason", "replacement"}`. The stack
  stays in the catalog with its files and its reason, so the same idea is not rebuilt and the same mistake is not
  made twice. A retired stack never becomes production.

A stack that has sat in staging for 30 days with no pull is reviewed and takes one of the two exits. The build refuses
a stack that leaves staging without a reason. Both records are published in `registry.json` under `stack_packs[]`.

On 2026-11-29 the 41 stacks that had never been challenged were put through the four questions: 40 marked staging, 1 retired and kept. None was marked production, because none had a counted pull.

**How pulls are counted.** Each release carries every staging stack as one zip asset,
`rar-stack-<name>.zip` (agent assets are `rar_<publisher>_<slug>.py`, so the names cannot collide). Pull one with
`https://github.com/kody-w/RAR/releases/latest/download/rar-stack-<name>.zip`. The daily harvest records the pulls
in `api/v1/stats/downloads.json` under `stacks`, beside `agents`. `python scripts/graduate_staging.py` prints who
would graduate, retire or stay; `--write` edits the `pack.json` files and nothing else. Two caveats:

- The count is anonymous, so maintainers' own test pulls count too. Do not test-pull a staging stack's asset.
- A new release starts its asset counters at zero. The harvest sums each asset across every release it appeared in,
  as it already does for agents, so a new release never erases pulls. A stack with no entry under `stacks` has never
  been carried by a release: its pulls are unknown, not zero, and it is never retired for having none.

## Quality Tiers

| Tier | Meaning | Card Stage |
|------|---------|------------|
| `community` | Passes validation. All new agents start here. | Base |
| `verified` | Reviewed by maintainer. Tested. Follows standards. | Evolved |
| `official` | Core team maintained. Guaranteed compatibility. | Legendary |

## Categories

| Category | For agents that... |
|----------|-------------------|
| `core` | Provide fundamental capabilities (memory, orchestration) |
| `pipeline` | Build, generate, chain, or deploy other agents |
| `integrations` | Connect to external systems (APIs, databases) |
| `productivity` | Create content or automate tasks |
| `devtools` | Help developers (testing, scaffolding, base classes) |

Industry verticals: `b2b_sales`, `b2c_sales`, `energy`, `federal_government`, `financial_services`, `general`, `healthcare`, `human_resources`, `it_management`, `manufacturing`, `professional_services`, `retail_cpg`, `slg_government`, `software_digital_products`.

## Validation

```bash
python rapp_sdk.py validate agents/@yourname/my_agent.py
python rapp_sdk.py test agents/@yourname/my_agent.py
python build_registry.py
```

All three must pass before submission.
