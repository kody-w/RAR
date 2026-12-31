# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

@AGENTS.md

That file comes first: the rules for every AI that works here.

## What This Is

RAR (RAPP Agent Registry) is the open agent registry for the [CommunityRAPP](https://github.com/kody-w/CommunityRAPP) ecosystem. It stores single-file Python agents under publisher namespaces and auto-generates a machine-readable `registry.json` index. It also ships a zero-dependency web store (`index.html`) that works offline from `file://`.

## Before You Propose a Feature

What the whole product is, is locked: read the eight locked cards in `stacks/ghost-deck/decks/full-stack/STACK.md` first, and never change one unless the owner says so. Four product decks say what each product promises: `stacks/ghost-deck/decks/brainstem/`, `rapp-trinity/`, `agent-py/` and `openrappter/` (each a `deck.json`; [as pages](https://kody-w.github.io/RAR/stacks/ghost-deck/product.html)). Name the promise your idea makes truer. If there is none, leave the idea out. Promises broken today come first.

## Build & Test Commands

```bash
# Build (the only build step) — AST-parses all agent manifests, validates, writes registry.json
python build_registry.py

# Run all tests
pytest

# Run specific test files
pytest tests/test_registry_build.py
pytest tests/test_agent_contract.py

# Run tests for a specific agent by slug
pytest tests/test_agent_contract.py -k "agent-slug"
```

CI runs `build_registry.py` on every push to `agents/**` via `.github/workflows/build-registry.yml` and commits the updated `registry.json`.

## Core Principle: Single-File Agent

Every agent is **one `.py` file** — no separate manifest, no README, no subdirectory. The file contains everything:

1. A docstring (serves as documentation)
2. A `__manifest__` dict (serves as package metadata, extracted via AST — no code execution)
3. A class inheriting `BasicAgent` from `@rapp/basic_agent`
4. A `perform(**kwargs)` method that returns a `str`

Path convention: `agents/@publisher/agent_slug_agent.py` (lowercase snake_case)

## Agent `__manifest__` Schema

Required fields: `schema`, `name`, `version`, `display_name`, `description`, `author`, `tags`, `category`.

Optional: `quality_tier` (default `community`), `requires_env` (env var names), `dependencies` (list of `@publisher/slug`), `supersedes` (list of `@publisher/slug` this agent replaces), `distinct_from` (`{"@publisher/slug": "one-line reason"}` for a deliberate lookalike).

**Rhyme gate.** CI runs `scripts/check_near_duplicates.py --base <sha>` on every changed agent: if its slug or description/tags overlap strongly with an existing agent, the push fails unless the manifest declares `supersedes` or `distinct_from` for that agent (agents that list each other in `dependencies` or share a stack directory are exempt). `python scripts/check_near_duplicates.py --report` prints the rhyme clusters the registry already holds.

```python
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@yourname/my_agent",
    "version": "1.0.0",
    "display_name": "MyAgent",
    "description": "One sentence.",
    "author": "Your Name",
    "tags": ["keyword1", "keyword2"],
    "category": "integrations",  # core | pipeline | integrations | productivity | devtools
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
```

## Agent Conventions

- `perform()` always returns `str`, never other types.
- No network calls in `__init__()` — constructors must be fast for agent loading.
- Secrets via `os.environ.get()`, declared in `requires_env`, never hardcoded.
- Handle missing env vars gracefully — return an error message, don't crash.
- `display_name` is the human label; `self.name` and `metadata["name"]` are the callable tool ID and must match `^[A-Za-z0-9_-]+$`.
- Imports use CommunityRAPP paths: `from agents.basic_agent import BasicAgent`.
- Agents should not hardcode AI model names (Azure OpenAI is the platform).

## Architecture

### Key Files

| File | Role |
|------|------|
| `build_registry.py` | AST-based manifest extractor → writes `registry.json`. The only build step. |
| `registry.json` | **Auto-generated. Never hand-edit.** CI overwrites on push. |
| `index.html` | Simple agent browser — casual, no-frills view of all agents. Default landing page. |
| `store.html` | Advanced web store (browse, workbench, cards, decks, market, present mode). Single file. |
| `skill.md` | Machine-readable API for AI agents to discover/install agents programmatically. |
| `CONSTITUTION.md` | Governing document — single-file principle, namespaces, tiers, security, categories. |
| `rar.config.json` | Federation and feature flags. |
| `scripts/process_issues.py` | GitHub Issues-as-API processor (vote, review, submit_agent actions). |
| `scripts/discussion_ratings.py` | GitHub Discussions upvote/comment backend — `seed` creates one thread per agent, `fetch` snapshots positive reactions into `state/discussion_ratings.json`. |
| `scripts/build_federation.py` | Consolidated storefront snapshot — pulls the peer-store catalogs (RAPP_Store rapplications, RAPP_Sense_Store senses, rapp-skills) into `state/federation.json` for the store's Ecosystem tab. |
| `scripts/generate_holo_cards.py` | Procedural card art generation (MTG-style trading cards). |

### Agent Namespaces

| Publisher | Focus |
|-----------|-------|
| `@rapp` | Official base class (BasicAgent) |
| `@kody-w` | Core infrastructure — registry client, memory, workbench |
| `@howardh` | Borg assimilator + CardSmith (Howard Hoy) |
| `@discreetRappers` | Pipeline, integrations, sales, productivity |
| `@aibast-agents-library` | 104 industry vertical templates across 14 verticals |

### Quality Tiers

Promotion path: **Frontier → Community → Verified → Official**

- `community` — passes automated validation (default for new submissions)
- `verified` — reviewed by maintainers, tested, follows standards
- `official` — core team maintained

### CI/CD Workflows

- `build-registry.yml` — rebuilds `registry.json` on pushes to `agents/**`
- `process-issues.yml` — processes GitHub Issues with `[RAR]`/`[AGENT]` prefix for votes, reviews, submissions
- `refresh-ratings.yml` — daily: seeds Discussion threads for new agents, re-counts positive reactions (thumbs-up/heart/hooray/rocket/laugh only; RAR tracks upvotes only — there is no downvote), commits `state/discussion_ratings.json` only when counts changed

**Positive by design (2026-08-18):** RAR carries no automated reviews (the model critic panel and the engine "curator notes" were retired) and no downvotes. Reviews are human, via the Issue pipeline; votes are upvotes.
- `rappterpedia-heartbeat.yml` — Dream Catcher fleet: 5 parallel workers every 2 hours, produces deltas, merges at frame boundary
- `template_setup.yml` — setup automation for new federated instances

### Federation

RAR is a GitHub template repo. Instances can host their own agents, submit upstream, pull from upstream, or operate independently. See `rar.config.json` and CONSTITUTION.md Article XIV.

## Rappterpedia

Community wiki and forum at `rappterpedia/index.html`. Agent-first Wikipedia with 360+ articles, 200+ forum threads, and engine-generated reviews.

### Key Files

| File | Role |
|------|------|
| `rappterpedia/index.html` | Zero-dependency wiki + forum web app |
| `rappterpedia/rappterpedia_engine.py` | Rules-as-data content engine (articles, threads) |
| `rappterpedia/dream_catcher.py` | Dream Catcher: parallel fleet with delta-based merge |
| `rappterpedia/rappterpedia_state.json` | Accumulated state across all frames |
| `rappterpedia/rappterpedia_export.json` | Export for web UI consumption |
| `rappterpedia/stream_deltas/` | Delta files from fleet workers; once a frame merges its deltas fold losslessly into `stream_deltas/bundles/` (one file per 100 frames) |

### The Dream Catcher Pattern

Parallel content production with zero collision. Streams produce isolated deltas tagged with `(frame, utc, author, title)` composite PK. Merge is additive — append + deduplicate at frame boundaries. Nothing is ever lost: merge then folds the frame's deltas, keyed by original file name, into a bundle that reproduces each original file byte for byte, which keeps RAR inside the RAPP/1 checker's bounded scan (`docs/RAPP1-CONFORMANCE.md`). No delta file is ever overwritten: a name a loose or bundled delta already has gets the next free `frame-<N>-<stream> 2.json`.

```bash
# Produce a delta (one stream)
python rappterpedia/dream_catcher.py produce --stream alpha --frame 42

# Merge all deltas for a frame (and fold them into their bundle)
python rappterpedia/dream_catcher.py merge --frame 42

# Full cycle: 5 streams + merge
python rappterpedia/dream_catcher.py cycle --streams 5

# Write every bundled delta back out as its original file
python rappterpedia/dream_catcher.py extract --out some/dir

# Copy downloaded deltas in without overwriting any (the heartbeat's merge job)
python rappterpedia/dream_catcher.py collect --from delta-output
```

### LLM Support

The heartbeat can use the Copilot CLI when the runner is authenticated for Copilot requests, or an explicitly configured local Ollama model. If no LLM backend is available, it falls back to rules-as-data templates.

```bash
# Copilot CLI (uses the runner's gh copilot auth)
python rappterpedia/dream_catcher.py produce --stream cloud-1

# Ollama local (Gemma, Llama, Mistral — opt-in)
OLLAMA_MODEL=gemma3:4b python rappterpedia/dream_catcher.py produce --stream local-1
```

### Echo-Driven Frames

Each frame reads previous state to make intelligent decisions. Underserved categories get boosted, content gaps get filled, recently covered topics get skipped. The output of frame N is the input to frame N+1.

## Rappter Engine

The `@kody-w/rappter_engine_agent` is the base class for building data-driven content engines. Subclass it, define RULES as data, override `tick()`. Works as both a CLI and a Brainstem-harnessable agent. All engines in the ecosystem (Zoo, Economy, Academy, Interaction, Rappterpedia) follow this pattern.

## Naming Conventions

- Agent files MUST end with `_agent.py` (e.g., `rappterpedia_agent.py`). This is sacred.
- Manifest name uses snake_case: `@publisher/my_agent` (dashes are forbidden everywhere)
- File name uses snake_case ONLY: `my_agent.py` (dashes in filenames are rejected by CI)

## Testing

Tests in `tests/` are parametrized over all agent files. `conftest.py` discovers agents dynamically via `importlib`.

Contract tests validate: manifest presence/fields, `@publisher/slug` naming, `BasicAgent` inheritance, instantiation, `perform()` return type, and standalone execution (`python agent.py` exits 0).

## Python Version

Python 3.11+ required (Azure Functions v4 dependency).

## Stack packs and scan-to-summon

`stacks/<name>/pack.json` packs are projected into `registry.json` under `stack_packs` by `build_stack_packs()` in `build_registry.py`. The projection is additive and read-only: each listed file's sha256 is re-checked against the bytes on disk, and `_verified` is true only when all match. A stale pack never fails the build; it is published as unverified and summon clients must refuse it. Fix a stale pack by updating its `pack.json` hashes deliberately, never by loosening the check. A pack may carry an optional `kernel` object (a distro pinning the unchanged Brainstem kernel by sha256); it passes through untouched, and packs without it keep working. Each pack gets a `_seed` from the same permanent forge as agent seeds (keyed on `@stacks/<name>`); a seed that would collide with an agent seed is withheld, never reused.

`s.html` is the scan-to-summon landing page. A card's QR code encodes `s.html#<seed>` (or `s.html#stack=<name>`). The page only shows the card; Summon hands the seed to the owner's own paired Brainstem summon sidecar (`s.html#pair=<url>` pairs a phone once), which re-fetches from RAR, checks every sha256, and imports through the kernel's own `/agents/import`, which checks again. Only notarized agents and verified stacks can be summoned. Tests: `tests/test_stack_packs.py`.
