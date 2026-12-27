---
name: "rar-kody-w-estate-factory"
description: "Generate a full functioning digital estate from intent.\n\nEstate types (classical 1-5):\n  1 - Sanctum (identity, memory, twins)\n  2 - Polity  (governance, decisions, scenarios)\n  3 - Works   (production, content, code, ops)\n  4 - Press   (judgment, publication, analytics)\n  5 - Commons (federation, peer exchange)\n\nActions:\n  design    - preview the estate tree (no writes)\n  generate  - write the estate to ~/.rapp/estates/<name>/\n  provision - prepare the dashboard + register rappids\n  tour      - describe an existing estate\n  list      - all estates on this box"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/estate_factory", "rar_sha256": "45f0d7cf80cfb2deaf3ccaabf4f99a935225e87aa59e08eb934dd8c21f2e89ce", "source_kind": "rar-agent", "source_commit": "2b983dcf95c238400b6340c1de155548ed39df8e", "version": "0.1.3", "author": "kody-w", "tags": ["meta", "factory", "estate", "scaffolding", "rapplication", "singleton"]}
---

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

<!-- rci-capsule:v1:H4sIAAAAAAAC/6286a7jSJYm+CoX3j86chgZlLiIZHZVY7jvFPdFHY0C933fRBVqnn2oe90jIjMrsxqDIeB+RaPZOWZn+c53BFD//i1cl6Kfvv3lW90nx5/3bz9/S9I5nsphKfvuHObTLp3CJf0IP7K1ac7/uvj9qOzyj6TMyyVsPtJ5ec/Ipr79KLsl7ZZffu1+7div4eUY0vnjp7gJ57mMz+nXP6N/+suv3cfH9ePPH1Z4ylvbj5/K5FxXLsfPH23a9tP5d9nLbv7TeyJ0TtT75nz68fFT3m/p1J3L0p8/kjQu53M3888fc5x24VT2Xyvgc4XXT/X8ca4Ypj5ZP3f980fcf27w/SE5BfTD13zkrWFK58/51Zrk7eekYY2ac89fS8MubI6ljL9WoOcKum/bU/nHT1mavK30OW1I0+kjfcZF2OXpn96GID91z59nPq1b5uffj3P5MKVbme4fS5H+sOEypenHT13/sU/lkn5pyn+44FzyOfxXC/qP/wf8ZQqHAfwamcF/6cI2/Z/ge+l58u3TQF/ahnD6WpyEcxH14ZR8AB9Tmpfzcu75LaRM5ve6pV+nj4+vXX7FQ3RGQHce65z6dv2XrvfU5hz5MTVsfgTD/HHqXIpy/oj65xlU6TNshyadv/3lf/3vn7+V5+dvf/n3b58xcQbZV6RwYbycjifP8y7nkua03/lsOM4A7c77IZ2yfmrPoSTNPr7f/TSnTXa65tPC//rrt/dufv3288f/9X/Vezjl81egfV3LdPzh7n2V2feVH//6rx+/fvvyza/f/mbW+5rSZZ26j7e2X/7ta95Pv+n4p0J/eO+/Fvtj5v+h4N98+19L/m3q/6Hot/v/a6nvWf+HAr/c8l8JfM/6RwK/T6zmvvslWdth/unff/32Dpt1PgWfKtJp6s9N//z3On791p6JHeZvF3xkv35bu7rr9+7HBv/7v399+I///suv3/7jD2rPHE6H5YP9/POeGc4f6V/+P27r/fGHoPeTeZl+Sv/0H3/69h9nOnTn3RdAvbPhK4P+LftKh38L3/nwy3B8/LpClyvyOxyEH5yjKP8EkX/t/gjJH/fuTPypH/5cnkf5LvQTqIN+/T3L9yJcPo5zpEvT5OOnX7+JH3vYLZ/Z/x1y3jO+8OncQxKWzfERNX1+Tkl+7eaiHOaPoU/i8ASGr1Jy2uJP76ef2PNXyf6Xt/6zEvzyoZfxidY/9dPpl7ed5j/9EebsQGd/GOB6yl2KqV/z4gNdih/D6/y2wLnmu4d+Lzg/ICmbwvY958S5pjwPd2LnD4M1YdRPv3zWml8+mM/8nj/191P+cUL5tPzltGOyno4qT0mnyisBnSYq8xNHp6Lvk98Gv/x2zvoUB//y4X2ZKj3L1vGRlc1f4ffbyvN7J025pX/5jsG/vOPp5+9Tvm6+H+rvgmJe1uhtttO3JyT+eP6nsx72a/NLm3yOnv9OGeEPId/lFkvb/F4Jfv4wWZJR2XPNzx+/nFY5TdBP6echkDN4PiP3BPjj96Iy/+W34jH/qB6nlX4rSO978CsqPvUO0xmKX2aty7NUzHu5xMXfcYVfu3/9w/U9QE6ff/ezfS7/wRo+oeY/Jw5fFvhznabD6fNPz54B+AcZPwjF+/oHnOIkC2e5W9avwv4bw/j06/RXwn5wja9j/k43PuPqN9YBvkkHeHKOT6P+Hrqf2/nOPt5XH83ptH3nE/+AjZyJtZTj+hnt6F+L+kFLPgPmD8wknvp5/vP3wPvBUH6I/ZjH9aQHn84I4+LTFR9fyXy6qXhnepqFa3PmXnqW7x9k5ZdPjeEUF2eQx8uPUDvXNM2vXfo8j/2V9r+tisL5zL1PepCeSZtO/33+DlE/zhAmyTtNf8+3M3C7r9T9q4z7+RNT5uF0WHa8n36P/k/Pz59xReriZzh9RdFfQc9Pv5GGH3X/53c0fe7kX3+DPf8NXb9f/+0Hafsn4n6v+D//Lu6XX35537+p2Xn3Jttfgv/bF5L+E3F/qPP/yfq/uv7bCQcnVH2Uyz+R91Xcf/5c8M/FnfJ+lIV/Iu+rtv/94v9E2h/44dshn0kzhHH6h4z/ctTfUdq5WfMvSvvxR4z8B5q+x9EZi23YvQPLcURmQ36Dii85f4DXfy7nM3w/ifnvIfkF9n8Vjl9Dv8H/n/5KyyfY/lMtyXSmzJ+TNzP5DZS/RPwGzP/QtH9DDZIzdpv6e438kvH7zsF/+f75+GHQj49/+eNBfh8+H3xPqT+OffzGHv7JVv6uUJ1s/ash+P7kj/I+8xX8l+/Y8T//6qTf5b0L3HvaVwF9F7Wya8ouTX4gzh/lnV4vs9Pw/5lvv8uLwyGMyrMCvOHlpCvT8ue++/NvufbuP8oT7+f021+6s+/9+ds7Vf62VXl3JeFJKtJ3BXw3NOf6cztvme+7rxR5f0q79Wxc/td3pDmX/fDUW8IfdL5z81P1vHw7+6Q3Bp863347e6FPpviGk7fEv+7SvTcl+4Gnn8A1/02TmPS/fJjpuJbTabK3L743osBvQfPLt/9E4dep/1addWbjd4f+0PE30n8IBX87Hfg+23+q42vgb3X8gRG8vzH4nYH8j9Pz2Umr35p+p7fvjqNvy+UM/reSNnyW7dvm6Pm57L4+X39T/l6Tp9Nb+yf8/ttnBP79Ju7dbyc5i00z92fcnBj2PrZ1rvhkdr/Rq7eZv2p/evKik1R+xus50p5s9uOnuen3dPofJ5tMw+GjPZnAx1y/y+tnVrwr2em8kzk3JyAWfXOW7flPf7BX1PdNGnbf/uPc8/Td1O+Q+h5kv0dLH1VnIX4f7V1vv1rmfz9boCVMwiX8HqXvKV9HnMLpz3Pcrwt4/eVyqjvvv5L2fPZ/f30pBP51R/J90lyEEHo7ZyFodkmwOMMvcRZBSRpmcByHYZQhGUGEBIxCEJriWBiiRHrB04iAkSTBY+iaQSlOxO8cOC01xem/xSdxKd+KoYjA4STOCDSGYBy5XKIbjFzia5JeURRF8DSBiSTD/7C0PkHt+2m+dv+201mr30TqbagzG/PvqRPdkHOmgMwi+XXRIHACNxxFlhD1dwwoyQoQZ7Yx6hKsDHQNnWQ7FkqPLoNS39JOvFemmNNSKKokZajLWDQNenSad52OeMZRTC+FDXjYQD2pmxv4dBWKtfS6E2ybWWLPj77rYcQEQ0qFGBv4QjuAApGuAm9sUe9ZZb0Iq4qosQ4Kmd16GlSmZFfAvb8hM4LPvquJDx+ACC4tWrY38jLthkvnwFWp9Ci70BoIzQTL4x1SDanEK6t0NJeE0BQYVzuxX7hzKKUV+R7L2iTIeDLCIcQri0kh2X3ou6182S8UqrP9fkGQaWMZS0JUSl/o6DWRUvnk4Yh9UZes2+yUSoTytm9P40mhuOuH3AuIN0VNOtW5HEBE+D0e2oB6uYFEC7xibAu7rVgaJ1X4rCyre0BHQ/MAc0s3t40t6MsDqiUA6LO9J5VW39Zua3zSfiQMd+RT6a+6hnJQVhcjnxF3o5NQSM6eZKWhF3rirkJGEZ3vPjcKCczSIBa2puBbhz1fKSSS9Pa4qqC/Sv7xqmnmrpvrPdIrMFVTAsCIqgGh+M6owgWLYzPorhftdsOPzbRjDySKl9lOgT+MaugJDCjx7JWkKRR25BgB8QmtA5u4qi99vxRZijSQbO6beFBoTySzKQC54mhbWgE9PNAyzfX43XYItnLYWSFpmxGlflPH+W2656Q5yt745QvXpoG3ci6f9zsCVFcl2QcuWRfJkx4UL8X2Ea0P3i+nYJq23bQhEJyya4RnM5nMdO2Q9MPqpdeT4tQNxpm8WHYIUaVIzVvwBYNXTJxHpI4zsO30fUMwOtu50nZaBNzgvpPEYugMc+cugb+TS85qTzveXq6EFPXBgIFXHPS80SbfFYbca9oIGvnxBHU7NmXVUW0KHFWn7HbDhOBpiopDBEzgnN6T1BBLjtD2iH2BSUqMKJvnCIYNb74dSDc5TQ8Ntg2bFuR0eIQahuQls1c8f0WdjXAsWQnvBml10l2J8aQUmCq8Nuk9AbviYshbSgZ5jgMK93QNnIpb9vUMhqk40RCtrsYr0XKMS/W55J/StWAhJlBFkstN0+TJKXEeO3KhuPrCzyBj3cpGDbV632qyMGmR7v3wEbDkvfQzEPUNttnVwL1fXhUEkM3GYE/hrtKA/qJSkCaAeIbo45pLQWU0N+MWX824N0lFB4wmGI97hFNJakF+d4H2p1HZlJRLzLglkHmzn2JntkJ1bdzOaRiyubbzlYbk2kFXpBX5VGfAR7a9AFIpIEoh56l6qpkLkmzIW/eGNEugmdQaLJRaFWGHCqXsyZLokQ4dE0mcRCuADAkwvF7Alz3qZGMod122HKh1LyzU5XIhOLm8DhgWeksO0hqd32FOcVwqTUXasIiWouE90K9Ukl/HlwRSeTWX6y6jB76t/jYBgh74yZMTbd0By1p/175c7COtJMn8xuq6AN7pe8nAhhAIkCH5NMbw2Wq0xuNVamWA9hRYUmxhH7zPwa2iYkED0WRxuC0epzCydSc2SKh4hGafx1f/dLppAf2mwD4RplT8umm5ieNOT4lK88TJ1cvojjKVl7PrqvxkTJVbW3ohmOuQacjLXqxVObZd0cwiBciys/QDjp9kWq+AOvTuvse41NoS9wSDFqNFvgK1Gh+4C1XifIEnz1onnUNoU7kdKZ1XHmSatVblO93lrpCuvEeOxDberXW0ysSu4N0AfBG6TUaJzjEtw66oj+YLkmBJi27uwl4jRn65UEXcIFSqnYHMo0cGBRCFPhXCo4CWKwq83zNXqBkM3fZ0L8GbvyvEWMhmPRK+WXN0lXdC+doOqjBGTWTQnE9y0Xxp+uJtBbxrFJXjPeg8DD4tcm8YAnpvSNnqUpruWWnEBs9QZUkkrX68eHMsxEK2LuQ8j+CQLWkJ2rHAP6+HOgRsCRcVbxgiQ+76QMZbd9ZoeFIu+GXBYhX3HYahJVET/ej+gKiIRg1eePn9MqyN41YqtG9kPG35dInRTLbXdjahvqCdK4cZ4lYMrpleGSALV6ABhX1RrYy1YH0Fyhpv4GehU1JY25nWh5IgjVQPRUyr7cGMTFlq4R2UIn4jWi9HT0reNbexPUg5xyu4kY09UHmAKnQyXmBIDI/nHU4EMi4G7gQ8tTQfGnK7tS1sUK0yPewyVhSJQ3JAEIeiuKOkh0i0wZJ22KjEzunO46lUuCakr9As1SuXGgUo2dz8ujxA0u9FuJIubdxISKP3VaVpms4hglCDUu4+eb4dlBtcCqK+30tvvHpFFdwtD5735kaTh/jidW0dVSxDQo3ISInmykuOm6hjpwVYKiqMW8rBdFTLiPUsyBqzoTzVe4JHGR5L7vRiokiEjE+HRBkw1+qcnpRiluAbEtgcx0+Pl+i7qxCCD0NhpfwG9yIwtmbpADN/Ky73KxBRHYmxtcEFt27rX9z14uD5LJHYJXkQSxngLq3qJQS3jTE59KO+WlyxbPdq0wI9S2mOsy3CpSg5zkE4LroaNahFd+gpIRSz9myuOso0LZm4XMNLJ9rizc/08gotcJrWihfU0X1pqMemuM0UyTbZAYQOY6ByAuwIHO5eZEF5Ca8YAdwIkrsIVtfL2ABiVPCckqd9q2rntaTOCLMOVJlaLPGaPDmYxPoHs9749AGgHD2Dd5TVivBhyDcvygfYnu2FtqkNUvzn/Wi1+qgD5qLv6xLVpLkxrR9cKAY85LXKrzwtDaUBUEdb8bd2n/P7dGkOnqXqe2dUGJZLKnh1e1Zg1CFn7jIlbTjmVA5PAOUTDPEVW3ID0xGjLbFX5Du2t7WHKkBKYwl3c6i1Z5bie1YC8NYUBsbM4PyiDCvGqO3ag09lQRExQqmKme6VPS5aSEZxcLI2JPdhaiUZecpMHy0tZvSbY+2IW8yIuF7tOBWd+LHEaD6By11w8wJR62rYFR3SvflFA2/cIlPvsT2eg67r0bLmUnnsGv0ipHDXjfCkJT2WbjYSbvAT3fThNc5xY9y0ar/LF4929kusUnwUaAIlPdsSQFKwdaU2K/PBUhDkZimOvT5f2w2GwCu6gitYrKleyzyPS6BDp+qkQ1209LqcETd+eAXHtvmuU2ux7K7TybFnAU9jhSSQJpZH+lVtqK2zr+kxo/O+bhY1vHA2I8nL5c5ePFHG8AkiFWbVFKAdIxkr5OuJ8wqTsK9k4i/Zyt19y6EP1jVtulBpFoqNAoKqh1OSxrISVDWZkEa8Si+/3VuNVnofLU5qgwi9+NK0JdQjb0KWIxWEK4bdhMMs1kPcn/rtwhwrVEdwiRGtH1YEe3cyg2cPWepVBCLsBx++VsuUqSu0BtEY2KK8bfQLUCiEmhz2ZcHJfshZTiWqvMXu3E2Pp7GW956/4GeUvtCiyo3LQPVsWW3K+ORxxzRrno9EC/YcnmHTuUNIKdc03pJJsbqh7qhkWAWjCHonpN0FeAlcidSZcCJMXvApEVM3D8R6PiFvos511eAjWY6a8uVM/eVSrERnYzA1SEINtJKSDKlOaic8XAmDeoZPJaiUluNOTJXuj0M7wfbZCfm97VDWmYfxhuTDjcUCMXgICqQGmypNL35IABaIhhrCJTeJkQhaUeYK2BfG5hGylMZWv0qbZvAOU9/wtpmVQW2wa7OeztxZ6ZAc9JbYSZaNs24NJc7d2chnTKblj8heqxClgCW/YyQZyIx2h9AIFfCzL3NLY0AIm+LmHkjM6AEJIa2RDzC4B1YjiqPRzGxl9TAPq7140kWp5q1HAbH2ygYL50PZHiibH4v3bgMVt6ADuzieaFradYMn2AskZn1HQBYzBFeypjs55EE37Nk2m1y5bShO5rrbFJEa2HkFJsR9gnlZYgKMk3hDgIUHHkjl2fepm67h7TMm0d69EVMp6ndRw0Xllbh6X3ARQUuxbx/BFsoQzQ0bR1nPXq4f4IFf9sfJ7DsrDgavU3rjKrkmLQA8zj4LWD0GkjHtlUebUgRP5J9RNWN9vetuYiNCylW2p+kWZDvPrPORBwnk244wMnsByUpjXKIikKHIgg4rS1GOa9FGv9gvxe7VVyeASpLwzmCT4haS1u1yH9mhFG47YSTK7ekKUDR213MLmAEri5gFsxtx8OyhlzB0h/yR4QF5dj+c3lYij4/4AnNGDcYDPihaFcole5V0y773WS5SZxDeH6PuU/Re8zhY45sUWXujHP2eKwk90sZts8r2hDCfje1AVERG18UOUh4oRV4Hf7CWUEjA0b0MULsBG6nVVeOFhGU/6+kRwbLVCHJmSVlDE8NN317EiCIAR5m6DHakr/IQHTe0w22oxwbHcnsND58VU+gY1PgO5C9ZlOKLb3neRm1WgrG2k+2otwOmhgAPKF7LBwhu+hPJGBLQmQqbt+clzYSCSPQKItGxakrzmjwR1Uiy5Erd8QUQMiF79glpClJ/bGoyKg+Fh3BgZXo4FXQMAXNRWNzF66iL8pj1bd9BDCPRGzMF+2vzo8Px8yvgY2WbNuQC1WeLWZrD/SpNz6JShmnvubspFrl8es22BDgg9wGkJHko9ldHndxN8Jqt9YmHZzvKVHTY8mJeU79TjBDCCUqcdTzbs5c8hwClqTNpgLYcO0YqmhwbOqJ/o9nyrFdehUCVOiz3sQqHWRTnG0C/erJTisWxX1ZL0GlGyC6nXn2hu5kZ4QhRTydi+rzlNJ82BDRWi+uriaVgbiGsuO4/AeOYoOBBXLrZc6pk7BEP9Sm4P1wnp4ruIgZ7DKz4bIE4zqdUzYqLpOhYeKgdrFWPe3usrDCWgMYVuiwUnB3tlarWDFfdVzXtXX+oxhRAEQquHhx0XxQvNOy8IR2f1wyqTNwLwiJeNSwpvcV0WrXo9SHY3FrvQ6TNDx9aLsHklISV9e9GpvZtbaHKLrw52ck2tLMo5IGLkvNIqHdIqR5++VoRSL6YRlC7KXhra0bmqauY3tFn7NW6XqdULwRP5aK/hOQw0pmKwftB2FmzgvoygzpHcyGKyROnU3JuSZicFQDNGsXLAgbCGGQM3OzLoZZcc4TRi0qaR9+Wwwldu8sAvnU2zDUtJb1oHU+CQlP8tt47sQjPHm2JiKYBE3jDhDNAcG8ac6wRH2RF98EJ1Gu4NLqzDA3ckguXAqMrkXRQ+U90vg787Wa6u6e4Cop0I6fTm+bSDdlIjE2zyCUQ+s6RRUf1FDwrHl0N+PbIaojnPTlkW7TX6Cmd3bCqsetgR838Q6pFRWEUUmL7odCi5jTA2c/0jj3l407WJqpTGsRGhgQ4JcDK2aWvI8fTp3wSbuIxH8ItecIKwcrhU4q52ufkcJygm1wa9n5nfR9HyPnAYVotyNHa9ihI3UbvrvGFvQCK8dimk6plMAU1PkzC9oMCETKDzZBjd7g0V43qxOOkaYU9bRAzD8H2eJGOSxPEWr32hzcketLOKFWoq1W8mNTMroxwx3Rxx+IaAUqlfm2vNIU7mCHdqu59P+jiKHfQnMHkxUe6BUhcvLzwqrbFVvKg5qOGEAWbcSc+kMoy1kC1RQmrDQk9zQH4lepAdM2C8IwNhbsSqIZ0hUfSaFby2i12gXnseP4wxAvcBghlwEKU8T3d6qYyXw0no3ZzVaateEGrFDEqdR/OtsYpXUEPqK2WCMgcUWt4pC9VBv1eqHqpuifrvYc7yofYAco7QqeBFYF365YJNywObS7PYpRAlv3a4tOVLJvs5OxjRwBBDUtkeZ+u2BmhppiXBJbneHE71VQLrihY9QQzTkKuTxmxR5M5sQahUjnoL0/n1U8wzly7xjpeY1A0iWcPpebi+G25dPf1mPVbivFTk1Bwh3VGdjY9l6a4El6VAqfLscntSh0KJf5lnl1DcEOf++m1Vy89dztKX08wFYLVzFDPa2JcANNXCjVPDXfD4CHLMy/o7B3OVyK/IihUL9jrWPAeVY0Q7rplawftZuagVJwN1i14HUQFg7V0vWyWmvSyi/iCZYBsCL40MG0o2xs8lKUrBclFe+KcHjoLYkELcL44JmafLVHx/hof0NmkBYJ16MSK9yjv5JRpvxkNiK8E2DymUlNDrABAYMOWW8xONsM/FXKdOITub2ch2lAZFVhgTIzkPiLeVXlwu3V0SqdcXt0cDh10lmfZqrZEOwG48TjMCsd8mpnBNWJhNB1DJA3Ad6lHQa1wS5H+1R4PRc5VdEBIrrd1ylsfp2cU4eSZGSFciDqo+GYyG5dW8rxl4wbEFm18xOm0P1oYONuFEUtqpcuMx6PL5LVki+eONmg1TenjRl8s4dr2roNdiuZxsx8vuApwx7ZZRHkGGVMT3L2G6Jskj3fQmGtTRtdaXHZqz/1j7zY+W7Uw1IXjdgCGoh6LXi0X8pqqBkfv5UmPQjnIIkkKI8TJhVAnWSU7e8yZufT85MQ9be9cm9mie5Nfr2oFTVl3Ecoh1qKonMI2evJ1lOt+3celBdeVvfhTuqTrmAQ+0lxCp5ALoJJphWCkmsFGEbwQJtEcbImszipZ1hCf9feinUSkZT0eT4uDCdNQZF7kEHVO+KDZXvCqtuTuKY+G54mR8U4ewUUcIEmvXlWVF+5M40l7PCEY8o4jPWltcEdQh9wzEI/J85BKPhomGXMZW2tIbWCsP9xXZd93rjMNVUAsFhS2qlJ3l8TLGnAWtRicgcgni7voTe1c+Fxj1TzmCvgo3Eej0AvJS9qjTlTkWGpLyG0/lvxIC2TjrKxqrF68wFIttBpUH26X81icowt+xuEruCDpdYmfQSMQzpLcB7gBhICS7b7YxN3uHnSKoF3eqUVtucSVFIWX83rRzvNs5FeVnaGZetoqijFbvMVZMgCRAxFcqc0Ssl6us1WX5DXCzsSVZTxnOQq+8kYqcMw9zuuFQ+VVK4c1m7mFhwaKRECdWU1QEMhxibQuA0k8iIy0J/NqN+ihgp1mp7uKq7rUzvoeUkrVuh0uSxcthhgdswKYAImJj+GWKCG1IzOxZc697t4RpMx0YfHZygQ1A6DjnSXxUByd3Q41jDtDsZhng10tcqn17Lmb55a3p2ESL+GyZmGh2E9W1OXiLPB5bPnQeNcwp6WDRXzJe4J6on4RHCBY6GOuwNyUaHmPpCzgAIaqhdkTAjW85ZWYFjtjDTbwtOTmbgWEiu5wBOKiI+VcULHSVopsZodJ4MQzpYZzFzvBsLKn4xXYCzfOPJHQHi7CraSv/UOu1RSXK/BJC1ftMkcM1ShPvkAkYPRtOTwKJ0Ud3m/L29mEQ3c8GPzdddBobujbakonRS1ScOirG00R26pkec7FJWV6Bc+lbDGqtAFhjGqqpkkeUaQNtOiXZWsaXF+C1+yEnJnhsc2Xprv8wF4NWRvDanABOxVEwWpAgz95OtCyQBWlzHsQqw5nfX4hxnnDr/6JBTcrnpWeZfzbnZ87rPHStl56II8r3zSMeCOvFkS+6MfdUY7U62nXFwuMKPRg4J6qeO9xX641cUCeJj9KGBqQNK5NnjNcxGOMJf2KPu7jJecskNOGG5PXeVoqlmVmFOX6Z6kXVOWigtZW4mn5gF972dS+hxqglY8U6s5o3F1rFWa1DTBXvxAtlUUO8dFrsAAJ3l2fySbTzEdx56xEynSXNWIrn2lmNuMSvY0DA4gQ5eKYfcgJp8bVY2konTo7EuR+VkjHbSuSV2OOA/L5iC9rm+vKvbag6vWcmtS6IxgAq6QV31WBa+pjBIzWRR5j91r1g6Vzh3vGW02G9+ue1aCLhz151ANsNxYpUsKN2sPQsLDbEZ1Nez4+1atpFf6M1nf0pRGItfVB/ny0HXULhteNW+1rqr2SRyqy5KGL5SiTG04TnHTyoFYcQX7gFoaK7Z6hAYjK78/EGjzaU6d9VtJIWkV7EM8w8EZ9b+2ukBlHoJ5VJ96ooRGGmlJ7xIqMG7/fdM6TSlkZ+inFhvUROzkTPFxehRtcE25rWJ1RhKRV106qX9bDLN2fecWSHRO9dDh8LNEUsO987R0OQ++GcCygBgX09DTlkb6Z64aSPWR04KWW6s02Wo4xzdzT52RTX4eDMG4e9dbDq+Gq362WjMH9hnUBCXGqbJV6YxeO+ajkCoImCi0G+yWZekJxwgVCLiMTKKiSHNGrr5/EhcrBewtPSj8NeCNKhHocXieVw0VNgip2UlNAKiN6ijuv8JiTRLJMQJ1X2E5zJYy5U/NgvIxvNl2zzkul6h4sLHPKUoPS9yApwsuC4Nebd+QkRAr3MqWvQR07I+fRzOuiSZtzjBclXS/5VGd1PnMqHzryYyP5Ir8ey0N9OuKmqP4MroKSpswSpC1LPsFAG9VHfOVTpWGuupMV0giqEml44V5BK4xvx573YnRHLpcb37VYhJZn5AV+b1kz6V6uDywsjIkFTDTbHeqUw9jVQy6DBMG61mEnkFgUUb5si2tkEcStF881NyOhotQKkgoJr+krD2zJEeQLORAW6jAOBC1TYJzVKD5bFwJqF0UTrn1HmGFbFw8vGeemc4pjH82pH6DVN+smf6DT1ZKS23I9YYmOotfTXHgKNjMlkyC8lzxcOQQYiHPtcnFGzfAtiy0su7BigAq21+I9LYUKdV3xc88acqqXYD1pBHGazbtzO6jVbAU6WVGT3uGwW2d6ca7Zqmg6cJ/9AwUBq1090KKEIwpXA7JbuUZR6aQy7qEtmhvnzToii4EjkfXggbHc+oenrGFxO/uvpIRaILbGRVyqQM6y+31sn94zbnfipXRg46aXYfZv8rYL+BBQCkOTiL4xCKIfnecbMkdC8b3APGZIs5x7SOvcQksRs4obNorf9f0Clpl7Ru1TFDHy+aCPOgf4g88s9qlNa2hrnsG+OHy8om10trcTsobo9LhfANkwfY6qNGx4mO3FLot0NSvtGfb7Y8DPthx7Lh5NQKV/L+yFNixPvgCt4TLdId2Mp+NoT0NDslGWHA08HmNhByMPjsl4Yx6usWcXCjsZwLPP6WQYj6MboP06v6zytMbpLXW+FcVLWoy5qWLTeRhn85mn/SS03uq1kJj7zqvzzIIbzoIUTmHoMclwwtvRQ+rDNMvMc5y5c11QuBZbnyeEH1Mik0fu8yR3rNbi20sWV8b2PZV+BXLAjXLSkv6Z4XkPjOpAuQkpAXM4D8VVuWhCW/NYd025nOELI0NvLn1r+fvlSbf5erkN0AERWjzeHs87ZRZrLmfwjqSOC29cjlHBi63cQTHOFF28sffZ3fP9h+66qYwfdhqGiaaT16PyS7zxsqAjJlgbIsBdUFJjgzQ5+0L4Dq3eeH1kacjkwEXEMyh7STx3U8oxiuSqzXImtQX19XQ0IUo04eHw6CN8kmQYEk8deKEuKSl7+WIc0fOFWLKP+IgZerzg3aFW+1C2sxUzCKynvSJxOT7a1cqijc1vF3ISNWBCyQiXMbzfhxDkH4bR3EUnanjmYY79XUgDCBNlS6uSNRfZA9kthE7jtqjhaDY7vSXKTUYcO7VvFoCUBfDSk8mXlm4+o8U1jl7GQrm5yq+yvTysOHa5JxpOrWPwAR+ORMPbgayFTKwM1m1JeZ4Gpct+z8W+doHjqXCdf9wgOVG60YpVJLBR0YMS5rBLJmrc1s670ISCR9+e+DJrDQBS1nx9NNUx1QnAc+BjNaEZnujWvWdQUVehoj8crvWv10zhH633XMtBWFlF9wg0O6zwqCRYDACAOumfbUpeS1PoHsYoRljt+Swa9YYzEyWVq6w05iugsh4lbVorPgYk24BxukyGAsNPOXzW1m5TFsCFdLxKlHncUJ/Drl6Dm4/UbgCxUUdF53wAiW0Os1XciiYxygXqIHKIwJ/664iup8xRmryNhbYI9ixscJTd1h8eg9aRD7MzfGxncfVm5ewcDAHL4CdBQgilnZRVZVK1TGp4LH3dx8x0aNorWMGIL6Lk9ZKZOrxw8B3wKBGoUnmDbRvhI0CV5emEzySPQgqcuWdZZg2Xr7wI9trCgeiGt2JcwIKVvSig2kA4yEWVvmIHQ5taBmx15eeZCXLeA1i0WsnpGFMK9ZVbiFrebu6jo0pweBTYSs36DXzAAn4jbvdq0xF1U8FkJM4aP0ML+ICSW0udJAk5qT8vBxDs1itqHdBypDaK41qsrNiaq7OkbqWX4ZJONsQsW7aSo3cEfz5LsyiuEp3q3XV8tWNHtlF3970QW/sVHjEsY8Rh2t2TnKwUhLblM3Gz1z2Np+s9NV6oSZYQVJivfDYxktpf4LO86iGhUslwdM+CxjTVePlTZcm4o8EzB76u+M5b9D1nOmanVD3pEhhNtBXpJkpcL6D2yhbLdP31ddzHzFWed3NJX4sezlEY+1nsR/EFZrTXKu312tQ49tI9gW6RZp6tpTFgUmRFt6eYDFUKbiyK7vVEq24e5sxh68wrbX3HbOSgKK6L03Fuy4JeY7V+4JzSc58QRcGpjuFpyhKjgxHE0r4eQAg1aKRCAvwI8AcAefozpw5lbjXhyCVky/VsS0mFepICt9DYEiWOPZyEBwY7RcEbcEgBfHDQYG5A0pAucDsvbCYaD1O8W7NKnh2+0yl5nl9chGFo58i5bIGhQU0YVjl6TFWD1zpipU/NKWn2sbpK6jDcTXBJqWJ6DBlLbRQQiAYWdB4QWEvssEanwdGzjeeUg6qzsMLJJiuGGte18sgje6PblhkMbuM1ey53FSyKy07B6MyMO98BTK7Wli89YY+R9wWf5efem9g8u9wW9rBfWK1/X0ouSYt+uGJF7BfqFnospFEW5UY8TtnPErxME89HOy+6WNtV9wCAoNtQ0EwBqXC0uO4wr+F1ruCRUJwKgydZf8AxdRXFfVgJSJ+PMeoo1mE8GYsYhGQvQAmnQszhnlBu2O5VXHl5pXWjanipr16pLZ18KbvIGu2R5xSwhWnxbj+9A4Om0sFixaH8Tfegu6NdKoPzGzOFjPzGgl5A+hf9UChVwc1ALk93F22WsSUcpskE2pk3wSE8i3OgDQOohIDwYOIISy5C7ANjPyHErCVn7VOnWjp4lezHmxKh67VlFIFiCCQl4WyjBJZFD2Fj7gDs0vzQqHjbkzhlMeNzKyHvMTKHWd4kNVkN/QKcje2yT/IcUnSQluUG03X9INgrzLFz9gTKMJhuxDGTx+BDK2WpqzBud0mp/RGn2upmoq9OuwacegbSKoLwi0onn34OJOLAEyh7EXiIvL95FFxhljoDfW/HTR9v6XPzh4y5AHdJyFvTxiBvq9Yt1m9YNNaY4hBR6jp3QLvZXf4qr63Pj6uy7LCCn/8wOFO0u+DOvg+BekLcY809wKYBlTRIwgbQe73jGF2/FuTJiFrJUC4ni4+PnYQ9e7WwghgunTcPfSM7/hSFj6ArLce+VwQdLkzZaaaTFtOkO2aD46+60OWH6CDbdfGp6wkdrIr39aZnjFBTcQeX0sumfHWy08SYyXt2jyEkLiuZLtUHpNKbBVojqHvXkGMzwRWv8jY9TEFMgfWoi2ZIEJ7vLvl8cma0ohP24op1mMsgdwZ3x4k0zTh4r2eWwCP3TJVT1c9e6NxNkrFz9xuVBvvFgVYH7IeRsFY4NqIKYusHmulBPMH2AjYcGzx8RBFu9Ho/iTQ0K3bzVHQXvWT4+kTyRC2Ap6f6gKUmoC4U+407u9ZWqTyHj29bu2oGftZY424GQxHtTyp83K1xjSZ9kCexreX2ICmy9x8QpyEjOcyPwa+nzL842tWw7Sz3bT7WJWw50WC4CFIvLYFw1W8PIwmxW9IfD8Jzg6VwCpJjqAWpGWA2hXUYOh4qkiq5N+DDNeltDJBgXT1tjYygXWINiAZrlUuFxbm8BHlIvtanLU03hLmy9Zvnc6Dd+3rCFKDLaDI+OnpfcR1NIMY5tolvyZNvbyIfjWSWOXMkcg0WKJCqejs0yainorMD3bcinlrtMnHBtbS454SeVKTget/eoj28bICkBdeq6WXB2w/8RWIRflUBA9RVa2cV7XlVPe66eWxpwO4WEIgP+u5ZH59+xHneENrA0J3JDeVqD62R1eov3XJf+Bn8IfCIuOKasc0ApQsYy1T50Nkgs9uBCK5P3dFSJrNz5rldai6UHznpCm7nu77G5CfpeWzXbLMnQ0Jit/CoPnd3+HpnWJXZ6jrbwyEQ6pwAe+k+gybC4kE1aLf8xeblAxU1zECsxu4HXpLTDaenRn6QdY9a7dnWjDGZoYLYw6zvcIYs5cdVzZR59s8Snm9RLbO3FvJf67Uo1sltPdnFr3KkPt3ubKddz4+zrYEHNY8i5qSPFxVC+CvU+W19epl6WZVCVTfHS2Kx7W6gNKWpVcGFn/CXFvbTzr/lJ8Htexfy0tsOx6XvzZtg7Frrsjxs3XKvAEK6x0aM1uK8v3eJdVFTRyXheyBqaYvXLwWcg4ue8D65szMhmNQFKZuOfSz8KHut/izcmJw7oLHMmgDAo+H7ywwuD3aD6krKxYAIzBp8NJG4o9RYsuXi33ii7uJNN3W3nG4edCmfvjiJ3DIHiTZuZ8Pcdtjd7KQFI6HFi/TXpR1doLOlTSm2Rn+iD1vwnkKv4KueO7pvI9x+qFhKqwp/RLUNYX48EWR8n8Dyks4hbS5AXZQvpO7D4RUqWXEPagCGGSFRxSe00aJx3Cinrnm6FnjiTk7ZXWd5gscOq9XOPqIhB3+4T17SFopfNEZOPvHbw+tLRH89osr1eanGcC/Pk3aM8i7fNZ4HY7e5jnZ9De3mCt7yqC7cI2J4F3Ui388JqaWLzmi8o9eCDg+vQtsGmmmYE460cuudLCkLtZIulvLRdA/WwIA4lg7iOYJ3qYizVztfAGzflFuyE4qok6HJTkKXNWHvHs0yC6jmjYUsp+GUBvhTKLAwaqWrdnXydiECl6U5+Tytyi+ziN5r5p42We8QjddeqvR6tbnFGXQR069pBLfu1E0tNoS+hPmDIw/GjZ7BEwny+KahHZ49QGzU0tdV729S73tMVzUPdDf6k8fgXAqvxBBymrfeu2XtHZXyheaI1ylqtsh/SXfv+uTnwGMeTsddMcyL2+zOKcgzv1uGjznIsPmBd5zMDfEInUAnTX2K95OJIO4E3ql7ckFQTb+j1j2hrhyszgl5ny4MczZg/BUtXFkg7kdOlwsKruubhzwq62FaZRV2hfrwx9d2wRcHBJuRT+yLT5jL0a5JGu9AyeTpq/EsHuSnc0e5+ugluRRMouRW/+Gu1NIlGSjncQ54mnx/nDy0tjEryuhVeWILRyDGk+ORvPAt5h5ASUyOWFEg/bjCKA9G7CNyZdyLM7Jg2ltYpgG4SRhrQpoKXoJchqRACZ9m4gKD1RAT86DpJY+o6TVFhHu3B5k5g54UdkxYoht7by/YozlbqxxPrceNTe3OFPVLKouWl3pTXSnkEQK6Hl5ASCKMcOMqfm3TWVTkE/OHCRd9KiG8zd0F8WUY4wQWqWG9CKLTwTK2zjJIR9L7q9dVeF3qjQg4glAHuRLPtHKXMLJTisZyS64dQMoM+Ca5fY0gIGgWC6HyF2QfXUk0qtB/YrHGsKOfiyfzDQxQQPzdXMoYj59DxQfROlpPEXsAK+T55BO7ubul6FlRBE/8IRzF9RhVvjLhq7+56HLS4cA/wBPkK/hes6azilI2KbeVEecJkMpxV8n5Tt6JfT8myAkrv3H8Ng9RNeWhYHjSIEiAuHidn8e87a9bJbsXujf7dFi0CApQBWX9l4GyXUygK+1Uk9ex9+craCUWxqowHx99BOe42GsE8WqPXrISH3X657NRHPfmwNcXcmZxKlKZJuzJKnNtSUIpAJUi5STkmqjsfKI4iZl92UCKHyPSxeLhEQgpix09LnOFe/pKpdSBJC2DZDzpbllXVcxz5ghT5UC6S8/EsRrR90QQdXz2pKz8td/7HJ0sbhJCZ6/byj+JMFXeLMON1rWE66fCYRmnD+b6QgmIQJAkXsRMBnxcSZmEVQEAm9zGUl9+rVdX99LwpXdmjuzPTGqwzfW2hPR+h8Qw2kukvjFyhgiwi0aRzwG3l5EnlmB7V4/wlSkgt9VNg4oxKKDUtGfs2OV+BRiHTLzXkxqY2yHkdq+0QpLrjs6FV9otrPGVkBKngSxEXyg7JkXItRlgj1otVG6MQt+hVzMooQfy/NX1ycexJXojYBhWnLR8JEiLZil0Stc6hPkJcgcdy+fn2TQEpWfYY9A/3NHk5HmohGJOcPN4mOldHM8yxNhVG013B98MJD4qct68znuN4vAUeA1EOeaK4DLVu89M9gEid7X0fsl9Xpvhsdjxs6FB4VmetrDh/KHO2+QRq7eZOOFjfvkgAJ+AGV5Oz1Mecc933o8q1Yi8FoVgkwybW31CvUcCXheaB+TleIY0FwgMYn1NZY1B9fxm81gOMjj+HHWcuV8y2ksM0nrC+XVeAsqAOwnYr7en+sDL4HIHHm7VKsh5r/EvNyEYwlaFyXMoEHxBjAnzywsFwWWnO0SbR9fbiHjNQBR00j4g3IsdKSCIK7fCfLQoW8be8VL1PnRL4/rALvtOS9g1ixzcPYYIhmpxvwM5PW+yihsSbam7k4DljvECu0Krj7+sR6FcrjJgPC+JDOGa4PD+yZp7ooRj2WNxF9VGfwQF72JhSy3oosLxNDfDIsa4uAtqCwO3Psq4yGEB9MTN+m0V8aEwwMFk1AMe9u0qi4UY6TeUr+vZJGNTR8qTH0DZ2Qt4wSWOW5lxZ+cuAyv7cpH9JPEPuFl3F4PPzEkUY1wCdrxItw5vKJ5kn8gNDglxHVJWNQMmlbhnggv+6wnPQr33MJJPGMjsQfNszBNVSPLbz9/eryl/f2X4H/yey/vdxf/fXqH8etux39LPH7F4vxc6pWHyl09df/lHG/jfP3+b4vJU//Xm5/sd+++vUH699/n9pyL+/Pt7n/MxL2n7b58/Z/FcfrwavYT5+4edPt8xfR/9t+lf69/r4jDL+ub9sw6fb4++f4Dl64cs3g/P0SZdvl5i3dJp/nox9fLL9Rf423/8v30SZsijTAAA -->
