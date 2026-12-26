# RAR: skills for your own AI

**What do you need done?** Say it at **[kody-w.github.io/RAR](https://kody-w.github.io/RAR/)**, and RAR gives your AI the skill to do it.
It is a free public library without accounts. What runs the skills is a [Brainstem](https://kody-w.github.io/RAR/install.html), your own AI on your own computer. It is free too, and asks you to sign in to GitHub once.

- **Get a skill your AI lacks.** Ask in your own words. You get the skill, or an honest no.
- **Take one that a friend sent you.** Their link opens the skill's own page: what it does, what you need first, and the file itself.
- **Share one you made.** [Send it in](https://kody-w.github.io/RAR/submit.html), and somebody at RAR approves it.

Two words to know: an **agent** is one `.py` file you can read first. A **[stack](https://kody-w.github.io/RAR/distros.html)** is one or more of them that go in together.
What RAR only points to, in somebody else's library, says so. How many there are today: [`api/v1/status.json`](api/v1/status.json).

**[Find](https://kody-w.github.io/RAR/)** | **[Stacks](https://kody-w.github.io/RAR/distros.html)** | **[Decks](https://kody-w.github.io/RAR/cards/decks/)** | **[Install](https://kody-w.github.io/RAR/install.html)** | **[FAQ](https://kody-w.github.io/RAR/faq.html)** | **[Whitepaper](https://kody-w.github.io/RAR/whitepaper.html)** | **[Try it in the browser](https://kody-w.github.io/RAR/virtual-brainstem.html)**

Everything below is for people who build with RAR.

---

## Where RAR belongs

RAR is the RAPP Agent Registry. You can use it without knowing the rest of RAPP.

<!-- rapp1:network-header:start -->
RAPP/1 · **New to RAPP?** [Start here: get your Brainstem →](https://github.com/kody-w/rapp-installer#start-here) · **Already have an AI?** [Say one sentence to it →](https://kody-w.github.io/RAR/install.html#second-door)
<!-- rapp1:network-header:end -->

> **Spec:** `rapp-registry/1.0` — the canonical agent registry + minting authority (peer to RAPP_Store/RAPP_Sense_Store).

**RAPP + X™** is the headless collaboration pattern behind the ecosystem:
`X` may be a person, AI, twin, rapplication, Brainstem, or neighborhood peer.
Everyone uses the same `/chat`-shaped capability contract; UI is always an
optional client, never a requirement.

See [`TRADEMARKS.md`](TRADEMARKS.md) for the mark definition, correct `™`
usage, public first-use evidence, and legal-registration handoff.

> **Need a bundled rapplication** (agent + UI / service / state) **rather than a single file?** Browse **[kody-w/RAPP_Store](https://kody-w.github.io/RAPP_Store/)** — the catalog of packaged rapplications. Most of them are here as [stacks](https://kody-w.github.io/RAR/distros.html) too. Per [Constitution Article XXVII](https://github.com/kody-w/RAPP/blob/main/CONSTITUTION.md#article-xxvii--rar-holds-files-the-rapp-store-holds-bundles): bare agents live here in RAR; bundles live in the rapp store.

---

## Install RAR + Brainstem in Scout or Copilot CLI

RAR follows the same plugin-marketplace path used by Microsoft Power CAT
Skills:

| Plugin identity | Purpose |
|---|---|
| `rapp@brainstem` | Install and verify Brainstem, then install RAR |
| `rapp@rar` | Operate RAR, skills, exports, and callback bootstrap |

```bash
copilot plugin marketplace add kody-w/RAR
copilot plugin install rapp@rar
```

Claude Code:

```bash
claude plugin marketplace add kody-w/RAR
claude plugin install rapp@rar
```

From an interactive Copilot CLI session:

```text
/plugin marketplace add kody-w/RAR
/plugin install rapp@rar
```

Or ask Microsoft Scout:

```text
Add the kody-w/RAR plugin marketplace and install rapp@rar.
Then start or install my local Brainstem and show me the available RAR channels.
```

The unified `rapp` plugin installs the reversible `rapp-skills` manager. It can
start an existing Brainstem, perform an explicitly authorized fresh Brainstem
install, hotload RAR skill channels, bootstrap the optional external-AI
collaboration callback, and generate manual HTML loading guides for Scout,
Copilot Studio, and Microsoft Copilot Cowork.

Start a new Scout or Copilot CLI conversation after plugin installation so the
new skill is discovered.

---

## Submit an Agent (one command)

```bash
# Get the SDK
curl -O https://raw.githubusercontent.com/kody-w/RAR/main/rapp_sdk.py

# Write your agent
python rapp_sdk.py new @yourname/my_cool_agent

# Submit
python rapp_sdk.py submit agents/@yourname/my_cool_agent.py
```

That's it. The SDK creates a versioned GitHub Issue command. RAR records the
authenticated GitHub identity, stages the exact source hash, and binds approval
to that immutable revision. Hashes use `sha256-lf-v1`: UTF-8 with CRLF replaced
by LF and no other normalization. Successful checks produce a receipt committed to
`main`; the forge then mints the card.

**Update an agent:** bump the version in `__manifest__` and submit again.

---

## What is this?

RAPP is npm for AI agents — but local-first, single-file, and offline-capable. No `node_modules`. No build step. No server.

The nine main UI pages (`index`, `distros`, `skills`, `install`, `front`, `store`,
`discover`, `metrics`, and `submit`) share `nav.js` and `nav.css`. The bar holds
four words, and a new one goes in only when an old one goes out; everything else
is under the native `More` dropdown, with the legacy links and controls. Change
destinations in `nav.js` and keep each page's plain `<noscript>` links in sync.
The brand leads home, and the existing cart stays where available. Legacy
header rows stay hidden with their script-referenced IDs intact; live controls
move into `More` and the store tab bar stays as the secondary row. No fetch or
build step is needed, including when opening a page from `file://`. The dropdown
and plain fallback links also work without JavaScript.

- **Every agent is one `.py` file** — the file IS the package, the manifest, and the documentation
- **Every card has a seed** — a 64-bit number that reconstructs the full card offline, anywhere
- **Every card answers to its seven words** — say or type them and the card is there: `TWIST MOLD BEQUEST VALOR LEFT ORBIT RUNE`
- **`git clone` = you have everything** — works from `file://`, no internet required

Read **[The Ode](https://kody-w.github.io/RAR/ode.html)** for why single-file agents are the only pattern that scales to all of humanity.

---

## Hologram DOGGs

RAR also publishes hash-addressed **data-only DOGGs** for compatible renderers.
The first channel is [`doggs/holograms/`](doggs/holograms/): procedural 3D
characters and live data projections for RAPP Zoo.

The records are caught reusable bottles: stable dimensions and projection
memory receive fresh per-run `data_slosh`. The records contain no HTML, JavaScript, shaders, or remote assets. RAPP Zoo
downloads a small JSON record, verifies its SHA-256 from the index, validates a
closed schema, and then renders it with its own sandboxed Three.js runtime.

```text
https://raw.githubusercontent.com/kody-w/RAR/main/doggs/holograms/index.json
```

This keeps the DOGG principle intact: RAR distributes capability-shaping data;
the receiving application owns and constrains execution.

---

## The Agent Store

The store (`index.html`) is a single HTML file. Open it in any browser.

- **Ask** — say what you need done in your own words, and get one honest answer: this does it, is it one of these, ask your AI first, or RAR doesn't have that yet. [`scripts/find.js`](scripts/find.js) answers in the page from [`api/v1/find.json`](api/v1/find.json); nothing you type leaves it
- **Browse** — everything, behind one press
- **Cards** — every agent is a collectible card with types, stats, abilities, and art
- **[Decks](https://kody-w.github.io/RAR/cards/decks/)** — cards about one product: what it promises and what is still broken. How we work with them: [Deck-First Design](https://kody-w.github.io/RAR/blog/posts/016-deck-first-design.html)
- **Workbench** — write agents in the browser, validate, preview as card
- **Submit** — publish through the UI or the SDK

## The Skills Store

Portable skills are cataloged separately from executable agent `.py` files.
[`skills.html`](https://kody-w.github.io/RAR/skills.html) reads the committed
[`api/v1/skills.json`](api/v1/skills.json) snapshot and never calls the GitHub
API on page load.

- Reviewed skills point to a full source commit and hash every file.
- Existing Scout projections identify their source agent or rapplication
  explicitly; they do not create duplicate agent registry entries.
- `artifact_type` and `protocol_conformance` are separate. Catalog admission
  does not claim runtime, authenticated, quality-tier, or RAPP/1 compliance.
- New and updated records use the versioned GitHub Issue front door documented
  in [`skill.md`](skill.md#8a-rar-skills-store-distinct-artifact-type).

## Repository Workspace Bootstrap

Trusted clones include a checksum-pinned, source-preserving local workspace
bootstrap:

```bash
python3 .rapp/bootstrap.py audit --allow-network
python3 .rapp/bootstrap.py bootstrap --apply \
  --owner YOUR-LOWERCASE-OWNER --world-id YOUR-LOCAL-WORLD --allow-network
python3 .rapp/bootstrap.py verify --allow-network
```

The public control files are `.rapp/bootstrap.py`, `.rapp/bootstrap.json`,
`.rapp/bootstrap-managed.json`, and
`.github/skills/rapp-workspace-bootstrap/SKILL.md`. Private cache, workspace,
identity, and reports remain under ignored `.rapp/` directories. The bootstrap
does not move application source, install a global runtime, or assert RAPP/1 or
production conformance.

## The SDK

`rapp_sdk.py` — zero dependencies, one file.

| Command | What |
|---------|------|
| `new @pub/slug` | Scaffold agent from template |
| `validate path.py` | Validate manifest |
| `test path.py` | Run contract tests |
| `submit path.py` | Submit to RAPP |
| `delete @pub/slug --reason "..."` | Request hash-bound deletion |
| `request-read @pub/slug` | Create an auditable read Issue |
| `request-status ISSUE` | Read the Issues-backed lifecycle |
| `card resolve NAME` | Find a card by its name, its number or its seven words |
| `card words NAME` | Get the seven words of any agent |
| `egg forge @a @b @c` | Compress agents to a shareable string |
| `egg hatch STRING` | Reconstruct agents from compact string |

All commands support `--json`.

---

## Card Type System

7 agent types, deterministic from manifest data:

| Type | Color | Weak to | Resists |
|------|-------|---------|---------|
| LOGIC | Blue | Wealth | Data |
| DATA | Green | Logic | Social |
| SOCIAL | Yellow | Data | Shield |
| SHIELD | White | Social | Craft |
| CRAFT | Red | Shield | Heal |
| HEAL | Pink | Craft | Wealth |
| WEALTH | Purple | Heal | Logic |

Cards have HP, ATK/DEF/SPD/INT stats, 1-3 abilities with cost and damage, weakness/resistance, retreat cost, and evolution stage (Seed → Base → Evolved → Legendary).

---

## The Seed Protocol

Every card has a 64-bit seed forged from the agent's manifest. The seed IS the card's DNA.

```
manifest → forge_seed() → resolve_card_from_seed() = the card
```

Three ways to resolve a card:
- **From file:** `python rapp_sdk.py card mint agent.py`
- **From name:** `python rapp_sdk.py card resolve @kody-w/deal_desk_agent`
- **From seed:** `python rapp_sdk.py card resolve 3736335358696106227`
- **From its seven words:** `python rapp_sdk.py card resolve TWIST MOLD BEQUEST VALOR LEFT ORBIT RUNE`

All four produce the same card. Lossless. Offline. Permanent.

---

## Run RAR headless

RAR is consumable as a static, read-only API. Every endpoint is a plain JSON
file on a CDN — no server, no key, no rate limit, CORS open to everyone. This is
how host applications embed the registry without sending anyone to GitHub.

Start at **[manifest.json](https://raw.githubusercontent.com/kody-w/RAR/main/manifest.json)**;
it names every other endpoint, so one URL is the only thing worth hardcoding.

| Endpoint | What it is for |
|----------|----------------|
| `manifest.json` | Discovery root. Start here. |
| `api/v1/catalog.json` | Every agent as a lean record — one fetch renders a whole catalog |
| `api/v1/skills.json` | Distinct skill records and explicit agent/rapplication projections, with immutable revisions and file hashes |
| `api/v1/audience/business.json` | Pre-curated enterprise slice, safe to surface unfiltered |
| `api/v1/audience/consumer.json` | Pre-curated individual slice |
| `api/v1/audience/map.json` | Just the audience verdict per agent (~14KB) if you already hold the catalog |
| `api/v1/match.json` | Use case → ranked agents, plus a term index for free-text search you run client-side |
| `api/v1/marketplaces.json` | Ratified `rapp@x` identities and install commands for Scout, Copilot CLI, and Claude Code |
| `api/v1/taxonomy.json` | Categories, tags and publishers with counts |
| `api/v1/status.json` | Content hashes per endpoint, for cheap change detection |

```bash
# The curated enterprise catalog, ready to render
curl -s https://raw.githubusercontent.com/kody-w/RAR/main/api/v1/audience/business.json

# Installing an agent is one request — the response body is the whole package
curl -s https://raw.githubusercontent.com/kody-w/RAR/main/agents/@rapp/drift_agent.py
```

**[discover.html](https://kody-w.github.io/RAR/discover.html)** is this API with a
face on it: search, recommend and copy an install command without a GitHub
account. It is the reference implementation for embedding RAR elsewhere.

Those agent URLs are permanent. See
[Article XXIII](CONSTITUTION.md#article-xxiii--the-permanent-url-contract) — a
published agent path is a public contract and is never renamed, moved or
deleted. `scripts/check_url_stability.py` enforces it in CI on every push.

For how RAR answers specific enterprise-adoption requirements — consumption,
trust, curation, integration, economics — see
**[docs/FIELD-REQUIREMENTS.md](docs/FIELD-REQUIREMENTS.md)**, which states what is
solved, what is partly solved, and what is deliberately not claimed.

---

## For AI Agents

Read **[api.json](https://raw.githubusercontent.com/kody-w/RAR/main/api.json)** —
the machine-readable API manifest. Create, read, update, delete, restore, and
inspect requests through the same GitHub Issues surface used by humans. No UI
or human proxy is required.

Read **[skill.md](https://raw.githubusercontent.com/kody-w/RAR/main/skill.md)** — the full skill interface for autonomous agent operations.

---

## Quality Tiers

| Tier | Card Stage | Meaning |
|------|------------|---------|
| `experimental` | Seed | Author says it works |
| `community` | Base | Passes automated validation (default) |
| `verified` | Evolved | Reviewed by maintainer |
| `official` | Legendary | Core team maintained |

---

## Publishers

| Publisher | Agents | Focus |
|-----------|--------|-------|
| **@cowork-cookbook** | 1,481 | Microsoft Copilot Cowork business-process use cases |
| **@aibast-agents-library** | 104 | Industry vertical templates (14 verticals) |
| **@cat-agent-skills** | 95 | Power CAT / Power Platform agent skills |
| **@kody-w** | 64 | Core infrastructure, registry, engine, Rappterpedia |
| **@rapp** | 23 | BasicAgent base class, core platform agents |
| **@discreetRappers** | 13 | Pipeline, integrations, sales, productivity |
| **@howardh** | 8 | Assimilation, cards, productivity |
| **@rapter** | 3 | RapterBox customer leave-behind agents |
| **@wildhaven** | 3 | CEO agent |
| **@rarbookworld** | 2 | Pipeline |
| **@bill** | 1 | Core |
| **@borg** | 1 | Read-only public-site assimilation |

---

## Federation

RAPP is a GitHub template repo. Clone it → your own registry + agents/ collection + GitHub Pages.

```bash
python scripts/federate.py status    # check federation config
python scripts/federate.py submit    # submit agents upstream
python scripts/federate.py sync      # pull from upstream
```

---

## Links

- **[Agent Store](https://kody-w.github.io/RAR/)** — browse and collect
- **[Whitepaper](https://kody-w.github.io/RAR/whitepaper.html)** — the protocol specification
- **[FAQ](https://kody-w.github.io/RAR/faq.html)** — every design decision explained
- **[The Ode](https://kody-w.github.io/RAR/ode.html)** — why single-file agents matter
- **[Release Notes](https://kody-w.github.io/RAR/releases.html)** — what shipped when
- **[Rappterpedia](https://kody-w.github.io/RAR/rappterpedia/)** — community wiki
- **[CONTRIBUTING.md](CONTRIBUTING.md)** — how to submit
- **[CONSTITUTION.md](CONSTITUTION.md)** — the governing document

---

## License

[MIT](LICENSE)

---

*One file. One card. Seven words.*
