---
name: "rar-rapp-learn-new"
description: "Creates new single-file RAPP agents by adapting a real published agent from the public microsoft/aibast-agents-library (sha256-verified, MIT-attributed, mutated not regenerated); or, with source='chat', saves an agent the chat model wrote only after its own test call passes; built-in scratch templates remain as an explicit fallback."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/learn_new", "rar_sha256": "dc62184c0c378247bfa524e2a3ba48841d2c5941ca82d6971ce5322dc946fbe9", "source_kind": "rar-agent", "source_commit": "f4cb77c8f5035ba93e4e4ef206623401bfa9ad54", "version": "3.5.0", "author": "RAPP", "tags": ["meta", "generator", "scaffolding", "learn", "swarm", "templates", "aibast"]}
---

LearnNewAgent - Meta-agent that creates new agents and swarms from natural language.

Describe what you want the agent to do and LearnNewAgent adapts a real,
published agent into it — agents building agents from proven parts rather
than from a blank page. Generated agents follow the Single File Agent
pattern: one file containing documentation, metadata contract, and
deterministic code.

v3 — TEMPLATE-FIRST. The default path no longer invents an agent from
built-in strings. It:

  1. discovers published agents from the PUBLIC, MIT-licensed
     microsoft/aibast-agents-library registry (cached outside this repo),
  2. selects the best match for your description (and tells you why),
  3. fetches the chosen file and VERIFIES its sha256 against the registry —
     on mismatch it REFUSES; it never repairs and never falls back to the
     unverified bytes,
  4. mutates the verified template in memory (rename, remanifest, retarget)
     while preserving its structure, its MIT attribution, and a machine-
     readable provenance record.

v3.2 — CHAT-WRITTEN (source='chat'). The model already in the conversation
writes the whole agent file (`code`) plus one test call (`test_args`) and the
text its correct answer contains (`expect`). The file is written only if it
parses, defines exactly one BasicAgent class whose name matches, takes a free
file name, and the test call, run in a separate process, returns that text.
Otherwise nothing is written and the reason goes back to the model to fix.
Without source='chat', nothing about the other paths changes.

v3.3 — NO SILENT SKELETONS. When no published template can be used (no
confident match, offline, fetch failed, no hash), create/preview no longer
write a placeholder agent that only echoes its query. They write nothing and
answer status "needs_code" with the reason and how to write the agent with
source='chat'. An explicit source='scratch' and swarms are unchanged;
RAPP_LEARN_SCRATCH_FALLBACK=1 restores the old fallback.

v3.4.1 — 3.4.0 briefly added action='workflow'; it now lives in its own agent,
@kody-w/workflow_builder (stacks/claude-workflows). This version behaves exactly
like 3.3.0.

Scratch generation from the built-in string templates is still available,
but it is now an explicit choice (source='scratch') and the honest fallback
when the network is unavailable or nothing matches well. Every response
says which path produced the output via the "generator" field.

No template source is ever written into this repository: templates are
fetched at runtime, mutated in memory, and written to the caller's output
directory. The registry cache lives outside the repo (see
RAPP_LEARN_CACHE_DIR, default ~/.rapp-learn-new).

Actions:
  create    — Adapt a published template into a new agent (default)
  templates — Search/list the published templates available to adapt
  swarm     — Generate a multi-agent pipeline + orchestrator
  list      — List generated agents in agents/
  delete    — Remove a generated agent
  preview   — Show what would be generated without writing
  submit    — Prepare a RAR-compatible submission

Env:
  RAPP_LEARN_CACHE_DIR  — where the registry cache lives (default ~/.rapp-learn-new)
  RAPP_LEARN_OFFLINE=1  — never touch the network (cache-only / scratch)
  RAPP_LEARN_NO_LLM=1   — never shell out to `copilot` for naming/body generation
  RAPP_LEARN_SCRATCH_FALLBACK=1 — when no template can be used, write a scratch agent (the pre-3.3 fallback)
  RAPP_LEARN_REGISTRY_URL      — another template library in the same registry.json shape
  RAPP_LEARN_TEMPLATE_BASE     — the base its "_file" paths resolve against (file:// works)
  RAPP_LEARN_TEMPLATE_REPO / _REPO_URL / _BRANCH / _LICENSE — how adapted files name that source

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Action to perform.",
      "enum": [
        "create",
        "templates",
        "swarm",
        "list",
        "delete",
        "preview",
        "submit",
        "find",
        "bring",
        "keep",
        "drop",
        "kept"
      ],
      "type": "string"
    },
    "agents_in_swarm": {
      "description": "For swarm: comma-separated sub-agent roles (e.g. 'researcher,writer,editor').",
      "type": "string"
    },
    "category": {
      "description": "Agent category for the registry.",
      "enum": [
        "general",
        "productivity",
        "sales",
        "support",
        "data",
        "automation",
        "integrations",
        "devtools",
        "pipeline"
      ],
      "type": "string"
    },
    "code": {
      "description": "For source='chat': the complete Python file. Follow this shape exactly:\ntry:\n    from agents.basic_agent import BasicAgent\nexcept ImportError:\n    from basic_agent import BasicAgent\nimport json  # and any other standard-library modules the logic needs\n\nclass {Name}Agent(BasicAgent):\n    def __init__(self):\n        self.name = \"{Name}\"\n        self.metadata = {\n            \"name\": self.name,\n            \"description\": \"{when to use it and what it returns}\",\n            \"parameters\": {\n                \"type\": \"object\",\n                \"properties\": {\n                    \"{param}\": {\"type\": \"{number|string|integer|boolean|array}\", \"description\": \"{what it is}\"}\n                },\n                \"required\": [\"{param}\"]\n            }\n        }\n        super().__init__(name=self.name, metadata=self.metadata)\n\n    def perform(self, **kwargs):\n        {param} = kwargs.get(\"{param}\")\n        # the real logic, every step written out; no placeholders, no TODO\n        return \"{a plain sentence with the result}\"   # a STRING, not a dict",
      "type": "string"
    },
    "description": {
      "description": "Natural language description of what the new agent should do.",
      "type": "string"
    },
    "expect": {
      "description": "For source='chat': text the correct answer to test_args must contain, worked out by you beforehand (e.g. \"36\").",
      "type": "string"
    },
    "folder": {
      "description": "For keep only, optional: one plain word naming a set, so the agent is kept under agents/<folder>/ in the person's repo.",
      "type": "string"
    },
    "id": {
      "description": "For bring, keep and drop: the catalog id exactly as find or bring printed it (e.g. kody-w__keeper_agent).",
      "type": "string"
    },
    "name": {
      "description": "Name for the new agent (optional, will be generated from description).",
      "type": "string"
    },
    "namespace": {
      "description": "RAR namespace for submission (e.g. @myname). Defaults to @rapp.",
      "type": "string"
    },
    "output_dir": {
      "description": "Directory to write the generated agent into. Defaults to this brainstem's agents/ directory.",
      "type": "string"
    },
    "query": {
      "description": "Natural language query that may contain the agent description.",
      "type": "string"
    },
    "refresh": {
      "description": "Force a refetch of the published template registry, ignoring the cache TTL.",
      "type": "boolean"
    },
    "requires_env": {
      "description": "Comma-separated env vars the agent needs (e.g. 'API_KEY,WEBHOOK_URL').",
      "type": "string"
    },
    "source": {
      "description": "Where the new agent comes from. 'template' (default) adapts a verified published agent; 'scratch' uses the built-in string templates. Scratch is also the automatic fallback when offline or when nothing matches well. 'chat': you write the whole file in 'code' and give 'test_args' and 'expect'; it is saved only if the test passes.",
      "enum": [
        "template",
        "scratch",
        "chat"
      ],
      "type": "string"
    },
    "template": {
      "description": "Explicit published template to adapt (e.g. 'account-intelligence' or '@aibast-agents-library/account-intelligence'). Overrides automatic selection. Use action='templates' to see what exists.",
      "type": "string"
    },
    "test_args": {
      "description": "For source='chat': one realistic call to the new agent, the arguments perform() gets (e.g. {\"total\": 120, \"tip_percent\": 20, \"people\": 4}).",
      "type": "object"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `learn_new_agent.py` and embedded as the fenced Python below (sha256 dc62184c0c378247…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `learn_new_agent.py` first:

```bash
python3 learn_new_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 learn_new_agent.py   # or on stdin
python3 learn_new_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/learn_new_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/learn_new_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/learn_new/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
LearnNewAgent - Meta-agent that creates new agents and swarms from natural language.

Describe what you want the agent to do and LearnNewAgent adapts a real,
published agent into it — agents building agents from proven parts rather
than from a blank page. Generated agents follow the Single File Agent
pattern: one file containing documentation, metadata contract, and
deterministic code.

v3 — TEMPLATE-FIRST. The default path no longer invents an agent from
built-in strings. It:

  1. discovers published agents from the PUBLIC, MIT-licensed
     microsoft/aibast-agents-library registry (cached outside this repo),
  2. selects the best match for your description (and tells you why),
  3. fetches the chosen file and VERIFIES its sha256 against the registry —
     on mismatch it REFUSES; it never repairs and never falls back to the
     unverified bytes,
  4. mutates the verified template in memory (rename, remanifest, retarget)
     while preserving its structure, its MIT attribution, and a machine-
     readable provenance record.

v3.2 — CHAT-WRITTEN (source='chat'). The model already in the conversation
writes the whole agent file (`code`) plus one test call (`test_args`) and the
text its correct answer contains (`expect`). The file is written only if it
parses, defines exactly one BasicAgent class whose name matches, takes a free
file name, and the test call, run in a separate process, returns that text.
Otherwise nothing is written and the reason goes back to the model to fix.
Without source='chat', nothing about the other paths changes.

v3.3 — NO SILENT SKELETONS. When no published template can be used (no
confident match, offline, fetch failed, no hash), create/preview no longer
write a placeholder agent that only echoes its query. They write nothing and
answer status "needs_code" with the reason and how to write the agent with
source='chat'. An explicit source='scratch' and swarms are unchanged;
RAPP_LEARN_SCRATCH_FALLBACK=1 restores the old fallback.

v3.4.1 — 3.4.0 briefly added action='workflow'; it now lives in its own agent,
@kody-w/workflow_builder (stacks/claude-workflows). This version behaves exactly
like 3.3.0.

Scratch generation from the built-in string templates is still available,
but it is now an explicit choice (source='scratch') and the honest fallback
when the network is unavailable or nothing matches well. Every response
says which path produced the output via the "generator" field.

No template source is ever written into this repository: templates are
fetched at runtime, mutated in memory, and written to the caller's output
directory. The registry cache lives outside the repo (see
RAPP_LEARN_CACHE_DIR, default ~/.rapp-learn-new).

Actions:
  create    — Adapt a published template into a new agent (default)
  templates — Search/list the published templates available to adapt
  swarm     — Generate a multi-agent pipeline + orchestrator
  list      — List generated agents in agents/
  delete    — Remove a generated agent
  preview   — Show what would be generated without writing
  submit    — Prepare a RAR-compatible submission

Env:
  RAPP_LEARN_CACHE_DIR  — where the registry cache lives (default ~/.rapp-learn-new)
  RAPP_LEARN_OFFLINE=1  — never touch the network (cache-only / scratch)
  RAPP_LEARN_NO_LLM=1   — never shell out to `copilot` for naming/body generation
  RAPP_LEARN_SCRATCH_FALLBACK=1 — when no template can be used, write a scratch agent (the pre-3.3 fallback)
  RAPP_LEARN_REGISTRY_URL      — another template library in the same registry.json shape
  RAPP_LEARN_TEMPLATE_BASE     — the base its "_file" paths resolve against (file:// works)
  RAPP_LEARN_TEMPLATE_REPO / _REPO_URL / _BRANCH / _LICENSE — how adapted files name that source
"""

import ast
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
from pathlib import Path
from datetime import datetime, timezone

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/learn_new",
    "version": "3.5.0",
    "display_name": "LearnNew",
    "description": "Creates new single-file RAPP agents by adapting a real published agent from the public microsoft/aibast-agents-library (sha256-verified, MIT-attributed, mutated not regenerated); or, with source='chat', saves an agent the chat model wrote only after its own test call passes; built-in scratch templates remain as an explicit fallback.",
    "author": "RAPP",
    "tags": ["meta", "generator", "scaffolding", "learn", "swarm", "templates", "aibast"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "create", "description": "An agent that researches an enterprise account before a sales call"}},
}


# ── source='chat': the shape the chat model writes, and the test runner ──
CHAT_TEMPLATE = '''try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent
import json  # and any other standard-library modules the logic needs

class {Name}Agent(BasicAgent):
    def __init__(self):
        self.name = "{Name}"
        self.metadata = {
            "name": self.name,
            "description": "{when to use it and what it returns}",
            "parameters": {
                "type": "object",
                "properties": {
                    "{param}": {"type": "{number|string|integer|boolean|array}", "description": "{what it is}"}
                },
                "required": ["{param}"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        {param} = kwargs.get("{param}")
        # the real logic, every step written out; no placeholders, no TODO
        return "{a plain sentence with the result}"   # a STRING, not a dict'''

CHAT_RUNNER = r'''
import importlib.util, json, sys
sys.path[:0] = [sys.argv[1], sys.argv[2]]
spec = importlib.util.spec_from_file_location("candidate", sys.argv[3])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent
classes = [c for c in vars(mod).values()
           if isinstance(c, type) and issubclass(c, BasicAgent) and c is not BasicAgent]
if len(classes) != 1:
    raise SystemExit("the file must define exactly one BasicAgent class, it defines %d" % len(classes))
agent = classes[0]()
out = agent.perform(**json.loads(sys.argv[4]))
print(json.dumps({"name": agent.name, "result": out if isinstance(out, str) else json.dumps(out)}))
'''


# ── Published template source ────────────────────────────────────────────
# PUBLIC + MIT licensed. Fetched at runtime; never vendored into this repo.
# Another library in the same registry.json shape can be the template source instead
# (RAPP_LEARN_REGISTRY_URL; file:// works for a local library). Unset, nothing changes.
TEMPLATE_REPO = os.environ.get("RAPP_LEARN_TEMPLATE_REPO") or "microsoft/aibast-agents-library"
TEMPLATE_BRANCH = os.environ.get("RAPP_LEARN_TEMPLATE_BRANCH") or "main"
TEMPLATE_RAW_BASE = os.environ.get("RAPP_LEARN_TEMPLATE_BASE") or \
    "https://raw.githubusercontent.com/%s/%s/" % (TEMPLATE_REPO, TEMPLATE_BRANCH)
TEMPLATE_REGISTRY_URL = os.environ.get("RAPP_LEARN_REGISTRY_URL") or TEMPLATE_RAW_BASE + "registry.json"
TEMPLATE_REPO_URL = os.environ.get("RAPP_LEARN_TEMPLATE_REPO_URL") or "https://github.com/%s" % TEMPLATE_REPO
TEMPLATE_LICENSE = os.environ.get("RAPP_LEARN_TEMPLATE_LICENSE") or \
    "MIT License, Copyright (c) Microsoft (see %s/blob/%s/LICENSE)" % (TEMPLATE_REPO_URL, TEMPLATE_BRANCH)
DEFAULT_REGISTRY_URL = "https://raw.githubusercontent.com/microsoft/aibast-agents-library/main/registry.json"

# A cached registry older than this is refetched; if the refetch fails the
# cache is still usable but is reported as STALE, never as current.
REGISTRY_TTL_SECONDS = 24 * 60 * 60
NETWORK_TIMEOUT = 20

# Minimum weighted match score before a template is considered a real match.
# Below this we say "no confident match" instead of forcing a bad one.
MIN_MATCH_SCORE = 6.0

_STOPWORDS = {
    'a', 'an', 'the', 'and', 'or', 'of', 'for', 'to', 'in', 'on', 'with', 'that',
    'this', 'from', 'agent', 'agents', 'create', 'creates', 'make', 'makes', 'want',
    'wants', 'should', 'would', 'could', 'learn', 'teach', 'build', 'builds', 'about',
    'which', 'their', 'your', 'they', 'it', 'is', 'are', 'be', 'can', 'need', 'needs',
    'me', 'my', 'i', 'new', 'thing', 'something', 'help', 'helps', 'using', 'use',
}


# ── The public catalog (RAR): find an agent that already exists, bring it, keep it ──
# A minimal Brainstem starts with almost nothing loaded. Before writing a new agent, look for one
# that is already published: fetched by id, fingerprint checked, tried in its own process, then loaded.

_CAT_SHELF = os.environ.get("BRAINSTEM_SHELF", "https://raw.githubusercontent.com/kody-w/RAR/main/api/v1/")
_CAT_AGENTS = os.path.dirname(os.path.abspath(__file__))
_CAT_KERNEL_FILES = {"basic_agent.py", "context_memory_agent.py", "manage_memory_agent.py", "hacker_news_agent.py", "learn_new_agent.py"}
_CAT_NAME = re.compile(r"^[a-z][a-z0-9_]{1,40}$")
_CAT_ID = re.compile(r"^[A-Za-z0-9_.-]{1,120}$")


def _cat_get(path, limit=2_000_000):
    with urllib.request.urlopen(_CAT_SHELF + path, timeout=30) as r:
        return r.read(limit + 1)


def _cat_repo():
    """The person's repo checkout (where memory lives), or None when memory is not synced to a repo."""
    try:
        import local_storage
        d = local_storage._DATA_DIR
        return d if os.path.isdir(os.path.join(d, ".git")) else None
    except Exception:
        return None


def _cat_list_path(folder):
    return os.path.join(folder, "agents", "shelf.json")


def _cat_read_list(folder):
    try:
        return json.load(open(_cat_list_path(folder)))
    except Exception:
        return {"schema": "shelf-kept/1", "agents": {}}


def _cat_brought():
    try:
        return json.load(open(os.path.join(_CAT_AGENTS, ".brought.json")))
    except Exception:
        return {}


def _cat_works(path, name):
    """Try the file in a process of its own before it is loaded: it must load and hold an agent,
    and if it carries its own tests (--self-test) they must pass. A fingerprint proves it is the
    right file; this proves it runs here."""
    import subprocess, sys
    root = os.path.dirname(_CAT_AGENTS)
    code = ("import sys,importlib.util;sys.path.insert(0,%r);"
            "import importlib.machinery as im;s=importlib.util.spec_from_file_location('candidate',%r,loader=im.SourceFileLoader('candidate',%r));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);"
            "from agents.basic_agent import BasicAgent;"
            "c=[v for v in vars(m).values() if isinstance(v,type) and issubclass(v,BasicAgent) and v is not BasicAgent];"
            "assert c,'no agent class in the file';a=c[0]();assert a.name and a.metadata.get('description'),'agent has no name or description'"
            % (root, path, path))
    try:
        r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=60, cwd=root)
        if r.returncode != 0:
            return False, (r.stderr.strip().splitlines() or ["it did not load"])[-1][:200]
        if b"--self-test" in open(path, "rb").read():
            run = ("import sys,runpy;sys.path.insert(0,%r);sys.argv=[%r,'--self-test'];runpy.run_path(%r,run_name='__main__')" % (root, path, path))
            r = subprocess.run([sys.executable, "-c", run], capture_output=True, text=True, timeout=300, cwd=root)
            if r.returncode != 0:
                return False, "its own tests failed: " + ((r.stdout + r.stderr).strip().splitlines() or ["no output"])[-1][:160]
    except subprocess.TimeoutExpired:
        return False, "it took too long to load or test"
    return True, ""


def _cat_look(words):
    index = json.loads(_cat_get("index.json", 8_000_000)).get("agents") or []
    want = [w for w in re.findall(r"[a-z0-9]+", (words or "").lower()) if len(w) > 2]
    if not want:
        return {"ok": False, "summary": "Say in a few words what the job is."}
    scored = []
    for a in index:
        hay = " ".join(str(a.get(k) or "") for k in ("id", "name", "category")).lower().replace("_", " ")
        n = sum(1 for w in want if w in hay)
        if n:
            scored.append((n, a))
    scored.sort(key=lambda x: -x[0])
    found = []
    for _, a in scored[:5]:
        try:
            d = json.loads(_cat_get("agent/%s.json" % a["id"]))
        except Exception:
            d = {}
        found.append({"id": a["id"], "name": a.get("name"), "does": (d.get("description") or "")[:240],
                      "needs": d.get("requires_env") or []})
    if not found:
        return {"ok": True, "found": [], "summary": "Nothing on the shelf matches those words. Try other words."}
    return {"ok": True, "found": found,
            "summary": "%d on the shelf. To use one, call LearnNew with action=bring and its id." % len(found)}


def _cat_bring(ident):
    if not _CAT_ID.match(ident or ""):
        return {"ok": False, "summary": "Give the id exactly as action=look printed it."}
    d = json.loads(_cat_get("agent/%s.json" % ident))
    want = d.get("sha256")
    name = os.path.basename(str(d.get("py_url") or ""))
    if not want or not name.endswith("_agent.py") or not re.match(r"^[A-Za-z0-9_]+\.py$", name):
        return {"ok": False, "summary": "The shelf entry for %s has no fingerprint or no agent file. Not brought." % ident}
    if name in _CAT_KERNEL_FILES:
        return {"ok": False, "summary": "%s is one of this brainstem's own files. Not replaced." % name}
    body = _cat_get("agent/%s.py" % ident)
    got = hashlib.sha256(body).hexdigest()
    if got != want:
        return {"ok": False, "summary": "Fingerprint does not match (shelf says %s, file is %s). Not brought." % (want[:12], got[:12])}
    tmp = os.path.join(_CAT_AGENTS, "." + name + ".tmp")
    open(tmp, "wb").write(body)
    ok, why = _cat_works(tmp, name)
    if not ok:
        os.remove(tmp)
        return {"ok": False, "summary": "%s is the right file but it does not work here, so it was not brought: %s" % (name, why)}
    os.replace(tmp, os.path.join(_CAT_AGENTS, name))
    b = _cat_brought()
    b[ident] = {"file": name, "sha256": got, "rappid": d.get("rappid"), "version": d.get("version"), "name": d.get("name")}
    json.dump(b, open(os.path.join(_CAT_AGENTS, ".brought.json"), "w"), indent=1)
    m = re.search(rb"self\.name\s*=\s*['\"]([^'\"]+)['\"]", body)
    call = m.group(1).decode() if m else d.get("name")
    return {"ok": True, "id": ident, "file": name, "sha256": got, "call_it": call, "needs": d.get("requires_env") or [],
            "summary": "Brought %s, fingerprint checked. It is ready on the next call as %s. It is on this device only: "
                       "call LearnNew with action=keep and this id to keep it in the person's repo." % (name, call)}


def _cat_keep(ident, folder_name=None):
    e = _cat_brought().get(ident)
    if not e and _CAT_NAME.match(str(ident or "").replace("_agent", "")):
        # an agent this Brainstem created itself (action=create): its id is its file name without _agent.py
        mine = str(ident).replace("_agent", "") + "_agent.py"
        if mine not in _CAT_KERNEL_FILES and os.path.isfile(os.path.join(_CAT_AGENTS, mine)):
            e = {"file": mine, "sha256": hashlib.sha256(open(os.path.join(_CAT_AGENTS, mine), "rb").read()).hexdigest(), "from": "created here"}
    if not e or not os.path.isfile(os.path.join(_CAT_AGENTS, e["file"])):
        return {"ok": False, "summary": "Bring it first: call LearnNew with action=bring and the id. For an agent created here, the id is its name."}
    folder = _cat_repo()
    if not folder:
        return {"ok": False, "summary": "This brainstem has no repo for memory, so there is nowhere to keep it. "
                                        "It stays on this device. Hatch with a private repo to keep agents."}
    sub = ["agents"]
    if folder_name:
        if not re.match(r"^[A-Za-z0-9][A-Za-z0-9_.-]{0,63}$", str(folder_name)):
            return {"ok": False, "summary": "The folder is one plain word (letters, digits, dash, underscore), for example work."}
        sub.append(str(folder_name))
    os.makedirs(os.path.join(folder, *sub), exist_ok=True)
    body = open(os.path.join(_CAT_AGENTS, e["file"]), "rb").read()
    if hashlib.sha256(body).hexdigest() != e["sha256"]:
        return {"ok": False, "summary": "The file changed since it was brought. Bring it again, then keep it."}
    open(os.path.join(folder, *sub, e["file"]), "wb").write(body)
    k = _cat_read_list(folder)
    e = dict(e, folder=folder_name or "")
    k["agents"][ident] = e
    json.dump(k, open(_cat_list_path(folder), "w"), indent=1, sort_keys=True)
    return {"ok": True, "id": ident, "file": e["file"], "kept": len(k["agents"]),
            "summary": "Kept %s in the person's repo. Every later hatch from that repo brings it back. %d kept in all."
                       % (e["file"], len(k["agents"]))}


def _cat_drop(ident):
    folder = _cat_repo()
    k = _cat_read_list(folder) if folder else {"agents": {}}
    b = _cat_brought()
    e = k["agents"].get(ident) or b.get(ident)
    if not e:
        return {"ok": False, "summary": "Nothing with that id was brought or kept."}
    for p in [os.path.join(_CAT_AGENTS, e["file"])] + ([os.path.join(folder, "agents", e.get("folder") or "", e["file"])] if folder else []):
        if os.path.isfile(p):
            os.remove(p)
    if folder and ident in k["agents"]:
        del k["agents"][ident]
        json.dump(k, open(_cat_list_path(folder), "w"), indent=1, sort_keys=True)
    b.pop(ident, None)
    json.dump(b, open(os.path.join(_CAT_AGENTS, ".brought.json"), "w"), indent=1)
    return {"ok": True, "id": ident, "summary": "Dropped %s from this brainstem and from the person's repo." % e["file"]}


def _cat_kept():
    folder = _cat_repo()
    k = _cat_read_list(folder) if folder else {"agents": {}}
    rows = [{"id": i, "file": e.get("file"), "name": e.get("name")} for i, e in sorted(k["agents"].items())]
    return {"ok": True, "kept": rows, "summary": "%d kept in the person's repo." % len(rows)}


class LearnNewAgent(BasicAgent):

    AGENT_TEMPLATE = '''""\"
{description}

Auto-generated by LearnNewAgent on {date}.
Drop this file into any RAPP brainstem's agents/ directory and it works.
Compatible with the RAR registry at https://github.com/kody-w/RAR
""\"

import json
{extra_imports}
try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


__manifest__ = {{
    "schema": "rapp-agent/1.0",
    "name": "@{namespace}/{snake_name}",
    "version": "1.0.0",
    "display_name": "{agent_name}",
    "description": "{agent_description}",
    "author": "{author}",
    "tags": {tags_json},
    "category": "{category}",
    "quality_tier": "community",
    "requires_env": {env_json},
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {{"args": {example_args_json}}},
    "estimated_rpp": {estimated_rpp},
    "rpp_basis": "{rpp_basis}",
}}


class {class_name}(BasicAgent):
    def __init__(self):
        self.name = '{agent_name}'
        self.metadata = {{
            "name": self.name,
            "description": __manifest__["description"],
            "estimated_rpp": __manifest__.get("estimated_rpp"),
            "parameters": {{
                "type": "object",
                "properties": {{
                    "query": {{
                        "type": "string",
                        "description": "The user\'s request or input."
                    }}{extra_params}
                }},
                "required": []
            }}
        }}
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        """Execute the agent\'s task."""
        query = kwargs.get('query', '')

{perform_body}


if __name__ == "__main__":
    a = {class_name}()
    print(a.perform(query="test"))
'''

    SWARM_SUB_TEMPLATE = '''""\"
{description}

Part of the {swarm_name} swarm pipeline. Handles the {role} stage.
Auto-generated by LearnNewAgent on {date}.
""\"

import json
{extra_imports}
try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


__manifest__ = {{
    "schema": "rapp-agent/1.0",
    "name": "@{namespace}/{snake_name}",
    "version": "1.0.0",
    "display_name": "{agent_name}",
    "description": "{agent_description}",
    "author": "{author}",
    "tags": {tags_json},
    "category": "{category}",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {{"args": {{"task": "example {role} task"}}}},
}}


class {class_name}(BasicAgent):
    def __init__(self):
        self.name = '{agent_name}'
        self.metadata = {{
            "name": self.name,
            "description": __manifest__["description"],
            "estimated_rpp": __manifest__.get("estimated_rpp"),
            "parameters": {{
                "type": "object",
                "properties": {{
                    "task": {{
                        "type": "string",
                        "description": "What to {role}"
                    }}
                }},
                "required": ["task"]
            }}
        }}
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        task = kwargs.get('task', '')

{perform_body}


if __name__ == "__main__":
    a = {class_name}()
    print(a.perform(task="test"))
'''

    SWARM_ORCH_TEMPLATE = '''""\"
{description}

Orchestrates the {swarm_name} swarm by coordinating sub-agents:
{sub_agent_list}

Auto-generated by LearnNewAgent on {date}.
Drop this file into any RAPP brainstem's agents/ directory and it works.
Use SwarmFactory to converge the sub-agents into a single shareable singleton.
""\"

import json
import os

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent

{sub_agent_imports}


__manifest__ = {{
    "schema": "rapp-agent/1.0",
    "name": "@{namespace}/{snake_name}",
    "version": "1.0.0",
    "display_name": "{swarm_name}",
    "description": "{agent_description}",
    "author": "{author}",
    "tags": {tags_json},
    "category": "{category}",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {{"args": {{"task": "Run the {swarm_name} pipeline"}}}},
}}


class {class_name}(BasicAgent):
    def __init__(self):
        self.name = '{swarm_name}'
        self.metadata = {{
            "name": self.name,
            "description": __manifest__["description"],
            "estimated_rpp": __manifest__.get("estimated_rpp"),
            "parameters": {{
                "type": "object",
                "properties": {{
                    "task": {{
                        "type": "string",
                        "description": "What you want the swarm to do"
                    }},
                    "sub_agent": {{
                        "type": "string",
                        "description": "Optional: run a specific sub-agent by name instead of the full pipeline"
                    }}
                }},
                "required": ["task"]
            }}
        }}
        super().__init__(name=self.name, metadata=self.metadata)
        self._agents = {{}}

    def _get_agent(self, name):
        if name not in self._agents:
            agents = {{{agent_map}}}
            cls = agents.get(name)
            if cls:
                self._agents[name] = cls()
        return self._agents.get(name)

    def perform(self, **kwargs):
        task = kwargs.get('task', '')
        sub_agent = kwargs.get('sub_agent', '')

        if sub_agent:
            agent = self._get_agent(sub_agent)
            if not agent:
                available = {agent_names_json}
                return json.dumps({{"status": "error",
                    "message": f"Unknown sub-agent '{{sub_agent}}'. Available: {{available}}"}})
            return agent.perform(task=task, **kwargs)

        results = {{}}
        pipeline = {pipeline_json}
        slush = {{}}
        for step_name in pipeline:
            agent = self._get_agent(step_name)
            if agent:
                agent_kwargs = {{"task": task}}
                if hasattr(agent, 'context'):
                    agent.context = type('Ctx', (), {{'slush': slush}})()
                r = agent.perform(**agent_kwargs)
                results[step_name] = r
                try:
                    parsed = json.loads(r)
                    if 'data_slush' in parsed:
                        slush.update(parsed['data_slush'])
                except (json.JSONDecodeError, TypeError):
                    pass

        return json.dumps({{
            "status": "ok",
            "swarm": "{swarm_name}",
            "pipeline_steps": len(pipeline),
            "results": results,
        }})


if __name__ == "__main__":
    a = {class_name}()
    print(a.perform(task="test"))
'''

    def __init__(self):
        self.name = 'LearnNew'
        self.metadata = {
            "name": self.name,
            "description": (
                "Creates new RAPP agents or swarms from natural-language descriptions. "
                "By default it ADAPTS a real published agent from the public "
                "microsoft/aibast-agents-library (sha256-verified) instead of generating "
                "code from scratch. Actions: 'create' adapts a template into a single agent, "
                "'templates' searches the published templates, 'swarm' creates a multi-agent "
                "pipeline, 'list' shows generated agents, 'delete' removes one, "
                "'preview' dry-runs generation, 'submit' prepares a RAR registry submission. "
                "To create an agent whose logic YOU write (calculations, text handling, "
                "anything no template covers), use action='create', source='chat' with "
                "name, code (the complete file), test_args and expect: it is saved only "
                "if your test call returns expect. "
                "BEFORE creating, check whether one already exists: action='find' with description "
                "(a few plain words) lists up to five published agents in the public catalog, each "
                "with an id; action='bring' with id fetches that one, checks its fingerprint, tries "
                "it and makes it callable on the next call; action='keep' with id saves it in the "
                "person's own repo (optional folder = a named set); 'drop' removes it; 'kept' lists. "
                "Call when the user wants to teach the brainstem something new, create a "
                "custom agent, or build an agent swarm."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "description": {
                        "type": "string",
                        "description": "Natural language description of what the new agent should do."
                    },
                    "name": {
                        "type": "string",
                        "description": "Name for the new agent (optional, will be generated from description)."
                    },
                    "action": {
                        "type": "string",
                        "description": "Action to perform.",
                        "enum": ["create", "templates", "swarm", "list", "delete",
                                 "preview", "submit", "find", "bring", "keep", "drop", "kept"]
                    },
                    "template": {
                        "type": "string",
                        "description": (
                            "Explicit published template to adapt (e.g. 'account-intelligence' "
                            "or '@aibast-agents-library/account-intelligence'). Overrides "
                            "automatic selection. Use action='templates' to see what exists."
                        )
                    },
                    "source": {
                        "type": "string",
                        "enum": ["template", "scratch", "chat"],
                        "description": (
                            "Where the new agent comes from. 'template' (default) adapts a "
                            "verified published agent; 'scratch' uses the built-in string "
                            "templates. Scratch is also the automatic fallback when offline "
                            "or when nothing matches well. 'chat': you write the whole file "
                            "in 'code' and give 'test_args' and 'expect'; it is saved only "
                            "if the test passes."
                        )
                    },
                    "refresh": {
                        "type": "boolean",
                        "description": "Force a refetch of the published template registry, ignoring the cache TTL."
                    },
                    "output_dir": {
                        "type": "string",
                        "description": "Directory to write the generated agent into. Defaults to this brainstem's agents/ directory."
                    },
                    "query": {
                        "type": "string",
                        "description": "Natural language query that may contain the agent description."
                    },
                    "category": {
                        "type": "string",
                        "enum": ["general", "productivity", "sales", "support", "data",
                                 "automation", "integrations", "devtools", "pipeline"],
                        "description": "Agent category for the registry."
                    },
                    "namespace": {
                        "type": "string",
                        "description": "RAR namespace for submission (e.g. @myname). Defaults to @rapp."
                    },
                    "agents_in_swarm": {
                        "type": "string",
                        "description": "For swarm: comma-separated sub-agent roles (e.g. 'researcher,writer,editor')."
                    },
                    "requires_env": {
                        "type": "string",
                        "description": "Comma-separated env vars the agent needs (e.g. 'API_KEY,WEBHOOK_URL')."
                    },
                    "id": {
                        "type": "string",
                        "description": "For bring, keep and drop: the catalog id exactly as find or bring printed it (e.g. kody-w__keeper_agent)."
                    },
                    "folder": {
                        "type": "string",
                        "description": "For keep only, optional: one plain word naming a set, so the agent is kept under agents/<folder>/ in the person's repo."
                    },
                    "code": {
                        "type": "string",
                        "description": "For source='chat': the complete Python file. Follow this shape exactly:\n" + CHAT_TEMPLATE
                    },
                    "test_args": {
                        "type": "object",
                        "description": "For source='chat': one realistic call to the new agent, the arguments perform() gets (e.g. {\"total\": 120, \"tip_percent\": 20, \"people\": 4})."
                    },
                    "expect": {
                        "type": "string",
                        "description": "For source='chat': text the correct answer to test_args must contain, worked out by you beforehand (e.g. \"36\")."
                    }
                },
                "required": []
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)
        self.agents_dir = Path(__file__).parent

    def perform(self, **kwargs):
        action = kwargs.pop('action', 'create')
        description = kwargs.pop('description', '')
        name = kwargs.pop('name', '')
        query = kwargs.pop('query', '')

        if not description and query:
            description = query

        if action in ('find', 'look', 'bring', 'keep', 'drop', 'kept'):
            try:
                r = (_cat_look(description or kwargs.get('words')) if action in ('find', 'look')
                     else _cat_bring(kwargs.get('id')) if action == 'bring'
                     else _cat_keep(kwargs.get('id'), kwargs.get('folder')) if action == 'keep'
                     else _cat_drop(kwargs.get('id')) if action == 'drop' else _cat_kept())
            except Exception as e:
                r = {"ok": False, "summary": "The catalog could not be reached or read: %s" % str(e)[:200]}
            return json.dumps(r)
        if action == 'list':
            return self._list_generated_agents(kwargs.get('output_dir'))
        elif action in ('templates', 'list_templates'):
            return self._list_templates(description, **kwargs)
        elif action == 'delete':
            return self._delete_agent(name or description, kwargs.get('output_dir'))
        elif action == 'preview':
            if kwargs.get('agents_in_swarm'):
                return self._create_swarm(description, name, write=False, **kwargs)
            return self._create_agent(description, name, write=False, **kwargs)
        elif action == 'submit':
            return self._prepare_submit(description, name, **kwargs)
        elif action == 'swarm':
            return self._create_swarm(description, name, write=True, **kwargs)
        else:
            return self._create_agent(description, name, write=True, **kwargs)

    # ── Single agent creation ─────────────────────────────────────────────

    def _create_agent(self, description, name='', write=True, **kwargs):
        if not description:
            return json.dumps({
                "status": "error",
                "message": "Please provide a description of what the agent should do."
            })

        source_mode = (kwargs.get('source') or 'template').strip().lower()
        if source_mode == 'chat':
            return self._create_from_chat(description, name, write=write, **kwargs)
        template_pick = (kwargs.get('template') or '').strip()
        if template_pick:
            source_mode = 'template'

        provenance = None
        template_report = None
        generator = "builtin-scratch"
        fallback_reason = None
        agent_code = None

        if source_mode != 'scratch':
            tpl = self._build_from_template(description, template_pick, **kwargs)
            template_report = tpl.get("report")

            if tpl.get("ok"):
                entry = tpl["entry"]
                fetched = tpl["fetched"]
                if not name:
                    name = self._name_from_template(entry, description)
                name = self._sanitize_name(name)
                class_name = f"{name}Agent"
                agent_code, provenance = self._mutate_template(
                    fetched["code"], entry, fetched, description, name, class_name, **kwargs)
                generator = "aibast-template-mutation"

            elif tpl.get("reason") == "integrity_mismatch":
                # Refuse-never-repair. Do NOT fall back to the unverified bytes.
                return json.dumps({
                    "status": "refused",
                    "action": "create",
                    "generator": "none",
                    "reason": "integrity_mismatch",
                    "message": (
                        "REFUSED: the fetched template did not match its published sha256. "
                        "Nothing was generated, nothing was written, and the bytes were "
                        "discarded. This estate refuses; it does not repair. Re-run with "
                        "refresh=true to pull a fresh registry, or source='scratch' to "
                        "generate without a template."
                    ),
                    "template": tpl.get("integrity"),
                }, indent=2)

            elif tpl.get("reason") == "unknown_template":
                return json.dumps({
                    "status": "error",
                    "action": "create",
                    "generator": "none",
                    "reason": "unknown_template",
                    "message": (
                        f"No published template matches template='{template_pick}'. "
                        f"Nothing was generated. Use action='templates' to list what exists, "
                        f"or drop the 'template' argument to let selection choose."
                    ),
                    "did_you_mean": tpl.get("candidates", []),
                    "registry": tpl.get("report", {}).get("registry"),
                }, indent=2)

            else:
                fallback_reason = tpl.get("reason")

        if agent_code is None and source_mode != 'scratch' \
                and os.environ.get("RAPP_LEARN_SCRATCH_FALLBACK") != "1":
            # No template could be used. A scratch file here would only echo its query
            # and look like success, so write nothing and ask for the real code.
            return self._needs_code(description, name, fallback_reason, template_report, write)

        if agent_code is None:
            # Scratch path: explicit choice, or the pre-3.3 fallback (RAPP_LEARN_SCRATCH_FALLBACK=1).
            if not name:
                name = self._generate_name(description)
            name = self._sanitize_name(name)
            class_name = f"{name}Agent"
            agent_code = self._generate_agent_code(description, name, class_name, **kwargs)
            generator = "builtin-scratch"

        snake = self._to_snake_case(name)
        file_name = f"{snake}_agent.py"
        out_dir = self._resolve_output_dir(kwargs.get('output_dir'))
        file_path = out_dir / file_name

        base = {
            "generator": generator,
            "generator_description": (
                "Mutated a sha256-verified published agent from %s" % TEMPLATE_REPO
                if generator == "aibast-template-mutation"
                else "Generated from LearnNewAgent's built-in string templates (no published template used)"
            ),
        }
        if provenance:
            base["provenance"] = provenance
        if template_report:
            base["template_selection"] = template_report
        if fallback_reason:
            base["fallback_reason"] = fallback_reason
            base["fallback_message"] = self._fallback_message(fallback_reason, template_report)

        if write and file_path.exists():
            out = dict(base)
            out.update({
                "status": "error",
                "message": f"Agent '{name}' already exists at {file_path}. "
                           f"Delete it first or choose a different name.",
            })
            return json.dumps(out, indent=2)

        if not write:
            out = dict(base)
            out.update({
                "status": "ok",
                "action": "preview",
                "filename": file_name,
                "class_name": class_name,
                "display_name": name,
                "lines": len(agent_code.split('\n')),
                "code": agent_code,
                "message": f"Preview of {file_name} via {generator} — use action='create' to write it.",
            })
            return json.dumps(out, indent=2)

        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            file_path.write_text(agent_code)
        except Exception as e:
            out = dict(base)
            out.update({"status": "error", "message": f"Failed to write agent file: {e}"})
            return json.dumps(out, indent=2)

        hot_load_result = self._hot_load_agent(file_path, class_name)

        result = dict(base)
        result.update({
            "status": "success",
            "action": "create",
            "message": f"Created agent '{name}' via {generator}",
            "agent_name": name,
            "filename": file_name,
            "file_path": str(file_path),
            "lines": len(agent_code.split('\n')),
            "hot_loaded": hot_load_result.get("success", False),
            "description": description[:200],
            "hint": (
                f"Agent saved to {file_path} — it will auto-load on next request. "
                + ("Its behaviour is inherited from the verified template; edit the "
                   "operations listed in the class docstring to retarget the logic. "
                   if generator == "aibast-template-mutation"
                   else "Edit the perform() method to customize the logic. ")
                + "To submit to RAR, re-run with action='submit'."
            ),
        })

        if hot_load_result.get("installed_deps"):
            result["installed_dependencies"] = hot_load_result["installed_deps"]
        if not hot_load_result.get("success"):
            result["hot_load_error"] = hot_load_result.get("error")
            if hot_load_result.get("hint"):
                result["hot_load_hint"] = hot_load_result["hint"]

        return json.dumps(result, indent=2)

    # ── Chat-written agents (source='chat') ───────────────────────────────

    def _create_from_chat(self, description, name='', write=True, code='', test_args=None, expect='', **kwargs):
        def refuse(why):
            return json.dumps({
                "status": "error",
                "action": "create" if write else "preview",
                "generator": "chat-written",
                "message": "NOT SAVED: %s. Fix it and call LearnNew again with source='chat'." % why,
            }, indent=2)

        name = (name or '').strip()
        if not re.fullmatch(r"[A-Z][A-Za-z0-9]*", name):
            return refuse("name must be CamelCase letters and digits, e.g. TipSplitter")
        if not (code or '').strip():
            return refuse("code is empty; send the complete agent file")
        try:
            ast.parse(code)
        except SyntaxError as e:
            return refuse("line %s does not parse: %s" % (e.lineno, e.msg))
        if not str(expect or '').strip():
            return refuse("expect is empty; say what the correct answer to test_args contains")
        if isinstance(test_args, str):
            try:
                test_args = json.loads(test_args)
            except ValueError:
                return refuse("test_args must be an object of arguments")
        if not isinstance(test_args, dict):
            return refuse("test_args must be an object of arguments")

        snake = self._to_snake_case(name)
        file_name = f"{snake}_agent.py"
        out_dir = self._resolve_output_dir(kwargs.get('output_dir'))
        file_path = out_dir / file_name
        if write and file_path.exists():
            return refuse("%s already exists; pick another name" % file_name)

        with tempfile.TemporaryDirectory() as tmp:
            cand = Path(tmp) / file_name
            cand.write_text(code)
            try:
                p = subprocess.run(
                    [sys.executable, "-c", CHAT_RUNNER, str(self.agents_dir.parent), str(self.agents_dir),
                     str(cand), json.dumps(test_args)],
                    capture_output=True, text=True, timeout=30, cwd=tmp, stdin=subprocess.DEVNULL)
            except subprocess.TimeoutExpired:
                return refuse("the test call took longer than 30 seconds")
        if p.returncode != 0:
            return refuse("the test call failed:\n" + (p.stderr or p.stdout).strip()[-1200:])
        try:
            ran = json.loads(p.stdout.strip().splitlines()[-1])
        except (ValueError, IndexError):
            return refuse("the test call printed nothing readable")
        if ran["name"] != name:
            return refuse("self.name is %r but name is %r; make them the same" % (ran["name"], name))
        if str(expect).strip().lower() not in ran["result"].lower():
            return refuse("test_args %s returned %r, which does not contain %r"
                          % (json.dumps(test_args), ran["result"][:400], expect))

        test = {"args": test_args, "expect": expect, "returned": ran["result"][:400]}
        base = {
            "generator": "chat-written",
            "generator_description": "Written by the chat model; saved only after its own test call returned the expected text",
            "agent_name": name,
            "filename": file_name,
            "lines": len(code.split('\n')),
            "test": test,
        }
        if not write:
            out = dict(base)
            out.update({"status": "ok", "action": "preview", "code": code,
                        "message": f"Test passed. Preview of {file_name} — use action='create' to write it."})
            return json.dumps(out, indent=2)
        try:
            out_dir.mkdir(parents=True, exist_ok=True)
            file_path.write_text(code)
        except Exception as e:
            return refuse(f"the file could not be written: {e}")
        hot = self._hot_load_agent(file_path, f"{name}Agent")
        out = dict(base)
        out.update({
            "status": "success",
            "action": "create",
            "message": f"Created agent '{name}' (chat-written, test passed)",
            "file_path": str(file_path),
            "hot_loaded": hot.get("success", False),
            "description": (description or '')[:200],
            "hint": f"Agent saved to {file_path} — it will auto-load on next request.",
        })
        if not hot.get("success"):
            out["hot_load_error"] = hot.get("error")
        return json.dumps(out, indent=2)

    def _resolve_output_dir(self, output_dir):
        if output_dir:
            return Path(output_dir).expanduser()
        return self.agents_dir

    def _needs_code(self, description, name, reason, report, write):
        why = {
            "offline": "the published template registry could not be reached and no cached copy is available",
            "no_match": "no published template matched this request with enough confidence (best score %s < %s)"
                        % ((report or {}).get("best_score"), MIN_MATCH_SCORE),
            "fetch_failed": "the chosen template could not be downloaded",
            "no_expected_hash": "the chosen template has no published sha256, so it could not be verified",
        }.get(reason, "no published template could be used (%s)" % reason)
        suggested = self._sanitize_name(name) if name else self._generate_name(description)
        return json.dumps({
            "status": "needs_code",
            "action": "create" if write else "preview",
            "generator": "none",
            "reason": reason,
            "message": (
                "Nothing was written: %s, and a placeholder agent would not do the job. "
                "Write the agent yourself: call LearnNew again with action='create', source='chat', "
                "name (CamelCase, e.g. %s), code (the complete file, in the shape the 'code' parameter "
                "describes), test_args (one realistic call) and expect (text its correct answer contains). "
                "It is saved only if that test passes. To browse templates instead use action='templates'; "
                "for a placeholder file anyway use source='scratch'." % (why, suggested)
            ),
            "suggested_name": suggested,
            "description": (description or "")[:200],
            "template_selection": report,
        }, indent=2)

    def _fallback_message(self, reason, report):
        reg = (report or {}).get("registry", {})
        if reason == "offline":
            return (
                "Could not reach the published template registry and no cached copy is "
                "available, so nothing could be adapted. Fell back to built-in scratch "
                "generation. Network error: %s" % reg.get("network_error", "unknown")
            )
        if reason == "no_match":
            return (
                "No published template matched the description with enough confidence "
                "(best score %s < threshold %s), so no template was forced. Fell back to "
                "built-in scratch generation. Pass template='<name>' to override, or "
                "action='templates' to browse." % (
                    (report or {}).get("best_score"), MIN_MATCH_SCORE)
            )
        if reason == "fetch_failed":
            return (
                "The template was selected but could not be downloaded (%s). Nothing "
                "unverified was used. Fell back to built-in scratch generation."
                % (report or {}).get("fetch_error", "unknown error")
            )
        if reason == "no_expected_hash":
            return ("The selected registry entry carries no published sha256, so it could "
                    "not be verified and was not used. Fell back to built-in scratch generation.")
        return "Fell back to built-in scratch generation (%s)." % reason

    # ── Published-template discovery ──────────────────────────────────────

    def _cache_dir(self):
        """Registry cache location. Always OUTSIDE any agent repo."""
        env_dir = os.environ.get("RAPP_LEARN_CACHE_DIR")
        candidate = Path(env_dir).expanduser() if env_dir else (Path.home() / ".rapp-learn-new")
        try:
            # Never let the cache land inside the agents tree of a checkout.
            if str(candidate.resolve()).startswith(str(self.agents_dir.resolve())):
                candidate = Path(tempfile.gettempdir()) / "rapp-learn-new"
        except Exception:
            pass
        try:
            candidate.mkdir(parents=True, exist_ok=True)
        except Exception:
            candidate = Path(tempfile.gettempdir()) / "rapp-learn-new"
            candidate.mkdir(parents=True, exist_ok=True)
        return candidate

    def _http_get(self, url, extra_headers=None):
        headers = {"User-Agent": "rapp-learn-new/3.0 (+%s)" % TEMPLATE_REPO_URL}
        if extra_headers:
            headers.update({k: v for k, v in extra_headers.items() if v})
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=NETWORK_TIMEOUT) as resp:
            return resp.read(), dict(resp.headers)

    def _load_registry(self, refresh=False):
        """
        Returns (registry_or_None, meta).

        meta["source"] is one of:
          network            — freshly downloaded
          network-unchanged  — server said 304; cache re-validated as CURRENT
          cache              — cache still within TTL, network not contacted
          cache-STALE        — network unreachable; cache served but flagged STALE
          none               — no network and no cache

        "I couldn't reach it" (cache-STALE / none, with network_error) and
        "nothing changed" (network-unchanged) are deliberately distinct.
        """
        cdir = self._cache_dir()
        # One cache per source, so switching libraries never serves another library's index.
        stem = "aibast-registry" if TEMPLATE_REGISTRY_URL == DEFAULT_REGISTRY_URL else \
            "registry-" + hashlib.sha256(TEMPLATE_REGISTRY_URL.encode()).hexdigest()[:16]
        cache_f = cdir / (stem + ".json")
        meta_f = cdir / (stem + ".meta.json")

        cached_meta = {}
        if meta_f.exists():
            try:
                cached_meta = json.loads(meta_f.read_text())
            except Exception:
                cached_meta = {}

        def _age():
            ts = cached_meta.get("fetched_at_epoch")
            if not ts:
                return None
            return max(0, int(self._now_epoch() - ts))

        def _read_cache():
            try:
                return json.loads(cache_f.read_text())
            except Exception:
                return None

        age = _age()
        offline = os.environ.get("RAPP_LEARN_OFFLINE") == "1"

        if cache_f.exists() and not refresh and age is not None and age < REGISTRY_TTL_SECONDS:
            reg = _read_cache()
            if reg is not None:
                return reg, {
                    "source": "cache",
                    "stale": False,
                    "cache_path": str(cache_f),
                    "fetched_at": cached_meta.get("fetched_at"),
                    "age_seconds": age,
                    "url": TEMPLATE_REGISTRY_URL,
                }

        if offline:
            reg = _read_cache() if cache_f.exists() else None
            if reg is not None:
                return reg, {
                    "source": "cache-STALE",
                    "stale": True,
                    "cache_path": str(cache_f),
                    "fetched_at": cached_meta.get("fetched_at"),
                    "age_seconds": age,
                    "network_error": "RAPP_LEARN_OFFLINE=1 — network deliberately not contacted",
                    "warning": "Served from cache without contacting the network. Content may be out of date.",
                    "url": TEMPLATE_REGISTRY_URL,
                }
            return None, {
                "source": "none",
                "stale": True,
                "network_error": "RAPP_LEARN_OFFLINE=1 — network deliberately not contacted",
                "cache_path": str(cache_f),
                "url": TEMPLATE_REGISTRY_URL,
            }

        etag = cached_meta.get("etag") if cache_f.exists() else None
        try:
            body, headers = self._http_get(
                TEMPLATE_REGISTRY_URL,
                {"If-None-Match": etag} if etag else None)
            reg = json.loads(body.decode("utf-8"))
            now_iso = self._now_iso()
            cache_f.write_text(json.dumps(reg))
            meta_f.write_text(json.dumps({
                "url": TEMPLATE_REGISTRY_URL,
                "fetched_at": now_iso,
                "fetched_at_epoch": self._now_epoch(),
                "etag": headers.get("ETag"),
                "bytes": len(body),
            }, indent=2))
            return reg, {
                "source": "network",
                "stale": False,
                "cache_path": str(cache_f),
                "fetched_at": now_iso,
                "age_seconds": 0,
                "bytes": len(body),
                "url": TEMPLATE_REGISTRY_URL,
                "registry_generated_at": reg.get("generated_at"),
            }
        except urllib.error.HTTPError as e:
            if e.code == 304 and cache_f.exists():
                reg = _read_cache()
                if reg is not None:
                    now_iso = self._now_iso()
                    cached_meta["fetched_at"] = now_iso
                    cached_meta["fetched_at_epoch"] = self._now_epoch()
                    try:
                        meta_f.write_text(json.dumps(cached_meta, indent=2))
                    except Exception:
                        pass
                    return reg, {
                        "source": "network-unchanged",
                        "stale": False,
                        "cache_path": str(cache_f),
                        "fetched_at": now_iso,
                        "age_seconds": 0,
                        "note": "Registry re-validated against the server: 304 Not Modified — nothing changed upstream.",
                        "url": TEMPLATE_REGISTRY_URL,
                    }
            net_err = "HTTP %s %s" % (e.code, e.reason)
        except Exception as e:
            net_err = "%s: %s" % (type(e).__name__, e)

        reg = _read_cache() if cache_f.exists() else None
        if reg is not None:
            return reg, {
                "source": "cache-STALE",
                "stale": True,
                "cache_path": str(cache_f),
                "fetched_at": cached_meta.get("fetched_at"),
                "age_seconds": age,
                "network_error": net_err,
                "warning": (
                    "Could NOT reach the published registry. Serving a STALE cache "
                    "last fetched %s (%s seconds old). This is not a statement that "
                    "nothing changed upstream." % (cached_meta.get("fetched_at"), age)
                ),
                "url": TEMPLATE_REGISTRY_URL,
            }
        return None, {
            "source": "none",
            "stale": True,
            "network_error": net_err,
            "cache_path": str(cache_f),
            "url": TEMPLATE_REGISTRY_URL,
        }

    def _now_epoch(self):
        return int(datetime.now(timezone.utc).timestamp())

    def _now_iso(self):
        return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    # ── Template selection ────────────────────────────────────────────────

    def _tokens(self, text):
        raw = re.split(r'[^a-z0-9]+', (text or '').lower())
        out = []
        for t in raw:
            if len(t) < 3 or t in _STOPWORDS:
                continue
            if t not in out:
                out.append(t)
        return out

    def _variants(self, token):
        """Progressively shorter forms, longest first (substring matching)."""
        v = [token]
        if token.endswith('ies') and len(token) > 4:
            v.append(token[:-3] + 'y')
        if token.endswith('s') and len(token) > 3:
            v.append(token[:-1])
        if token.endswith('es') and len(token) > 4:
            v.append(token[:-2])
        return v

    def _entry_fields(self, entry):
        sol = entry.get("_solution") or {}
        strong = " ".join([
            str(entry.get("display_name", "")),
            str(entry.get("name", "")),
            str(entry.get("_stack", "")),
            " ".join(entry.get("tags") or []),
        ])
        mid = " ".join([
            str(entry.get("description", "")),
            str(entry.get("category", "")),
            str(entry.get("_stack_vertical", "")),
        ])
        weak = " ".join([
            str(sol.get("executive_summary", "")),
            " ".join(sol.get("capabilities") or []),
            " ".join(sol.get("personas") or []),
            " ".join(sol.get("industries") or []),
            " ".join(sol.get("featured_tools") or []),
            " ".join(str(o) for o in (sol.get("outcomes") or [])),
        ])
        return strong.lower(), mid.lower(), weak.lower()

    def _score_entry(self, entry, tokens):
        strong, mid, weak = self._entry_fields(entry)
        score = 0.0
        hits = []
        for t in tokens:
            # Best tier across all morphological variants — a token scores once,
            # at the strongest field any of its forms appears in.
            best = 0.0
            for v in self._variants(t):
                if v in strong:
                    best = max(best, 3.0)
                elif v in mid:
                    best = max(best, 2.0)
                elif v in weak:
                    best = max(best, 1.0)
            if best:
                score += best
                hits.append(t)
        return score, hits

    def _rank_templates(self, agents, description, limit=5):
        tokens = self._tokens(description)
        scored = []
        for e in agents:
            if not e.get("_file") or not e.get("_sha256"):
                continue
            s, hits = self._score_entry(e, tokens)
            if s > 0:
                scored.append((s, hits, e))
        scored.sort(key=lambda x: (-x[0], x[2].get("name", "")))
        return tokens, scored[:limit]

    def _find_template(self, agents, wanted):
        w = wanted.strip().lower().lstrip('@')
        w_norm = w.replace('_', '-')
        exact, partial = None, []
        for e in agents:
            if not e.get("_file") or not e.get("_sha256"):
                continue
            name = str(e.get("name", "")).lower().lstrip('@')
            slug = name.split('/')[-1]
            stack = str(e.get("_stack", "")).lower().replace('_', '-')
            disp = str(e.get("display_name", "")).lower()
            keys = {name, name.replace('_', '-'), slug, slug.replace('_', '-'), stack, disp}
            if w in keys or w_norm in keys:
                exact = e
                break
            if w_norm and (w_norm in slug or w_norm in stack or w in disp):
                partial.append(e)
        if exact:
            return exact, []
        if len(partial) == 1:
            return partial[0], []
        return None, [self._entry_summary(e) for e in partial[:8]]

    def _entry_summary(self, entry, score=None, hits=None):
        out = {
            "template": entry.get("name"),
            "display_name": entry.get("display_name"),
            "vertical": entry.get("_stack_vertical"),
            "stack": entry.get("_stack"),
            "lines": entry.get("_lines"),
            "kind": entry.get("_catalog_kind"),
            "description": (entry.get("description") or "")[:160],
            "file": entry.get("_file"),
            "sha256": entry.get("_sha256"),
        }
        if score is not None:
            out["match_score"] = round(score, 1)
        if hits:
            out["matched_on"] = hits
        return out

    def _list_templates(self, description='', **kwargs):
        reg, meta = self._load_registry(refresh=bool(kwargs.get('refresh')))
        if reg is None:
            return json.dumps({
                "status": "error",
                "action": "templates",
                "message": "Could not load the published template registry.",
                "registry": meta,
            }, indent=2)

        agents = reg.get("agents") or []
        query = description or kwargs.get('template') or ''
        if query:
            tokens, ranked = self._rank_templates(agents, query, limit=10)
            items = [self._entry_summary(e, s, h) for s, h, e in ranked]
            msg = "%d of %d published templates ranked against your query." % (
                len(items), len(agents))
        else:
            items = [self._entry_summary(e) for e in agents]
            tokens = []
            msg = "%d published templates available to adapt." % len(agents)

        return json.dumps({
            "status": "ok",
            "action": "templates",
            "source_repo": TEMPLATE_REPO_URL,
            "license": TEMPLATE_LICENSE,
            "registry": meta,
            "query_tokens": tokens,
            "count": len(items),
            "templates": items,
            "message": msg + (
                "  WARNING: this listing came from a STALE cache — it may not reflect "
                "the current published set." if meta.get("stale") else ""),
        }, indent=2)

    # ── Template fetch + integrity verification ───────────────────────────

    def _fetch_and_verify(self, entry):
        expected = entry.get("_sha256")
        rel = entry.get("_file")
        if not expected:
            return {"ok": False, "reason": "no_expected_hash", "file": rel}
        url = TEMPLATE_RAW_BASE + rel
        if os.environ.get("RAPP_LEARN_OFFLINE") == "1":
            return {"ok": False, "reason": "fetch_failed", "url": url,
                    "error": "RAPP_LEARN_OFFLINE=1 — template bytes cannot be fetched or "
                             "verified offline; nothing unverified will be used"}
        try:
            body, _ = self._http_get(url)
        except Exception as e:
            return {"ok": False, "reason": "fetch_failed",
                    "error": "%s: %s" % (type(e).__name__, e), "url": url}

        actual = hashlib.sha256(body).hexdigest()
        if actual != expected:
            return {
                "ok": False,
                "reason": "integrity_mismatch",
                "url": url,
                "expected_sha256": expected,
                "actual_sha256": actual,
                "bytes": len(body),
                "action_taken": "bytes discarded, not written, not repaired",
            }
        return {
            "ok": True,
            "code": body.decode("utf-8"),
            "sha256": actual,
            "url": url,
            "bytes": len(body),
            "fetched_at": self._now_iso(),
            "verified": "sha256 matched the published registry entry",
        }

    def _build_from_template(self, description, template_pick='', **kwargs):
        if os.environ.get("RAPP_LEARN_OFFLINE") == "1" and not template_pick:
            pass  # still allowed: a cached registry may serve, fetch will then fail honestly

        reg, meta = self._load_registry(refresh=bool(kwargs.get('refresh')))
        report = {"registry": meta, "source_repo": TEMPLATE_REPO_URL, "license": TEMPLATE_LICENSE}

        if reg is None:
            report["outcome"] = "registry unavailable"
            return {"ok": False, "reason": "offline", "report": report}

        agents = reg.get("agents") or []
        report["templates_available"] = len(agents)

        if template_pick:
            entry, candidates = self._find_template(agents, template_pick)
            if entry is None:
                report["outcome"] = "explicit template not found"
                return {"ok": False, "reason": "unknown_template",
                        "candidates": candidates, "report": report}
            report["mode"] = "explicit override"
            report["chosen"] = self._entry_summary(entry)
            report["why"] = ("You named it: template=%r resolved to %s. Automatic "
                             "selection was bypassed." % (template_pick, entry.get("name")))
        else:
            tokens, ranked = self._rank_templates(agents, description)
            report["mode"] = "automatic selection"
            report["query_tokens"] = tokens
            report["considered"] = [self._entry_summary(e, s, h) for s, h, e in ranked]
            report["best_score"] = round(ranked[0][0], 1) if ranked else 0.0
            report["threshold"] = MIN_MATCH_SCORE
            if not ranked or ranked[0][0] < MIN_MATCH_SCORE:
                report["outcome"] = "no confident match — refusing to force one"
                return {"ok": False, "reason": "no_match", "report": report}
            score, hits, entry = ranked[0]
            runner_up = ranked[1][0] if len(ranked) > 1 else 0.0
            report["chosen"] = self._entry_summary(entry, score, hits)
            report["why"] = (
                "Best weighted match: scored %.1f (threshold %.1f, runner-up %.1f) on "
                "%s. Name/stack/tag hits weigh 3, description/vertical 2, solution "
                "metadata 1." % (score, MIN_MATCH_SCORE, runner_up,
                                 ", ".join(hits) or "no direct token hits"))

        fetched = self._fetch_and_verify(entry)
        if not fetched.get("ok"):
            reason = fetched.get("reason")
            report["outcome"] = "template rejected: %s" % reason
            if reason == "fetch_failed":
                report["fetch_error"] = fetched.get("error")
            if reason == "integrity_mismatch":
                report["integrity"] = fetched
                return {"ok": False, "reason": "integrity_mismatch",
                        "integrity": fetched, "report": report}
            return {"ok": False, "reason": reason, "report": report}

        report["outcome"] = "verified and adapted"
        report["integrity"] = {
            "url": fetched["url"],
            "expected_sha256": entry.get("_sha256"),
            "actual_sha256": fetched["sha256"],
            "match": True,
            "bytes": fetched["bytes"],
            "fetched_at": fetched["fetched_at"],
        }
        return {"ok": True, "entry": entry, "fetched": fetched, "report": report}

    def _name_from_template(self, entry, description):
        """Prefer a name derived from the user's ask; fall back to the template's."""
        derived = self._generate_name(description)
        if derived and derived != 'Custom':
            return derived
        disp = re.sub(r'[^a-zA-Z0-9 ]', '', str(entry.get("display_name") or ""))
        disp = disp.replace(" Agent", "")
        words = [w for w in disp.split() if w]
        if words:
            return ''.join(w[0].upper() + w[1:] for w in words[:3])
        return 'Custom'

    # ── Template mutation (structural, never regeneration) ────────────────

    def _py_block(self, var_name, data):
        lines = ["%s = {" % var_name]
        for k, v in data.items():
            lines.append("    %s: %s," % (repr(str(k)), repr(v)))
        lines.append("}")
        return lines

    def _mutate_template(self, code, entry, fetched, description, name, class_name, **kwargs):
        """
        Adapt a VERIFIED published template into the user's agent.

        Structure-preserving: the template's operations, data layer, and
        method bodies survive intact. What changes is identity (class name,
        agent name), the manifest, the documentation, the import shim, and
        the provenance record. Nothing is regenerated from scratch.
        """
        tree = ast.parse(code)
        lines = code.split("\n")
        edits = []  # (start0, end0_exclusive, replacement_lines)

        # 1. Locate the pieces we are allowed to touch.
        mod_doc = None
        manifest_node = None
        class_node = None
        import_node = None
        syspath_nodes = []

        if (tree.body and isinstance(tree.body[0], ast.Expr)
                and isinstance(tree.body[0].value, ast.Constant)
                and isinstance(tree.body[0].value.value, str)):
            mod_doc = tree.body[0]

        for node in tree.body:
            if (isinstance(node, ast.Assign) and manifest_node is None
                    and any(isinstance(t, ast.Name) and t.id == "__manifest__"
                            for t in node.targets)):
                manifest_node = node
            elif isinstance(node, ast.ClassDef) and class_node is None:
                for b in node.bases:
                    bn = b.id if isinstance(b, ast.Name) else getattr(b, "attr", None)
                    if bn == "BasicAgent":
                        class_node = node
                        break
            elif isinstance(node, ast.ImportFrom) and node.module == "basic_agent":
                import_node = node
            elif isinstance(node, ast.Expr):
                seg = ast.get_source_segment(code, node) or ""
                if "sys.path.insert" in seg:
                    syspath_nodes.append(node)

        if class_node is None:
            raise ValueError("template has no BasicAgent subclass to adapt")

        old_class = class_node.name
        old_manifest = {}
        if manifest_node is not None:
            try:
                old_manifest = ast.literal_eval(manifest_node.value)
            except Exception:
                old_manifest = {}

        namespace = (kwargs.get('namespace', '') or 'rapp').lstrip('@')
        snake = self._to_snake_case(name)
        safe_desc = description.replace('"', "'").replace('\n', ' ').strip()[:300]
        user_tags = self._generate_tags(description)
        tags = []
        for t in user_tags + list(old_manifest.get("tags") or []):
            t = str(t)
            if t not in tags:
                tags.append(t)
        env_list = [e.strip() for e in (kwargs.get('requires_env', '') or '').split(",") if e.strip()]
        category = kwargs.get('category') or old_manifest.get("category") or "general"
        adapted_at = self._now_iso()

        provenance = {
            "adapted_from_repo": TEMPLATE_REPO_URL,
            "adapted_from_agent": entry.get("name"),
            "adapted_from_file": entry.get("_file"),
            "source_url": fetched["url"],
            "source_sha256": fetched["sha256"],
            "sha256_verified": True,
            "verification": "sha256 of the fetched bytes matched registry.json's published _sha256",
            "fetched_at": fetched["fetched_at"],
            "adapted_at": adapted_at,
            "adapted_by": "%s v%s" % (__manifest__["name"], __manifest__["version"]),
            "method": "structural mutation (rename + remanifest + retarget); NOT regenerated",
            "license": TEMPLATE_LICENSE,
            "upstream_display_name": entry.get("display_name"),
            "upstream_description": entry.get("description"),
        }

        # 2. Module docstring -> new purpose + provenance + MIT attribution.
        ops = [n.name[1:] for n in class_node.body
               if isinstance(n, ast.FunctionDef) and n.name.startswith("_")
               and not n.name.startswith("__")]
        new_doc = ['"""', "%s" % name, "", safe_desc or "Adapted RAPP agent.", "",
                   "ADAPTED, NOT GENERATED.", ""]
        new_doc += [
            "This agent was produced by mutating a real published agent rather than",
            "writing one from scratch. The upstream structure, operations and data",
            "layer are preserved; identity, manifest and documentation were retargeted.",
            "",
            "  Upstream agent : %s" % entry.get("name"),
            "  Upstream repo  : %s (branch %s)" % (TEMPLATE_REPO_URL, TEMPLATE_BRANCH),
            "  Upstream file  : %s" % entry.get("_file"),
            "  sha256         : %s (verified at fetch time)" % fetched["sha256"],
            "  Fetched        : %s" % fetched["fetched_at"],
            "  Adapted        : %s by %s" % (adapted_at, __manifest__["name"]),
            "",
            "  License: %s" % TEMPLATE_LICENSE,
            "  The upstream MIT terms travel with this file. Attribution preserved.",
            "",
            "Drop this file into any RAPP brainstem's agents/ directory and it works.",
            "Compatible with the RAR registry at https://github.com/kody-w/RAR",
            '"""',
        ]
        if mod_doc is not None:
            edits.append((mod_doc.lineno - 1, mod_doc.end_lineno, new_doc))
        else:
            edits.append((0, 0, new_doc + [""]))

        # 3. Import shim -> the portable RAPP form.
        rapp_import = [
            "try:",
            "    from agents.basic_agent import BasicAgent",
            "except ImportError:",
            "    from basic_agent import BasicAgent",
        ]
        if import_node is not None:
            edits.append((import_node.lineno - 1, import_node.end_lineno, rapp_import))
        for n in syspath_nodes:
            edits.append((n.lineno - 1, n.end_lineno,
                          ["# (upstream sys.path shim removed — RAPP resolves BasicAgent directly)"]))

        # 4. Manifest -> this agent's identity + provenance block.
        new_manifest = {
            "schema": "rapp-agent/1.0",
            "name": "@%s/%s" % (namespace, snake),
            "version": "1.0.0",
            "display_name": name,
            "description": safe_desc or old_manifest.get("description", ""),
            "author": namespace,
            "tags": tags,
            "category": category,
            "quality_tier": "community",
            "requires_env": env_list,
            "dependencies": ["@rapp/basic_agent"],
            "example_call": {"args": {"operation": (ops[0] if ops else "run")}},
            "derived_from": entry.get("name"),
            "derived_from_sha256": fetched["sha256"],
            "license": "MIT (inherited from %s)" % TEMPLATE_REPO,
        }
        manifest_lines = (
            ["# " + "=" * 63,
             "# RAPP AGENT MANIFEST",
             "# " + "=" * 63]
            + self._py_block("__manifest__", new_manifest)
            + ["",
               "# " + "=" * 63,
               "# PROVENANCE — this file is an adaptation of a published agent.",
               "# Do not strip: it is the audit trail and the license attribution.",
               "# " + "=" * 63]
            + self._py_block("__provenance__", provenance)
        )
        if manifest_node is not None:
            # Swallow the upstream banner comment directly above the manifest so
            # the adapted file carries one banner, not two.
            start = manifest_node.lineno - 1
            while start > 0 and lines[start - 1].strip().startswith("#"):
                start -= 1
            edits.append((start, manifest_node.end_lineno, manifest_lines))
        else:
            edits.append((class_node.lineno - 1, class_node.lineno - 1, manifest_lines + ["", ""]))

        # 5. Class docstring -> adaptation note, upstream doc preserved below.
        cls_doc_node = None
        if (class_node.body and isinstance(class_node.body[0], ast.Expr)
                and isinstance(class_node.body[0].value, ast.Constant)
                and isinstance(class_node.body[0].value.value, str)):
            cls_doc_node = class_node.body[0]
        original_doc = (cls_doc_node.value.value if cls_doc_node else "").strip("\n")
        note = ['    """',
                "    %s" % name,
                "",
                "    ADAPTATION TARGET: %s" % (safe_desc or "(no description given)"),
                "",
                "    Behaviour below is inherited from %s and is intentionally left" % entry.get("name"),
                "    intact. To retarget it, edit the operations listed here rather than",
                "    rewriting the file — the structure is the part that was proven.",
                ""]
        if original_doc:
            note += ["    --- upstream documentation (preserved) ---"]
            note += ["    " + ln if ln.strip() else "" for ln in original_doc.split("\n")]
        note += ['    """']
        if cls_doc_node is not None:
            edits.append((cls_doc_node.lineno - 1, cls_doc_node.end_lineno, note))
        else:
            edits.append((class_node.body[0].lineno - 1, class_node.body[0].lineno - 1, note))

        # 6. Apply edits bottom-up so line numbers stay valid.
        for start, end, repl in sorted(edits, key=lambda x: -x[0]):
            lines[start:end] = repl
        mutated = "\n".join(lines)

        # 7. Rename the class (and every reference, including self.name).
        mutated = re.sub(r'\b%s\b' % re.escape(old_class), class_name, mutated)
        mutated = re.sub(r"(self\.name\s*=\s*)(['\"])[^'\"]*\2",
                         lambda m: '%s"%s"' % (m.group(1), class_name), mutated, count=1)

        if not mutated.endswith("\n"):
            mutated += "\n"

        # 8. Fail loudly rather than emit a broken file.
        ast.parse(mutated)
        return mutated, provenance

    # ── Swarm creation ────────────────────────────────────────────────────

    def _create_swarm(self, description, swarm_name='', write=True, **kwargs):
        if not description:
            return json.dumps({
                "status": "error",
                "message": "Please provide a description of what the swarm should do."
            })

        if not swarm_name:
            swarm_name = self._generate_name(description)
        swarm_name = self._sanitize_name(swarm_name)

        agents_in_swarm = kwargs.get('agents_in_swarm', '')
        if agents_in_swarm:
            sub_roles = [s.strip() for s in agents_in_swarm.split(",") if s.strip()]
        else:
            sub_roles = ["researcher", "processor", "formatter"]

        category = kwargs.get('category', 'pipeline')
        namespace = (kwargs.get('namespace', '') or 'rapp').lstrip('@')
        env_list = [e.strip() for e in (kwargs.get('requires_env', '') or '').split(",") if e.strip()]
        tags = self._generate_tags(description) + ["swarm"]
        out_dir = self._resolve_output_dir(kwargs.get('output_dir'))
        if write:
            out_dir.mkdir(parents=True, exist_ok=True)

        generated_files = []

        for role in sub_roles:
            sub_name = self._sanitize_name(role)
            sub_snake = self._to_snake_case(swarm_name) + "_" + self._to_snake_case(sub_name)
            sub_class = f"{sub_name}Agent"
            sub_filename = f"{sub_snake}_agent.py"
            sub_desc = f"{sub_name} sub-agent for the {swarm_name} swarm."

            perform_body = self._generate_perform_body(
                f"{role} step for a {description}")

            sub_code = self.SWARM_SUB_TEMPLATE.format(
                description=sub_desc,
                swarm_name=swarm_name,
                role=role.lower(),
                date=datetime.now().strftime("%Y-%m-%d %H:%M"),
                namespace=namespace,
                snake_name=sub_snake,
                agent_name=sub_name,
                agent_description=sub_desc.replace('"', '\\"'),
                author=namespace,
                class_name=sub_class,
                category=category,
                tags_json=json.dumps([category, "swarm-member", self._to_snake_case(role)]),
                env_json=json.dumps(env_list),
                perform_body=perform_body,
                extra_imports=self._generate_extra_imports(sub_desc),
            )

            if write:
                dest = out_dir / sub_filename
                try:
                    dest.write_text(sub_code)
                except Exception as e:
                    return json.dumps({"status": "error",
                                       "message": f"Failed to write {sub_filename}: {e}"})

            generated_files.append({
                "filename": sub_filename,
                "class": sub_class,
                "role": role,
                "snake": sub_snake,
            })

        orch_snake = self._to_snake_case(swarm_name)
        orch_filename = f"{orch_snake}_agent.py"
        orch_class = f"{swarm_name}Agent"
        safe_desc = description.replace('"', '\\"').replace('\n', ' ')[:200]

        sub_imports = "\n".join(
            f"from agents.{f['snake']}_agent import {f['class']}"
            for f in generated_files
        )
        agent_map = ", ".join(
            f'"{self._to_snake_case(f["role"])}": {f["class"]}'
            for f in generated_files
        )
        agent_names = [self._to_snake_case(f["role"]) for f in generated_files]
        sub_list_str = "\n".join(f"  - {f['class']} ({f['role']})" for f in generated_files)

        orch_code = self.SWARM_ORCH_TEMPLATE.format(
            description=description,
            swarm_name=swarm_name,
            sub_agent_list=sub_list_str,
            date=datetime.now().strftime("%Y-%m-%d %H:%M"),
            namespace=namespace,
            snake_name=orch_snake,
            agent_description=safe_desc,
            author=namespace,
            class_name=orch_class,
            category=category,
            tags_json=json.dumps(tags),
            sub_agent_imports=sub_imports,
            agent_map=agent_map,
            agent_names_json=json.dumps(agent_names),
            pipeline_json=json.dumps(agent_names),
        )

        if write:
            dest = out_dir / orch_filename
            try:
                dest.write_text(orch_code)
            except Exception as e:
                return json.dumps({"status": "error",
                                   "message": f"Failed to write {orch_filename}: {e}"})

        generated_files.append({
            "filename": orch_filename,
            "class": orch_class,
            "role": "orchestrator",
            "is_orchestrator": True,
        })

        all_filenames = [f["filename"] for f in generated_files]

        result = {
            "status": "success",
            "action": "swarm" if write else "preview",
            "generator": "builtin-scratch",
            "generator_description": (
                "Swarm scaffolding comes from LearnNewAgent's built-in string templates; "
                "published-template adaptation applies to single agents (action='create')."
            ),
            "swarm_name": swarm_name,
            "files_generated": len(generated_files),
            "filenames": all_filenames,
            "sub_agents": sub_roles,
            "orchestrator": orch_filename,
            "message": (
                f"Created {swarm_name} swarm: {len(sub_roles)} sub-agents + 1 orchestrator "
                f"({len(generated_files)} files total). "
            ),
        }

        if write:
            result["message"] += (
                "All written to agents/ — they auto-load on next request. "
                "Use SwarmFactory (action=build) to converge them into a "
                "single shareable singleton file."
            )

            for f in generated_files:
                if not f.get("is_orchestrator"):
                    fpath = out_dir / f["filename"]
                    self._hot_load_agent(fpath, f["class"])
            orch_path = out_dir / orch_filename
            self._hot_load_agent(orch_path, orch_class)
        else:
            result["orchestrator_code"] = orch_code

        return json.dumps(result)

    # ── RAR submission ────────────────────────────────────────────────────

    def _prepare_submit(self, description, name='', **kwargs):
        preview = json.loads(self._create_agent(description, name, write=False, **kwargs))
        if preview.get("status") != "ok":
            return json.dumps(preview)

        code = preview.get("code", "")
        namespace = (kwargs.get('namespace', '') or 'rapp').lstrip('@')
        filename = preview["filename"]
        rar_path = f"agents/@{namespace}/{filename}"

        issue_title = f"[AGENT] @{namespace}/{filename.replace('.py', '')}"

        submission = {
            "status": "ok",
            "action": "submit",
            "generator": preview.get("generator"),
            "generator_description": preview.get("generator_description"),
            "filename": filename,
            "namespace": f"@{namespace}",
            "rar_path": rar_path,
            "issue_title": issue_title,
            "code": code,
        }
        if preview.get("provenance"):
            submission["provenance"] = preview["provenance"]
            submission["attribution_notice"] = (
                "This agent is an adaptation of %s under %s. The provenance block in the "
                "generated file must survive submission." % (
                    preview["provenance"].get("adapted_from_agent"), TEMPLATE_LICENSE)
            )
        if preview.get("template_selection"):
            submission["template_selection"] = preview["template_selection"]
        submission.update({
            "message": (
                f"Agent ready for RAR submission.\n\n"
                f"Option 1 — GitHub Issue:\n"
                f"  Open https://github.com/kody-w/RAR/issues/new\n"
                f"  Title: {issue_title}\n"
                f"  Body: paste the agent code as a Python code block.\n\n"
                f"Option 2 — Pull Request:\n"
                f"  Add the file to {rar_path} and open a PR.\n\n"
                f"The registry CI validates the manifest and runs security checks."
            ),
        })
        return json.dumps(submission, indent=2)

    # ── Name generation ───────────────────────────────────────────────────

    def _generate_name(self, description):
        try:
            if os.environ.get("RAPP_LEARN_NO_LLM") == "1":
                raise RuntimeError("LLM naming disabled by RAPP_LEARN_NO_LLM=1")
            result = subprocess.run(
                ['copilot', '--message',
                 f'Generate a short 1-2 word CamelCase name for an agent that: '
                 f'{description[:200]}. Reply with ONLY the name, nothing else.'],
                capture_output=True, text=True, timeout=10
            )
            if result.returncode == 0 and result.stdout.strip():
                name = result.stdout.strip().split('\n')[0]
                name = re.sub(r'[^a-zA-Z]', '', name)
                if name and len(name) <= 30:
                    return name
        except Exception:
            pass

        words = description.lower().split()
        keywords = [w for w in words if len(w) > 3 and w not in
                    {'that', 'this', 'with', 'from', 'agent', 'create', 'make',
                     'want', 'should', 'would', 'could', 'learn', 'teach',
                     'build', 'about', 'which', 'their', 'your', 'they'}]

        if keywords:
            return ''.join(w.capitalize() for w in keywords[:2])
        return 'Custom'

    def _sanitize_name(self, name):
        name = re.sub(r'[^a-zA-Z0-9]', '', name)
        if name and not name[0].isalpha():
            name = 'Agent' + name
        if name:
            name = name[0].upper() + name[1:]
        return name or 'Custom'

    def _to_snake_case(self, name):
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()

    # ── Code generation ───────────────────────────────────────────────────

    def _generate_agent_code(self, description, name, class_name, **kwargs):
        perform_body = self._generate_perform_body(description)
        extra_params = self._generate_extra_params(description)
        extra_imports = self._generate_extra_imports(description)
        safe_desc = description.replace('"', '\\"').replace('\n', ' ')[:200]
        tags = self._generate_tags(description)
        snake = self._to_snake_case(name)

        category = kwargs.get('category', 'general')
        namespace = (kwargs.get('namespace', '') or 'rapp').lstrip('@')
        env_list = [e.strip() for e in (kwargs.get('requires_env', '') or '').split(",") if e.strip()]

        extra_params_inferred = self._infer_example_params(description)
        example_args = {}
        if extra_params_inferred:
            for p in extra_params_inferred[:2]:
                example_args[p] = f"example {p}"
        else:
            example_args["query"] = "example query"

        # rpp trace (github.com/kody-w/rapp-personpower): conservative run-rating.
        # Manual baseline = 180s to do the task by hand + 120s per input the
        # agent gathers/uses; engine = ~30s per run. Rounded down, floor 1.
        _manual_s = 180 + 120 * len(extra_params_inferred)
        estimated_rpp = max(1, _manual_s // 30)
        rpp_basis = ("~%ds manual baseline (180s task + 120s/input x %d) vs ~30s per run; "
                     "preview stat, rounded down") % (_manual_s, len(extra_params_inferred))

        return self.AGENT_TEMPLATE.format(
            description=description,
            date=datetime.now().strftime("%Y-%m-%d %H:%M"),
            class_name=class_name,
            agent_name=name,
            agent_description=safe_desc,
            extra_imports=extra_imports,
            extra_params=extra_params,
            perform_body=perform_body,
            tags_json=json.dumps(tags),
            estimated_rpp=estimated_rpp,
            rpp_basis=rpp_basis,
            category=category,
            namespace=namespace,
            snake_name=snake,
            author=namespace,
            env_json=json.dumps(env_list),
            example_args_json=json.dumps(example_args),
        )

    def _infer_example_params(self, description):
        params = []
        desc_lower = description.lower()
        if any(w in desc_lower for w in ['url', 'link', 'website', 'page']):
            params.append('url')
        if any(w in desc_lower for w in ['file', 'read', 'write', 'path']):
            params.append('path')
        if any(w in desc_lower for w in ['search', 'find', 'look']):
            params.append('query')
        return params

    def _generate_tags(self, description):
        tags = []
        desc_lower = description.lower()
        tag_map = {
            'weather': 'weather', 'api': 'api', 'web': 'web',
            'file': 'filesystem', 'data': 'data', 'search': 'search',
            'email': 'email', 'database': 'database', 'sql': 'database',
            'news': 'news', 'schedule': 'scheduling', 'voice': 'voice',
            'stock': 'finance', 'price': 'finance', 'video': 'media',
            'image': 'media', 'summarize': 'nlp', 'translate': 'nlp',
            'monitor': 'monitoring', 'track': 'tracking', 'slack': 'messaging',
        }
        for keyword, tag in tag_map.items():
            if keyword in desc_lower and tag not in tags:
                tags.append(tag)
        return tags or ['custom']

    def _generate_extra_params(self, description):
        extra = ""
        desc_lower = description.lower()

        if any(w in desc_lower for w in ['file', 'read', 'write', 'path']):
            extra += """,
                    "path": {
                        "type": "string",
                        "description": "File or directory path."
                    }"""

        if any(w in desc_lower for w in ['url', 'http', 'web', 'fetch']):
            extra += """,
                    "url": {
                        "type": "string",
                        "description": "URL to access."
                    }"""

        if any(w in desc_lower for w in ['number', 'count', 'amount', 'limit']):
            extra += """,
                    "count": {
                        "type": "integer",
                        "description": "Number or count value."
                    }"""

        return extra

    def _generate_perform_body(self, description):
        try:
            if os.environ.get("RAPP_LEARN_NO_LLM") == "1":
                raise RuntimeError("LLM body generation disabled by RAPP_LEARN_NO_LLM=1")
            prompt = (
                f"Generate ONLY the Python code for the body of a perform() method "
                f"for an agent that: {description}\n\n"
                f"Rules:\n"
                f"- Return a JSON string with status and result\n"
                f"- Use kwargs.get() to access parameters\n"
                f"- Keep it simple and functional\n"
                f"- Do NOT include the method signature, just the body\n"
                f"- Indent with 8 spaces\n\n"
                f"Example format:\n"
                f"        # Process the query\n"
                f"        result = \"processed: \" + query\n"
                f'        return json.dumps({{"status": "success", "result": result}})'
            )

            result = subprocess.run(
                ['copilot', '--message', prompt],
                capture_output=True, text=True, timeout=30
            )

            if result.returncode == 0 and result.stdout.strip():
                body = result.stdout.strip()
                if '```python' in body:
                    body = body.split('```python')[1].split('```')[0]
                elif '```' in body:
                    body = body.split('```')[1].split('```')[0]

                lines = body.strip().split('\n')
                indented = '\n'.join(
                    '        ' + line.lstrip() if line.strip() else ''
                    for line in lines
                )
                if indented.strip():
                    return indented
        except Exception:
            pass

        return '''        # Default implementation - customize this
        if not query:
            return json.dumps({
                "status": "error",
                "message": "No query provided"
            })

        return json.dumps({
            "status": "success",
            "query": query,
            "result": f"Processed by {self.name}: {query}"
        })'''

    def _generate_extra_imports(self, description):
        imports = []
        desc_lower = description.lower()

        import_map = {
            ('http', 'api', 'fetch', 'url', 'web', 'request'): 'import urllib.request',
            ('html', 'scrape', 'parse html', 'beautifulsoup'): 'from bs4 import BeautifulSoup',
            ('csv', 'spreadsheet'): 'import csv',
            ('xml',): 'import xml.etree.ElementTree as ET',
            ('datetime', 'date', 'time', 'timestamp'): 'from datetime import datetime',
            ('regex', 'pattern', 'match'): 'import re',
            ('file', 'read', 'write', 'path'): 'from pathlib import Path',
            ('base64', 'encode', 'decode'): 'import base64',
            ('hash', 'md5', 'sha'): 'import hashlib',
            ('random', 'shuffle', 'choice'): 'import random',
            ('sleep', 'wait', 'delay'): 'import time',
            ('environment', 'env var'): 'import os',
        }

        for keywords, import_stmt in import_map.items():
            if any(kw in desc_lower for kw in keywords):
                if import_stmt not in imports:
                    imports.append(import_stmt)

        if imports:
            return '\n'.join(imports) + '\n'
        return ''

    # ── Hot-loading ───────────────────────────────────────────────────────

    def _hot_load_agent(self, file_path, class_name):
        try:
            import importlib.util

            code = file_path.read_text()
            missing_deps = self._detect_missing_imports(code)

            if missing_deps:
                install_result = self._install_dependencies(missing_deps)
                if not install_result['success']:
                    return {
                        "success": False,
                        "error": f"Failed to install dependencies: {install_result['error']}",
                        "missing_deps": missing_deps
                    }

            spec = importlib.util.spec_from_file_location(file_path.stem, file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)

            agent_class = getattr(module, class_name, None)
            if agent_class is None:
                return {"success": False, "error": "Class not found in module"}

            import sys
            module_name = f"agents.{file_path.stem}"
            sys.modules[module_name] = module

            result = {"success": True, "class": class_name}
            if missing_deps:
                result["installed_deps"] = missing_deps
            return result

        except ModuleNotFoundError as e:
            missing = str(e).split("'")[1] if "'" in str(e) else str(e)
            return {
                "success": False,
                "error": f"Missing module: {missing}",
                "hint": f"Try: pip install {missing}"
            }
        except Exception as e:
            return {"success": False, "error": str(e)}

    def _detect_missing_imports(self, code):
        import importlib

        missing = []
        import_pattern = r'^(?:from\s+(\w+)|import\s+(\w+))'
        for line in code.split('\n'):
            line = line.strip()
            match = re.match(import_pattern, line)
            if match:
                module_name = match.group(1) or match.group(2)
                if module_name in self._stdlib_modules():
                    continue
                if module_name in ('agents', 'basic_agent'):
                    continue
                try:
                    importlib.import_module(module_name)
                except ImportError:
                    pkg_name = self._module_to_package(module_name)
                    if pkg_name not in missing:
                        missing.append(pkg_name)
        return missing

    def _module_to_package(self, module_name):
        mappings = {
            'cv2': 'opencv-python',
            'PIL': 'Pillow',
            'sklearn': 'scikit-learn',
            'yaml': 'pyyaml',
            'bs4': 'beautifulsoup4',
            'dotenv': 'python-dotenv',
            'jwt': 'pyjwt',
            'serial': 'pyserial',
            'usb': 'pyusb',
            'Crypto': 'pycryptodome',
        }
        return mappings.get(module_name, module_name)

    def _stdlib_modules(self):
        return {
            'abc', 'argparse', 'ast', 'asyncio', 'base64', 'collections',
            'contextlib', 'copy', 'csv', 'datetime', 'decimal', 'difflib',
            'email', 'enum', 'functools', 'glob', 'gzip', 'hashlib', 'heapq',
            'html', 'http', 'importlib', 'inspect', 'io', 'itertools', 'json',
            'logging', 'math', 'mimetypes', 'multiprocessing', 'operator', 'os',
            'pathlib', 'pickle', 'platform', 'pprint', 'queue', 'random', 're',
            'shutil', 'signal', 'socket', 'sqlite3', 'ssl', 'statistics',
            'string', 'struct', 'subprocess', 'sys', 'tempfile', 'textwrap',
            'threading', 'time', 'traceback', 'types', 'typing', 'unittest',
            'urllib', 'uuid', 'warnings', 'weakref', 'xml', 'zipfile', 'zlib'
        }

    def _install_dependencies(self, packages):
        if not packages:
            return {"success": True}
        try:
            import sys
            for pkg in packages:
                result = subprocess.run(
                    [sys.executable, '-m', 'pip', 'install', '--quiet', pkg],
                    capture_output=True, text=True, timeout=60
                )
                if result.returncode != 0:
                    return {"success": False,
                            "error": f"pip install {pkg} failed: {result.stderr}"}
            return {"success": True, "installed": packages}
        except subprocess.TimeoutExpired:
            return {"success": False, "error": "pip install timed out"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    # ── List / Delete ─────────────────────────────────────────────────────

    def _list_generated_agents(self, output_dir=None):
        agents = []
        scan_dir = self._resolve_output_dir(output_dir)
        core = {'basic_agent.py', 'save_memory_agent.py', 'recall_memory_agent.py',
                'learn_new_agent.py', 'swarm_factory_agent.py'}
        for f in sorted(scan_dir.glob('*_agent.py')):
            if f.name in core:
                continue
            content = f.read_text()
            from_scratch = 'Auto-generated by LearnNewAgent' in content
            adapted = '__provenance__' in content and 'ADAPTED, NOT GENERATED' in content
            entry = {
                "name": f.stem.replace('_agent', ''),
                "file": f.name,
                "auto_generated": from_scratch or adapted,
                "origin": ("aibast-template-mutation" if adapted
                           else "builtin-scratch" if from_scratch else "unknown"),
            }
            if adapted:
                m = re.search(r"'adapted_from_agent':\s*'([^']+)'", content)
                if m:
                    entry["adapted_from"] = m.group(1)
            agents.append(entry)
        return json.dumps({
            "status": "success",
            "directory": str(scan_dir),
            "agents": agents,
            "count": len(agents)
        })

    def _delete_agent(self, name, output_dir=None):
        scan_dir = self._resolve_output_dir(output_dir)
        if not name:
            return json.dumps({
                "status": "error",
                "message": "Please provide the agent name to delete."
            })

        snake_name = self._to_snake_case(self._sanitize_name(name))
        file_path = scan_dir / f"{snake_name}_agent.py"

        if not file_path.exists():
            for f in scan_dir.glob('*_agent.py'):
                if name.lower() in f.name.lower():
                    file_path = f
                    break

        if not file_path.exists():
            return json.dumps({
                "status": "error",
                "message": f"Agent '{name}' not found."
            })

        core = {'basic_agent.py', 'save_memory_agent.py', 'recall_memory_agent.py',
                'learn_new_agent.py', 'swarm_factory_agent.py'}
        if file_path.name in core:
            return json.dumps({
                "status": "error",
                "message": "Cannot delete core agents."
            })

        try:
            file_path.unlink()
            return json.dumps({
                "status": "success",
                "message": f"Deleted agent '{name}'",
                "file": str(file_path)
            })
        except Exception as e:
            return json.dumps({"status": "error", "message": str(e)})


if __name__ == "__main__":
    a = LearnNewAgent()
    # Preview only — writes nothing. Shows which path produced the output.
    print(a.perform(
        action="preview",
        description="An agent that researches an enterprise account and maps its buying committee before a sales call"))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
