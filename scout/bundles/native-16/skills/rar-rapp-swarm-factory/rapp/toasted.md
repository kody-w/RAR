---
name: "rar-rapp-swarm-factory"
description: "Generate, build, install, list, and uninstall RAPP swarms.\n\nA SWARM is a multi-persona pipeline collapsed into ONE shareable agent file \u2014 like BookFactory (Writer\u2192Editor\u2192CEO\u2192Publisher\u2192Reviewer all inlined as _Internal* classes behind one public entrypoint). Each persona has its own SOUL/system prompt; deterministic Python in perform() orchestrates them \u2014 the LLM calls are leaf nodes, the control flow is code.\n\nROLE BOUNDARY:\n \u2022 Single one-shot agent (fetch xkcd, roll dice) \u2192 LearnNew with action='create'. Do NOT use SwarmFactory.\n \u2022 Multi-persona converged singleton (research\u2192write\u2192critique, write\u2192edit\u2192publish) \u2192 SwarmFactory.generate.\n \u2022 Existing multi-file agents to collapse into one shippable file \u2192 SwarmFactory.build.\n\nActions:\n \u2022 'generate' \u2014 Design a BRAND-NEW converged swarm. YOU (the LLM) compose the full Python source \u2014 multiple _Internal persona classes (each with its own SOUL) plus ONE public composite \u2014 and pass it as 'agent_code'. Hot-loads on the next request. If the request is single-persona, REFUSE and route to LearnNew.create.\n \u2022 'build' \u2014 Converge existing local agents into a singleton .py.\n \u2022 'list' / 'install' / 'uninstall' \u2014 RAPP Store catalog ops.\n\nHARD RULES for generated swarm code (each maps to a shipped pattern in @rarbookworld/bookfactory v0.4 \u2014 read it as the exemplar):\n 1. ERRORS ARE DATA, NEVER CONTENT. _post retries once on 429/5xx/network then RAISES RuntimeError. perform() wraps the pipeline in ONE try/except and returns json.dumps({'status':'error','failed_stage':...,'completed_stages':[...]}). NEVER return '(LLM HTTP ...)' strings \u2014 the next persona would edit the error as if it were prose and every downstream call burns on garbage.\n 2. GATES ACTUALLY GATE. When a persona renders a verdict (ship/hold, a score), obtain it via _llm_json (stdlib parse + required-keys check + one re-prompt-with-the-error) and BRANCH on it in code; honor 'hold' by halting with a partial report. Use _llm_json ONLY for verdict-shaped outputs \u2014 prose stages stay raw text (JSON-wrapping a draft corrupts code fences and voice).\n 3. PER-RUN WORKSPACE. Artifacts go under a fresh subdir per run (timestamp+uuid). The brainstem serves requests threaded; fixed paths make concurrent runs clobber each other.\n 4. STATIC BOUNDS. Every revision/retry cycle is capped by a hard-coded constant, and a run-scoped counter inside _llm_call refuses past _MAX_LLM_CALLS with a clear error. Refusal is a feature.\n 5. PARALLEL ONLY WHEN SAFE. If \u22652 stages consume the SAME input and NEITHER writes a shared memory GUID, you may inline a 6-line ThreadPoolExecutor helper (cap 3 branches). Personas sharing a memory GUID must stay sequential \u2014 the local storage shim has no file locking, so concurrent writers lose updates.\n 6. TIERING IS OPPORTUNISTIC. _llm_call(soul, prompt, tier=None); tier='small' reads AZURE_OPENAI_DEPLOYMENT_SMALL / OPENAI_MODEL_SMALL when set and silently falls back to the primary deployment. Never hard-code a literal model name \u2014 on Azure the 'model' is a per-tenant deployment name; a baked-in id 404s on every box but the author's.\n\nMemory architecture (each swarm picks its own):\nPersonas use AzureFileStorageManager().set_memory_context(<guid>) to read/write a NAMESPACED memory file. Strategies:\n \u2022 SHARED \u2014 one _SWARM_MEMORY_GUID = '<slug>-shared-v1' module constant; every persona uses it (researcher\u2192writer pipelines).\n \u2022 SEGMENTED \u2014 per-persona GUID constants (a critic that must review fresh, with no prior bias).\n \u2022 MIXED \u2014 shared GUID for coordinating personas, private for the isolated ones. \u2022 USER-SCOPED \u2014 pipe the caller's user_guid through.  \u2022 EPHEMERAL \u2014 don't import the storage manager at all.\nBake GUIDs as MODULE CONSTANTS at code-write time (deterministic and portable). Remember rule 5: shared-GUID personas never run in parallel.\n\nRequired shape for 'generate':\n    from agents.basic_agent import BasicAgent\n    import json, os, time, uuid, threading, urllib.request, urllib.error\n\n    __manifest__ = {\"schema\": \"rapp-agent/1.0\", \"name\": \"@user/<slug>\",\n                     \"version\": \"0.1.0\",\n                     \"tags\": [\"composite\", \"swarm-factory-generated\"],\n                     \"delegates_to_inlined\": [\"<persona1>\", \"<persona2>\"]}\n\n    _MAX_LLM_CALLS = 30   # static bound (rule 4)\n    _SOUL_RESEARCHER = \"You are a researcher...\"  # one SOUL per persona\n    _SOUL_WRITER     = \"You are a writer...\"\n    _SOUL_CRITIC     = \"You are a brutal critic...\"\n\n    _calls = {\"n\": 0}; _lock = threading.Lock()\n    def _llm_call(soul, prompt, tier=None):\n        with _lock:\n            _calls[\"n\"] += 1\n            if _calls[\"n\"] > _MAX_LLM_CALLS:\n                raise RuntimeError(f\"call budget exceeded ({_MAX_LLM_CALLS})\")\n        msgs = [{\"role\": \"system\", \"content\": soul},\n                {\"role\": \"user\", \"content\": prompt}]\n        ep, key = os.environ.get(\"AZURE_OPENAI_ENDPOINT\", \"\"),\\\n                  os.environ.get(\"AZURE_OPENAI_API_KEY\", \"\")\n        dep = os.environ.get(\"AZURE_OPENAI_DEPLOYMENT\", \"\")\n        if tier == \"small\":\n            dep = os.environ.get(\"AZURE_OPENAI_DEPLOYMENT_SMALL\") or dep  # graceful fallback (rule 6)\n        if ep and key:\n            url = ep.rstrip(\"/\") + f\"/openai/deployments/{dep}/chat/completions?api-version=2025-01-01-preview\"\n            return _post(url, {\"messages\": msgs, \"model\": dep},\n                          {\"Content-Type\": \"application/json\", \"api-key\": key})\n        if os.environ.get(\"OPENAI_API_KEY\"):\n            m = os.environ.get(\"OPENAI_MODEL\", \"gpt-4o\")\n            if tier == \"small\": m = os.environ.get(\"OPENAI_MODEL_SMALL\") or m\n            return _post(\"https://api.openai.com/v1/chat/completions\",\n                          {\"model\": m, \"messages\": msgs},\n                          {\"Content-Type\": \"application/json\",\n                           \"Authorization\": \"Bearer \" + os.environ[\"OPENAI_API_KEY\"]})\n        raise RuntimeError(\"no LLM configured\")  # raise \u2014 never return error text (rule 1)\n\n    def _post(url, body, headers):\n        for attempt in (1, 2):\n            req = urllib.request.Request(url, data=json.dumps(body).encode(\"utf-8\"),\n                                          headers=headers, method=\"POST\")\n            try:\n                with urllib.request.urlopen(req, timeout=120) as r:\n                    c = json.loads(r.read().decode(\"utf-8\")).get(\"choices\") or []\n                return (c[0][\"message\"].get(\"content\") or \"\") if c else \"\"\n            except urllib.error.HTTPError as e:\n                if (e.code == 429 or e.code >= 500) and attempt == 1:\n                    time.sleep(2); continue\n                raise RuntimeError(f\"LLM HTTP {e.code}\")\n            except urllib.error.URLError as e:\n                if attempt == 1: time.sleep(2); continue\n                raise RuntimeError(f\"LLM network error: {e}\")\n\n    def _llm_json(soul, prompt, required_keys, retries=1):  # verdicts ONLY (rule 2)\n        err = \"\"\n        for _ in range(retries + 1):\n            nudge = f\"\\nPrevious reply invalid ({err}); reply with ONLY the JSON object.\" if err else \"\"\n            raw = _llm_call(soul, prompt + \"\\nReply with ONLY a JSON object with keys: \"\n                            + \", \".join(required_keys) + nudge)\n            s, e = raw.find(\"{\"), raw.rfind(\"}\")\n            try:\n                obj = json.loads(raw[s:e + 1])\n            except ValueError as ex:\n                err = str(ex); continue\n            if all(k in obj for k in required_keys):\n                return obj\n            err = \"missing keys\"\n        raise RuntimeError(\"structured handoff failed: \" + err)\n\n    # _Internal prefix keeps personas out of *Agent auto-discovery.\n    class _InternalResearcher:\n        def perform(self, topic): return _llm_call(_SOUL_RESEARCHER, topic)\n    class _InternalWriter:\n        def perform(self, research): return _llm_call(_SOUL_WRITER, research)\n    class _InternalCritic:  # renders a verdict the orchestrator branches on\n        def verdict(self, draft):\n            return _llm_json(_SOUL_CRITIC, \"Judge this draft:\\n\" + draft +\n                '\\n\"verdict\" is \"ship\" or \"revise\"; \"note\" is one sentence.',\n                [\"verdict\", \"note\"])\n\n    class <PascalCase>Agent(BasicAgent):\n        def __init__(self):\n            self.name = \"<PascalCase>\"\n            self.metadata = {\"name\": \"<PascalCase>\",\n                             \"description\": \"<what the swarm does \u2014 one line>\",\n                             \"parameters\": {\"type\": \"object\",\n                                            \"properties\": {\"topic\": {\"type\": \"string\"}},\n                                            \"required\": [\"topic\"]}}\n            super().__init__(self.name, self.metadata)\n        def perform(self, topic=\"\", **kwargs):\n            ws = os.path.join(\"/tmp/<slug>\",  # per-run dir (rule 3)\n                              time.strftime(\"%Y%m%dT%H%M%S\") + \"-\" + uuid.uuid4().hex[:6])\n            os.makedirs(ws, exist_ok=True)\n            stage = \"start\"\n            try:\n                stage = \"researcher\"; research = _InternalResearcher().perform(topic)\n                stage = \"writer\";     draft = _InternalWriter().perform(research)\n                stage = \"critic\";     v = _InternalCritic().verdict(draft)\n                if v[\"verdict\"] != \"ship\":  # the gate is real (rule 2)\n                    return json.dumps({\"status\": \"held\", \"reason\": v[\"note\"],\n                                       \"draft\": draft, \"workspace\": ws})\n                return json.dumps({\"status\": \"ok\", \"final\": draft, \"workspace\": ws})\n            except RuntimeError as e:  # errors are data (rule 1)\n                return json.dumps({\"status\": \"error\", \"failed_stage\": stage,\n                                   \"message\": str(e), \"workspace\": ws})"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/swarm_factory_agent", "rar_sha256": "54ef914e46c15b4127235a1e17dd3a1d0257fbae0f9cede71a33173d52da4d93", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "0.3.1", "author": "RAPP", "tags": ["meta", "build", "singleton", "swarm-factory", "store"]}
---

swarm_factory_agent.py — Build, install, generate, and manage RAPP swarms.

Actions:
  generate  — Design a brand-new single-file agent from scratch and persist it
  build     — Converge existing local agents into a single shareable .py singleton
  list      — Show available swarms in the RAPP Store
  install   — Pull a swarm from the RAPP Store into your agents/ dir
  uninstall — Remove an installed swarm

Usage:
  "Build me an agent that fetches today's NYT front page and summarizes it" → generate
  "Package my agents as a swarm called SalesBot"                            → build
  "What swarms are available in the RAPP Store?"                            → list
  "Install the BookFactory swarm"                                           → install
  "Uninstall BookFactory"                                                   → uninstall

v0.3.0: the generate contract teaches the orchestration-harness hard rules —
errors raise (never flow downstream as prose), verdicts are structured and
actually gate, per-run workspaces, statically bounded cycles with a run
budget, parallel only for stateless same-input stages, opportunistic small-
model tiering with graceful fallback. Also fixes the build-mode manifest
name bug (built singletons previously claimed to BE the factory).

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "generate (design+persist a new agent), build (package locals into a singleton), list (browse store), install (pull from store), uninstall (remove)",
      "enum": [
        "generate",
        "build",
        "list",
        "install",
        "uninstall"
      ],
      "type": "string"
    },
    "agent_code": {
      "description": "REQUIRED for 'generate'. Full Python source for the new agent, top to bottom \u2014 imports, __manifest__ dict, the BasicAgent subclass with __init__/metadata/perform. Will be syntax-checked and contract-checked before persistence.",
      "type": "string"
    },
    "description": {
      "description": "One-line description of what this agent/swarm does. Used in the agent's manifest and in the LLM-facing description so the LLM knows when to call it.",
      "type": "string"
    },
    "exclude": {
      "description": "For 'build' only: comma-separated agent names to exclude. Built-in memory/factory agents are excluded automatically.",
      "type": "string"
    },
    "swarm_name": {
      "description": "PascalCase name for the new agent/swarm (generate, build) OR the swarm id/name (install, uninstall). Example: 'NytSummarizer'",
      "type": "string"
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `swarm_factory_agent.py` and embedded as the fenced Python below (sha256 54ef914e46c15b41…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `swarm_factory_agent.py` first:

```bash
python3 swarm_factory_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 swarm_factory_agent.py   # or on stdin
python3 swarm_factory_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/swarm_factory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/swarm_factory_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/swarm_factory_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
swarm_factory_agent.py — Build, install, generate, and manage RAPP swarms.

Actions:
  generate  — Design a brand-new single-file agent from scratch and persist it
  build     — Converge existing local agents into a single shareable .py singleton
  list      — Show available swarms in the RAPP Store
  install   — Pull a swarm from the RAPP Store into your agents/ dir
  uninstall — Remove an installed swarm

Usage:
  "Build me an agent that fetches today's NYT front page and summarizes it" → generate
  "Package my agents as a swarm called SalesBot"                            → build
  "What swarms are available in the RAPP Store?"                            → list
  "Install the BookFactory swarm"                                           → install
  "Uninstall BookFactory"                                                   → uninstall

v0.3.0: the generate contract teaches the orchestration-harness hard rules —
errors raise (never flow downstream as prose), verdicts are structured and
actually gate, per-run workspaces, statically bounded cycles with a run
budget, parallel only for stateless same-input stages, opportunistic small-
model tiering with graceful fallback. Also fixes the build-mode manifest
name bug (built singletons previously claimed to BE the factory).
"""

from agents.basic_agent import BasicAgent
import ast
import os
import re
import json
import hashlib
import glob
import urllib.request
import urllib.error


RAPP_STORE_CATALOG_URL = "https://raw.githubusercontent.com/kody-w/RAPP/main/rapp_store/index.json"

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/swarm_factory_agent",
    "display_name": "SwarmFactory",
    "description": "Generates, builds, installs, and uninstalls RAPP swarms \u2014 converging local agents into single shareable .py files via the RAPP Store catalog.",
    "author": "RAPP",
    "version": "0.3.1",
    "tags": ["meta", "build", "singleton", "swarm-factory", "store"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "list"}},
}


class SwarmFactoryAgent(BasicAgent):
    def __init__(self):
        self.name = "SwarmFactory"
        self.metadata = {
            "name": "SwarmFactory",
            "description": (
                "Generate, build, install, list, and uninstall RAPP swarms.\n\n"
                "A SWARM is a multi-persona pipeline collapsed into ONE shareable "
                "agent file — like BookFactory (Writer→Editor→CEO→Publisher→Reviewer "
                "all inlined as _Internal* classes behind one public entrypoint). "
                "Each persona has its own SOUL/system prompt; deterministic Python "
                "in perform() orchestrates them — the LLM calls are leaf nodes, the "
                "control flow is code.\n\n"
                "ROLE BOUNDARY:\n"
                " • Single one-shot agent (fetch xkcd, roll dice) → LearnNew with "
                "action='create'. Do NOT use SwarmFactory.\n"
                " • Multi-persona converged singleton (research→write→critique, "
                "write→edit→publish) → SwarmFactory.generate.\n"
                " • Existing multi-file agents to collapse into one shippable file "
                "→ SwarmFactory.build.\n\n"
                "Actions:\n"
                " • 'generate' — Design a BRAND-NEW converged swarm. YOU (the LLM) "
                "compose the full Python source — multiple _Internal persona classes "
                "(each with its own SOUL) plus ONE public composite — and pass it as "
                "'agent_code'. Hot-loads on the next request. If the request is "
                "single-persona, REFUSE and route to LearnNew.create.\n"
                " • 'build' — Converge existing local agents into a singleton .py.\n"
                " • 'list' / 'install' / 'uninstall' — RAPP Store catalog ops.\n\n"
                "HARD RULES for generated swarm code (each maps to a shipped pattern "
                "in @rarbookworld/bookfactory v0.4 — read it as the exemplar):\n"
                " 1. ERRORS ARE DATA, NEVER CONTENT. _post retries once on 429/5xx/"
                "network then RAISES RuntimeError. perform() wraps the pipeline in "
                "ONE try/except and returns json.dumps({'status':'error',"
                "'failed_stage':...,'completed_stages':[...]}). NEVER return "
                "'(LLM HTTP ...)' strings — the next persona would edit the error "
                "as if it were prose and every downstream call burns on garbage.\n"
                " 2. GATES ACTUALLY GATE. When a persona renders a verdict (ship/"
                "hold, a score), obtain it via _llm_json (stdlib parse + required-"
                "keys check + one re-prompt-with-the-error) and BRANCH on it in "
                "code; honor 'hold' by halting with a partial report. Use _llm_json "
                "ONLY for verdict-shaped outputs — prose stages stay raw text "
                "(JSON-wrapping a draft corrupts code fences and voice).\n"
                " 3. PER-RUN WORKSPACE. Artifacts go under a fresh subdir per run "
                "(timestamp+uuid). The brainstem serves requests threaded; fixed "
                "paths make concurrent runs clobber each other.\n"
                " 4. STATIC BOUNDS. Every revision/retry cycle is capped by a hard-"
                "coded constant, and a run-scoped counter inside _llm_call refuses "
                "past _MAX_LLM_CALLS with a clear error. Refusal is a feature.\n"
                " 5. PARALLEL ONLY WHEN SAFE. If ≥2 stages consume the SAME input "
                "and NEITHER writes a shared memory GUID, you may inline a 6-line "
                "ThreadPoolExecutor helper (cap 3 branches). Personas sharing a "
                "memory GUID must stay sequential — the local storage shim has no "
                "file locking, so concurrent writers lose updates.\n"
                " 6. TIERING IS OPPORTUNISTIC. _llm_call(soul, prompt, tier=None); "
                "tier='small' reads AZURE_OPENAI_DEPLOYMENT_SMALL / "
                "OPENAI_MODEL_SMALL when set and silently falls back to the primary "
                "deployment. Never hard-code a literal model name — on Azure the "
                "'model' is a per-tenant deployment name; a baked-in id 404s on "
                "every box but the author's.\n\n"
                "Memory architecture (each swarm picks its own):\n"
                "Personas use AzureFileStorageManager().set_memory_context(<guid>) "
                "to read/write a NAMESPACED memory file. Strategies:\n"
                " • SHARED — one _SWARM_MEMORY_GUID = '<slug>-shared-v1' module "
                "constant; every persona uses it (researcher→writer pipelines).\n"
                " • SEGMENTED — per-persona GUID constants (a critic that must "
                "review fresh, with no prior bias).\n"
                " • MIXED — shared GUID for coordinating personas, private for the "
                "isolated ones. • USER-SCOPED — pipe the caller's user_guid through. "
                " • EPHEMERAL — don't import the storage manager at all.\n"
                "Bake GUIDs as MODULE CONSTANTS at code-write time (deterministic "
                "and portable). Remember rule 5: shared-GUID personas never run in "
                "parallel.\n\n"
                "Required shape for 'generate':\n"
                "    from agents.basic_agent import BasicAgent\n"
                "    import json, os, time, uuid, threading, urllib.request, urllib.error\n\n"
                "    __manifest__ = {\"schema\": \"rapp-agent/1.0\", \"name\": \"@user/<slug>\",\n"
                "                     \"version\": \"0.1.0\",\n"
                "                     \"tags\": [\"composite\", \"swarm-factory-generated\"],\n"
                "                     \"delegates_to_inlined\": [\"<persona1>\", \"<persona2>\"]}\n\n"
                "    _MAX_LLM_CALLS = 30   # static bound (rule 4)\n"
                "    _SOUL_RESEARCHER = \"You are a researcher...\"  # one SOUL per persona\n"
                "    _SOUL_WRITER     = \"You are a writer...\"\n"
                "    _SOUL_CRITIC     = \"You are a brutal critic...\"\n\n"
                "    _calls = {\"n\": 0}; _lock = threading.Lock()\n"
                "    def _llm_call(soul, prompt, tier=None):\n"
                "        with _lock:\n"
                "            _calls[\"n\"] += 1\n"
                "            if _calls[\"n\"] > _MAX_LLM_CALLS:\n"
                "                raise RuntimeError(f\"call budget exceeded ({_MAX_LLM_CALLS})\")\n"
                "        msgs = [{\"role\": \"system\", \"content\": soul},\n"
                "                {\"role\": \"user\", \"content\": prompt}]\n"
                "        ep, key = os.environ.get(\"AZURE_OPENAI_ENDPOINT\", \"\"),\\\n"
                "                  os.environ.get(\"AZURE_OPENAI_API_KEY\", \"\")\n"
                "        dep = os.environ.get(\"AZURE_OPENAI_DEPLOYMENT\", \"\")\n"
                "        if tier == \"small\":\n"
                "            dep = os.environ.get(\"AZURE_OPENAI_DEPLOYMENT_SMALL\") or dep  # graceful fallback (rule 6)\n"
                "        if ep and key:\n"
                "            url = ep.rstrip(\"/\") + f\"/openai/deployments/{dep}/chat/completions?api-version=2025-01-01-preview\"\n"
                "            return _post(url, {\"messages\": msgs, \"model\": dep},\n"
                "                          {\"Content-Type\": \"application/json\", \"api-key\": key})\n"
                "        if os.environ.get(\"OPENAI_API_KEY\"):\n"
                "            m = os.environ.get(\"OPENAI_MODEL\", \"gpt-4o\")\n"
                "            if tier == \"small\": m = os.environ.get(\"OPENAI_MODEL_SMALL\") or m\n"
                "            return _post(\"https://api.openai.com/v1/chat/completions\",\n"
                "                          {\"model\": m, \"messages\": msgs},\n"
                "                          {\"Content-Type\": \"application/json\",\n"
                "                           \"Authorization\": \"Bearer \" + os.environ[\"OPENAI_API_KEY\"]})\n"
                "        raise RuntimeError(\"no LLM configured\")  # raise — never return error text (rule 1)\n\n"
                "    def _post(url, body, headers):\n"
                "        for attempt in (1, 2):\n"
                "            req = urllib.request.Request(url, data=json.dumps(body).encode(\"utf-8\"),\n"
                "                                          headers=headers, method=\"POST\")\n"
                "            try:\n"
                "                with urllib.request.urlopen(req, timeout=120) as r:\n"
                "                    c = json.loads(r.read().decode(\"utf-8\")).get(\"choices\") or []\n"
                "                return (c[0][\"message\"].get(\"content\") or \"\") if c else \"\"\n"
                "            except urllib.error.HTTPError as e:\n"
                "                if (e.code == 429 or e.code >= 500) and attempt == 1:\n"
                "                    time.sleep(2); continue\n"
                "                raise RuntimeError(f\"LLM HTTP {e.code}\")\n"
                "            except urllib.error.URLError as e:\n"
                "                if attempt == 1: time.sleep(2); continue\n"
                "                raise RuntimeError(f\"LLM network error: {e}\")\n\n"
                "    def _llm_json(soul, prompt, required_keys, retries=1):  # verdicts ONLY (rule 2)\n"
                "        err = \"\"\n"
                "        for _ in range(retries + 1):\n"
                "            nudge = f\"\\nPrevious reply invalid ({err}); reply with ONLY the JSON object.\" if err else \"\"\n"
                "            raw = _llm_call(soul, prompt + \"\\nReply with ONLY a JSON object with keys: \"\n"
                "                            + \", \".join(required_keys) + nudge)\n"
                "            s, e = raw.find(\"{\"), raw.rfind(\"}\")\n"
                "            try:\n"
                "                obj = json.loads(raw[s:e + 1])\n"
                "            except ValueError as ex:\n"
                "                err = str(ex); continue\n"
                "            if all(k in obj for k in required_keys):\n"
                "                return obj\n"
                "            err = \"missing keys\"\n"
                "        raise RuntimeError(\"structured handoff failed: \" + err)\n\n"
                "    # _Internal prefix keeps personas out of *Agent auto-discovery.\n"
                "    class _InternalResearcher:\n"
                "        def perform(self, topic): return _llm_call(_SOUL_RESEARCHER, topic)\n"
                "    class _InternalWriter:\n"
                "        def perform(self, research): return _llm_call(_SOUL_WRITER, research)\n"
                "    class _InternalCritic:  # renders a verdict the orchestrator branches on\n"
                "        def verdict(self, draft):\n"
                "            return _llm_json(_SOUL_CRITIC, \"Judge this draft:\\n\" + draft +\n"
                "                '\\n\"verdict\" is \"ship\" or \"revise\"; \"note\" is one sentence.',\n"
                "                [\"verdict\", \"note\"])\n\n"
                "    class <PascalCase>Agent(BasicAgent):\n"
                "        def __init__(self):\n"
                "            self.name = \"<PascalCase>\"\n"
                "            self.metadata = {\"name\": \"<PascalCase>\",\n"
                "                             \"description\": \"<what the swarm does — one line>\",\n"
                "                             \"parameters\": {\"type\": \"object\",\n"
                "                                            \"properties\": {\"topic\": {\"type\": \"string\"}},\n"
                "                                            \"required\": [\"topic\"]}}\n"
                "            super().__init__(self.name, self.metadata)\n"
                "        def perform(self, topic=\"\", **kwargs):\n"
                "            ws = os.path.join(\"/tmp/<slug>\",  # per-run dir (rule 3)\n"
                "                              time.strftime(\"%Y%m%dT%H%M%S\") + \"-\" + uuid.uuid4().hex[:6])\n"
                "            os.makedirs(ws, exist_ok=True)\n"
                "            stage = \"start\"\n"
                "            try:\n"
                "                stage = \"researcher\"; research = _InternalResearcher().perform(topic)\n"
                "                stage = \"writer\";     draft = _InternalWriter().perform(research)\n"
                "                stage = \"critic\";     v = _InternalCritic().verdict(draft)\n"
                "                if v[\"verdict\"] != \"ship\":  # the gate is real (rule 2)\n"
                "                    return json.dumps({\"status\": \"held\", \"reason\": v[\"note\"],\n"
                "                                       \"draft\": draft, \"workspace\": ws})\n"
                "                return json.dumps({\"status\": \"ok\", \"final\": draft, \"workspace\": ws})\n"
                "            except RuntimeError as e:  # errors are data (rule 1)\n"
                "                return json.dumps({\"status\": \"error\", \"failed_stage\": stage,\n"
                "                                   \"message\": str(e), \"workspace\": ws})"
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["generate", "build", "list", "install", "uninstall"],
                        "description": "generate (design+persist a new agent), build (package locals into a singleton), list (browse store), install (pull from store), uninstall (remove)"
                    },
                    "swarm_name": {
                        "type": "string",
                        "description": "PascalCase name for the new agent/swarm (generate, build) OR the swarm id/name (install, uninstall). Example: 'NytSummarizer'"
                    },
                    "description": {
                        "type": "string",
                        "description": "One-line description of what this agent/swarm does. Used in the agent's manifest and in the LLM-facing description so the LLM knows when to call it."
                    },
                    "agent_code": {
                        "type": "string",
                        "description": "REQUIRED for 'generate'. Full Python source for the new agent, top to bottom — imports, __manifest__ dict, the BasicAgent subclass with __init__/metadata/perform. Will be syntax-checked and contract-checked before persistence."
                    },
                    "exclude": {
                        "type": "string",
                        "description": "For 'build' only: comma-separated agent names to exclude. Built-in memory/factory agents are excluded automatically."
                    }
                },
                "required": ["action"]
            }
        }
        super().__init__(self.name, self.metadata)

    def _fetch_catalog(self):
        req = urllib.request.Request(RAPP_STORE_CATALOG_URL,
                                     headers={"User-Agent": "RAPP-SwarmFactory/0.3"})
        resp = urllib.request.urlopen(req, timeout=10)
        return json.loads(resp.read().decode())

    def _list_swarms(self):
        cat = self._fetch_catalog()
        rapps = cat.get("rapplications", [])
        swarms = [r for r in rapps
                  if (r.get("produced_by", {}).get("source_files_collapsed", 0) > 1
                      and not r.get("egg_url"))]
        results = []
        for s in swarms:
            results.append({
                "id": s.get("id"),
                "name": s.get("display_name") or s.get("name") or s.get("id"),
                "description": s.get("description", ""),
                "version": s.get("version", ""),
                "agents_collapsed": s.get("produced_by", {}).get("source_files_collapsed", 0),
                "singleton_filename": s.get("singleton_filename", ""),
            })
        return json.dumps({
            "status": "ok",
            "action": "list",
            "swarms": results,
            "count": len(results),
            "message": f"Found {len(results)} swarm(s) in the RAPP Store.",
        })

    def _install_swarm(self, swarm_name):
        if not swarm_name:
            return json.dumps({"status": "error",
                               "message": "Provide swarm_name to install (e.g. 'bookfactory')."})
        agents_dir = os.environ.get("AGENTS_PATH",
                        os.path.join(os.path.dirname(os.path.abspath(__file__))))
        cat = self._fetch_catalog()
        rapps = cat.get("rapplications", [])
        lookup = swarm_name.lower().replace(" ", "").replace("-", "").replace("_", "")
        entry = None
        for r in rapps:
            rid = (r.get("id") or "").lower().replace("-", "").replace("_", "")
            rname = (r.get("display_name") or r.get("name") or "").lower().replace(" ", "").replace("-", "").replace("_", "")
            if lookup in (rid, rname):
                entry = r
                break
        if not entry:
            return json.dumps({"status": "error",
                               "message": f"Swarm '{swarm_name}' not found in the RAPP Store."})
        url = entry.get("singleton_url")
        fname = entry.get("singleton_filename")
        if not url or not fname:
            return json.dumps({"status": "error",
                               "message": f"Catalog entry for '{swarm_name}' is missing singleton_url or filename."})
        req = urllib.request.Request(url, headers={"User-Agent": "RAPP-SwarmFactory/0.3"})
        body = urllib.request.urlopen(req, timeout=15).read()
        dest = os.path.join(agents_dir, fname)
        os.makedirs(agents_dir, exist_ok=True)
        with open(dest, "wb") as f:
            f.write(body)
        return json.dumps({
            "status": "ok",
            "action": "install",
            "id": entry.get("id"),
            "filename": fname,
            "bytes": len(body),
            "destination": dest,
            "message": f"Installed '{entry.get('display_name') or entry.get('name') or entry.get('id')}' → agents/{fname} ({len(body)} bytes). It will load on the next request.",
        })

    def _generate_swarm(self, swarm_name, description, agent_code):
        # Validation gauntlet — refuse to write a file that won't load
        # cleanly. Every failure here returns a structured error the LLM
        # can read and retry with corrections, instead of "your agent
        # silently doesn't show up after restart" (the worst UX).
        if not swarm_name or not isinstance(swarm_name, str):
            return json.dumps({"status": "error",
                "message": "Provide swarm_name (PascalCase, e.g. 'NytSummarizer')."})
        if not agent_code or not isinstance(agent_code, str):
            return json.dumps({"status": "error",
                "message": "Provide agent_code — the full Python source for the new agent."})

        # Syntax check first — cheapest fail.
        try:
            tree = ast.parse(agent_code)
        except SyntaxError as e:
            return json.dumps({"status": "error",
                "message": f"agent_code has a SyntaxError on line {e.lineno}: {e.msg}",
                "lineno": e.lineno, "offset": e.offset})

        # Contract check: must define at least one class and a perform()
        # method on it. We don't enforce the BasicAgent base class via AST
        # because the import path could be aliased; the brainstem's loader
        # is the final word on whether it's a valid agent.
        classes = [n for n in tree.body if isinstance(n, ast.ClassDef)]
        if not classes:
            return json.dumps({"status": "error",
                "message": "agent_code defines no classes. The agent must be a class extending BasicAgent."})

        # Role boundary: SwarmFactory.generate is for CONVERGED SWARMS
        # (multi-persona composites — BookFactory pattern). Single-class
        # one-shot agents (fetch xkcd, roll dice) belong to LearnNew.create.
        # Refuse here so the LLM gets a clear pointer to the right tool
        # instead of silently producing a non-swarm via the swarm-shaped
        # path. The "swarm" name actually means something this way.
        if len(classes) < 2:
            return json.dumps({"status": "error",
                "message": (
                    "agent_code has only one class — that's a single-persona "
                    "agent, not a swarm. SwarmFactory.generate is for converged "
                    "multi-persona pipelines (BookFactory pattern: Writer→Editor"
                    "→CEO→Publisher→Reviewer all inlined). For a single one-shot "
                    "agent, call the LearnNew tool with action='create' instead."
                ),
                "hint": "If this really IS a multi-persona swarm, split the work "
                        "into _Internal<Role> classes (one per persona) plus one "
                        "public BasicAgent composite that orchestrates them.",
                "class_count": len(classes)})
        has_perform = any(
            isinstance(m, ast.FunctionDef) and m.name == "perform"
            for c in classes for m in c.body
        )
        if not has_perform:
            return json.dumps({"status": "error",
                "message": "No class defines perform(**kwargs). The brainstem won't know how to call this agent."})
        has_manifest = any(
            isinstance(n, ast.Assign)
            and any(isinstance(t, ast.Name) and t.id == "__manifest__" for t in n.targets)
            for n in tree.body
        )

        # Non-blocking lint against the hard rules — surfaced so the LLM
        # can self-correct on the next generate, but legacy-shaped code
        # still persists (graceful, not punitive).
        warnings = []
        if '"(LLM HTTP' in agent_code or "'(LLM HTTP" in agent_code:
            warnings.append(
                "legacy error-as-prose pattern detected ('(LLM HTTP ...' string). "
                "Hard rule 1: _post should RAISE after one retry; perform() catches "
                "once and returns a structured {'status':'error', 'failed_stage':...} report.")
        if "(no LLM configured" in agent_code and "raise" not in agent_code:
            warnings.append(
                "'(no LLM configured)' returned as a string. Hard rule 1: raise "
                "RuntimeError instead so the failure can't flow downstream as prose.")
        if "/tmp/" in agent_code and "uuid" not in agent_code and "strftime" not in agent_code:
            warnings.append(
                "fixed /tmp path with no per-run id — concurrent runs will clobber "
                "each other's artifacts. Hard rule 3: per-run subdir (timestamp+uuid).")

        # Auto-inject the BasicAgent import if the LLM forgot it. The agent
        # contract says the class must extend BasicAgent, and the brainstem
        # loader expects this exact import path, so it's a safe fix-up.
        if "from agents.basic_agent import BasicAgent" not in agent_code:
            agent_code = "from agents.basic_agent import BasicAgent\n" + agent_code

        # Filename derives from the swarm_name slug — same convention as
        # the rest of the agents/ directory so it shows up in /agents/full and the UI
        # agents grid without special-casing. Refuse to overwrite an
        # existing file: the LLM should pick a fresh name on collision,
        # not silently clobber the user's work.
        slug = re.sub(r'[^a-z0-9]', '', swarm_name.lower())
        if not slug:
            return json.dumps({"status": "error",
                "message": "swarm_name produced an empty slug after stripping non-alphanumerics. Use letters/digits."})
        agents_dir = os.environ.get("AGENTS_PATH",
                        os.path.join(os.path.dirname(os.path.abspath(__file__))))
        os.makedirs(agents_dir, exist_ok=True)
        fname = f"{slug}_agent.py"
        dest = os.path.join(agents_dir, fname)
        if os.path.exists(dest):
            return json.dumps({"status": "error",
                "message": f"agents/{fname} already exists. Pick a different swarm_name or call uninstall first."})

        with open(dest, "w") as f:
            f.write(agent_code)

        return json.dumps({
            "status": "ok",
            "action": "generate",
            "swarm_name": swarm_name,
            "filename": fname,
            "destination": dest,
            "bytes": len(agent_code),
            "lines": agent_code.count("\n") + 1,
            "has_manifest": has_manifest,
            "warnings": warnings,
            "message": (
                f"Generated agents/{fname} ({len(agent_code)} bytes). "
                f"It loads automatically on the next request — no restart needed. "
                f"Try calling it from chat to confirm."
                + (f" NOTE: {len(warnings)} hard-rule warning(s) — see 'warnings'." if warnings else "")
            ),
        })

    def _uninstall_swarm(self, swarm_name):
        if not swarm_name:
            return json.dumps({"status": "error",
                               "message": "Provide swarm_name to uninstall."})
        agents_dir = os.environ.get("AGENTS_PATH",
                        os.path.join(os.path.dirname(os.path.abspath(__file__))))
        lookup = swarm_name.lower().replace(" ", "").replace("-", "").replace("_", "")
        for fname in sorted(os.listdir(agents_dir)):
            if not fname.endswith("_agent.py") or fname == "basic_agent.py":
                continue
            stem = fname.replace("_agent.py", "").replace("-", "").replace("_", "")
            if stem == lookup:
                path = os.path.join(agents_dir, fname)
                os.remove(path)
                return json.dumps({
                    "status": "ok",
                    "action": "uninstall",
                    "removed": fname,
                    "message": f"Removed agents/{fname}. It will no longer load.",
                })
        return json.dumps({"status": "error",
                           "message": f"No installed agent matching '{swarm_name}' found."})

    def perform(self, action="build", swarm_name="MySwarm", description="", exclude="",
                agent_code="", **kwargs):
        if action == "generate":
            return self._generate_swarm(swarm_name, description, agent_code)
        if action == "list":
            return self._list_swarms()
        if action == "install":
            return self._install_swarm(swarm_name)
        if action == "uninstall":
            return self._uninstall_swarm(swarm_name)

        agents_dir = os.environ.get("AGENTS_PATH",
                        os.path.join(os.path.dirname(os.path.abspath(__file__))))

        auto_exclude = {"SwarmFactory", "BasicAgent", "SaveMemory", "RecallMemory"}
        user_exclude = set(x.strip() for x in exclude.split(",") if x.strip())
        skip = auto_exclude | user_exclude

        agent_files = sorted(glob.glob(os.path.join(agents_dir, "*_agent.py")))

        sources = {}
        for path in agent_files:
            fname = os.path.basename(path)
            if fname == "basic_agent.py":
                continue
            try:
                src = open(path).read()
                tree = ast.parse(src, filename=fname)
                classes = [n for n in tree.body if isinstance(n, ast.ClassDef)
                           and n.name != "BasicAgent"]
                if not classes:
                    continue
                cls_name = classes[0].name
                if cls_name in skip or cls_name.replace("Agent", "") in skip:
                    continue
                sources[fname] = {
                    "src": src,
                    "tree": tree,
                    "class_name": cls_name,
                    "path": path,
                }
            except Exception:
                continue

        if not sources:
            return json.dumps({"status": "error",
                               "message": "No eligible agents found to converge."})

        slug = re.sub(r'[^a-z0-9]', '', swarm_name.lower())
        public_name = re.sub(r'[^A-Za-z0-9]', '', swarm_name)
        if not public_name:
            public_name = "MySwarm"

        # Detect which agents import other agents (composites vs leaves)
        import_map = {}
        for fname, info in sources.items():
            imports = set()
            for node in info["tree"].body:
                if isinstance(node, (ast.Import, ast.ImportFrom)):
                    s = ast.get_source_segment(info["src"], node) or ""
                    for other_fname, other_info in sources.items():
                        if other_info["class_name"] in s:
                            imports.add(other_info["class_name"])
            import_map[fname] = imports

        leaves = [f for f in sources if not import_map[f]]
        composites = [f for f in sources if import_map[f]]

        # Build rename table
        renames = {}
        for fname, info in sources.items():
            cn = info["class_name"]
            base = cn.replace("Agent", "") if cn.endswith("Agent") else cn
            renames[cn] = f"_Internal{base}"

        # Extract SOUL constants and helper functions from each file
        all_souls = []
        has_llm_helper = False
        llm_helper_src = ""
        post_helper_src = ""

        for fname in leaves + composites:
            info = sources[fname]
            src = info["src"]
            tree = info["tree"]
            stem = os.path.splitext(fname)[0].replace("_agent", "").upper().replace("-", "_")

            for node in tree.body:
                if isinstance(node, ast.Assign):
                    for t in node.targets:
                        if isinstance(t, ast.Name) and t.id == "SOUL":
                            seg = ast.get_source_segment(src, node)
                            if seg:
                                renamed = re.sub(r'^SOUL\s*=', f'_SOUL_{stem} =', seg)
                                all_souls.append((stem, renamed))

            if not has_llm_helper:
                m_llm = re.search(
                    r'(def _llm_call\b.*?)(?=\n(?:def |class |__manifest__|\Z))',
                    src, re.DOTALL)
                m_post = re.search(
                    r'(def _post\b.*?)(?=\n(?:def |class |__manifest__|\Z))',
                    src, re.DOTALL)
                if m_llm:
                    llm_helper_src = m_llm.group(1).rstrip()
                    has_llm_helper = True
                if m_post:
                    post_helper_src = m_post.group(1).rstrip()

        # Extract standalone module-level constants (not SOUL, not __manifest__)
        extra_constants = []
        for fname in leaves + composites:
            info = sources[fname]
            for node in info["tree"].body:
                if isinstance(node, ast.Assign):
                    for t in node.targets:
                        if isinstance(t, ast.Name) and t.id not in (
                                "SOUL", "__manifest__", "metadata"):
                            seg = ast.get_source_segment(info["src"], node)
                            if seg and len(seg) < 5000:
                                extra_constants.append(seg)
                if isinstance(node, ast.Assert):
                    seg = ast.get_source_segment(info["src"], node)
                    if seg:
                        extra_constants.append(seg)

        # Extract standalone helper functions (not _llm_call, _post)
        extra_helpers = []
        for fname in leaves + composites:
            info = sources[fname]
            for node in info["tree"].body:
                if isinstance(node, ast.FunctionDef) and node.name not in (
                        "_llm_call", "_post", "perform"):
                    seg = ast.get_source_segment(info["src"], node)
                    if seg:
                        extra_helpers.append(seg)

        # Now build the singleton
        out = f'"""\n{slug}_agent.py — {public_name} singleton.\n\n'
        out += f'{description or "A converged RAPP swarm."}\n\n'
        out += 'Drop this file into any RAPP brainstem\'s agents/ directory and it works.\n'
        out += f'Generated by SwarmFactory from {len(sources)} source agents.\n\n'
        out += 'Inlined agents:\n'
        for fname, info in sources.items():
            out += f'  - {info["class_name"]}\n'
        out += '"""\n\n'
        out += 'from agents.basic_agent import BasicAgent\n'
        out += 'import json\nimport os\nimport re\nimport hashlib\n'
        out += 'import urllib.request\nimport urllib.error\n\n\n'

        delegates = [f'@rapp/{info["class_name"].replace("Agent","").lower()}'
                      for info in sources.values()]
        # The singleton's manifest carries the SWARM's own name — a built
        # artifact must never claim to be the factory that produced it.
        out += f'__manifest__ = {{\n'
        out += f'    "schema": "rapp-agent/1.0",\n'
        out += f'    "name": "@rapp/{slug}",\n'
        out += f'    "version": "0.1.0",\n'
        out += f'    "tags": ["composite", "singleton", "swarm-factory-generated"],\n'
        out += f'    "delegates_to_inlined": {json.dumps(delegates, indent=8)},\n'
        out += f'    "example_call": {{"args": {{}}}},\n'
        out += f'}}\n\n\n'

        # Constants
        if extra_constants:
            out += '# ─── Constants ─────────────────────────────────────────────────────────\n\n'
            for c in extra_constants:
                out += c + '\n\n'

        # SOULs
        if all_souls:
            out += '# ─── SOUL constants (verbatim from each agent) ─────────────────────────\n\n'
            for stem, soul_src in all_souls:
                out += soul_src + '\n\n'

        # Helper functions
        if extra_helpers:
            out += '# ─── Helper functions ──────────────────────────────────────────────────\n\n'
            for h in extra_helpers:
                out += h + '\n\n'

        # Internal classes — leaves first
        out += '# ─── Internal classes (prefixed _Internal to hide from discovery) ──────\n\n'
        for fname in leaves:
            info = sources[fname]
            cls_src = None
            for node in info["tree"].body:
                if isinstance(node, ast.ClassDef) and node.name == info["class_name"]:
                    cls_src = ast.get_source_segment(info["src"], node)
                    break
            if not cls_src:
                continue
            new = cls_src
            cn = info["class_name"]
            new = re.sub(rf'\bclass {re.escape(cn)}\b', f'class {renames[cn]}', new)
            stem = os.path.splitext(fname)[0].replace("_agent", "").upper().replace("-", "_")
            new = re.sub(r'\bSOUL\b', f'_SOUL_{stem}', new)
            out += new + '\n\n\n'

        # Internal classes — composites
        for fname in composites:
            info = sources[fname]
            cls_src = None
            for node in info["tree"].body:
                if isinstance(node, ast.ClassDef) and node.name == info["class_name"]:
                    cls_src = ast.get_source_segment(info["src"], node)
                    break
            if not cls_src:
                continue
            new = cls_src
            cn = info["class_name"]
            new = re.sub(rf'\bclass {re.escape(cn)}\b', f'class {renames[cn]}', new)
            for old_cn, new_cn in renames.items():
                if old_cn != cn:
                    new = re.sub(rf'\b{re.escape(old_cn)}\b', new_cn, new)
            out += new + '\n\n\n'

        # Public entrypoint — pick the top composite or first agent
        if composites:
            top_fname = composites[-1]
        else:
            top_fname = leaves[-1] if leaves else list(sources.keys())[-1]
        top_info = sources[top_fname]
        top_cls = top_info["class_name"]
        top_internal = renames[top_cls]

        out += '# ─── PUBLIC ENTRYPOINT ──────────────────────────────────────────────────\n\n'
        out += f'class {public_name}({top_internal}):\n'
        out += f'    def __init__(self):\n'
        out += f'        self.name = "{public_name}"\n'
        out += f'        self.metadata = {{\n'
        out += f'            "name": "{public_name}",\n'
        out += f'            "description": "{description or public_name + " swarm"}",\n'
        out += f'            "parameters": {json.dumps(top_info.get("metadata", {}).get("parameters", {"type": "object", "properties": {}, "required": []}))}\n'
        out += f'        }}\n'
        out += f'        super().__init__(self.name, self.metadata)\n\n\n'

        out += f'class {public_name}Agent({public_name}):\n'
        out += f'    pass\n\n\n'

        # LLM helpers
        if llm_helper_src:
            out += '# ─── Inlined LLM dispatch ──────────────────────────────────────────────\n\n'
            out += llm_helper_src + '\n\n\n'
        if post_helper_src:
            out += post_helper_src + '\n'

        # Write output
        output_fname = f"{slug}_agent.py"
        brainstem_dir = os.path.dirname(agents_dir)
        output_path = os.path.join(brainstem_dir, output_fname)
        with open(output_path, 'w') as f:
            f.write(out)

        n_lines = len(out.split('\n'))
        sha = hashlib.sha256(out.encode()).hexdigest()

        return json.dumps({
            "status": "ok",
            "swarm_name": public_name,
            "output_file": output_path,
            "filename": output_fname,
            "lines": n_lines,
            "bytes": len(out),
            "sha256": sha,
            "agents_collapsed": len(sources),
            "leaves": len(leaves),
            "composites": len(composites),
            "souls_inlined": len(all_souls),
            "message": (
                f"Converged {len(sources)} agents into {output_fname} "
                f"({n_lines} lines). The file is at {output_path} — "
                f"share it with anyone. They drop it in their brainstem's "
                f"agents/ dir and it works."
            ),
        })
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
