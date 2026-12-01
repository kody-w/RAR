---
name: "rar-rapp-learn-new"
description: "Creates new single-file RAPP agents by adapting a real published agent from the public microsoft/aibast-agents-library (sha256-verified, MIT-attributed, mutated not regenerated); or, with source='chat', saves an agent the chat model wrote only after its own test call passes; built-in scratch templates remain as an explicit fallback."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/learn_new", "rar_sha256": "dc62184c0c378247bfa524e2a3ba48841d2c5941ca82d6971ce5322dc946fbe9", "source_kind": "rar-agent", "source_commit": "f4cb77c8f5035ba93e4e4ef206623401bfa9ad54", "version": "3.5.0", "author": "RAPP", "tags": ["meta", "generator", "scaffolding", "learn", "swarm", "templates", "aibast"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@rapp/learn_new`. The original RAPP
agent is preserved byte-for-byte in `learn_new_agent.py` and in the RCI capsule.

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
