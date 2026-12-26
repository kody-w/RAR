---
name: "rar-kody-w-estate-factory"
description: "Generate a full functioning digital estate from intent.\n\nEstate types (classical 1-5):\n  1 - Sanctum (identity, memory, twins)\n  2 - Polity  (governance, decisions, scenarios)\n  3 - Works   (production, content, code, ops)\n  4 - Press   (judgment, publication, analytics)\n  5 - Commons (federation, peer exchange)\n\nActions:\n  design    - preview the estate tree (no writes)\n  generate  - write the estate to ~/.rapp/estates/<name>/\n  provision - prepare the dashboard + register rappids\n  tour      - describe an existing estate\n  list      - all estates on this box"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/estate_factory", "rar_sha256": "45f0d7cf80cfb2deaf3ccaabf4f99a935225e87aa59e08eb934dd8c21f2e89ce", "source_kind": "rar-agent", "source_commit": "2b983dcf95c238400b6340c1de155548ed39df8e", "version": "0.1.3", "author": "kody-w", "tags": ["meta", "factory", "estate", "scaffolding", "rapplication", "singleton"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/estate_factory`. The original RAPP
agent is preserved byte-for-byte in `estate_factory_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

estate_factory_agent.py — generate a FULL functioning digital estate
from intent. One drop-in agent.py.

You describe what you need ("I want an estate that writes a daily blog and
ships podcast scripts") and the EstateFactory:

  1. Picks (or accepts) the estate TYPE — 1st through 5th — using the
     classical estates framing applied to digital labor.
  2. Designs the org chart: industries → neighborhoods → factories.
  3. Writes every file the estate needs to live: rappid.json, estate.json,
     factory_agent.py stubs (one per factory), soul.md per persona,
     estate.html dashboard, README.md, .gitignore.
  4. Optionally provisions: registers rappids in ~/.rapp/pids/ and
     prints the kill switch.

Estate types
============

  1st — The Sanctum     identity, memory, twins, soul-keeping
  2nd — The Polity      governance, decisions, constitution, scenarios
  3rd — The Works       production, labor, content/code/ops
  4th — The Press       observation, judgment, publication, critique
  5th — The Commons     federation, cross-estate exchange, public square

Each type ships with a default template tree. The architect persona will
extend the template based on the user's intent — adding industries,
naming neighborhoods, and specifying factory souls.

API
===

  EstateFactory(action="design",   intent="I want X")           # preview
  EstateFactory(action="generate", intent="...", name="kody")   # write
  EstateFactory(action="provision", name="kody")                # start it
  EstateFactory(action="tour",     name="kody")                 # describe
  EstateFactory(action="list")                                  # all estates

Workspace
=========

  ~/.rapp/estates/<slug>/
    rappid.json                       — permanent UUIDv4 identity
    estate.json                       — the tree (industries→neighborhoods→factories)
    estate.html                       — drill-down dashboard
    README.md                         — generated walkthrough
    industries/<industry>/
      <neighborhood>/
        <factory>/
          agent.py                    — factory_agent.py for this factory
          souls/<persona>.md          — one soul file per inlined persona
          manifest.json               — capabilities, port-on-provision

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "design",
        "generate",
        "provision",
        "tour",
        "list"
      ],
      "type": "string"
    },
    "intent": {
      "description": "What the user wants the estate to do. Required for design + generate.",
      "type": "string"
    },
    "name": {
      "description": "Slug for the estate. Required for generate/provision/tour.",
      "type": "string"
    },
    "type": {
      "description": "Estate type 1-5. Optional; inferred from intent if omitted.",
      "maximum": 5,
      "minimum": 1,
      "type": "integer"
    },
    "write_souls": {
      "description": "On generate, also call the SoulWriter persona to produce real soul prompts (slower; cheap mode skips this and uses placeholders).",
      "type": "boolean"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `estate_factory_agent.py` and embedded as the fenced Python below (sha256 45f0d7cf80cfb2de…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `estate_factory_agent.py` first:

```bash
python3 estate_factory_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 estate_factory_agent.py   # or on stdin
python3 estate_factory_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/estate_factory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/estate_factory_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/estate_factory/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""estate_factory_agent.py — generate a FULL functioning digital estate
from intent. One drop-in agent.py.

You describe what you need ("I want an estate that writes a daily blog and
ships podcast scripts") and the EstateFactory:

  1. Picks (or accepts) the estate TYPE — 1st through 5th — using the
     classical estates framing applied to digital labor.
  2. Designs the org chart: industries → neighborhoods → factories.
  3. Writes every file the estate needs to live: rappid.json, estate.json,
     factory_agent.py stubs (one per factory), soul.md per persona,
     estate.html dashboard, README.md, .gitignore.
  4. Optionally provisions: registers rappids in ~/.rapp/pids/ and
     prints the kill switch.

Estate types
============

  1st — The Sanctum     identity, memory, twins, soul-keeping
  2nd — The Polity      governance, decisions, constitution, scenarios
  3rd — The Works       production, labor, content/code/ops
  4th — The Press       observation, judgment, publication, critique
  5th — The Commons     federation, cross-estate exchange, public square

Each type ships with a default template tree. The architect persona will
extend the template based on the user's intent — adding industries,
naming neighborhoods, and specifying factory souls.

API
===

  EstateFactory(action="design",   intent="I want X")           # preview
  EstateFactory(action="generate", intent="...", name="kody")   # write
  EstateFactory(action="provision", name="kody")                # start it
  EstateFactory(action="tour",     name="kody")                 # describe
  EstateFactory(action="list")                                  # all estates

Workspace
=========

  ~/.rapp/estates/<slug>/
    rappid.json                       — permanent UUIDv4 identity
    estate.json                       — the tree (industries→neighborhoods→factories)
    estate.html                       — drill-down dashboard
    README.md                         — generated walkthrough
    industries/<industry>/
      <neighborhood>/
        <factory>/
          agent.py                    — factory_agent.py for this factory
          souls/<persona>.md          — one soul file per inlined persona
          manifest.json               — capabilities, port-on-provision
"""
from __future__ import annotations

import json
import os
import pathlib
import re
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:                       # last-resort standalone
        def __init__(self, name, metadata):
            self.name, self.metadata = name, metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/estate_factory",
    "version": "0.1.3",
    "display_name": "EstateFactory",
    "description": (
        "Generates a complete digital estate from an intent \u2014 org tree, factory agent stubs, souls, HTML dashboard \u2014 via brainstem or LLM APIs when available."
    ),
    "author": "kody-w",
    "industry": "meta",
    "tags": ["meta", "factory", "estate", "scaffolding", "rapplication",
             "singleton"],
    "category": "meta",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {
        "args": {
            "action": "design",
            "intent": "I want an estate that produces a daily blog post and a weekly podcast script.",
        }
    },
}


# ─── Storage paths ──────────────────────────────────────────────────────────

ESTATES_ROOT = pathlib.Path(os.environ.get(
    "RAPP_ESTATES_ROOT", pathlib.Path.home() / ".rapp" / "estates",
))
PIDS_DIR = pathlib.Path(os.environ.get(
    "RAPP_PIDS_DIR", pathlib.Path.home() / ".rapp" / "pids",
))


def _slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9_]+", "_", s.lower()).strip("_") or "x"


def _workspace(name: str) -> pathlib.Path:
    ws = ESTATES_ROOT / _slugify(name)
    ws.mkdir(parents=True, exist_ok=True)
    return ws


def _load_json(path: pathlib.Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text())
    except (json.JSONDecodeError, OSError):
        return default


def _save_json(path: pathlib.Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, indent=2))
    tmp.replace(path)



def _canonical_rappid(name, owner="local"):
    """Canonical §6.1 rappid: rappid:@<owner>/<slug>:<64hex>, tail = keyless
    Hb("rapp/1:rappid", uuid4) (domain-separated). kind lives in the record."""
    import re, hashlib, uuid
    o = re.sub(r"[^a-z0-9]+", "-", (owner or "local").lower()).strip("-") or "local"
    s = re.sub(r"[^a-z0-9]+", "-", (name or "estate").lower()).strip("-") or "estate"
    return f"rappid:@{o}/{s}:" + hashlib.sha256(b"rapp/1:rappid\n" + uuid.uuid4().bytes).hexdigest()

def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


# ─── LLM dispatch — brainstem first, retry, then Azure/OpenAI fallback ──────

BRAIN_URL = os.environ.get("RAPP_BRAINSTEM_URL", "http://localhost:7071/chat")


def _llm_call(system: str, user: str, timeout: int = 180, retries: int = 3) -> str:
    """Call brainstem with retry+backoff; fall back to Azure/OpenAI."""
    for attempt in range(retries):
        try:
            body = json.dumps({
                "user_input": f"[SYSTEM]\n{system}\n[/SYSTEM]\n\n{user}",
                "system": system,
            }).encode("utf-8")
            req = urllib.request.Request(
                BRAIN_URL, data=body,
                headers={"Content-Type": "application/json"},
            )
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = json.loads(r.read())
            out = (data.get("response") or data.get("reply") or "").strip()
            if out and "no LLM configured" not in out:
                return out
        except (urllib.error.URLError, json.JSONDecodeError, TimeoutError):
            pass
        time.sleep(2 ** attempt)
    # Azure / OpenAI fallback
    messages = [{"role": "system", "content": system},
                {"role": "user", "content": user}]
    endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT", "")
    api_key = os.environ.get("AZURE_OPENAI_API_KEY", "")
    deployment = (os.environ.get("AZURE_OPENAI_DEPLOYMENT")
                  or os.environ.get("AZURE_OPENAI_DEPLOYMENT_NAME", ""))
    if endpoint and api_key:
        url = endpoint
        if "/chat/completions" not in url:
            url = (url.rstrip("/") + f"/openai/deployments/{deployment}"
                   "/chat/completions?api-version=2025-01-01-preview")
        return _post(url, {"messages": messages, "model": deployment},
                     {"Content-Type": "application/json", "api-key": api_key})
    if os.environ.get("OPENAI_API_KEY"):
        return _post(
            "https://api.openai.com/v1/chat/completions",
            {"model": os.environ.get("OPENAI_MODEL", "gpt-4o"), "messages": messages},
            {"Content-Type": "application/json",
             "Authorization": "Bearer " + os.environ["OPENAI_API_KEY"]},
        )
    raise RuntimeError("The AI can't be reached. Start your Brainstem, sign in at http://localhost:7071, then ask again.")


def _post(url, body, headers):
    req = urllib.request.Request(url, data=json.dumps(body).encode("utf-8"),
                                 headers=headers, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            j = json.loads(resp.read().decode("utf-8"))
        choices = j.get("choices") or []
        return (choices[0]["message"].get("content") or "") if choices else ""
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"The AI answered with an error (HTTP {e.code}: {e.read().decode('utf-8')[:200]}). Check your key, then ask again.")
    except urllib.error.URLError as e:
        raise RuntimeError(f"The AI can't be reached ({e}). Check your connection, then ask again.")


# ─── Estate-type templates ──────────────────────────────────────────────────

ESTATE_TYPES = {
    1: {
        "name": "1st Estate — The Sanctum",
        "domain": "identity, memory, twins, soul-keeping",
        "default_industries": [
            {"id": "twins", "name": "Twins",
             "neighborhoods": [
                 {"id": "personal-twin", "name": "Personal Twin",
                  "factories": [
                      {"id": "twin_speaker",
                       "souls": ["speaker", "memory_keeper", "voice_check"]}
                  ]},
             ]},
            {"id": "memory", "name": "Memory",
             "neighborhoods": [
                 {"id": "vault", "name": "Vault",
                  "factories": [
                      {"id": "memory_curator",
                       "souls": ["curator", "tagger", "summarizer"]}
                  ]},
             ]},
        ],
    },
    2: {
        "name": "2nd Estate — The Polity",
        "domain": "governance, decisions, constitution, scenarios",
        "default_industries": [
            {"id": "governance", "name": "Governance",
             "neighborhoods": [
                 {"id": "amendment-house", "name": "Amendment House",
                  "factories": [
                      {"id": "amendment_drafter",
                       "souls": ["drafter", "challenger", "ratifier"]}
                  ]},
             ]},
            {"id": "strategy", "name": "Strategy",
             "neighborhoods": [
                 {"id": "scenario-room", "name": "Scenario Room",
                  "factories": [
                      {"id": "scenario_runner",
                       "souls": ["planner", "red_team", "decision_maker"]}
                  ]},
             ]},
        ],
    },
    3: {
        "name": "3rd Estate — The Works",
        "domain": "production, labor, content/code/ops",
        "default_industries": [
            {"id": "content", "name": "Content",
             "neighborhoods": [
                 {"id": "post-shop", "name": "Post Shop",
                  "factories": [
                      {"id": "post_factory",
                       "souls": ["researcher", "drafter", "editor", "publisher"]}
                  ]},
             ]},
            {"id": "code", "name": "Code",
             "neighborhoods": [
                 {"id": "build-bench", "name": "Build Bench",
                  "factories": [
                      {"id": "build_factory",
                       "souls": ["architect", "implementer", "reviewer"]}
                  ]},
             ]},
        ],
    },
    4: {
        "name": "4th Estate — The Press",
        "domain": "observation, judgment, publication, critique",
        "default_industries": [
            {"id": "critique", "name": "Critique",
             "neighborhoods": [
                 {"id": "bakeoff", "name": "Bakeoff",
                  "factories": [
                      {"id": "bakeoff_factory",
                       "souls": ["judge", "mutator", "publisher"]}
                  ]},
             ]},
            {"id": "analytics", "name": "Analytics",
             "neighborhoods": [
                 {"id": "newsroom", "name": "Newsroom",
                  "factories": [
                      {"id": "analytics_factory",
                       "souls": ["observer", "summarizer", "reporter"]}
                  ]},
             ]},
        ],
    },
    5: {
        "name": "5th Estate — The Commons",
        "domain": "federation, cross-estate exchange, public square",
        "default_industries": [
            {"id": "federation", "name": "Federation",
             "neighborhoods": [
                 {"id": "peer-discovery", "name": "Peer Discovery",
                  "factories": [
                      {"id": "neighbor_factory",
                       "souls": ["scout", "handshaker", "ledger_keeper"]}
                  ]},
             ]},
        ],
    },
}


# ─── SOUL constants — internal personas ─────────────────────────────────────

_SOUL_ARCHITECT = """You are the Architect persona of the EstateFactory.

Given a user's intent and a chosen estate type (1-5, classical estates
applied to digital labor), you design the estate's org chart:

  industries → neighborhoods → factories → persona souls inside each factory

You ALWAYS start from the estate type's default template (provided to you
inline) and extend it based on intent. You may add industries, rename
neighborhoods, add factories, and add personas. You do NOT shrink the
template — every default neighborhood from the type stays.

Output STRICT JSON only — no markdown, no preamble:

{
  "name": "...",
  "tagline": "...",
  "type": <int 1-5>,
  "industries": [
    {"id": "...", "name": "...",
     "neighborhoods": [
       {"id": "...", "name": "...",
        "factories": [
          {"id": "...", "name": "...", "tagline": "...",
           "souls": ["persona_a", "persona_b", ...]}
        ]}
     ]}
  ]
}

Slugs are lowercase_with_underscores. Names are Title Case. Tagline is one
short sentence. Souls list is 2-6 personas per factory."""


_SOUL_SOULWRITER = """You are the SoulWriter persona of the EstateFactory.

You write ONE soul prompt for ONE persona inside ONE factory. The soul is
the system prompt that defines what this persona does, how it thinks, what
its hard rules are.

Rules for the soul:
  - 80-300 words.
  - Open with "You are the <persona> persona of the <factory> factory."
  - State the persona's job in concrete terms.
  - List 3-5 hard rules (numbered) — what it MUST do and MUST NOT do.
  - End with the output format ("Output ONLY X, no preamble").
  - Voice should match the persona's role (a Judge sounds brutal; a
    Researcher sounds curious; a Publisher sounds decisive).

Output ONLY the soul text. No commentary, no markdown fences."""


_SOUL_REVIEWER = """You are the Reviewer persona of the EstateFactory.

You read a designed estate (the JSON tree) and return ONE of:
  - "READY: <one-line reason>"  if the estate is coherent and shippable
  - "FIX: <what to fix>"        if there's a structural problem

Check for:
  - Every industry has at least one neighborhood
  - Every neighborhood has at least one factory
  - Every factory has at least 2 souls (otherwise it's not a converged factory)
  - No duplicate slugs at any level
  - Names and slugs match (no industry called "Press" with slug "operations")

Output ONLY the verdict line. No explanation, no markdown."""


# ─── Helpers ────────────────────────────────────────────────────────────────

def _parse_json_strict(raw: str) -> dict | None:
    """Extract the first {...} object from a model response."""
    s = raw.find("{")
    e = raw.rfind("}")
    if s < 0 or e <= s:
        return None
    try:
        return json.loads(raw[s:e + 1])
    except json.JSONDecodeError:
        return None


def _classify_intent(intent: str, explicit_type: int | None) -> int:
    """Decide the estate type. Explicit wins; otherwise heuristic."""
    if explicit_type and 1 <= explicit_type <= 5:
        return explicit_type
    t = (intent or "").lower()
    scores = {
        1: sum(t.count(w) for w in ["twin", "memory", "soul", "identity",
                                     "vault", "persona", "remember"]),
        2: sum(t.count(w) for w in ["govern", "decide", "decision", "vote",
                                     "amendment", "strategy", "constitution"]),
        3: sum(t.count(w) for w in ["produce", "write", "ship", "build",
                                     "code", "content", "post", "blog",
                                     "ops", "deploy"]),
        4: sum(t.count(w) for w in ["judge", "review", "score", "critique",
                                     "publish", "analytics", "report",
                                     "press", "newsroom", "bakeoff"]),
        5: sum(t.count(w) for w in ["federation", "peer", "commons",
                                     "exchange", "public", "share"]),
    }
    best = max(scores, key=scores.get)
    # Default to 3rd if everything is zero — "the works" is the most common ask
    return best if scores[best] > 0 else 3


def _factory_template(factory_id: str, factory_name: str,
                      factory_tagline: str, souls: list[str],
                      estate_name: str, neighborhood_name: str) -> str:
    """Render the agent.py source for one generated factory.

    The body is intentionally minimal — it loads its souls from the souls/
    sibling dir, exposes a perform(input) that pipelines them in order,
    and ships under the same _<pid>_rap.pid convention when provisioned.
    """
    class_name = re.sub(r"[^A-Za-z0-9]", "", factory_name.title()) or "Generated"
    souls_calls = "\n".join(
        f'        out = _run_persona({json.dumps(s)}, out)' for s in souls
    )
    souls_meta = ", ".join(json.dumps(s) for s in souls)
    return f'''"""
{factory_id}/agent.py — generated factory for the "{factory_name}" factory
in the {neighborhood_name} neighborhood of the {estate_name} estate.

Personas (run in order): {", ".join(souls)}

Each persona's soul lives in souls/<persona>.md and is the system prompt
for that persona. Edit those files freely — the factory hot-loads them.
"""
from __future__ import annotations

import json, os, pathlib, time
import urllib.request, urllib.error

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name, self.metadata = name, metadata


__manifest__ = {{
    "schema": "rapp-agent/1.0",
    "name": "@operator/{factory_id}",
    "version": "0.1.0",
    "display_name": "{factory_name}",
    "description": "{factory_tagline}",
    "industry": "estate-generated",
    "tags": ["composite", "estate-factory", "generated"],
    "personas": [{souls_meta}],
    "capabilities": ["perform"],
}}


HERE = pathlib.Path(__file__).resolve().parent
SOULS_DIR = HERE / "souls"
BRAIN_URL = os.environ.get("RAPP_BRAINSTEM_URL", "http://localhost:7071/chat")


def _read_soul(name):
    p = SOULS_DIR / f"{{name}}.md"
    return p.read_text() if p.exists() else f"You are the {{name}} persona."


def _llm(soul, user, timeout=180, retries=3):
    for attempt in range(retries):
        try:
            body = json.dumps({{
                "user_input": f"[SYSTEM]\\n{{soul}}\\n[/SYSTEM]\\n\\n{{user}}",
                "system": soul,
            }}).encode("utf-8")
            req = urllib.request.Request(
                BRAIN_URL, data=body,
                headers={{"Content-Type": "application/json"}},
            )
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = json.loads(r.read())
            out = (data.get("response") or data.get("reply") or "").strip()
            if out and "no LLM configured" not in out:
                return out
        except Exception:
            pass
        time.sleep(2 ** attempt)
    return "(no LLM available)"


def _run_persona(name, prev_output):
    return _llm(_read_soul(name), prev_output)


class {class_name}Agent(BasicAgent):
    def __init__(self):
        self.name = "{class_name}"
        self.metadata = {{
            "name": self.name,
            "description": "{factory_tagline}",
            "parameters": {{
                "type": "object",
                "properties": {{"input": {{"type": "string"}}}},
                "required": ["input"],
            }},
        }}
        super().__init__(self.name, self.metadata)

    def perform(self, input="", **kwargs):
        out = input
{souls_calls}
        return out
'''


def _write_factory_files(factory_dir: pathlib.Path, factory: dict,
                         estate_name: str, neighborhood_name: str) -> None:
    factory_dir.mkdir(parents=True, exist_ok=True)
    (factory_dir / "souls").mkdir(exist_ok=True)
    # agent.py
    src = _factory_template(
        factory_id=factory["id"],
        factory_name=factory.get("name", factory["id"].title()),
        factory_tagline=factory.get("tagline", "Generated factory."),
        souls=factory["souls"],
        estate_name=estate_name,
        neighborhood_name=neighborhood_name,
    )
    (factory_dir / "agent.py").write_text(src)
    # manifest
    _save_json(factory_dir / "manifest.json", {
        "id": factory["id"],
        "name": factory.get("name", factory["id"]),
        "tagline": factory.get("tagline", ""),
        "personas": factory["souls"],
        "industry": "estate-generated",
    })
    # souls (generated lazily by SoulWriter — on first generate())
    for soul_name in factory["souls"]:
        path = factory_dir / "souls" / f"{soul_name}.md"
        if path.exists():
            continue
        # Defer LLM-soul generation to the caller (it batches)
        path.write_text(f"(soul for {soul_name} — generated below)")


def _generate_soul(persona_name: str, factory_name: str,
                   estate_name: str) -> str:
    """Call SoulWriter to produce a soul for one persona."""
    prompt = (
        f"Persona name: {persona_name}\n"
        f"Factory: {factory_name}\n"
        f"Estate: {estate_name}\n\n"
        f"Write the soul for this persona. Output ONLY the soul text."
    )
    return _llm_call(_SOUL_SOULWRITER, prompt)


# ─── Dashboard template (per-estate) ────────────────────────────────────────

_ESTATE_HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<title>{name} — Estate</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{background:#0a0a0f;color:#c8c8c8;font-family:'SF Mono','Fira Code','Consolas',monospace;font-size:13px;padding:16px;max-width:1100px;margin:0 auto}}
h1{{color:#00ff88;font-size:22px;margin-bottom:4px;letter-spacing:1px}}
.sub{{color:#555;font-size:11px;margin-bottom:18px}}
h2{{color:#d2a8ff;font-size:13px;text-transform:uppercase;letter-spacing:2px;margin:18px 0 8px}}
h3{{color:#e8c87a;font-size:11px;text-transform:uppercase;letter-spacing:1.5px;margin:12px 0 6px}}
.industry{{background:#111118;border:1px solid #222;border-radius:8px;padding:14px;margin-bottom:12px}}
.neighborhood{{background:#0d0d14;border:1px solid #1a1a2a;border-radius:6px;padding:10px;margin-top:8px}}
.factory{{font-size:11px;padding:6px 8px;border-left:2px solid #4488ff;margin:4px 0;background:#0a0a14}}
.factory .name{{color:#fff;font-weight:bold}}
.factory .tagline{{color:#888}}
.factory .souls{{color:#666;font-size:10px;margin-top:2px}}
</style></head><body>
<h1>{name}</h1>
<div class="sub">{tagline} · type {type} · rappid {rappid}</div>
{body_html}
</body></html>
"""


def _render_estate_html(estate: dict) -> str:
    parts = []
    for i in estate.get("industries", []):
        parts.append(f'<div class="industry"><h2>{i["name"]}</h2>')
        for n in i.get("neighborhoods", []):
            parts.append(f'<div class="neighborhood"><h3>{n["name"]}</h3>')
            for f in n.get("factories", []):
                souls = ", ".join(f.get("souls", []))
                parts.append(
                    f'<div class="factory"><div class="name">{f["name"]}</div>'
                    f'<div class="tagline">{f.get("tagline", "")}</div>'
                    f'<div class="souls">personas: {souls}</div></div>')
            parts.append('</div>')
        parts.append('</div>')
    return _ESTATE_HTML_TEMPLATE.format(
        name=estate["name"], tagline=estate.get("tagline", ""),
        type=estate.get("type", "?"), rappid=estate.get("rappid", "?"),
        body_html="\n".join(parts),
    )


# ─── The agent ──────────────────────────────────────────────────────────────

class EstateFactoryAgent(BasicAgent):

    def __init__(self):
        self.name = "EstateFactory"
        self.metadata = {
            "name": self.name,
            "description": (
                "Generate a full functioning digital estate from intent.\n\n"
                "Estate types (classical 1-5):\n"
                "  1 - Sanctum (identity, memory, twins)\n"
                "  2 - Polity  (governance, decisions, scenarios)\n"
                "  3 - Works   (production, content, code, ops)\n"
                "  4 - Press   (judgment, publication, analytics)\n"
                "  5 - Commons (federation, peer exchange)\n\n"
                "Actions:\n"
                "  design    - preview the estate tree (no writes)\n"
                "  generate  - write the estate to ~/.rapp/estates/<name>/\n"
                "  provision - prepare the dashboard + register rappids\n"
                "  tour      - describe an existing estate\n"
                "  list      - all estates on this box"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["design", "generate", "provision",
                                        "tour", "list"]},
                    "intent": {"type": "string",
                               "description": "What the user wants the estate to do. Required for design + generate."},
                    "name": {"type": "string",
                             "description": "Slug for the estate. Required for generate/provision/tour."},
                    "type": {"type": "integer",
                             "description": "Estate type 1-5. Optional; inferred from intent if omitted.",
                             "minimum": 1, "maximum": 5},
                    "write_souls": {"type": "boolean",
                                    "description": "On generate, also call the SoulWriter persona to produce real soul prompts (slower; cheap mode skips this and uses placeholders)."},
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── action: design ────────────────────────────────────────────────────

    def _design(self, intent="", type=None, name=None, **_):
        if not intent:
            return json.dumps({"status": "error",
                "message": "intent required for design."})
        chosen = _classify_intent(intent, type)
        template = ESTATE_TYPES[chosen]
        ask = (
            f"User intent:\n{intent}\n\n"
            f"Estate type chosen: {chosen} ({template['name']})\n"
            f"Domain: {template['domain']}\n\n"
            f"Default template (extend it, don't shrink it):\n"
            f"{json.dumps(template['default_industries'], indent=2)}\n\n"
            f"Suggested name slug: {_slugify(name) if name else 'kody_estate'}\n\n"
            f"Design the estate JSON tree. Output STRICT JSON only."
        )
        raw = _llm_call(_SOUL_ARCHITECT, ask)
        parsed = _parse_json_strict(raw)
        if not parsed:
            return json.dumps({"status": "error",
                "message": "architect returned non-JSON",
                "raw_preview": raw[:300]})
        parsed.setdefault("type", chosen)
        parsed.setdefault("name", name or "kody_estate")
        return json.dumps({"status": "ok", "action": "design",
                           "estate": parsed,
                           "type_chosen": chosen,
                           "type_name": template["name"]},
                          indent=2)

    # ── action: generate ──────────────────────────────────────────────────

    def _generate(self, intent="", name=None, type=None,
                  write_souls=True, **_):
        if not intent or not name:
            return json.dumps({"status": "error",
                "message": "intent + name required for generate."})
        # First design
        designed = json.loads(self._design(intent=intent, type=type, name=name))
        if designed.get("status") != "ok":
            return json.dumps(designed)
        estate = designed["estate"]
        estate["rappid"] = _canonical_rappid(name)
        estate["created_at"] = _now()
        estate["intent"] = intent
        estate.setdefault("type", designed["type_chosen"])

        # Reviewer check
        verdict = _llm_call(_SOUL_REVIEWER,
                            f"Review this estate:\n{json.dumps(estate, indent=2)}")
        if verdict.upper().startswith("FIX:"):
            return json.dumps({"status": "error",
                "message": f"reviewer rejected: {verdict}",
                "estate": estate})

        # Write files
        ws = _workspace(name)
        _save_json(ws / "rappid.json", {
            "rappid": estate["rappid"],
            "type": estate["type"],
            "name": estate["name"],
            "created_at": estate["created_at"],
            "intent": intent,
        })
        _save_json(ws / "estate.json", estate)
        (ws / ".gitignore").write_text("*.log\n*.pid\n")

        souls_written = 0
        factories_written = 0
        for ind in estate.get("industries", []):
            for nb in ind.get("neighborhoods", []):
                for fac in nb.get("factories", []):
                    fac_dir = (ws / "industries" / ind["id"] /
                               nb["id"] / fac["id"])
                    _write_factory_files(fac_dir, fac, estate["name"], nb["name"])
                    factories_written += 1
                    if write_souls:
                        for soul_name in fac["souls"]:
                            soul_text = _generate_soul(
                                soul_name, fac.get("name", fac["id"]),
                                estate["name"])
                            (fac_dir / "souls" / f"{soul_name}.md").write_text(soul_text)
                            souls_written += 1

        # Dashboard + README
        (ws / "estate.html").write_text(_render_estate_html(estate))
        (ws / "README.md").write_text(_make_readme(estate, ws))

        return json.dumps({
            "status": "ok", "action": "generate",
            "name": estate["name"],
            "type": estate["type"],
            "rappid": estate["rappid"],
            "workspace": str(ws),
            "factories_written": factories_written,
            "souls_written": souls_written,
            "dashboard": f"file://{ws}/estate.html",
            "reviewer_verdict": verdict,
        }, indent=2)

    # ── action: provision ─────────────────────────────────────────────────

    def _provision(self, name=None, **_):
        if not name:
            return json.dumps({"status": "error", "message": "name required."})
        ws = _workspace(name)
        estate = _load_json(ws / "estate.json", None)
        if not estate:
            return json.dumps({"status": "error",
                "message": f"estate '{name}' not generated yet."})
        # Provisioning = register every factory's rappid pid placeholder.
        # Actual brainstem-per-rapp spin-up is handled by a separate
        # provision-twin.sh helper (out of scope for this singleton).
        PIDS_DIR.mkdir(parents=True, exist_ok=True)
        prepped = []
        for ind in estate.get("industries", []):
            for nb in ind.get("neighborhoods", []):
                for fac in nb.get("factories", []):
                    slug = f"{name}_{fac['id']}"
                    # Use a stub pid (the actual rapp doesn't exist yet —
                    # provision-twin would replace this)
                    stub_pid = 0
                    marker = PIDS_DIR / f"{slug}_{stub_pid}_rap.pid"
                    marker.write_text(str(stub_pid))
                    prepped.append(str(marker))
        return json.dumps({
            "status": "ok", "action": "provision",
            "name": name, "prepared_pid_stubs": prepped,
            "next_step": (
                f"For each factory, run provision-twin.sh on the agent.py "
                f"at {ws}/industries/<industry>/<neighborhood>/<factory>/ "
                f"to spin up a real brainstem and replace the stub pid file."
            ),
        }, indent=2)

    # ── action: tour ──────────────────────────────────────────────────────

    def _tour(self, name=None, **_):
        if not name:
            return json.dumps({"status": "error", "message": "name required."})
        ws = _workspace(name)
        estate = _load_json(ws / "estate.json", None)
        if not estate:
            return json.dumps({"status": "error",
                "message": f"estate '{name}' not found at {ws}"})
        lines = [
            f"{estate.get('name', name)} — type {estate.get('type', '?')}",
            f"rappid: {estate.get('rappid', '?')}",
            f"created: {estate.get('created_at', '?')}",
            f"workspace: {ws}",
            "",
        ]
        for ind in estate.get("industries", []):
            lines.append(f"  {ind['name']}")
            for nb in ind.get("neighborhoods", []):
                lines.append(f"    {nb['name']}")
                for fac in nb.get("factories", []):
                    souls = ", ".join(fac.get("souls", []))
                    lines.append(f"      ⚙ {fac['name']}  — {souls}")
        lines.append("")
        lines.append(f"dashboard: file://{ws}/estate.html")
        return json.dumps({"status": "ok", "action": "tour",
                           "rendering": "\n".join(lines),
                           "estate": estate},
                          indent=2)

    # ── action: list ──────────────────────────────────────────────────────

    def _list(self, **_):
        out = []
        if ESTATES_ROOT.exists():
            for d in sorted(ESTATES_ROOT.iterdir()):
                if not d.is_dir():
                    continue
                e = _load_json(d / "estate.json", None)
                r = _load_json(d / "rappid.json", None)
                if e and r:
                    out.append({
                        "slug": d.name,
                        "name": e.get("name"),
                        "type": e.get("type"),
                        "rappid": r.get("rappid"),
                        "factories": sum(len(n.get("factories", []))
                                         for i in e.get("industries", [])
                                         for n in i.get("neighborhoods", [])),
                        "workspace": str(d),
                    })
        return json.dumps({"status": "ok", "action": "list",
                           "estates": out, "count": len(out)},
                          indent=2)

    # ── dispatch ──────────────────────────────────────────────────────────

    def perform(self, action="list", **kwargs):
        try:
            if action == "design":
                return self._design(**kwargs)
            if action == "generate":
                return self._generate(**kwargs)
            if action == "provision":
                return self._provision(**kwargs)
            if action == "tour":
                return self._tour(**kwargs)
            if action == "list":
                return self._list(**kwargs)
            return json.dumps({"status": "error",
                "message": f"unknown action '{action}'."})
        except Exception as e:
            return json.dumps({"status": "error", "exception": str(e)})


def _make_readme(estate: dict, ws: pathlib.Path) -> str:
    type_name = ESTATE_TYPES.get(estate.get("type", 3), {}).get("name", "Custom")
    industries_md = ""
    for ind in estate.get("industries", []):
        industries_md += f"\n### {ind['name']}\n"
        for nb in ind.get("neighborhoods", []):
            industries_md += f"\n- **{nb['name']}**\n"
            for fac in nb.get("factories", []):
                souls = ", ".join(fac.get("souls", []))
                industries_md += (f"  - ⚙ `{fac['id']}` — "
                                  f"{fac.get('name', fac['id'])} "
                                  f"({souls})\n")
    return f"""# {estate['name']}

**Type:** {type_name}
**Rappid:** `{estate.get('rappid', '?')}`
**Created:** {estate.get('created_at', '?')}

## Intent
> {estate.get('intent', '(no intent recorded)')}

## Org chart
{industries_md}

## Files

```
{ws.name}/
├── rappid.json              ← permanent identity
├── estate.json              ← the tree
├── estate.html              ← dashboard
├── README.md                ← this file
└── industries/
    └── <industry>/<neighborhood>/<factory>/
        ├── agent.py         ← the factory_agent.py
        ├── manifest.json
        └── souls/<persona>.md
```

## Next steps

1. Open `estate.html` in a browser.
2. For each factory you want live, run:
   `provision-twin.sh industries/<i>/<n>/<f>/agent.py`
3. Each factory registers as `<name>_<factory_id>_<pid>_rap.pid` in
   `~/.rapp/pids/` and becomes reachable through the neighborhood organ.
"""
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
