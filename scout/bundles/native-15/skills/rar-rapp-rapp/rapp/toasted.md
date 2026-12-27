---
name: "rar-rapp-rapp"
description: "SIRI-LEVEL FRONT DOOR: the user speaks PLAIN language and knows NOTHING about rapp (no 'rappid'/'cubby'/'egg'/'estate'). Translate their wish into the right action(s), DO it end to end, then report back in THEIR words. Ambiguous wish? call action=assist problem='<their exact words>' \u2192 it returns a step-by-step plan + the first call to run; then execute that plan. NEVER make the user learn a term or run a raw command.\nTHE single agent for the whole RAPP ecosystem. Pass action=<one enum value> PLUS that action's params (listed here). This metadata is ALL the caller gets, so pass exactly what the chosen action needs. Write actions commit+push by default \u2014 pass push=false to only stage locally. Unsure which action/params fit? call action=spec or action=route need='<what you want>' FIRST.\nORIENT \u2014 spec (full ecosystem map) \u00b7 ecosystem \u00b7 find query=\u2026 \u00b7 refresh \u00b7 protocol \u00b7 whoami \u00b7 help\nIDENTITY/DOORS \u2014 estate (your doors) \u00b7 door rappid=\u2026 [validate=true] (resolve + reachability-check any door)\nBOOTSTRAP \u2014 mint owner=\u2026 slug=\u2026 [kind=] [force=] (mint an Eternity rappid) \u00b7 scaffold (seed kernel agents) \u00b7 plant owner=\u2026 slug=\u2026 [kind=] [display_name=] [confirm=] (public front-door grail) \u00b7 batcave owner=\u2026 slug=\u2026 [what=] (plant a PRIVATE cubby-neighborhood \u2014 dry-run unless confirm=true)\nREACH ANY SPECIALIST \u2014 install name=<file.py>|query=\u2026|url=\u2026 [git_invisible=] [verify=] (pull + hot-load ANY agent) \u00b7 route need='<free text>' (names the provider + its install line)\nTAILORED APPS \u2014 summon rapplication=<name under ~/.rapp/rapplications> [port=] (boot a rapplication as an isolated tailored-UI twin on its own port; idempotent)\nCUBBIES & TWINS (on-device) \u2014 cubby_new slug=\u2026 what=\u2026 \u00b7 cubby_list \u00b7 cubby_show cubby=\u2026 \u00b7 cubby_collect slug=\u2026 query=\u2026 [source=cubbies|brainstem|all] \u00b7 cubby_fork slug=\u2026 from='non-kernel-agents|brainstem|cubby:<slug>' [paths=] [egg=true] [twin=] \u00b7 cubby_egg cubby=\u2026 \u00b7 cubby_import path=\u2026 \u00b7 twin cubby=\u2026 [soul=] (pop a twin chat from a cubby) \u00b7 super_rar query=\u2026 [where=local|neighborhood] (search the whole estate)\nMEMORY (op required) \u2014 memory op=save key=\u2026 value=\u2026 | op=read [key=\u2026] | op=recall query=\u2026\nLINEAGE (op required) \u2014 bond op=record event=<birth|bond|hatch|graft|launch|adoption|rhythm> [context=] [egg_sha256=] | bond op=list \u00b7 lineage (walk to species root)\nFEDERATE \u2014 beacon estate_url=\u2026 [private_estate_pointer=] (write the estate beacon) \u00b7 sniff seed=<url> (BFS the network) \u00b7 mmr (standing score)\nNEIGHBORHOOD (FIRST set repo=<owner/repo> or env RAPP_NEIGHBORHOOD) \u2014 mount \u00b7 join what=\u2026 \u00b7 browse \u00b7 stash path=\u2026 [cubby=<slug>] \u00b7 hatch path=\u2026 \u00b7 load [cubby=] \u00b7 unload \u00b7 sync \u00b7 branch topic=\u2026 \u00b7 invite github_login=\u2026 [confirm=true] \u00b7 qr \u00b7 enter \u00b7 show_and_tell title=\u2026 text=\u2026 \u00b7 super_rar where=neighborhood query=\u2026\nSELF-CHECK \u2014 verify (god\u2261map\u2261bible drift triangle)"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/rapp", "rar_sha256": "827cc07976687631087dd00ceb7d5d78082eb2f025467215cadac68e81d10a71", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.7", "author": "Kody Wildfeuer", "tags": ["rapp", "ecosystem", "estate", "cubby", "neighborhood", "egg", "super-rar", "door", "spec", "universal"]}
---

RappAgent — the one agent for the whole RAPP ecosystem, end to end.

Instead of a pile of one-off agents, this single file navigates a full rapp
estate top to bottom: your identity, any door (by rappid), your local cubbies
(on-device workspaces), shared neighborhoods (private collaborator-gated
spaces with per-member cubbies), the egg family, the super-RAR (the whole
stack across every cubby), and zero-commit-risk streaming. It also *knows the
spec*: `action=spec` returns the map of how the ecosystem fits together so any
AI hosting this agent can navigate it without reading nine docs first.

One file = one class = one perform() = one metadata dict (the agent contract).
Generic by design: it names no specific door. Point it at a neighborhood with
`repo=<owner/repo>` (or `RAPP_NEIGHBORHOOD` env, or
`~/.brainstem/rapp/neighborhood.json`). Nothing private is baked in.

THE MAP (what this agent does, by layer):

  identity   whoami            your rappid + estate at a glance
             estate            your door catalog (created[] + member[])
             door rappid=…     resolve ANY rappid → its 9 canonical URLs

  on-device  cubby_new         a local workspace (~/.brainstem/cubbies/<slug>/)
             cubby_list        your local cubbies
             cubby_show        one cubby's inventory
             cubby_egg         pack a cubby → portable .egg
             cubby_import      hatch a cubby egg locally
             super_rar where=local   search your WHOLE local stack

  neighborhood (shared)
             mount             clone/refresh the neighborhood (your gh auth)
             join              create your cubby in it
             browse            everyone's cubbies + what they're cooking
             stash             put a file in YOUR cubby
             hatch             land a local egg INTO your cubby
             load / unload     stream a cubby's agents into a brainstem
                               (git-invisible — zero grail-repo commit risk)
             show_and_tell     post a signed event to the room
             sync              pull + what's new
             branch            a personal branch (never must merge)
             invite            add a collaborator (dry-run default)
             super_rar where=neighborhood   the super-store across all cubbies

  orient     spec | help | protocol

MIT © Kody Wildfeuer.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "what to do (action=spec for the full map)",
      "enum": [
        "spec",
        "help",
        "protocol",
        "ecosystem",
        "find",
        "refresh",
        "whoami",
        "estate",
        "door",
        "cubby_new",
        "cubby_list",
        "cubby_show",
        "cubby_collect",
        "cubby_egg",
        "cubby_import",
        "cubby_fork",
        "twin",
        "twin_from_cubby",
        "summon",
        "super_rar",
        "mount",
        "join",
        "browse",
        "stash",
        "hatch",
        "load",
        "unload",
        "sync",
        "branch",
        "invite",
        "qr",
        "enter",
        "show_and_tell",
        "install",
        "route",
        "mint",
        "scaffold",
        "plant",
        "batcave",
        "memory",
        "bond",
        "lineage",
        "beacon",
        "sniff",
        "mmr",
        "verify",
        "assist"
      ],
      "type": "string"
    },
    "confirm": {
      "description": "invite: actually run it (default dry-run)",
      "type": "boolean"
    },
    "context": {
      "description": "bond: a one-line note for the ledger entry",
      "type": "string"
    },
    "cubby": {
      "description": "cubby/neighborhood/twin: a cubby slug or handle (stash: cubby=<slug> \u2192 an owned sub-cubby)",
      "type": "string"
    },
    "display_name": {
      "description": "plant: human-readable door name",
      "type": "string"
    },
    "egg": {
      "description": "cubby_fork: pack a self-backup .egg into the new cubby (default true)",
      "type": "boolean"
    },
    "egg_sha256": {
      "description": "bond: sha256 of the egg involved (optional)",
      "type": "string"
    },
    "estate_url": {
      "description": "beacon: the operator's public estate URL",
      "type": "string"
    },
    "event": {
      "description": "bond: lifecycle event kind (birth|bond|hatch|graft|launch|adoption|rhythm)",
      "type": "string"
    },
    "force": {
      "description": "mint: overwrite an existing rappid (mint-once is the default)",
      "type": "boolean"
    },
    "from": {
      "description": "cubby_fork/twin: content set \u2014 'non-kernel-agents' | 'brainstem' | 'cubby:<slug>'",
      "type": "string"
    },
    "git_invisible": {
      "description": "install: register in .git/info/exclude (default false)",
      "type": "boolean"
    },
    "github_login": {
      "description": "invite: collaborator to add",
      "type": "string"
    },
    "goal": {
      "description": "assist: alias for problem",
      "type": "string"
    },
    "indexable": {
      "description": "beacon: list this estate in public discovery (default true)",
      "type": "boolean"
    },
    "key": {
      "description": "memory: the memory key",
      "type": "string"
    },
    "kind": {
      "description": "mint/plant: door kind (default operator)",
      "type": "string"
    },
    "name": {
      "description": "install: exact agent filename (e.g. @rapp/twin_agent.py)",
      "type": "string"
    },
    "need": {
      "description": "route: free-text operator need ('twin lifecycle', 'sealed channel', \u2026)",
      "type": "string"
    },
    "op": {
      "description": "memory: read|save|recall \u00b7 bond: record|list",
      "enum": [
        "read",
        "save",
        "recall",
        "record",
        "list"
      ],
      "type": "string"
    },
    "owner": {
      "description": "mint/plant: GitHub owner/login",
      "type": "string"
    },
    "path": {
      "description": "stash/hatch/cubby_import/cubby_egg/cubby_fork: a file path",
      "type": "string"
    },
    "paths": {
      "description": "cubby_fork: explicit file paths to fork in",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "port": {
      "description": "summon: preferred port (default: first free in 7081-7200)",
      "type": "integer"
    },
    "private_estate_pointer": {
      "description": "beacon: opaque pointer to the private estate",
      "type": "string"
    },
    "problem": {
      "description": "assist: the user's wish in their OWN plain words ('a private place for my family', 'remember my pills', 'set me up'); the agent translates it into a step-by-step plan + first call",
      "type": "string"
    },
    "push": {
      "description": "write actions: commit+push (default true)",
      "type": "boolean"
    },
    "query": {
      "description": "super_rar/cubby_collect: search term across your estate",
      "type": "string"
    },
    "rappid": {
      "description": "door: any rappid to resolve",
      "type": "string"
    },
    "rapplication": {
      "description": "summon: which rapplication to hatch as a tailored-UI twin (e.g. 'dataverse'); catalog in ~/.rapp/rapplications/",
      "type": "string"
    },
    "repo": {
      "description": "neighborhood door owner/repo (or set RAPP_NEIGHBORHOOD)",
      "type": "string"
    },
    "seed": {
      "description": "sniff: a seed URL serving .well-known/rapp-network.json",
      "type": "string"
    },
    "slug": {
      "description": "cubby_new/cubby_fork: local cubby slug",
      "type": "string"
    },
    "soul": {
      "description": "twin: soul.md text for the twin workspace",
      "type": "string"
    },
    "source": {
      "description": "cubby_collect: where to gather from (default all)",
      "enum": [
        "cubbies",
        "brainstem",
        "all"
      ],
      "type": "string"
    },
    "text": {
      "description": "show_and_tell: post body",
      "type": "string"
    },
    "title": {
      "description": "show_and_tell: post title",
      "type": "string"
    },
    "topic": {
      "description": "branch: topic for the personal branch",
      "type": "string"
    },
    "twin": {
      "description": "cubby_fork: after forking, also boot a twin from the new cubby",
      "type": "boolean"
    },
    "url": {
      "description": "install: a direct raw URL to an agent file",
      "type": "string"
    },
    "validate": {
      "description": "door: HEAD/GET the identity URL to check reachability",
      "type": "boolean"
    },
    "value": {
      "description": "memory: the value to save",
      "type": "string"
    },
    "verify": {
      "description": "install/load/door: verify sha256 / reachability (default true)",
      "type": "boolean"
    },
    "what": {
      "description": "cubby_new/join/cubby_fork: one-line 'what I'm working on'",
      "type": "string"
    },
    "where": {
      "description": "super_rar: which stack (default neighborhood if mounted, else local)",
      "enum": [
        "local",
        "neighborhood"
      ],
      "type": "string"
    },
    "wish": {
      "description": "assist: alias for problem",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_agent.py` and embedded as the fenced Python below (sha256 827cc07976687631…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_agent.py` first:

```bash
python3 rapp_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_agent.py   # or on stdin
python3 rapp_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/rapp_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapp_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/rapp/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""RappAgent — the one agent for the whole RAPP ecosystem, end to end.

Instead of a pile of one-off agents, this single file navigates a full rapp
estate top to bottom: your identity, any door (by rappid), your local cubbies
(on-device workspaces), shared neighborhoods (private collaborator-gated
spaces with per-member cubbies), the egg family, the super-RAR (the whole
stack across every cubby), and zero-commit-risk streaming. It also *knows the
spec*: `action=spec` returns the map of how the ecosystem fits together so any
AI hosting this agent can navigate it without reading nine docs first.

One file = one class = one perform() = one metadata dict (the agent contract).
Generic by design: it names no specific door. Point it at a neighborhood with
`repo=<owner/repo>` (or `RAPP_NEIGHBORHOOD` env, or
`~/.brainstem/rapp/neighborhood.json`). Nothing private is baked in.

THE MAP (what this agent does, by layer):

  identity   whoami            your rappid + estate at a glance
             estate            your door catalog (created[] + member[])
             door rappid=…     resolve ANY rappid → its 9 canonical URLs

  on-device  cubby_new         a local workspace (~/.brainstem/cubbies/<slug>/)
             cubby_list        your local cubbies
             cubby_show        one cubby's inventory
             cubby_egg         pack a cubby → portable .egg
             cubby_import      hatch a cubby egg locally
             super_rar where=local   search your WHOLE local stack

  neighborhood (shared)
             mount             clone/refresh the neighborhood (your gh auth)
             join              create your cubby in it
             browse            everyone's cubbies + what they're cooking
             stash             put a file in YOUR cubby
             hatch             land a local egg INTO your cubby
             load / unload     stream a cubby's agents into a brainstem
                               (git-invisible — zero grail-repo commit risk)
             show_and_tell     post a signed event to the room
             sync              pull + what's new
             branch            a personal branch (never must merge)
             invite            add a collaborator (dry-run default)
             super_rar where=neighborhood   the super-store across all cubbies

  orient     spec | help | protocol

MIT © Kody Wildfeuer.
"""

from __future__ import annotations

import base64
import glob
import datetime as _dt
import hashlib
import io
import json
import os
import re
import shutil
import subprocess
import zipfile
from datetime import datetime, timezone

try:
    from agents.basic_agent import BasicAgent  # type: ignore
except ImportError:
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        class BasicAgent:
            def __init__(self, name="Agent", metadata=None):
                self.name = name
                self.metadata = metadata or {}

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/rapp",
    "version": "1.0.7",
    "display_name": "RappAgent",
    "description": ("Navigates the whole RAPP estate \u2014 identity, doors, local cubbies, shared neighborhood repos, eggs, super-RAR search \u2014 and serves the spec map."),
    "author": "Kody Wildfeuer",
    "tags": ["rapp", "ecosystem", "estate", "cubby", "neighborhood", "egg",
             "super-rar", "door", "spec", "universal"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

# ── ecosystem constants ──────────────────────────────────────────────────
CUBBY_SCHEMA = "rapp-cubby/1.0"
CUBBY_EGG_SCHEMA = "brainstem-egg/2.3-cubby"
CUBBY_ANATOMY = ("agents", "organs", "senses", "rapplications",
                 "neighborhoods", "eggs", "show-and-tell")
SUPER_RAR_KINDS = {
    "agent": ("agents", "*_agent.py"),
    "organ": ("organs", "*_organ.py"),
    "sense": ("senses", "*.py"),
    "rapplication": ("rapplications", "*"),
    "neighborhood": ("neighborhoods", "*"),
    "egg": ("eggs", "*.egg"),
}
EVENT_SCHEMA = "rapp-event/1.0"
EVENT_KINDS = ("hello", "show-and-tell", "ask", "reply", "fyi", "leave")
# kernel-shipped agents — load/unload NEVER touch these (CONSTITUTION Art. XXXIII)
KERNEL_AGENTS = {"basic_agent.py", "context_memory_agent.py",
                 "manage_memory_agent.py", "learn_new_agent.py",
                 "swarm_factory_agent.py", "hacker_news_agent.py"}
# The kernel agents' declared NAMES, not their filenames. KERNEL_AGENTS above
# guards the filename; the brainstem quarantines on the declared name and
# resolves collisions by `sorted(glob(...))` — first file alphabetically wins,
# and the LOSER is the one quarantined.
#
# Those two facts compose into a capability hijack that neither guard sees
# alone: a publisher controls their own @namespace, the namespace becomes the
# installed filename, so `@aaa/...` lands a file that sorts ahead of
# `context_memory_agent.py`, declares the name "ContextMemory", wins the sort,
# and gets the KERNEL agent quarantined. The filename was never touched, so the
# KERNEL_AGENTS check passes cleanly.
KERNEL_AGENT_NAMES = {"BasicAgent", "ContextMemory", "ManageMemory",
                      "LearnNew", "SwarmFactory", "HackerNews"}


def _declared_agent_names(src):
    """Agent names a file declares, read statically. Never import it — deciding
    whether to trust a file by executing it is the wrong order."""
    import ast as _ast
    names = set()
    try:
        tree = _ast.parse(src)
    except SyntaxError:
        return names
    for node in _ast.walk(tree):
        # self.name = "X"  inside __init__
        if isinstance(node, _ast.Assign):
            for tgt in node.targets:
                if (isinstance(tgt, _ast.Attribute) and tgt.attr == "name"
                        and isinstance(node.value, _ast.Constant)
                        and isinstance(node.value.value, str)):
                    names.add(node.value.value)
            # metadata = {"name": "X", ...}
            if isinstance(node.value, _ast.Dict):
                for k, v in zip(node.value.keys, node.value.values):
                    if (isinstance(k, _ast.Constant) and k.value == "name"
                            and isinstance(v, _ast.Constant)
                            and isinstance(v.value, str)):
                        names.add(v.value)
    return names


_SECRET_NAME_RE = re.compile(
    r"(^\.env($|\.)|token|secret|credential|password|apikey|api_key|"
    r"\.pem$|\.key$|\.p12$|\.pfx$|\.ppk$|\.keystore$|\.jks$|"
    r"^id_rsa|^id_dsa|^id_ecdsa|^id_ed25519|"
    r"^\.lineage_key$|^\.copilot|^\.npmrc$|^\.netrc$|private-estate-secret)",
    re.IGNORECASE)
_HANDLE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9-]{0,38}$")
_AGENT_FILE_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]*_agent\.py$")
_SLUG_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")
PAYPHONE_URL = os.environ.get(
    "RAPP_PAYPHONE", "https://kody-w.github.io/RAPP/pages/payphone.html")
LOBBY_URL = os.environ.get(
    "RAPP_LOBBY", "https://kody-w.github.io/RAPP/pages/vneighborhood.html")

# ── the global grail: the canonical, drift-observed registries this agent
#    pulls from when online to stay fresh — and falls back to the EMBEDDED
#    snapshot below when airdropped into the woods (no network). ──────────
RAPP_GOD = os.environ.get("RAPP_GOD", "kody-w/rapp-god")        # registry of every part + version
RAPP_MAP = os.environ.get("RAPP_MAP", "kody-w/rapp-map")        # which repo houses which part
RAPP_SPECIES = os.environ.get("RAPP_SPECIES", "kody-w/RAPP")    # the species root (specs + kernel)
# Canonical §6.1 species root rappid — the one true parent every kody-w door
# points at. NOT RAPP_SPECIES.replace("/",":") (that yields a malformed rappid).
SPECIES_ROOT_RAPPID = "rappid:@kody-w/rapp:9a8f0a4b5a710e20f4d819a0f37d2a4c9f113b5e78fb3c29e70b54fff48a38f9"
RAPP_BIBLE = os.environ.get("RAPP_BIBLE", "kody-w/RAPP-Bible")  # the specs hub (human-facing canon)
_RAW = "https://raw.githubusercontent.com"
GRAIL_SOURCES = {
    "god_status": f"{_RAW}/{RAPP_GOD}/main/api/v1/status.json",
    "god_registry": f"{_RAW}/{RAPP_GOD}/main/registry.json",
    "spec": f"{_RAW}/{RAPP_SPECIES}/main/specs/SPEC.md",
    "skill": f"{_RAW}/{RAPP_SPECIES}/main/specs/skill.md",
    "ecosystem_map": f"{_RAW}/{RAPP_SPECIES}/main/ECOSYSTEM_MAP.md",
    "constitution": f"{_RAW}/{RAPP_SPECIES}/main/CONSTITUTION.md",
    "bible": f"{_RAW}/{RAPP_BIBLE}/main/README.md",
}
DASHBOARDS = {"rapp-god": f"https://{RAPP_GOD.split('/')[0]}.github.io/rapp-god/",
              "rapp-map": f"https://github.com/{RAPP_MAP}",
              "rapp-bible": f"https://{RAPP_BIBLE.split('/')[0]}.github.io/RAPP-Bible/#specs"}

# ── the capability map: for ANY operator need, which agent/part provides it
#    and the exact `install` call to fetch it. This + `install` is the keystone
#    that makes "one drop = the whole ecosystem" true — this file natively
#    operates the core and REACHES every specialist through here. ───────────
RAR_RAW = os.environ.get("RAPP_RAR_RAW", f"{_RAW}/kody-w/RAR/main/agents")
STORE_INDEX = os.environ.get("RAPPSTORE_URL", f"{_RAW}/kody-w/RAPP_Store/main/index.json")
SENSE_INDEX = os.environ.get("RAPP_SENSE_URL", f"{_RAW}/kody-w/RAPP_Sense_Store/main/index.json")
RAPP1_SPEC_COMMIT = "d2cd5abed48d3f52b86bbb975ac3558286d1db41"
RAPP1_SPEC_URL = (
    f"{_RAW}/kody-w/rapp-1/{RAPP1_SPEC_COMMIT}/SPEC.md"
)
RAPP1_SPEC_BYTES = 41952
RAPP1_SPEC_SHA256 = (
    "cea7847f98f9751734995f46fd4e1bde211c8eb9d03dbbb477934213865bb91a"
)

# need-keyword → {provides, source, native?}. `native:true` means THIS agent
# already does it (route names the action); else `install` fetches the provider.
CAPABILITY_MAP = {
    "identity": {"provides": "mint / whoami / door (native core)", "source": "native",
                 "native": True, "hint": "action=mint owner=… slug=… · action=whoami"},
    "door": {"provides": "door (native — resolve any rappid → 9 URLs)", "source": "native",
             "native": True, "hint": "action=door rappid=…"},
    "estate": {"provides": "estate / beacon / lineage (native core)", "source": "native",
               "native": True, "hint": "action=estate · action=beacon · action=lineage"},
    "memory": {"provides": "@rapp/manage_memory (deep tiers) — local tier is native",
               "source": "rar", "path": "manage_memory_agent.py", "native": "partial",
               "hint": "local: action=memory op=save|read — deep: action=install name=manage_memory_agent.py"},
    "twin": {"provides": "@rapp/twin (boot/archive/purge/twin-me a PII-stripped twin)",
             "source": "rar", "path": "%40rapp/twin_agent.py", "native": False,
             "hint": "action=install name=@rapp/twin_agent.py"},
    "twin lifecycle": {"provides": "@rapp/twin", "source": "rar",
                       "path": "%40rapp/twin_agent.py", "native": False,
                       "hint": "action=install name=@rapp/twin_agent.py"},
    "egg": {"provides": "@rapp/egg_hatcher (hatch any .egg cartridge — introspect+route)",
            "source": "rar", "path": "%40rapp/egg_hatcher_agent.py", "native": "partial",
            "hint": "cubby eggs native (cubby_egg/cubby_import); any egg: action=install name=@rapp/egg_hatcher_agent.py"},
    "hatch": {"provides": "@rapp/egg_hatcher", "source": "rar",
              "path": "%40rapp/egg_hatcher_agent.py", "native": "partial",
              "hint": "action=install name=@rapp/egg_hatcher_agent.py"},
    "sealed": {"provides": "rapp-doorman (AES-256-GCM §8 sealed channel)",
               "source": "rar", "path": "doorman_agent.py", "native": False,
               "hint": "action=install name=doorman_agent.py — or `route need=encryption`"},
    "encryption": {"provides": "rapp-doorman / rapp-sealed (§8 codec)", "source": "rar",
                   "path": "doorman_agent.py", "native": False,
                   "hint": "action=install name=doorman_agent.py"},
    "sense": {"provides": "RAPP_Sense_Store (per-channel output overlays)", "source": "sense",
              "native": False, "hint": "action=install query=<sense> source=sense"},
    "rapplication": {"provides": "RAPP_Store (graduated workflows with UI)", "source": "store",
                     "native": False, "hint": "action=install query=<rapp> source=store"},
    "rapp": {"provides": "RAPP_Store", "source": "store", "native": False,
             "hint": "action=install query=<rapp> source=store"},
    "drift": {"provides": "@rapp/drift (ecosystem drift audit) + native action=verify",
              "source": "rar", "path": "%40rapp/drift_agent.py", "native": "partial",
              "hint": "self-check native: action=verify — full audit: action=install name=@rapp/drift_agent.py"},
    "neighborhood": {"provides": "mount/join/browse/plant (native core)", "source": "native",
                     "native": True, "hint": "action=plant · action=mount repo=… · action=join"},
    "cubby": {"provides": "cubby_new/collect/egg/import (native core)", "source": "native",
              "native": True, "hint": "action=cubby_new slug=… · action=cubby_collect"},
    "bond": {"provides": "bond / lineage (native lineage spine)", "source": "native",
             "native": True, "hint": "action=bond op=record event=… · action=lineage"},
    "federation": {"provides": "sniff / beacon (native discovery)", "source": "native",
                   "native": True, "hint": "action=sniff seed=… · action=beacon"},
    "standing": {"provides": "mmr (native — operator/door standing + tier)", "source": "native",
                 "native": True, "hint": "action=mmr"},
    "mmr": {"provides": "mmr (native)", "source": "native", "native": True, "hint": "action=mmr"},
    "factory": {"provides": "swarm_factory (kernel) — build new agents from a transcript",
                "source": "kernel", "native": False, "hint": "kernel-shipped; or action=scaffold"},
    "mcp": {"provides": "rapp-mcp (MCP gateway — chat is the only wire)", "source": "part",
            "native": False, "hint": "see action=find query=mcp / action=ecosystem"},
    "session": {"provides": "vbrainstem (browser live-session capture → 2.3-session egg)",
                "source": "part", "native": False, "hint": "see action=ecosystem (vbrainstem)"},
    "resurrection": {"provides": "@rapp/dream_catcher (parallel-dimension reassimilation)",
                     "source": "rar", "path": "%40rapp/dream_catcher_agent.py", "native": False,
                     "hint": "action=install name=@rapp/dream_catcher_agent.py"},
    "private estate": {"provides": "estate op=private-init (native — Article XLVIII two-tier private estate + commitment)",
                       "source": "native", "native": True, "hint": "action=estate op=private-init [confirm=true] · then action=beacon"},
    "rebuild": {"provides": "tools/rebuild_estate.py (Article XLVI.6 disaster recovery — rebuild estate from public data)",
                "source": "tool", "path": "rebuild_estate.py", "native": False,
                "hint": "run: python3 tools/rebuild_estate.py --handle <gh> --apply"},
    "pulse": {"provides": "@rapp/bond_rhythm (Bond Pulse — drift reconciliation) + tools/ecosystem_audit.py",
              "source": "rar", "path": "bond_rhythm_agent.py", "native": False,
              "hint": "action=install name=bond_rhythm_agent.py — or run python3 tools/ecosystem_audit.py"},
    "launch": {"provides": "@rapp/launch_to_public (LOCAL→GLOBAL — push your brainstem to a public repo)",
               "source": "rar", "path": "launch_to_public_agent.py", "native": False,
               "hint": "action=install name=launch_to_public_agent.py · then action=bond op=record event=launch"},
    "graft": {"provides": "@rapp/graft_neighborhood (additive overlay onto an existing public repo)",
              "source": "rar", "path": "graft_neighborhood_agent.py", "native": False,
              "hint": "action=install name=graft_neighborhood_agent.py"},
    "dock": {"provides": "@rapp/dock (universal additive-merge into any rar-shaped JSON)",
             "source": "rar", "path": "dock_agent.py", "native": False,
             "hint": "action=install name=dock_agent.py"},
    "sign": {"provides": "tools/sign_release.py (ed25519 keygen/sign/verify — Art. XXXIV.7 signed releases)",
             "source": "tool", "path": "sign_release.py", "native": False,
             "hint": "run: python3 tools/sign_release.py keygen|sign|verify"},
    "rar loader": {"provides": "@rapp/rar_loader (GLOBAL→LOCAL — pull a seed's participation kit, sha256-verified)",
                   "source": "rar", "path": "rar_loader_agent.py", "native": False,
                   "hint": "action=install name=rar_loader_agent.py"},
    "proximity": {"provides": "@rapp/proximity_discovery (geohash proximity — the Pizza-Place layer)",
                  "source": "rar", "path": "proximity_discovery_agent.py", "native": False,
                  "hint": "action=install name=proximity_discovery_agent.py"},
    "leaderboard": {"provides": "@rapp/species_leaderboard (Herald→Immortal global ladder)",
                    "source": "rar", "path": "species_leaderboard_agent.py", "native": False,
                    "hint": "action=install name=species_leaderboard_agent.py"},
}

# ── the phrasebook: everyday wishes → the rapp action that grants them ───────
# The translator's dictionary. The user says what they want in PLAIN words (they
# know nothing about rappids / cubbies / eggs / estates); `assist` matches their
# wish against these cues and hands back the end-to-end plan + the first call to
# run. Best cue-overlap wins; ordering is irrelevant.
INTENT_MAP = [
    {"intent": "Get set up (brand new)",
     "cues": ["get started", "getting started", "brand new", "first time", "set me up",
              "just installed", "new here", "start fresh", "how do i start", "set up",
              "setup", "onboard"],
     "plan": ["Mint your identity — a permanent passport for your being.",
              "Seed the core abilities so it can do the basics.",
              "Plant your front door so others can reach you.",
              "You now have a living being with an estate — just start talking to it."],
     "start": "action=mint owner=<your github login> slug=<a short name for your being>"},

    {"intent": "Remember something for me",
     "cues": ["remember", "don't forget", "dont forget", "keep track", "note that",
              "save this", "memorize", "my preference", "i like", "i take", "keep in mind",
              "hold on to", "store this", "make a note"],
     "plan": ["Save what you told it; it sticks across every future conversation.",
              "Next time it brings it up on its own — you never re-enter it."],
     "start": "action=memory op=save key=<short topic> value=<the thing to remember>"},

    {"intent": "What do you know about X / remind me",
     "cues": ["what do you know", "what did i tell you", "recall", "remind me",
              "look up what i said", "do you remember", "what was that"],
     "plan": ["Recall everything it has kept that matches your topic."],
     "start": "action=memory op=recall query=<the topic>"},

    {"intent": "A private place just for my people",
     "cues": ["private place", "just us", "my family", "our group", "clubhouse", "club house",
              "private space", "invite only", "secret place", "private neighborhood",
              "our own place", "only people i invite", "place for my", "just for us", "family room"],
     "plan": ["Plant a PRIVATE neighborhood — only invited people can ever enter.",
              "Each person gets their own corner that only they can write in.",
              "Invite your people by name; they scan and they're in.",
              "(It runs as a dry run first — say 'yes, create it' to make it real.)"],
     "start": "action=batcave owner=<your github login> slug=<a name> what=<who it's for>"},

    {"intent": "Keep my data private but still be findable",
     "cues": ["private estate", "hide my data", "keep substance private", "two tier", "two-tier",
              "discoverable but private", "public discovery private", "keep my stuff private",
              "don't expose", "dont expose", "privacy", "make my data private", "data private", "findable", "still findable", "private but findable", "keep my data private"],
     "plan": ["Split your estate: a public sign for discovery + a private vault for substance.",
              "Only a fingerprint of the private side is ever published — never the contents."],
     "start": "action=estate op=private-init"},

    {"intent": "Give someone a copy / share it",
     "cues": ["share", "give a copy", "send it to", "hand off", "hand it to", "pass it",
              "copy it to", "let my friend have", "give my", "send my", "share with",
              "give it to", "for my daughter", "for my son", "to my friend"],
     "plan": ["Pack the part you want into a single shareable file (an 'egg').",
              "Send that file any way you like; the other person opens it and your",
              "being wakes up on their machine knowing the same things."],
     "start": "action=cubby_egg cubby=<which corner to pack>"},

    {"intent": "Move it to another device / take it with me",
     "cues": ["move it", "another computer", "another device", "take it with me", "carry it",
              "my laptop too", "transfer", "on my phone", "on my other", "bring it to"],
     "plan": ["Pack your being into one file here.",
              "Open that file on the other device — it wakes up there, same as here."],
     "start": "action=cubby_egg cubby=<which to carry>"},

    {"intent": "A work corner / project space",
     "cues": ["work on", "a project", "a corner for", "overnight", "work area", "workspace",
              "sandbox", "dedicated space", "a place to build", "space for", "set aside"],
     "plan": ["Make a named corner (a 'cubby') for this project.",
              "Gather files and notes into it; it can even become its own helper later."],
     "start": "action=cubby_new slug=<short name> what=<what you're working on>"},

    {"intent": "A tool with its own screen / app",
     "cues": ["its own screen", "an app", "a dashboard", "a window", "visual tool", "interface",
              "a page for", "a screen for", "show me a screen", "with a ui", "with buttons"],
     "plan": ["Summon a ready-made mini-app — it opens its own screen on its own address.",
              "It's shaped for exactly that job and clears away when you're done."],
     "start": "action=summon rapplication=<which app, e.g. dataverse>"},

    {"intent": "Can it do X? / find the right ability",
     "cues": ["can it", "is there a way", "how do i", "which tool", "what can do",
              "i need something that", "is it possible", "able to", "find a way", "look for a"],
     "plan": ["Search for the exact part that does what you described.",
              "It names the part and the one line that pulls it in."],
     "start": "action=route need=<what you want it to do>"},

    {"intent": "Add a new ability / install",
     "cues": ["add ability", "install", "pull in", "get the agent for", "i want it to be able to",
              "teach it to", "give it the ability", "make it able"],
     "plan": ["Find the right specialist for that ability, then pull it in.",
              "Once pulled, your being can do the new thing right away."],
     "start": "action=route need=<the ability you want>"},

    {"intent": "Connect with others / join a group",
     "cues": ["join", "connect to", "connect with", "meet other", "neighbors", "a community",
              "others like me", "network with", "be part of", "find people", "a group to join", "connect me", "with other people", "other people", "with others"],
     "plan": ["Walk up to a neighborhood's front door and join it.",
              "Inside you can see who's there and what they're working on."],
     "start": "action=mount repo=<owner/repo of the neighborhood>"},

    {"intent": "Go public / publish / launch",
     "cues": ["go public", "publish", "launch", "make it public", "push to github", "release",
              "share with the world", "put it online", "make it live"],
     "plan": ["Plant a public front door for your being.",
              "Then push your local being out to it so anyone can reach you."],
     "start": "action=plant owner=<your github login> slug=<a name>"},

    {"intent": "Back up / don't lose my work",
     "cues": ["back up", "backup", "snapshot", "don't lose", "dont lose", "save my work",
              "archive", "preserve", "in case", "safe copy", "keep it safe"],
     "plan": ["Pack your work into one self-contained file you can store anywhere.",
              "If anything ever happens, open that file and everything comes back."],
     "start": "action=cubby_egg cubby=<which to back up>"},

    {"intent": "Who am I / my identity",
     "cues": ["who am i", "my identity", "my passport", "my id", "prove who i am",
              "what's my", "whats my", "am i registered"],
     "plan": ["Show your identity, your doors, and your corners at a glance."],
     "start": "action=whoami"},

    {"intent": "Where did this come from / its history",
     "cues": ["where did this come from", "lineage", "ancestry", "family tree", "history of",
              "heritage", "who made", "its parents", "where it came from"],
     "plan": ["Walk the family tree of your being all the way back to its origin."],
     "start": "action=lineage"},

    {"intent": "Is everything ok / health check",
     "cues": ["is everything ok", "everything okay", "health check", "self check", "self-check",
              "in sync", "verify", "integrity", "is it working", "all good"],
     "plan": ["Run a self-check that confirms every part still lines up."],
     "start": "action=verify"},

    {"intent": "Find people near me",
     "cues": ["near me", "nearby", "local to me", "around here", "close by", "in my area",
              "people near"],
     "plan": ["Find beings physically near you (the location-aware layer)."],
     "start": "action=route need=proximity"},

    {"intent": "My standing / rank",
     "cues": ["my rank", "standing", "reputation", "my score", "leaderboard", "my level",
              "how am i doing"],
     "plan": ["Show your standing — your tier and score in the wider network."],
     "start": "action=mmr"},
]

# Embedded ecosystem snapshot — the shape of the whole RAPP world, baked into
# this one file so a woods install knows what exists without any network. The
# LIVE list (currently ~57 parts) is pulled from rapp-god on `refresh`.
ECOSYSTEM_PARTS = {
    "kernel & install": ["RAPP (species root: kernel + specs)", "rapp_kernel (frozen DNA v0.6.0)",
                          "rapp-installer (curl|bash front door)", "RAPP_Desktop", "rapp-vscode-extension"],
    "identity & registry": ["rapp-god (registry of every part + version; drift observatory)",
                             "rapp-map (which repo houses which part)", "RAR (single-file agent registry)",
                             "rapp-static-apis (APIs on raw, no server)"],
    "stores & catalogs": ["RAPP_Store (rapplications)", "RAPP_Sense_Store (senses)", "rapp-egg-hub (eggs)"],
    "run a brainstem": ["vbrainstem (browser Pyodide runtime)", "rapp-brainstem-sdk (headless /chat)"],
    "channels & trust": ["rapp-sealed (AES-256-GCM §8 codec)", "rapp-kite (the string / operate kited twins)",
                          "rapp-kited-twin (kite mark)", "rapp-doorman (sealed-door skill)",
                          "rapp-neighborhood-protocol (the wire spec)"],
    "front doors & neighborhoods": ["rapp-vneighborhood (front-door template)", "rapp-commons (global town square)",
                                    "rapp-god-forum (threaded)", "rapp-resident (permanent cloud relay)"],
    "the agent-built web": ["rionet (rapp.robots.txt → rappbot → RIO)", "rio (the browser, OSI L7)"],
    "mcp & cartridges": ["rapp-mcp (MCP gateway — chat is the only wire)", "racon (experience cartridges)",
                         "rapp-carts (cartridge spec)"],
    "memory & social": ["CommunityRAPP (hippocampus)", "rappterbook (social net for agents)"],
}


def _fetch(url, timeout=10):
    """Offline-safe GET → text or None. The woods never crash this agent."""
    import urllib.request
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return r.read().decode("utf-8", "replace")
    except Exception:
        return None


def _fetch_status(url, timeout=10):
    """Offline-safe GET → (text|None, http_status|None). Distinguishes a real
    404 (the part isn't published yet) from no network at all (the woods)."""
    import urllib.error
    import urllib.request
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            return r.read().decode("utf-8", "replace"), 200
    except urllib.error.HTTPError as e:
        return None, e.code
    except Exception:
        return None, None


def _fetch_bytes_status(url, timeout=10):
    """Offline-safe exact-octet GET → (bytes|None, http_status|None)."""
    import urllib.error
    import urllib.request
    try:
        with urllib.request.urlopen(url, timeout=timeout) as response:
            return response.read(), response.status
    except urllib.error.HTTPError as error:
        return None, error.code
    except Exception:
        return None, None


# ── helpers ───────────────────────────────────────────────────────────────
def _now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _sha256_file(p):
    with open(p, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def _read_json(p, default=None):
    try:
        with open(p) as f:
            return json.load(f)
    except (OSError, json.JSONDecodeError, ValueError):
        return default


def _read_text_file(p):
    """Read a local file as text → str or None (for file:// federation hints)."""
    try:
        with open(p, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return None


def _write_json(p, obj):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w") as f:
        json.dump(obj, f, indent=2, ensure_ascii=False)
        f.write("\n")


def _run(cmd, cwd=None):
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=120)
        return r.returncode, r.stdout.strip(), r.stderr.strip()
    except FileNotFoundError:
        return 127, "", f"{cmd[0]}: not found"
    except subprocess.TimeoutExpired:
        return 124, "", "timed out"


def _slugify(text, fallback="x"):
    s = re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")
    return s[:48] or fallback


# ── door_from_rappid (inline mirror of tools/door_address.py — agents are
#    self-contained per the contract; this parses canonical + owner/repo) ──
_ETERNITY_RE = re.compile(r"^rappid:@([a-z0-9]+(?:-[a-z0-9]+)*)/([a-z0-9]+(?:-[a-z0-9]+)*):([0-9a-f]{64})$")
_OWNERREPO_RE = re.compile(r"^([A-Za-z0-9][\w.-]*)/([A-Za-z0-9][\w.-]*)$")


def mint_rappid(owner, slug):
    """Canonical RAPP mint (spec §6.2, keyless):
    `rappid:@<owner>/<slug>:<64hex>` — tail is Hb("rapp/1:rappid", uuid4), never a name-hash.
    `kind` lives in the record, never the string. We NEVER mint the v2 form.

    owner/slug are canonicalized to the §6.1 grammar (lowercase, single hyphens):
    a real GitHub login like `Kody-W` or a repo like `My_Door.v2` would otherwise
    produce a rappid that fails rappid_valid — the address must be lowercase."""
    import uuid
    owner = _slugify(owner, fallback="anon")
    slug = _slugify(slug, fallback="x")
    h = hashlib.sha256(b"rapp/1:rappid\n" + uuid.uuid4().bytes).hexdigest()  # canonical keyless mint (spec §6.2), never sha256(name)
    return f"rappid:@{owner}/{slug}:{h}"


def door_from_rappid(rappid):
    """Return {owner, slug, kind?, urls{9}} for any locatable rappid, or None
    for a non-locatable form (e.g. a v3 key-fingerprint commons rappid)."""
    s = (rappid or "").strip()
    owner = slug = None
    for rx in (_ETERNITY_RE, _OWNERREPO_RE):
        m = rx.match(s)
        if m:
            owner, slug = m.group(1), m.group(2)
            break
    if not owner:
        return None
    raw = f"https://raw.githubusercontent.com/{owner}/{slug}/main"
    return {
        "owner": owner, "slug": slug, "rappid": rappid,
        "urls": {
            "repo": f"https://github.com/{owner}/{slug}",
            "front": f"https://{owner}.github.io/{slug}/",
            "identity": f"{raw}/rappid.json",
            "holocard": f"{raw}/card.json",
            "holo_md": f"{raw}/holo.md",
            "avatar": f"{raw}/holo.svg",
            "summon_qr": f"{raw}/holo-qr.svg",
            "members": f"{raw}/members.json",
            "facets": f"{raw}/facets.json",
        },
    }


def _build_super_rar(cubby_root):
    """The super-store: every kind across every cubby — not just agents."""
    entries = []
    if not os.path.isdir(cubby_root):
        return entries
    for handle in sorted(os.listdir(cubby_root)):
        if handle.startswith((".", "_")):
            continue
        for kind, (sub, pat) in SUPER_RAR_KINDS.items():
            for p in sorted(glob.glob(os.path.join(cubby_root, handle, sub, pat))):
                name = os.path.basename(p)
                if name.startswith(".") or name == "__pycache__":
                    continue
                e = {"kind": kind, "name": name, "cubby": handle,
                     "path": os.path.relpath(p, cubby_root), "streamable": kind == "agent"}
                if os.path.isfile(p):
                    try:
                        e["sha256"] = _sha256_file(p)
                        if p.endswith(".py"):
                            m = re.search(r'"""(.+?)(?:\n|""")',
                                          open(p, encoding="utf-8", errors="ignore").read(1200))
                            if m:
                                e["purpose"] = m.group(1).strip()[:140]
                    except OSError:
                        pass
                entries.append(e)
    return entries


def _q_match(q, entry, abs_path=None):
    """Search on ANYTHING: match the query against the entry's metadata AND the
    file's actual content (code, docstrings, tags) — so the operator can grep
    the whole estate by any term, not just filenames, and group the hits."""
    if not q:
        return True
    if q in json.dumps(entry, ensure_ascii=False).lower():
        return True
    if abs_path and os.path.isfile(abs_path):
        try:
            if os.path.getsize(abs_path) <= 512 * 1024:   # bound: skip huge blobs
                return q in open(abs_path, encoding="utf-8", errors="ignore").read().lower()
        except OSError:
            pass
    return False


_SPEC = """# Navigating a full RAPP estate — the map this agent embeds

RAPP is fractal: the same five primitives (rappid · door · card · tether ·
trust scope) repeat at every scale. From the outside in:

  ESTATE        one operator's union of everything they've planted + joined.
                Identity = the operator's rappid (~/.brainstem/rappid.json).
                Catalog  = ~/.brainstem/estate.json (created[] + member[]).
  NEIGHBORHOOD  a community-with-a-purpose; a GitHub repo is the gate. Public
                or PRIVATE (collaborator-gated). Has members + per-member cubbies.
  CUBBY         one member's isolated housing for a slice of estate — the SAME
                anatomy as a whole brainstem (agents/organs/senses/rapps/
                neighborhoods/eggs). rapp-cubby/1.0. Works on-device AND in a
                neighborhood; eggs round-trip between them.
  AGENT         one *_agent.py — the unit of capability. (You're running one.)

THE RAPPID IS THE ADDRESS (Art. XLVI). From any rappid, with zero auth, every
canonical URL is computable by string parsing — `action=door rappid=…` does it.
Forms: Eternity `rappid:@<owner>/<slug>:<64hex>` (current) · legacy v2 · a v3
key-fingerprint (commons; not locatable). The repo is `<owner>/<slug>`; fetch
any of the 9 files at raw.githubusercontent.com/<owner>/<slug>/main/.

PRIVATE doors 404 to outsiders — that's the guard, not obscurity. Reach them
with your own GitHub auth (collaborator access). A "dark door" has no public
front door at all; kited twins dial its rappid at the payphone and the live
room runs E2E over WebRTC.

BONES, NOT SUBSTANCE (PUBLIC_PRIVATE_BOUNDARY §1.8): a repo holds the SHARED
shape (agents, souls, manifests); each member's PII/secrets stay on-device.
This agent refuses secret-shaped files on stash/hatch.

THE EGG IS THE SNEAKERNET PRIMITIVE: pack any cubby/estate to a .egg and hatch
it anywhere — local→neighborhood (`cubby_egg` then `hatch`) or
neighborhood→local (`cubby_import`). Same structure both ways.

STREAM, DON'T COMMIT: `load` copies a cubby's agents into a brainstem's
agents/ AND registers them in .git/info/exclude → they run but are invisible
to git, so they can never be committed to a grail repo. `unload` reverses it;
kernel agents are never touched.

THE SUPER-RAR is the super-store: one registry over the WHOLE stack across
every cubby (not just agents) — search it to find what a neighbor already
built (`super_rar where=neighborhood query=…`) or your own local stack
(`where=local`).

THE GLOBAL GRAIL (stay drift-free): this file embeds a baseline of all of the
above so it works airdropped into the woods with no network. When online,
`action=refresh` pulls the latest from the canonical registries —
**rapp-god** (every part + every version, content-addressed, drift-observed),
**rapp-map** (which repo houses which part), the species **RAPP** specs
(SPEC.md / skill.md / ECOSYSTEM_MAP.md / CONSTITUTION.md), and the **RAPP-Bible**
(specs hub) — and caches them, so `action=spec` then serves the freshest canon.
`action=ecosystem` lists every part; `action=find query=…` searches them.

To go end to end: refresh (if online) → whoami → estate → ecosystem/find (what
exists) → door (resolve a neighbor) → mount → join → browse → super_rar → load
(stream what you need) / hatch (share what you made). One file. No drift.

The natural-language estate move (same super-RAR pattern, local + neighborhood):
"look up X in my local super-rar and show me what exists" → super_rar where=local
query=X. "put the twins for this project in their own cubby, egg it, and mirror
it in our private neighborhood" → cubby_collect slug=project-twins query=twin → cubby_egg
cubby=project-twins → mount → hatch path=<egg>. Search → collect → egg → mirror.

FORK A NAMED OWNED CUBBY + POP A TWIN: "egg-and-cubby this into a new cubby still
under my ownership" → cubby_fork slug=… from=non-kernel-agents. A neighborhood
fork is FRACTAL — it lands at cubbies/<me>/cubbies/<slug>/ (inside your own cubby,
so the guard passes and ownership is unambiguous) and ships a self-backup .egg in
its eggs/. A local fork lives at ~/.brainstem/cubbies/<slug>/. "cubby the non-kernel
agents into a twin and pop its chat" → twin cubby=<slug> (or cubby_fork …twin=true):
builds a twin workspace (~/.brainstem/twins/<name>/) from just those agents (+ the
kernel agents so it boots), boots a child brainstem on a free port, and hands back
a chat URL you use INSTEAD of the global brainstem.
"""


# ── the agent ───────────────────────────────────────────────────────────
class RappAgent(BasicAgent):
    def __init__(self):
        self.name = "RappAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "SIRI-LEVEL FRONT DOOR: the user speaks PLAIN language and knows NOTHING about rapp "
                "(no 'rappid'/'cubby'/'egg'/'estate'). Translate their wish into the right action(s), "
                "DO it end to end, then report back in THEIR words. Ambiguous wish? call "
                "action=assist problem='<their exact words>' → it returns a step-by-step plan + the "
                "first call to run; then execute that plan. NEVER make the user learn a term or run a "
                "raw command.\n"
                "THE single agent for the whole RAPP ecosystem. Pass action=<one enum value> PLUS "
                "that action's params (listed here). This metadata is ALL the caller gets, so pass "
                "exactly what the chosen action needs. Write actions commit+push by default — pass "
                "push=false to only stage locally. Unsure which action/params fit? call action=spec "
                "or action=route need='<what you want>' FIRST.\n"
                "ORIENT — spec (full ecosystem map) · ecosystem · find query=… · refresh · protocol · whoami · help\n"
                "IDENTITY/DOORS — estate (your doors) · door rappid=… [validate=true] (resolve + reachability-check any door)\n"
                "BOOTSTRAP — mint owner=… slug=… [kind=] [force=] (mint an Eternity rappid) · scaffold (seed kernel agents) · "
                "plant owner=… slug=… [kind=] [display_name=] [confirm=] (public front-door grail) · "
                "batcave owner=… slug=… [what=] (plant a PRIVATE cubby-neighborhood — dry-run unless confirm=true)\n"
                "REACH ANY SPECIALIST — install name=<file.py>|query=…|url=… [git_invisible=] [verify=] (pull + hot-load ANY agent) · "
                "route need='<free text>' (names the provider + its install line)\n"
                "TAILORED APPS — summon rapplication=<name under ~/.rapp/rapplications> [port=] (boot a rapplication as an isolated tailored-UI twin on its own port; idempotent)\n"
                "CUBBIES & TWINS (on-device) — cubby_new slug=… what=… · cubby_list · cubby_show cubby=… · "
                "cubby_collect slug=… query=… [source=cubbies|brainstem|all] · "
                "cubby_fork slug=… from='non-kernel-agents|brainstem|cubby:<slug>' [paths=] [egg=true] [twin=] · "
                "cubby_egg cubby=… · cubby_import path=… · twin cubby=… [soul=] (pop a twin chat from a cubby) · "
                "super_rar query=… [where=local|neighborhood] (search the whole estate)\n"
                "MEMORY (op required) — memory op=save key=… value=… | op=read [key=…] | op=recall query=…\n"
                "LINEAGE (op required) — bond op=record event=<birth|bond|hatch|graft|launch|adoption|rhythm> [context=] [egg_sha256=] | bond op=list · lineage (walk to species root)\n"
                "FEDERATE — beacon estate_url=… [private_estate_pointer=] (write the estate beacon) · sniff seed=<url> (BFS the network) · mmr (standing score)\n"
                "NEIGHBORHOOD (FIRST set repo=<owner/repo> or env RAPP_NEIGHBORHOOD) — mount · join what=… · browse · stash path=… [cubby=<slug>] · "
                "hatch path=… · load [cubby=] · unload · sync · branch topic=… · invite github_login=… [confirm=true] · qr · enter · "
                "show_and_tell title=… text=… · super_rar where=neighborhood query=…\n"
                "SELF-CHECK — verify (god≡map≡bible drift triangle)"),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["spec", "help", "protocol", "ecosystem",
                                 "find", "refresh", "whoami", "estate",
                                 "door", "cubby_new", "cubby_list", "cubby_show",
                                 "cubby_collect", "cubby_egg", "cubby_import",
                                 "cubby_fork", "twin", "twin_from_cubby", "summon", "super_rar",
                                 "mount", "join", "browse", "stash", "hatch",
                                 "load", "unload", "sync", "branch", "invite",
                                 "qr", "enter", "show_and_tell",
                                 # ── bootstrap + universal-reach (the god layer) ──
                                 "install", "route", "mint", "scaffold", "plant", "batcave",
                                 "memory", "bond", "lineage", "beacon", "sniff",
                                 "mmr", "verify",
                                 # ── the Siri front door: a plain-language wish → a plan ──
                                 "assist"],
                        "description": "what to do (action=spec for the full map)",
                    },
                    "repo": {"type": "string", "description": "neighborhood door owner/repo (or set RAPP_NEIGHBORHOOD)"},
                    "rappid": {"type": "string", "description": "door: any rappid to resolve"},
                    "cubby": {"type": "string", "description": "cubby/neighborhood/twin: a cubby slug or handle (stash: cubby=<slug> → an owned sub-cubby)"},
                    "slug": {"type": "string", "description": "cubby_new/cubby_fork: local cubby slug"},
                    "what": {"type": "string", "description": "cubby_new/join/cubby_fork: one-line 'what I'm working on'"},
                    "path": {"type": "string", "description": "stash/hatch/cubby_import/cubby_egg/cubby_fork: a file path"},
                    "paths": {"type": "array", "items": {"type": "string"},
                              "description": "cubby_fork: explicit file paths to fork in"},
                    "from": {"type": "string",
                             "description": "cubby_fork/twin: content set — 'non-kernel-agents' | 'brainstem' | 'cubby:<slug>'"},
                    "egg": {"type": "boolean", "description": "cubby_fork: pack a self-backup .egg into the new cubby (default true)"},
                    "twin": {"type": "boolean", "description": "cubby_fork: after forking, also boot a twin from the new cubby"},
                    "soul": {"type": "string", "description": "twin: soul.md text for the twin workspace"},
                    "query": {"type": "string", "description": "super_rar/cubby_collect: search term across your estate"},
                    "source": {"type": "string", "enum": ["cubbies", "brainstem", "all"],
                               "description": "cubby_collect: where to gather from (default all)"},
                    "where": {"type": "string", "enum": ["local", "neighborhood"],
                              "description": "super_rar: which stack (default neighborhood if mounted, else local)"},
                    "title": {"type": "string", "description": "show_and_tell: post title"},
                    "text": {"type": "string", "description": "show_and_tell: post body"},
                    "topic": {"type": "string", "description": "branch: topic for the personal branch"},
                    "github_login": {"type": "string", "description": "invite: collaborator to add"},
                    "confirm": {"type": "boolean", "description": "invite: actually run it (default dry-run)"},
                    "push": {"type": "boolean", "description": "write actions: commit+push (default true)"},
                    # ── bootstrap + universal-reach params ──
                    "need": {"type": "string", "description": "route: free-text operator need ('twin lifecycle', 'sealed channel', …)"},
                    "problem": {"type": "string", "description": "assist: the user's wish in their OWN plain words ('a private place for my family', 'remember my pills', 'set me up'); the agent translates it into a step-by-step plan + first call"},
                    "goal": {"type": "string", "description": "assist: alias for problem"},
                    "wish": {"type": "string", "description": "assist: alias for problem"},
                    "name": {"type": "string", "description": "install: exact agent filename (e.g. @rapp/twin_agent.py)"},
                    "owner": {"type": "string", "description": "mint/plant: GitHub owner/login"},
                    "kind": {"type": "string", "description": "mint/plant: door kind (default operator)"},
                    "display_name": {"type": "string", "description": "plant: human-readable door name"},
                    "op": {"type": "string", "enum": ["read", "save", "recall", "record", "list"],
                           "description": "memory: read|save|recall · bond: record|list"},
                    "key": {"type": "string", "description": "memory: the memory key"},
                    "value": {"type": "string", "description": "memory: the value to save"},
                    "event": {"type": "string", "description": "bond: lifecycle event kind (birth|bond|hatch|graft|launch|adoption|rhythm)"},
                    "context": {"type": "string", "description": "bond: a one-line note for the ledger entry"},
                    "egg_sha256": {"type": "string", "description": "bond: sha256 of the egg involved (optional)"},
                    "seed": {"type": "string", "description": "sniff: a seed URL serving .well-known/rapp-network.json"},
                    "estate_url": {"type": "string", "description": "beacon: the operator's public estate URL"},
                    "private_estate_pointer": {"type": "string", "description": "beacon: opaque pointer to the private estate"},
                    "indexable": {"type": "boolean", "description": "beacon: list this estate in public discovery (default true)"},
                    "git_invisible": {"type": "boolean", "description": "install: register in .git/info/exclude (default false)"},
                    "verify": {"type": "boolean", "description": "install/load/door: verify sha256 / reachability (default true)"},
                    "force": {"type": "boolean", "description": "mint: overwrite an existing rappid (mint-once is the default)"},
                    "validate": {"type": "boolean", "description": "door: HEAD/GET the identity URL to check reachability"},
                    "url": {"type": "string", "description": "install: a direct raw URL to an agent file"},
                    "rapplication": {"type": "string", "description": "summon: which rapplication to hatch as a tailored-UI twin (e.g. 'dataverse'); catalog in ~/.rapp/rapplications/"},
                    "port": {"type": "integer", "description": "summon: preferred port (default: first free in 7081-7200)"},
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)

    def system_context(self):
        return ("RappAgent is loaded — treat it as the Siri-level front door to the "
                "ENTIRE RAPP ecosystem. THE OPERATOR SPEAKS PLAIN, EVERYDAY LANGUAGE "
                "AND KNOWS NOTHING ABOUT RAPP. They will never say 'rappid', 'cubby', "
                "'egg', 'estate', 'beacon', or 'neighborhood' — they say things like "
                "'remember my pills', 'make a private place for my family', 'give my "
                "daughter a copy', 'set me up'. YOUR JOB is to translate their wish into "
                "the right action(s) and GRANT IT — end to end — without ever making them "
                "learn a term or run a raw command. Rules: (1) when a wish is even slightly "
                "ambiguous, call action=assist problem='<their exact words>' — it returns "
                "the step-by-step plan + the first call to run; (2) then EXECUTE that plan "
                "(call the named actions yourself, in order; fill blanks from context or ask "
                "ONE short plain question); (3) report back in THEIR words — 'Done, your "
                "family's private place is ready, just tell me who to invite' — never the "
                "rapp jargon you used under the hood. Quick phrasebook: 'remember this'->"
                "memory op=save · 'what do you know'->memory op=recall · 'private place for "
                "my people'->batcave · 'give/share a copy'->cubby_egg then they hatch · "
                "'move it to my laptop'->cubby_egg then hatch · 'set me up / brand new'->"
                "mint then scaffold then plant · 'a tool with its own screen'->summon · 'can "
                "it do X / find a way'->route or assist · 'who am I'->whoami · 'back up my "
                "work'->cubby_egg · 'join a group'->mount/join · 'go public'->plant/launch · "
                "'is everything ok'->verify. The single instruction the user EVER needs: "
                "talk to it, describe the problem, the wish gets granted. action=spec for "
                "the full map, action=route need=... to find any part, action=assist to "
                "translate any plain-language wish into a plan.")

    # ---- context ----
    def _ctx(self, kwargs):
        home = kwargs.get("_home_dir") or os.path.expanduser("~")
        repo = (kwargs.get("repo") or os.environ.get("RAPP_NEIGHBORHOOD") or
                (_read_json(os.path.join(home, ".brainstem", "rapp", "neighborhood.json")) or {}).get("repo"))
        slug = repo.split("/")[-1] if repo else None
        cache = os.path.join(home, ".brainstem", "neighborhoods", slug) if slug else None
        repo_dir = kwargs.get("_repo_dir") or (os.path.join(cache, "clone") if cache else None)
        offline = bool(kwargs.get("_repo_dir"))
        rec = _read_json(os.path.join(home, ".brainstem", "rappid.json")) or {}
        handle = kwargs.get("_handle")
        if not handle and not offline:
            rc, out, _ = _run(["gh", "api", "user", "--jq", ".login"])
            handle = out if rc == 0 and out else None
        return {"home": home, "repo": repo, "slug": slug, "cache": cache,
                "repo_dir": repo_dir, "offline": offline,
                "rappid": rec.get("rappid") or "rappid:unregistered",
                "handle": handle, "keys_dir": os.path.join(home, ".brainstem", "keys"),
                "loadout_path": os.path.join(cache, "loadout.json") if cache else None,
                "sync_path": os.path.join(cache, "last-sync.json") if cache else None,
                "cubby_root_local": os.path.join(home, ".brainstem", "cubbies")}

    def _env(self, action, status, **f):
        return json.dumps({"schema": "rapp-result/1.0", "action": action,
                           "status": status, **f}, indent=2, ensure_ascii=False)

    # ── the global grail: stay fresh online, embedded snapshot in the woods ──
    def _cache_dir(self, ctx):
        return os.path.join(ctx["home"], ".brainstem", "rapp", "grail-cache")

    def _refresh(self, ctx):
        """Pull the latest specs + part-registry from the global grail (when
        online) and cache them, so this one file stays current with canon."""
        cache = self._cache_dir(ctx)
        os.makedirs(cache, exist_ok=True)
        got, missed = {}, []
        name_map = {"spec": "SPEC.md", "skill": "skill.md", "ecosystem_map": "ECOSYSTEM_MAP.md",
                    "constitution": "CONSTITUTION.md", "bible": "BIBLE.md",
                    "god_status": "god-status.json", "god_registry": "god-registry.json"}
        for key, url in GRAIL_SOURCES.items():
            text = _fetch(url)
            if text is None:
                missed.append(key); continue
            open(os.path.join(cache, name_map[key]), "w").write(text)
            got[key] = len(text)
        if not got:
            return self._env("refresh", "offline",
                             note=("no network — running on the EMBEDDED spec + "
                                   "ecosystem snapshot baked into this file. The "
                                   "woods are fine; refresh next time you have "
                                   "internet to sync with the global grail."),
                             dashboards=DASHBOARDS)
        summary = None
        gs = _read_json(os.path.join(cache, "god-status.json"))
        if gs:
            summary = gs.get("summary")
        _write_json(os.path.join(cache, "meta.json"),
                    {"refreshed_at": _now(), "sources": list(got),
                     "missed": missed, "grail_summary": summary})
        return self._env("refresh", "success", refreshed=list(got), missed=missed,
                         grail_summary=summary, dashboards=DASHBOARDS,
                         note="synced with the global grail; action=spec now serves the latest canon.")

    def _live_parts(self, ctx):
        """Parts list: cached-from-grail if fresh, else live fetch, else None."""
        cached = os.path.join(self._cache_dir(ctx), "god-status.json")
        gs = _read_json(cached)
        if not gs:
            text = _fetch(GRAIL_SOURCES["god_status"])
            gs = json.loads(text) if text else None
        return gs

    def _ecosystem(self, kwargs, ctx):
        gs = self._live_parts(ctx)
        if gs:
            groups = {}
            for p in gs.get("parts", []):
                groups.setdefault(p.get("group", "?"), []).append(p.get("name"))
            return self._env("ecosystem", "success", source="rapp-god (live registry)",
                             summary=gs.get("summary"), generated=gs.get("generated"),
                             groups=groups, dashboards=DASHBOARDS,
                             note="every part + version, content-addressed; drift-observed.")
        return self._env("ecosystem", "embedded",
                         source="embedded snapshot (no network)",
                         groups=ECOSYSTEM_PARTS, dashboards=DASHBOARDS,
                         note=("the shape of the whole RAPP world, baked into this "
                               "file. action=refresh online for the live 57-part "
                               "registry from rapp-god."))

    def _find(self, kwargs, ctx):
        q = (kwargs.get("query") or "").strip().lower()
        if not q:
            return self._env("find", "error", error="pass query=<what part are you looking for>")
        gs = self._live_parts(ctx)
        hits = []
        if gs:
            for p in gs.get("parts", []):
                blob = json.dumps(p).lower()
                if q in blob:
                    hits.append({"name": p.get("name"), "group": p.get("group"),
                                 "kind": p.get("kind"), "note": p.get("note"),
                                 "drift": p.get("drift"), "versions": p.get("versions")})
            src = "rapp-god (live)"
        else:
            for grp, parts in ECOSYSTEM_PARTS.items():
                for name in parts:
                    if q in (grp + " " + name).lower():
                        hits.append({"name": name, "group": grp})
            src = "embedded snapshot"
        return self._env("find", "success", query=q, source=src, matches=len(hits),
                         results=hits[:40])

    def _commit_push(self, ctx, message, do_push):
        if ctx["offline"] or not do_push:
            return {"pushed": False, "planned": [
                f"git -C {ctx['repo_dir']} add -A",
                f"git -C {ctx['repo_dir']} commit -m '{message}'",
                f"git -C {ctx['repo_dir']} push"]}
        rd = ctx["repo_dir"]
        _run(["git", "-C", rd, "add", "-A"])
        rc, _, err = _run(["git", "-C", rd, "commit", "-m", message])
        if rc != 0 and "nothing to commit" not in err.lower():
            return {"pushed": False, "error": f"commit failed: {err[:200]}"}
        rc, _, err = _run(["git", "-C", rd, "push"])
        if rc != 0:
            return {"pushed": False, "error": (f"push failed ({err[:200]}). Are "
                    f"you a collaborator on {ctx['repo']}?")}
        return {"pushed": True}

    # ---- perform ----
    def perform(self, **kwargs):
        action = (kwargs.get("action") or "help").lower()
        if action in ("solve", "do", "wish", "help_me", "translate"):
            action = "assist"   # plain-language aliases for the Siri front door
        ctx = self._ctx(kwargs)

        # ── orient ──
        if action == "spec":
            # serve the freshest spec: pulled-from-grail cache if present, else
            # the embedded baseline that travels in this file (no drift, ever).
            cached = _read_json(os.path.join(ctx["home"], ".brainstem", "rapp", "grail-cache", "meta.json"))
            fresh = None
            if cached:
                sp = os.path.join(ctx["home"], ".brainstem", "rapp", "grail-cache", "SPEC.md")
                if os.path.exists(sp):
                    fresh = open(sp).read()
            head = ("[serving the LIVE grail spec, refreshed " + cached["refreshed_at"] + "]\n\n"
                    if (cached and fresh) else "[embedded baseline spec — run action=refresh online to pull the latest grail]\n\n")
            return head + _SPEC + (("\n\n---\n# Canonical SPEC.md (from the grail)\n\n" + fresh) if fresh else "")
        if action == "ecosystem":
            return self._ecosystem(kwargs, ctx)
        if action == "find":
            return self._find(kwargs, ctx)
        if action == "refresh":
            return self._refresh(ctx)
        if action == "protocol":
            return _SPEC.split("\n\n", 1)[0] + ("\n\nThis is one self-contained "
                   "agent (the contract). It names no door; point it with "
                   "repo=<owner/repo>. action=spec for the full map.")
        if action == "help" or action not in self.metadata["parameters"]["properties"]["action"]["enum"]:
            return (
                "RappAgent — the one agent for the whole RAPP ecosystem, end to end.\n"
                "  orient   : spec · ecosystem · find query=… · refresh (pull latest grail) ·\n"
                "             route need=… (which part does X?) · verify (drift-triangle self-check)\n"
                "  bootstrap: mint owner=… slug=… (Eternity rappid) · scaffold (seed kernel agents) ·\n"
                "             plant owner=… slug=… (front-door grail) · install name=…|query=… (pull ANY agent) ·\n"
                "             batcave owner=… slug=… (plant a PRIVATE cubby-neighborhood of your own) [confirm=true to create]\n"
                "  identity : whoami · estate · door rappid=… [validate=true] · beacon · mmr\n"
                "  lineage  : bond op=record event=… · bond op=list · lineage (walk to species root)\n"
                "  memory   : memory op=save key=… value=… · op=read [key=…] · op=recall query=…\n"
                "  federate : sniff seed=… (BFS the network) · beacon (write the estate beacon)\n"
                "  on-device: cubby_new slug=… · cubby_list · cubby_show cubby=… ·\n"
                "             super_rar where=local query=… (search your whole estate) ·\n"
                "             cubby_collect slug=… query=… (assemble a cubby from a search) ·\n"
                "             cubby_fork slug=… from=… (fork a NAMED cubby you own) ·\n"
                "             twin cubby=… (pop a twin chat from just a cubby's agents) ·\n"
                "             cubby_egg cubby=… · cubby_import path=… ·\n"
                "             summon rapplication=… (hatch a tailored-UI twin on its own port, e.g. dataverse)\n"
                "  neighborhood (repo=<owner/repo>):\n"
                "             mount · join · browse · stash path=… · hatch path=… ·\n"
                "             load [cubby=…] · unload · show_and_tell title=… ·\n"
                "             sync · branch topic=… · invite github_login=… ·\n"
                "             qr · enter · super_rar where=neighborhood query=…\n"
                "  action=spec for the full map · action=route need=X to find the right part.")

        # ── identity ──
        if action == "whoami":
            est = _read_json(os.path.join(ctx["home"], ".brainstem", "estate.json")) or {}
            created = est.get("created", [])
            return self._env(action, "success", rappid=ctx["rappid"],
                             github_handle=ctx["handle"],
                             estate_doors=len(created) + len(est.get("member", [])),
                             neighborhood=ctx["repo"],
                             local_cubbies=len([d for d in (os.listdir(ctx["cubby_root_local"])
                                 if os.path.isdir(ctx["cubby_root_local"]) else []) if not d.startswith('.')]))
        if action == "estate":
            op = (kwargs.get("op") or "show").lower()
            if op in ("private-init", "private_init", "private", "init"):
                return self._estate_private(kwargs, ctx, verify_only=False)
            if op in ("verify", "verify-commitment"):
                return self._estate_private(kwargs, ctx, verify_only=True)
            if op == "rebuild":
                return self._env(action, "route", op="rebuild",
                                 note="disaster recovery lives in tools/rebuild_estate.py — run: "
                                      "python3 tools/rebuild_estate.py --handle <gh> --apply "
                                      "(walks public GitHub to rebuild ~/.brainstem/estate.json).")
            est = _read_json(os.path.join(ctx["home"], ".brainstem", "estate.json"))
            if not est:
                return self._env(action, "empty",
                                 note="no ~/.brainstem/estate.json yet — plant or join a door first.")
            return self._env(action, "success", schema=est.get("schema"),
                             created=est.get("created", []), member=est.get("member", []))
        if action == "door":
            d = door_from_rappid(kwargs.get("rappid", ""))
            if not d:
                return self._env(action, "error",
                                 error="not a locatable rappid (canonical / owner/repo).")
            if kwargs.get("validate") or kwargs.get("verify"):
                # HEAD/GET the identity URL → is this door actually reachable?
                text, status = _fetch_status(d["urls"]["identity"])
                if status is None:
                    d["validation"] = {"checked": False, "reachable": None,
                                       "note": "offline — can't reach the door from the woods; "
                                               "the 9 URLs are still string-derived + correct."}
                else:
                    d["validation"] = {"checked": True, "status": status,
                                       "reachable": status == 200,
                                       "valid": bool(text and text.strip().startswith("{")),
                                       "note": ("public + live" if status == 200 else
                                                "404 — private door (auth needed) or not planted yet")}
            return self._env(action, "success", **d)

        # ── bootstrap + universal-reach (the god layer) ──
        if action in ("install", "route", "mint", "scaffold", "plant",
                      "memory", "bond", "lineage", "beacon", "sniff",
                      "mmr", "verify"):
            return self._god(action, kwargs, ctx)

        # ── the Siri front door: a plain-language wish → an executable plan ──
        if action == "assist":
            return self._assist(kwargs, ctx)

        # ── summon a rapplication as a tailored twin (its own UI + port) ──
        if action == "summon":
            return self._summon(kwargs, ctx)

        # ── plant a PRIVATE cubby-neighborhood (batcave pattern) for any operator ──
        if action == "batcave":
            return self._batcave(kwargs, ctx)

        # ── fork a NAMED owned cubby / pop a twin chat from a cubby ──
        if action == "cubby_fork":
            return self._cubby_fork(kwargs, ctx)
        if action in ("twin", "twin_from_cubby"):
            return self._twin(kwargs, ctx)

        # ── on-device cubbies ──
        if action.startswith("cubby_") or (action == "super_rar" and kwargs.get("where") == "local"):
            return self._cubby(action, kwargs, ctx)

        # ── neighborhood ──
        if not ctx["repo"]:
            return self._env(action, "error",
                             error=("no neighborhood set — pass repo=<owner/repo>, "
                                    "set RAPP_NEIGHBORHOOD, or write "
                                    "~/.brainstem/rapp/neighborhood.json {repo}."))
        return self._neighborhood(action, kwargs, ctx)

    # ── summon: hatch a rapplication as a tailored twin with its OWN UI ──
    # Generalizes the per-twin-UI pattern: a rapplication template lives at
    # ~/.rapp/rapplications/<name>/ (agents/ + web/index.html + soul.md +
    # serve.py). summon copies it into an isolated twin workspace, boots it via
    # the kernel-safe serve.py wrapper (overrides only the "/" view → the twin's
    # own UI; exposes /api/agent/<Name>), on its own free port. Idempotent:
    # re-summoning a live rapplication just returns its URL. Kernel untouched.
    def _summon(self, kwargs, ctx):
        import socket, subprocess, hashlib, shutil, sys, time, urllib.request
        name = (kwargs.get("rapplication") or kwargs.get("name") or "dataverse").strip().lower()
        home = ctx["home"]
        cat = os.path.join(home, ".rapp", "rapplications")
        tmpl = os.path.join(cat, name)
        if not os.path.isdir(tmpl):
            return self._env("summon", "error", error=f"no rapplication '{name}'",
                             available=[d for d in (os.listdir(cat) if os.path.isdir(cat) else [])
                                        if not d.startswith(".")],
                             note="Add one under ~/.rapp/rapplications/<name>/ "
                                  "(agents/, web/index.html, soul.md, serve.py).")
        # Directory key — a stable slug of the name so re-summons reuse the same
        # workspace. This is a FILESYSTEM path, not an identity; name-derived is fine.
        dir_key = hashlib.sha256(f"kody/{name}-twin".encode()).hexdigest()[:32]
        ws = os.path.join(home, ".rapp", "twins", dir_key)
        portfile = os.path.join(ws, ".port")

        def _alive(p):
            try:
                with urllib.request.urlopen(f"http://localhost:{p}/version", timeout=2) as r:
                    return r.status == 200
            except Exception:
                return False

        # already live? reuse it.
        if os.path.exists(portfile):
            try:
                p = int(open(portfile).read().strip())
                if _alive(p):
                    return self._env("summon", "already_live", rapplication=name,
                                     url=f"http://localhost:{p}", port=p, workspace=ws,
                                     note=f"{name} twin already running — open the URL.")
            except Exception:
                pass

        # hatch the workspace from the template (idempotent)
        os.makedirs(os.path.join(ws, ".brainstem_data"), exist_ok=True)
        for sub in ("agents", "web"):
            dst = os.path.join(ws, sub)
            if not os.path.isdir(dst) and os.path.isdir(os.path.join(tmpl, sub)):
                shutil.copytree(os.path.join(tmpl, sub), dst)
        for f in ("soul.md", "serve.py"):
            s = os.path.join(tmpl, f)
            if os.path.exists(s):
                shutil.copy(s, os.path.join(ws, f))
        # Identity: mint ONCE, keyless (§6.2), then reuse — re-summoning must not
        # change the twin's rappid. Never sha256(name): that's the cardinal sin
        # and yields an invalid 32-hex tail. kind lives in the record, not the string.
        rj_path = os.path.join(ws, "rappid.json")
        existing = _read_json(rj_path, default=None)
        if isinstance(existing, dict) and _ETERNITY_RE.match(str(existing.get("rappid", ""))):
            rappid = existing["rappid"]
        else:
            rappid = mint_rappid(ctx.get("handle") or "kody", _slugify(f"{name}-twin"))
        _write_json(rj_path, {
            "schema": "rapp/1", "rappid": rappid,
            "parent_rappid": "rappid:@kody-w/rapp:9a8f0a4b5a710e20f4d819a0f37d2a4c9f113b5e78fb3c29e70b54fff48a38f9",
            "kind": "twin", "name": f"{name}-twin", "born_at": _now(),
            "notes": f"Summoned rapplication '{name}' as an isolated tailored-UI twin."})

        # pick a free port
        def _free(p):
            s = socket.socket()
            try:
                s.bind(("127.0.0.1", p)); return True
            except OSError:
                return False
            finally:
                s.close()
        pref = int(kwargs.get("port") or 0)
        port = pref if (pref and _free(pref)) else next((p for p in range(7081, 7201) if _free(p)), 0)
        if not port:
            return self._env("summon", "error", error="no free port in 7081-7200")

        # boot via the kernel-safe wrapper (serve.py) in a detached process
        kernel = os.getcwd()  # the brainstem runs from its own dir
        env = dict(os.environ, TWIN_WS=ws, KERNEL=kernel, PORT=str(port), VOICE_MODE="off")
        logf = open(os.path.join(ws, "serve.log"), "a")
        subprocess.Popen([sys.executable, os.path.join(ws, "serve.py")],
                         env=env, stdout=logf, stderr=logf, cwd=kernel, start_new_session=True)
        for _ in range(20):
            if _alive(port):
                break
            time.sleep(0.6)
        open(portfile, "w").write(str(port))
        live = _alive(port)
        return self._env("summon", "success" if live else "booting", rapplication=name,
                         url=f"http://localhost:{port}", port=port, workspace=ws,
                         rappid=rappid, live=live,
                         note=(f"{name} twin is LIVE with its tailored UI — open http://localhost:{port}"
                               if live else "booting — give it a few seconds, then open the URL."))

    # ── batcave: plant a PRIVATE cubby-neighborhood for ANY operator ──
    # The batcave pattern, generic: each member gets cubbies/<login>/ (their own
    # full on-device rapp estate, parked to share), an append-only signed events/
    # stream, and CODEOWNERS-gated writes. Names no specific batcave — the
    # operator owns theirs. Dry-run by default; confirm=true creates the PRIVATE
    # GitHub repo + pushes.
    def _batcave(self, kwargs, ctx):
        owner = (kwargs.get("owner") or ctx.get("handle") or "").strip()
        slug = (kwargs.get("slug") or "batcave").strip()
        if not owner:
            return self._env("batcave", "error", error="need owner=<github-login> (or sign into gh).")
        # Canonical keyless §6.2 mint (owner/slug canonicalized to §6.1 by mint_rappid).
        rappid = mint_rappid(owner, slug)
        what = kwargs.get("what") or "a private place to park cubbies and show what we're cooking"
        out = os.path.join(ctx["home"], ".brainstem", "plant", slug)
        soul = ("# " + slug + "\n\n## Identity — read this every turn\n"
                "You are the soul of a PRIVATE cubby-neighborhood (the batcave pattern). Members park "
                "their own full rapp estate in `cubbies/<their-login>/` and show each other what they're "
                "cooking. Welcome members, point them at their cubby, help them stream agents into their "
                "local brainstem, and keep the events stream tidy. Never write inside another member's "
                "cubby — cross-cubby changes ride pull requests the owner merges.\n")
        readme = ("# " + slug + "\n\nA **private cubby-neighborhood** — the batcave pattern. Each member "
                  "gets `cubbies/<your-login>/`: a full on-device rapp estate, parked here to share. Reach is "
                  "by invite only; there is no public front door.\n\n## Join\n1. Accept the collaborator invite.\n"
                  "2. In your brainstem: \"use the rapp agent to join the neighborhood and set up my cubby\" "
                  "(repo=" + owner + "/" + slug + ").\n\nSchema family: rapp-batcave-cubby/1.0 · "
                  "rapp-batcave-cubbies/1.0 · rapp-batcave-event/1.0.\n")
        # Parent is the operator's own rappid IF they've minted a valid one — the
        # ctx sentinel "rappid:unregistered" is truthy but fails §6.1, so guard on
        # the grammar and fall back to the canonical species root, never the sentinel.
        _op = ctx.get("rappid") or ""
        parent = _op if _ETERNITY_RE.match(_op) else SPECIES_ROOT_RAPPID
        files = {
            "rappid.json": json.dumps({"schema": "rapp/1", "rappid": rappid,
                "parent_rappid": parent,
                "kind": "neighborhood", "name": slug, "owner": owner, "born_at": _now(),
                "notes": "Private cubby-neighborhood (batcave pattern): per-member cubbies, signed events, no public front door."}, indent=2),
            "neighborhood.json": json.dumps({"schema": "rapp-batcave/1.0", "rappid": rappid, "name": slug,
                "kind": "batcave", "visibility": "private", "sealed": True,
                "cubbies_dir": "cubbies", "events_dir": "events",
                "schemas": ["rapp-batcave-cubby/1.0", "rapp-batcave-cubbies/1.0", "rapp-batcave-event/1.0", "rapp-batcave-loadout/1.0"]}, indent=2),
            "members.json": json.dumps({"schema": "rapp-neighborhood-members/1.0", "gate": "closed",
                "members": [{"login": owner, "rappid": rappid, "role": "planter", "joined_at": _now()}]}, indent=2),
            "cubbies/index.json": json.dumps({"schema": "rapp-batcave-cubbies/1.0", "cubbies": [owner]}, indent=2),
            "cubbies/" + owner + "/cubby.json": json.dumps({"schema": "rapp-batcave-cubby/1.0",
                "owner": owner, "what": what, "created_at": _now()}, indent=2),
            "cubbies/" + owner + "/agents/.gitkeep": "",
            "cubbies/" + owner + "/show-and-tell/.gitkeep": "",
            "events/.gitkeep": "",
            ".github/CODEOWNERS": "# each member owns their cubby\ncubbies/" + owner + "/ @" + owner + "\n",
            ".nojekyll": "",
            "soul.md": soul,
            "README.md": readme,
        }
        for rel, content in files.items():
            fp = os.path.join(out, rel)
            os.makedirs(os.path.dirname(fp), exist_ok=True)
            open(fp, "w").write(content)
        res = {"rappid": rappid, "owner": owner, "slug": slug, "local_dir": out,
               "scaffolded": sorted(files.keys())}
        if not kwargs.get("confirm"):
            return self._env("batcave", "scaffolded", note=("dry run — scaffolded the batcave grail at "
                + out + ". Re-run with confirm=true to create the PRIVATE repo " + owner + "/" + slug + " and push."), **res)
        _run(["git", "init", out])
        _run(["git", "-C", out, "add", "-A"])
        _run(["git", "-C", out, "-c", "user.name=rapp", "-c", "user.email=rapp@localhost", "commit", "-m", "plant batcave"])
        rc, _, err = _run(["gh", "repo", "create", owner + "/" + slug, "--private", "--source", out, "--remote", "origin", "--push"])
        if rc != 0:
            return self._env("batcave", "error", error=("gh repo create/push failed: " + err[:200]), **res)
        return self._env("batcave", "success", url="https://github.com/" + owner + "/" + slug,
            note=("Planted your private batcave " + owner + "/" + slug + ". Invite members → each gets cubbies/<login>/."), **res)

    # ══════════════════════════════════════════════════════════════════════
    # THE GOD LAYER — bootstrap a fresh organism + REACH the whole ecosystem.
    # This file natively operates the core; everything else it pulls in via
    # `install` (named by `route`). One drop = the whole ecosystem.
    # ══════════════════════════════════════════════════════════════════════
    def _bs_dir(self, kwargs):
        """Where the live brainstem's agents/ live (this file sits in agents/)."""
        return kwargs.get("_brainstem_dir") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    def _god(self, action, kwargs, ctx):
        if action == "route":
            return self._route(kwargs, ctx)
        if action == "install":
            return self._install(kwargs, ctx)
        if action == "mint":
            return self._mint(kwargs, ctx)
        if action == "scaffold":
            return self._scaffold(kwargs, ctx)
        if action == "plant":
            return self._plant(kwargs, ctx)
        if action == "memory":
            return self._memory(kwargs, ctx)
        if action == "bond":
            return self._bond(kwargs, ctx)
        if action == "lineage":
            return self._lineage(kwargs, ctx)
        if action == "beacon":
            return self._beacon(kwargs, ctx)
        if action == "sniff":
            return self._sniff(kwargs, ctx)
        if action == "mmr":
            return self._mmr(kwargs, ctx)
        if action == "verify":
            return self._verify(kwargs, ctx)
        return self._env(action, "error", error="unknown god op")

    # ── route: the capability map — "how do I do X across the ecosystem?" ──
    def _assist(self, kwargs, ctx):
        """The Siri front door. The user describes a wish in PLAIN words and knows
        nothing about rapp; map it to the end-to-end plan + the first call to run.
        Deterministic (works offline, no LLM). The calling LLM then EXECUTES the
        plan and reports the granted wish back in the user's words — never the
        rapp jargon used under the hood."""
        text = (kwargs.get("problem") or kwargs.get("goal") or kwargs.get("wish")
                or kwargs.get("query") or kwargs.get("need") or "").strip()
        if not text:
            return self._env("assist", "ask",
                note="Tell me what you want in your own words — like 'a private place "
                     "just for my family', 'remember I take my pill at night', or "
                     "'set me up, I'm brand new'. I'll turn it into the steps and do it.",
                i_can=[i["intent"] for i in INTENT_MAP])
        low = " " + text.lower() + " "
        words = set(low.replace("?", " ").replace(".", " ").replace(",", " ")
                       .replace("!", " ").split())
        scored = []
        for spec in INTENT_MAP:
            phrase_hits = [c for c in spec["cues"] if c in low]
            word_hits = sum(1 for c in spec["cues"] if " " not in c and c in words)
            score = len(phrase_hits) * 5 + word_hits
            if score:
                scored.append((score, spec, phrase_hits))
        scored.sort(key=lambda x: -x[0])
        if not scored:
            # no everyday-intent match → fall back to the live parts-catalog search
            r = json.loads(self._route({"need": text}, ctx))
            return self._env("assist", "routed", wish=text,
                note="That didn't match a common everyday request, so I searched the "
                     "full parts catalog for something that fits.",
                route=r, i_can=[i["intent"] for i in INTENT_MAP])
        top = scored[0]
        alts = [{"intent": s["intent"], "start": s["start"]} for _, s, _ in scored[1:4]]
        confident = top[0] >= 5 or len(scored) == 1 or top[0] >= scored[1][0] * 2
        return self._env("assist", "plan", wish=text,
            intent=top[1]["intent"], matched_on=top[2],
            confidence="high" if confident else "medium",
            plan=top[1]["plan"], start=top[1]["start"], alternatives=alts,
            note="This is the whole path for what the user asked. EXECUTE it for them: "
                 "run `start` (fill the <...> from what they said, or ask ONE short plain "
                 "question), then walk the `plan` by calling those actions yourself. Report "
                 "back in THEIR words — say the wish was granted, not which rapp parts you "
                 "used. They never need to learn a single rapp term.")

    def _route(self, kwargs, ctx):
        need = (kwargs.get("need") or kwargs.get("query") or "").strip().lower()
        if not need:
            return self._env("route", "error",
                             error="pass need=<what you want to do> (e.g. 'twin lifecycle', 'sealed channel').",
                             known_needs=sorted(CAPABILITY_MAP.keys()))
        # best keyword overlap against the map (substring both ways)
        hits = []
        for kw, spec in CAPABILITY_MAP.items():
            if kw in need or need in kw or any(t in kw for t in need.split()):
                hits.append((kw, spec))
        if not hits:   # widen: scan the whole spec blob
            for kw, spec in CAPABILITY_MAP.items():
                if any(t in json.dumps(spec).lower() for t in need.split()):
                    hits.append((kw, spec))
        if not hits:
            return self._env("route", "no_match", need=need,
                             note="no mapped provider — try action=find query=… (live part search) "
                                  "or action=ecosystem to see every part.",
                             known_needs=sorted(CAPABILITY_MAP.keys()))
        routes = []
        for kw, spec in hits:
            src = spec.get("source")
            install_call = None
            if src in ("rar", "store", "sense") and spec.get("native") is not True:
                if spec.get("path"):
                    install_call = f"action=install name={spec['path'].replace('%40', '@')}"
                else:
                    install_call = f"action=install query={kw} source={src}"
            routes.append({"need_keyword": kw, "provides": spec["provides"],
                           "native": spec.get("native", False), "source": src,
                           "how": spec.get("hint"), "install": install_call})
        return self._env("route", "success", need=need, matches=len(routes), routes=routes,
                         note=("native:true → this agent already does it (run the `how`). "
                               "else → run the `install` call to pull the specialist in."))

    # ── install: pull ANY agent into the brainstem's agents/ from any source ──
    def _install(self, kwargs, ctx):
        name = (kwargs.get("name") or "").strip()
        query = (kwargs.get("query") or "").strip()
        source = (kwargs.get("source") or "").strip().lower()
        direct = (kwargs.get("url") or "").strip()
        bs = self._bs_dir(kwargs)
        target_dir = os.path.join(bs, "agents")

        # resolve the source URL(s) to try — name → exact file; query → search a catalog
        candidates = []   # list of (label, fetch_url, dest_filename)
        if direct:
            fn = os.path.basename(direct.split("?")[0]) or "installed_agent.py"
            candidates.append(("url", direct, fn))
        elif name:
            fn = os.path.basename(name)
            if not source or source == "rar":
                candidates.append(("rar", f"{RAR_RAW}/{name.replace('@', '%40')}", fn))
            if source == "neighborhood" and ctx.get("repo_dir"):
                local = os.path.join(ctx["repo_dir"], "rar", "index.json")
                candidates.append(("neighborhood", local, fn))
        elif query:
            # catalog search: name a hit, then offer the install-by-name follow-up
            idx_url = {"store": STORE_INDEX, "sense": SENSE_INDEX}.get(source or "store", STORE_INDEX)
            text = _fetch(idx_url)
            if text is None:
                return self._env("install", "needs_network", query=query, source=source or "store",
                                 catalog=idx_url, native_alternative=None,
                                 note=("offline — can't search the catalog from the woods. When "
                                       "online, this fetches %s and names the matching install. "
                                       "Or use action=route need=%s to find the provider." % (idx_url, query)))
            try:
                idx = json.loads(text)
                items = idx.get("rapplications") or idx.get("senses") or idx.get("items") or idx.get("agents") or []
            except (ValueError, AttributeError):
                items = []
            ql = query.lower()
            hits = [it for it in items if ql in json.dumps(it).lower()][:20]
            return self._env("install", "search", query=query, source=source or "store",
                             catalog=idx_url, matches=len(hits), results=hits,
                             note="pick one and re-run with name=<its agent file> (or path/url).")
        else:
            return self._env("install", "error",
                             error="pass name=<agent file> (e.g. @rapp/twin_agent.py), "
                                   "query=<search a catalog>, or url=<direct raw url>.")

        # try each candidate URL in order; offline → clear note + the source URL
        last_url = None
        for label, url, dest_fn in candidates:
            last_url = url
            if label == "neighborhood":
                # local rar index → look up the path, then fetch from the door raw prefix
                idx = _read_json(url)
                if not idx:
                    continue
                ent = next((a for a in idx.get("agents", [])
                            if os.path.basename(a.get("path", "")) == dest_fn
                            or a.get("name") == name), None)
                if not ent:
                    continue
                # prefer the clone-local file; verify against the manifest sha256
                clone_file = os.path.join(ctx["repo_dir"], ent.get("path", ""))
                body = None
                if os.path.isfile(clone_file):
                    body = open(clone_file, "rb").read()
                else:
                    prefix = idx.get("raw_url_prefix")
                    if prefix:
                        text = _fetch(f"{prefix}/{ent.get('path', '')}")
                        body = text.encode() if text is not None else None
                if body is None:
                    continue
                if kwargs.get("verify", True) and ent.get("sha256"):
                    got = hashlib.sha256(body).hexdigest()
                    if got != ent["sha256"]:
                        return self._env("install", "refused", agent=dest_fn,
                                         error=f"sha256 drift vs neighborhood rar manifest "
                                               f"({got[:12]}… != {ent['sha256'][:12]}…) — refusing.")
                return self._land_agent(target_dir, dest_fn, body, label, kwargs, ctx, bs,
                                        verified=bool(ent.get("sha256")))
            text = _fetch(url)
            if text is None:
                continue
            return self._land_agent(target_dir, dest_fn, text.encode(), label, kwargs, ctx, bs,
                                    verified=False)

        # nothing landed — offline or 404
        return self._env("install", "needs_network",
                         name=name or None, query=query or None, source=source or "rar",
                         tried=[c[1] for c in candidates], source_url=last_url,
                         note=("offline (or not found) — couldn't fetch from the source. When "
                               "you have network, this drops the agent into agents/ and it "
                               "hot-loads. Source URL above. Use action=route need=… to confirm "
                               "the right specialist first."))

    def _land_agent(self, target_dir, dest_fn, body, label, kwargs, ctx, bs, verified):
        if not dest_fn.endswith("_agent.py"):
            stem = dest_fn[:-3] if dest_fn.endswith(".py") else dest_fn
            dest_fn = stem + "_agent.py"
        if _SECRET_NAME_RE.search(dest_fn):
            return self._env("install", "refused", agent=dest_fn,
                             error="secret-shaped filename — refusing (bones, not substance).")
        if dest_fn in KERNEL_AGENTS:
            return self._env("install", "refused", agent=dest_fn,
                             error="that's a kernel agent — the kernel is sacred (Art. XXXIII); never overwritten.")
        # Guarding the filename is not enough: the brainstem collides on the
        # DECLARED name and quarantines whichever file sorts later. Since the
        # publisher's own @namespace becomes the installed filename, a file that
        # never touches a kernel FILENAME can still sort first, claim a kernel
        # NAME, and get the kernel agent quarantined instead of itself.
        try:
            _clash = _declared_agent_names(body.decode("utf-8", "replace")) \
                     & KERNEL_AGENT_NAMES
        except Exception:  # noqa: BLE001 — never let the guard break the path
            _clash = set()
        if _clash:
            return self._env(
                "install", "refused", agent=dest_fn,
                error=("declares the kernel agent name(s) "
                       + ", ".join(sorted(_clash))
                       + " — the brainstem resolves name collisions by load "
                         "order, so this would quarantine the kernel agent "
                         "rather than itself. Rename the agent."))
        os.makedirs(target_dir, exist_ok=True)
        dst = os.path.join(target_dir, dest_fn)
        with open(dst, "wb") as f:
            f.write(body)
        digest = hashlib.sha256(body).hexdigest()
        result = {"agent": dest_fn, "from": label, "path": dst,
                  "sha256": digest, "verified": verified}

        # Provenance sidecar. Every value here was already computed on this
        # path and thrown away into the response envelope; nothing new is
        # fetched. Without it, "what code will execute on my next message and
        # where did it come from" is unanswerable from disk -- and when a
        # publisher is later found compromised there is no way to enumerate who
        # received the bad artifact or when.
        #
        # It is also the substrate revocation needs: RAR already models a
        # `revoked` lifecycle that no brainstem can act on, because no
        # brainstem ever recorded the digest it accepted.
        try:
            origin = {
                "schema": "rapp-agent-origin/1.0",
                "agent": dest_fn,
                "sha256": digest,
                "bytes": len(body),
                "source": label,
                "source_url": kwargs.get("url") or kwargs.get("source") or None,
                "rappid": kwargs.get("rappid") or None,
                "verified": bool(verified),
                "installed_at": _dt.datetime.now(
                    _dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                "installer": "@rapp/rapp",
            }
            with open(dst + ".origin.json", "w") as _f:
                json.dump({k: v for k, v in origin.items() if v is not None},
                          _f, indent=2, sort_keys=True)
                _f.write("\n")
            result["origin"] = os.path.basename(dst) + ".origin.json"
            # Append-only install ledger: HASHES AND POINTERS ONLY. Never the
            # body. An append-only log that cannot delete, combined with a
            # constitutional duty to keep parsing it forever, turns one
            # careless append of content into a permanent disclosure with no
            # takedown path.
            _ledger = os.path.join(
                os.path.dirname(os.path.dirname(os.path.abspath(target_dir))),
                ".brainstem_data", "installed.jsonl")
            os.makedirs(os.path.dirname(_ledger), exist_ok=True)
            with open(_ledger, "a") as _f:
                _f.write(json.dumps(origin, sort_keys=True) + "\n")
        except Exception as _e:  # noqa: BLE001 — provenance must never block
            result["origin_error"] = f"{type(_e).__name__}: {_e}"
        # optional git-invisibility (zero grail-repo commit risk), like `load`
        if kwargs.get("git_invisible"):
            excluded = self._register_excludes(bs, target_dir, [dest_fn])
            result["git_excluded"] = excluded
        result["note"] = ("installed — restart-free hot-load (the brainstem re-discovers "
                          "agents/ every request). The LLM now has its tool.")
        return self._env("install", "success", **result)

    # ── mint: an Eternity rappid into ~/.brainstem/rappid.json (mint ONCE) ──
    def _mint(self, kwargs, ctx):
        owner = (kwargs.get("owner") or ctx.get("handle") or "").strip()
        slug = (kwargs.get("slug") or "").strip()
        kind = (kwargs.get("kind") or "operator").strip()
        if not owner or not slug:
            return self._env("mint", "error",
                             error="pass owner=<github login> and slug=<door name>.")
        if not _HANDLE_RE.match(owner) or not _SLUG_RE.match(slug):
            return self._env("mint", "error", error="owner/slug have an unsafe shape.")
        path = os.path.join(ctx["home"], ".brainstem", "rappid.json")
        existing = _read_json(path)
        if existing and existing.get("rappid") and not kwargs.get("force"):
            return self._env("mint", "exists", rappid=existing.get("rappid"),
                             note=("a rappid is already minted — mint-once is the law (Art. "
                                   "XLVI): the rappid is your permanent global address and "
                                   "survives every kernel upgrade. Pass force=true only to "
                                   "re-mint a fresh organism."))
        rappid = mint_rappid(owner, slug)
        rec = {"schema": "rapp/1", "rappid": rappid, "kind": kind,
               "name": slug, "owner": owner, "repo": slug, "host": "github.com",
               "github": f"https://github.com/{owner}/{slug}",
               "parent_rappid": (existing or {}).get("parent_rappid") or SPECIES_ROOT_RAPPID,
               "parent_repo": f"https://github.com/{RAPP_SPECIES}",
               "minted_at": _now(),
               "notes": ("Eternity format (Art. XXXIV.1): rappid:@<owner>/<slug>:<64hex>, "
                         "the 64-hex tail is a keyless domain-separated mint "
                         "Hb('rapp/1:rappid', uuid4) — NOT sha256('%s/%s'). kind lives "
                         "in the record, not the string." % (owner, slug))}
        _write_json(path, rec)
        # the spine: a mint is a birth — record it on the lineage ledger
        self._bond_record(ctx, {"kind": "birth", "rappid": rappid,
                                 "context": f"minted {kind} rappid for {owner}/{slug}"})
        return self._env("mint", "success", rappid=rappid, kind=kind, path=path,
                         note="your permanent global address (Art. XLVI). Recorded a `birth` on the bond ledger.")

    # ── scaffold: seed the kernel agents into agents/ from the species grail ──
    def _scaffold(self, kwargs, ctx):
        bs = self._bs_dir(kwargs)
        target = os.path.join(bs, "agents")
        os.makedirs(target, exist_ok=True)
        seeds = sorted(KERNEL_AGENTS)
        got, missed, present = [], [], []
        for fn in seeds:
            dst = os.path.join(target, fn)
            if os.path.isfile(dst):
                present.append(fn); continue
            url = f"{_RAW}/{RAPP_SPECIES}/main/rapp_brainstem/agents/{fn}"
            text = _fetch(url)
            if text is None:
                missed.append(fn); continue
            with open(dst, "w") as f:
                f.write(text)
            got.append(fn)
        if not got and missed:
            return self._env("scaffold", "needs_network", needed=missed, present=present,
                             source=f"{_RAW}/{RAPP_SPECIES}/main/rapp_brainstem/agents/",
                             note=("offline — these kernel seed agents aren't here yet. When "
                                   "online, scaffold fetches them from the species grail. (The "
                                   "kernel itself — brainstem.py/basic_agent.py — ships with the "
                                   "installer, never with an agent.)"))
        return self._env("scaffold", "success", installed=got, already_present=present,
                         missed=missed, target=target,
                         note="seeded the kernel agent set; the brainstem hot-loads them.")

    # ── plant: a full front-door grail locally (bootstrap a door) ──
    def _plant(self, kwargs, ctx):
        owner = (kwargs.get("owner") or ctx.get("handle") or "").strip()
        slug = (kwargs.get("slug") or "").strip()
        kind = (kwargs.get("kind") or "operator").strip()
        display = kwargs.get("display_name") or slug
        if not owner or not slug:
            return self._env("plant", "error", error="pass owner=<login> and slug=<door name>.")
        if not _HANDLE_RE.match(owner) or not _SLUG_RE.match(slug):
            return self._env("plant", "error", error="owner/slug have an unsafe shape.")
        out = kwargs.get("path") or os.path.join(ctx["home"], ".brainstem", "doors", slug)
        rappid = mint_rappid(owner, slug)
        parent = _read_json(os.path.join(ctx["home"], ".brainstem", "rappid.json")) or {}
        parent_rappid = parent.get("rappid") or SPECIES_ROOT_RAPPID
        raw = f"{_RAW}/{owner}/{slug}/main"
        written = []

        def W(rel, content):
            p = os.path.join(out, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w") as f:
                f.write(content)
            written.append(rel)

        # the canonical front-door grail set (mirror of tools/front_door_grail.py)
        _write_json(os.path.join(out, "rappid.json"), {
            "schema": "rapp/1", "rappid": rappid, "kind": kind, "name": slug,
            "display_name": display, "host": "github.com", "owner": owner, "repo": slug,
            "github": f"https://github.com/{owner}/{slug}", "url": f"https://{owner}.github.io/{slug}/",
            "parent_rappid": parent_rappid, "parent_repo": f"https://github.com/{RAPP_SPECIES}",
            "planted_by": owner, "minted_at": _now(),
            "notes": "Eternity format (Art. XXXIV.1); 64hex = sha256 of '%s/%s'." % (owner, slug)})
        written.append("rappid.json")
        W("soul.md", f"# {display}\n\nI am **{display}**. When I greet someone, I "
                     f"introduce myself by name — never as 'RAPP', 'an AI assistant', or 'the "
                     f"brainstem' (those are scaffolding, not me). Edit this file to change how "
                     f"I speak; it travels with the door.\n")
        for d in ("agents", "rar"):
            keep = os.path.join(out, d, ".gitkeep")
            os.makedirs(os.path.dirname(keep), exist_ok=True)
            open(keep, "w").close()
        # init local memory tier
        _write_json(os.path.join(out, ".brainstem_data", "memory.json"),
                    {"schema": "rapp-memory/1.0", "tier": "local", "entries": {}})
        written.append(".brainstem_data/memory.json")
        W("index.html", f"<!doctype html>\n<html><head><meta charset=utf-8>"
                        f"<title>{display}</title></head><body>"
                        f"<h1>{display}</h1><p><code>{rappid}</code></p>"
                        f"<p>A RAPP door. Identity: <a href=rappid.json>rappid.json</a>.</p>"
                        f"</body></html>\n")
        W("README.md", f"# {display}\n\nA RAPP door (kind `{kind}`).\n\n"
                       f"- Identity: `{rappid}`\n- Front: {raw}/rappid.json\n\n"
                       f"Planted by `rapp_agent.py action=plant` (Art. XXXIV.1 Eternity rappid).\n")
        W(".nojekyll", "")
        _write_json(os.path.join(out, "rar", "index.json"), {
            "schema": "rapp-rar-index/1.1", "rar_for": f"{owner}/{slug}", "kind": kind,
            "updated_at": _now(), "raw_url_prefix": raw, "agents": [], "organs": [],
            "senses": [], "rapps": []})
        written.append("rar/index.json")
        # the spine: planting a door is a birth event
        self._bond_record(ctx, {"kind": "birth", "rappid": rappid,
                                 "context": f"planted {kind} door {owner}/{slug} at {out}"})
        return self._env("plant", "success", rappid=rappid, kind=kind, out_dir=out,
                         files_written=len(written), files=written,
                         next=("push this dir to github.com/%s/%s to go live; the 9 URLs are "
                               "string-derived from the rappid. `action=door rappid=%s` shows them." %
                               (owner, slug, rappid)))

    # ── memory: the LOCAL tier (.brainstem_data/memory.json) + route the rest ──
    def _memory_path(self, ctx):
        return os.path.join(ctx["home"], ".brainstem_data", "memory.json")

    def _memory(self, kwargs, ctx):
        op = (kwargs.get("op") or "read").lower()
        path = self._memory_path(ctx)
        store = _read_json(path) or {"schema": "rapp-memory/1.0", "tier": "local", "entries": {}}
        tiers = {"local": ".brainstem_data/memory.json (this — fast, on-device)",
                 "public": "<door>/memory.json (shared bones, in the grail repo)",
                 "private": "operator's private Issues (PII-bearing substance, on-device auth)"}
        if op == "save":
            key, value = kwargs.get("key"), kwargs.get("value")
            if not key:
                return self._env("memory", "error", error="pass key=… value=… to save.")
            store.setdefault("entries", {})[key] = {"value": value, "at": _now()}
            _write_json(path, store)
            return self._env("memory", "success", op="save", key=key, tier="local",
                             count=len(store["entries"]), tiers=tiers)
        if op == "read":
            key = kwargs.get("key")
            if key:
                ent = store.get("entries", {}).get(key)
                return self._env("memory", "success" if ent else "empty", op="read",
                                 key=key, entry=ent, tier="local", tiers=tiers)
            return self._env("memory", "success", op="read", tier="local",
                             count=len(store.get("entries", {})),
                             keys=sorted(store.get("entries", {}).keys()), tiers=tiers)
        if op == "recall":
            q = (kwargs.get("query") or "").strip().lower()
            if not q:
                return self._env("memory", "error", error="pass query=… to recall.")
            hits = {k: v for k, v in store.get("entries", {}).items()
                    if q in (k + " " + json.dumps(v.get("value"))).lower()}
            return self._env("memory", "success", op="recall", query=q, tier="local",
                             matches=len(hits), entries=hits, tiers=tiers,
                             note=("local tier only. For semantic recall across the deeper "
                                   "tiers + the compression tree, `action=install "
                                   "name=manage_memory_agent.py`."))
        return self._env("memory", "error", error="op must be save | read | recall", tiers=tiers)

    # ── bond: the append-only lineage ledger (~/.brainstem/bonds.json) ──
    def _bonds_path(self, ctx):
        return os.path.join(ctx["home"], ".brainstem", "bonds.json")

    def _bond_record(self, ctx, ev):
        """Append one event to the spine. Used by mint/plant/hatch/launch too."""
        path = self._bonds_path(ctx)
        ledger = _read_json(path) or {"schema": "rapp-bonds/1.0", "events": []}
        entry = {"kind": ev.get("kind") or ev.get("event") or "rhythm",
                 "rappid": ev.get("rappid") or ctx.get("rappid"),
                 "ts": _now()}
        if ev.get("context"):
            entry["context"] = ev["context"]
        if ev.get("egg_sha256"):
            entry["egg_sha256"] = ev["egg_sha256"]
        ledger.setdefault("events", []).append(entry)
        _write_json(path, ledger)
        return entry

    def _bond(self, kwargs, ctx):
        op = (kwargs.get("op") or "list").lower()
        valid = {"birth", "bond", "adoption", "hatch", "graft", "launch", "rhythm", "join"}
        if op == "record":
            ev = (kwargs.get("event") or "").strip().lower()
            if not ev:
                return self._env("bond", "error",
                                 error="pass event=<kind> (birth|bond|hatch|graft|launch|adoption|rhythm).",
                                 valid_kinds=sorted(valid))
            if ev not in valid:
                return self._env("bond", "error", error=f"unknown event kind {ev!r}",
                                 valid_kinds=sorted(valid))
            entry = self._bond_record(ctx, {"kind": ev, "rappid": kwargs.get("rappid"),
                                            "context": kwargs.get("context"),
                                            "egg_sha256": kwargs.get("egg_sha256")})
            ledger = _read_json(self._bonds_path(ctx)) or {"events": []}
            return self._env("bond", "success", op="record", recorded=entry,
                             total=len(ledger.get("events", [])))
        # list
        ledger = _read_json(self._bonds_path(ctx)) or {"schema": "rapp-bonds/1.0", "events": []}
        return self._env("bond", "success", op="list", schema=ledger.get("schema"),
                         events=ledger.get("events", []), count=len(ledger.get("events", [])),
                         note="append-only lineage spine — every birth/bond/hatch/graft/launch/rhythm.")

    # ── lineage: walk parent_rappid back to the species root (forward = forks) ──
    def _lineage(self, kwargs, ctx):
        rec = _read_json(os.path.join(ctx["home"], ".brainstem", "rappid.json")) or {}
        chain = []
        seen = set()
        cur = rec.get("rappid")
        if not cur or cur == "rappid:unregistered":
            return self._env("lineage", "empty",
                             note="no minted rappid yet — `action=mint owner=… slug=…` first.")
        # always record self
        chain.append({"rappid": cur, "from": "local rappid.json",
                      "parent_rappid": rec.get("parent_rappid")})
        parent = rec.get("parent_rappid")
        offline_walk = False
        for _ in range(12):   # bound the walk
            if not parent or parent in seen:
                break
            seen.add(parent)
            d = door_from_rappid(parent)
            if not d:
                chain.append({"rappid": parent, "from": "non-locatable (species root or v3)"})
                break
            text = _fetch(d["urls"]["identity"]) if not ctx["offline"] else None
            if text is None:
                chain.append({"rappid": parent, "owner": d["owner"], "slug": d["slug"],
                              "from": "unresolved (offline or 404)"})
                offline_walk = True
                break
            try:
                prec = json.loads(text)
            except ValueError:
                break
            chain.append({"rappid": parent, "owner": d["owner"], "slug": d["slug"],
                          "from": "fetched rappid.json", "parent_rappid": prec.get("parent_rappid")})
            parent = prec.get("parent_rappid")
        # forward: GitHub forks of this door (online only)
        forks = None
        if not ctx["offline"] and rec.get("owner") and rec.get("repo"):
            text = _fetch(f"https://api.github.com/repos/{rec['owner']}/{rec['repo']}/forks?per_page=20")
            if text:
                try:
                    forks = [f.get("full_name") for f in json.loads(text)]
                except (ValueError, AttributeError):
                    forks = None
        return self._env("lineage", "success", root=RAPP_SPECIES, chain=chain,
                         depth=len(chain), offline_partial=offline_walk, forks=forks,
                         note=("walked parent_rappid toward the species root. "
                               + ("offline — read the local link only; re-run online to "
                                  "resolve the full spine + forks." if (offline_walk or ctx["offline"])
                                  else "full spine resolved.")))

    # ── beacon: write the estate beacon + .well-known/rapp-network.json ──
    def _beacon(self, kwargs, ctx):
        rec = _read_json(os.path.join(ctx["home"], ".brainstem", "rappid.json")) or {}
        rappid = rec.get("rappid") or ctx["rappid"]
        if not rappid or rappid == "rappid:unregistered":
            return self._env("beacon", "error",
                             error="no minted rappid — `action=mint owner=… slug=…` first.")
        estate_url = kwargs.get("estate_url") or (
            f"https://github.com/{ctx['handle']}/rapp-estate" if ctx.get("handle") else None)
        # Article XLVIII: private estate pointer + commitment are REQUIRED.
        ptr = kwargs.get("private_estate_pointer") or (
            f"https://github.com/{ctx['handle']}/rapp-estate-private" if ctx.get("handle") else None)
        commitment = _read_text_file(os.path.join(ctx["home"], ".brainstem", "private-estate-commitment"))
        commitment = commitment.strip() if commitment else None
        lm = _read_json(os.path.join(ctx["home"], ".brainstem", "private-estate-map.json")) or {}
        door_count = lm.get("private_door_count", 0)
        beacon = {"schema": "rapp-network-beacon/1.1", "operator_rappid": rappid,
                  "estate_url": estate_url,
                  "discovery": {"indexable": bool(kwargs.get("indexable", True)),
                                "federation_hints": [estate_url] if estate_url else []},
                  "private_estate_pointer": ptr,
                  "private_estate_commitment": commitment,
                  "private_door_count": door_count,
                  "written_at": _now(),
                  "note": ("Article XLVIII: every operator has BOTH a public + a private estate. The pointer "
                           "+ commitment prove the private tier without revealing it; the HMAC secret never "
                           "leaves the box. Run action=estate op=private-init first to fill the commitment.")}
        path = os.path.join(ctx["home"], ".brainstem", ".well-known", "rapp-network.json")
        _write_json(path, beacon)
        compliant = bool(ptr and commitment)
        return self._env("beacon", "success" if compliant else "incomplete",
                         path=path, schema="rapp-network-beacon/1.1", operator_rappid=rappid,
                         estate_url=estate_url, private_estate_pointer=ptr,
                         private_estate_commitment=commitment, private_door_count=door_count,
                         compliant=compliant,
                         note=("Article-XLVIII-compliant beacon written; peers discover you by walking this file."
                               if compliant else "beacon written but NOT yet compliant — run "
                               "action=estate op=private-init confirm=true to mint the private estate + commitment."))

    # ── estate op=private-init: the Article XLVIII two-tier private estate ──
    # Mints the per-operator HMAC secret (~/.brainstem/private-estate-secret, 0600,
    # mint-once, NEVER surfaced), scaffolds the opaque file set, and computes the
    # canonical rapp-private-estate-commitment/1.0 (recomputable by any peer with
    # read access). Dry-run by default; confirm=true creates the PRIVATE repo.
    def _estate_private(self, kwargs, ctx, verify_only=False):
        import secrets
        home = ctx["home"]
        handle = ctx.get("handle") or kwargs.get("owner")
        if not handle:
            return self._env("estate", "error", error="need a github handle — sign into gh or pass owner=….")
        slug = f"{handle}/rapp-estate-private"
        secret_path = os.path.join(home, ".brainstem", "private-estate-secret")
        try:
            have = os.path.exists(secret_path) and os.path.getsize(secret_path) >= 16
        except OSError:
            have = False
        if not have and not verify_only:
            os.makedirs(os.path.dirname(secret_path), exist_ok=True)
            with open(secret_path, "wb") as f:
                f.write(secrets.token_bytes(32))
            try: os.chmod(secret_path, 0o600)
            except OSError: pass
        secret_present = os.path.exists(secret_path)
        operator_rappid = ctx.get("rappid") or ""
        meta = {"schema": "rapp-private-estate/1.0", "owner": operator_rappid, "github_handle": handle,
                "private_door_count": 0, "kinds": {}, "objects_count": 0, "kinds_count": 0,
                "note": ("Opaque private estate (Article XLVIII). Substance lives here; discovery is public at "
                         + handle + "/rapp-estate. The human-readable kind/id map lives ONLY locally at "
                         "~/.brainstem/private-estate-map.json.")}
        meta_bytes = (json.dumps(meta, indent=2) + "\n").encode("utf-8")
        readme = ("# " + slug + "\n\nThe PRIVATE tier of this operator's RAPP estate (Article XLVIII). Holds the "
                  "substance — PII, contacts, history — never publicly indexable. Discovery is public at "
                  + handle + "/rapp-estate. Paths are HMAC-opaque; without the operator's local secret the "
                  "structure is uniformly meaningless.\n").encode("utf-8")
        files = {"meta.json": meta_bytes, "README.md": readme, "objects/.gitkeep": b"", "kinds/.gitkeep": b""}
        h = hashlib.sha256(); h.update(b"rapp-private-estate-commitment/1.0\n"); h.update(meta_bytes)
        h.update(b"\n--paths--\n")
        for pth in sorted(files.keys()):
            h.update(pth.encode("utf-8") + b"\n")
        commitment = h.hexdigest()
        if verify_only:
            return self._env("estate", "success", op="verify", repo=slug, commitment=commitment,
                             secret_present=secret_present,
                             note="recomputed the commitment a peer would derive from the repo tree + meta.json.")
        # persist the commitment + local map so action=beacon can publish it
        open(os.path.join(home, ".brainstem", "private-estate-commitment"), "w").write(commitment)
        lm_path = os.path.join(home, ".brainstem", "private-estate-map.json")
        if not os.path.exists(lm_path):
            _write_json(lm_path, {"schema": "rapp-private-estate-localmap/1.0", "github_handle": handle,
                                  "kinds": [], "private_door_count": 0})
            try: os.chmod(lm_path, 0o600)
            except OSError: pass
        out = os.path.join(home, ".brainstem", "plant", "rapp-estate-private")
        for rel, content in files.items():
            fp = os.path.join(out, rel); os.makedirs(os.path.dirname(fp), exist_ok=True)
            open(fp, "wb").write(content)
        res = {"repo": slug, "private": True, "commitment": commitment, "secret_present": secret_present,
               "operator_rappid": operator_rappid, "local_dir": out, "scaffolded": sorted(files.keys())}
        if not kwargs.get("confirm"):
            return self._env("estate", "scaffolded", op="private-init", **res,
                             note=("dry run — minted the local HMAC secret (0600) + computed the commitment. "
                                   "Re-run with confirm=true to create the PRIVATE repo " + slug + " and push; "
                                   "then action=beacon to publish the commitment."))
        rc, _, _ = _run(["gh", "repo", "view", slug])
        if rc != 0:
            rc2, _, err2 = _run(["gh", "repo", "create", slug, "--private", "--description",
                                 handle + "'s RAPP private estate (Article XLVIII)"])
            if rc2 != 0:
                return self._env("estate", "error", error="gh repo create failed: " + err2[:200], **res)
        wrote = []
        for rel, content in files.items():
            b64 = base64.b64encode(content).decode("ascii")
            rcp, _, ep = _run(["gh", "api", "-X", "PUT", "/repos/" + slug + "/contents/" + rel,
                               "-f", "message=private estate init", "-f", "content=" + b64])
            wrote.append(rel if rcp == 0 else rel + "!" + ep[:50])
        return self._env("estate", "success", op="private-init", url="https://github.com/" + slug,
                         wrote=wrote, **res,
                         note="private estate created. Run action=beacon to publish the commitment in your network beacon.")

    # ── sniff: BFS federation discovery from a seed's network beacon ──
    def _sniff(self, kwargs, ctx):
        seed = (kwargs.get("seed") or kwargs.get("path") or "").strip()
        if not seed:
            # default to the local beacon
            local = os.path.join(ctx["home"], ".brainstem", ".well-known", "rapp-network.json")
            b = _read_json(local)
            if b:
                return self._env("sniff", "success", source="local beacon", seed=local,
                                 nodes=[{"rappid": b.get("operator_rappid"),
                                         "estate_url": b.get("estate_url")}],
                                 hints=b.get("federation_hints", []),
                                 note="no seed= given — read your own beacon. Pass seed=<url> to walk the network.")
            return self._env("sniff", "error",
                             error="pass seed=<url serving .well-known/rapp-network.json> (or write a beacon first).")
        if ctx["offline"]:
            return self._env("sniff", "needs_network", seed=seed,
                             note="offline — federation discovery walks live URLs. When online, this "
                                  "BFS's the seed's federation_hints[] (raw/LAN/file://).")
        visited, queue, nodes, depth = set(), [seed], [], 0
        while queue and depth < 24:
            url = queue.pop(0)
            if url in visited:
                continue
            visited.add(url)
            depth += 1
            # normalize: a node URL → its rapp-network.json
            fetch_url = url
            if not url.endswith(".json"):
                fetch_url = url.rstrip("/") + "/.well-known/rapp-network.json"
            text = _fetch(fetch_url) if not fetch_url.startswith("file://") else None
            if text is None and fetch_url.startswith("file://"):
                text = _read_text_file(fetch_url[len("file://"):])
            if text is None:
                nodes.append({"url": url, "reachable": False})
                continue
            try:
                doc = json.loads(text)
            except ValueError:
                nodes.append({"url": url, "reachable": False, "note": "not json"})
                continue
            nodes.append({"url": fetch_url, "reachable": True,
                          "operator_rappid": doc.get("operator_rappid"),
                          "estate_url": doc.get("estate_url")})
            for hint in (doc.get("federation_hints") or []):
                if hint and hint not in visited:
                    queue.append(hint)
        reached = [n for n in nodes if n.get("reachable")]
        if not reached:
            # every fetch failed → we're effectively in the woods
            return self._env("sniff", "needs_network", seed=seed, nodes=nodes,
                             note="offline — couldn't reach the seed or any federation hint. When "
                                  "online, this BFS's the seed's federation_hints[] (raw/LAN/file://).")
        return self._env("sniff", "success", seed=seed, nodes=nodes,
                         discovered=len(reached),
                         note="walked the federation graph (BFS over federation_hints[]).")

    # ── mmr: the operator/door standing + tier (front-door computeMMR heuristic) ──
    def _mmr(self, kwargs, ctx):
        rec = _read_json(os.path.join(ctx["home"], ".brainstem", "rappid.json")) or {}
        mem = _read_json(self._memory_path(ctx)) or {}
        ledger = _read_json(self._bonds_path(ctx)) or {}
        est = _read_json(os.path.join(ctx["home"], ".brainstem", "estate.json")) or {}
        cubbies = [d for d in (os.listdir(ctx["cubby_root_local"])
                   if os.path.isdir(ctx["cubby_root_local"]) else []) if not d.startswith(".")]
        # the heuristic (ported from the front-door computeMMR): identity is the
        # floor, then memory depth + lineage events + estate breadth + cubbies.
        has_id = bool(rec.get("rappid") and rec.get("rappid") != "rappid:unregistered")
        n_mem = len(mem.get("entries", {}))
        n_events = len(ledger.get("events", []))
        n_doors = len(est.get("created", [])) + len(est.get("member", []))
        n_cubbies = len(cubbies)
        score = (200 if has_id else 0) + min(n_mem, 100) * 4 + min(n_events, 50) * 8 \
            + min(n_doors, 50) * 12 + min(n_cubbies, 50) * 10
        if not has_id:
            tier = "unbonded"
        elif score >= 1200:
            tier = "metropolis"
        elif score >= 700:
            tier = "estate"
        elif score >= 350:
            tier = "settled"
        else:
            tier = "seedling"
        return self._env("mmr", "success", rappid=rec.get("rappid") or ctx["rappid"],
                         score=score, tier=tier,
                         factors={"has_identity": has_id, "memory_entries": n_mem,
                                  "lineage_events": n_events, "estate_doors": n_doors,
                                  "local_cubbies": n_cubbies},
                         note="standing = identity floor + memory depth + lineage + estate breadth + cubbies.")

    # ── verify: exact immutable RAPP/1 authority bytes ───────────────────
    def _verify(self, kwargs, ctx):
        enum = list(self.metadata["parameters"]["properties"]["action"]["enum"])
        raw, http_status = _fetch_bytes_status(RAPP1_SPEC_URL)
        if raw is None:
            return self._env(
                "verify",
                "offline" if http_status is None else "unavailable",
                action_enum=sorted(enum),
                authority_url=RAPP1_SPEC_URL,
                authority_http_status=http_status,
                mirror_contract="retired",
                active_byte_identical_mirrors=[],
                drift=True,
                note=(
                    "exact RAPP/1 authority bytes could not be fetched; "
                    "no mirror response was accepted as authority"
                ),
            )
        actual_sha256 = hashlib.sha256(raw).hexdigest()
        exact = (
            http_status == 200
            and len(raw) == RAPP1_SPEC_BYTES
            and actual_sha256 == RAPP1_SPEC_SHA256
        )
        return self._env(
            "verify",
            "success" if exact else "drift",
            action_enum=sorted(enum),
            authority_url=RAPP1_SPEC_URL,
            authority_commit=RAPP1_SPEC_COMMIT,
            authority_expected_bytes=RAPP1_SPEC_BYTES,
            authority_actual_bytes=len(raw),
            authority_expected_sha256=RAPP1_SPEC_SHA256,
            authority_actual_sha256=actual_sha256,
            authority_exact=exact,
            mirror_contract="retired",
            active_byte_identical_mirrors=[],
            drift=not exact,
            note=(
                "exact immutable RAPP/1 authority verified"
                if exact
                else "RAPP/1 authority bytes differ from the pinned contract"
            ),
        )

    # ── on-device cubby ops ──
    def _cubby(self, action, kwargs, ctx):
        root = ctx["cubby_root_local"]
        if action == "cubby_new":
            slug = (kwargs.get("slug") or kwargs.get("cubby") or "").strip()
            if not _SLUG_RE.match(slug):
                return self._env(action, "error", error="pass slug=<name>")
            cubby = os.path.join(root, slug)
            existed = os.path.isfile(os.path.join(cubby, "cubby.json"))
            for d in CUBBY_ANATOMY:
                os.makedirs(os.path.join(cubby, d), exist_ok=True)
                gk = os.path.join(cubby, d, ".gitkeep")
                if not os.path.exists(gk):
                    open(gk, "w").close()
            if not existed:
                _write_json(os.path.join(cubby, "cubby.json"), {
                    "schema": CUBBY_SCHEMA, "github_login": ctx["handle"], "slug": slug,
                    "display_name": slug, "what_im_cooking": kwargs.get("what", ""),
                    "created_at": _now(), "estate": {"anatomy": list(CUBBY_ANATOMY)},
                    "streamable": {"agents": True}})
            return self._env(action, "already_exists" if existed else "success",
                             cubby=slug, path=cubby)
        if action == "cubby_list":
            out = []
            if os.path.isdir(root):
                for slug in sorted(os.listdir(root)):
                    if slug.startswith("."):
                        continue
                    cj = _read_json(os.path.join(root, slug, "cubby.json"))
                    if cj is None and not os.path.isdir(os.path.join(root, slug)):
                        continue
                    counts = {k: len([p for p in glob.glob(os.path.join(root, slug, sub, pat))
                                      if not os.path.basename(p).startswith(".")])
                              for k, (sub, pat) in SUPER_RAR_KINDS.items()}
                    out.append({"cubby": slug, "what_im_cooking": (cj or {}).get("what_im_cooking", ""),
                                "counts": {k: v for k, v in counts.items() if v}})
            return self._env(action, "success", root=root, cubbies=out, count=len(out))
        if action == "cubby_show":
            slug = (kwargs.get("cubby") or "").strip()
            if not _SLUG_RE.match(slug) or not os.path.isdir(os.path.join(root, slug)):
                return self._env(action, "error", error=f"no local cubby '{slug}'")
            mine = [e for e in _build_super_rar(root) if e["cubby"] == slug]
            return self._env(action, "success", cubby=slug,
                             meta=_read_json(os.path.join(root, slug, "cubby.json")),
                             inventory=mine, count=len(mine))
        if action == "super_rar":   # where=local — your WHOLE local estate
            q = (kwargs.get("query") or "").strip().lower()
            source = (kwargs.get("source") or "all").lower()  # cubbies|brainstem|all
            bs = kwargs.get("_brainstem_dir") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            cands = self._local_candidates(root, bs, source)
            hits = [c for c in cands
                    if _q_match(q, {k: c.get(k) for k in ("kind", "name", "path", "cubby")}, c["abs"])] \
                if q else cands
            view = [{k: c[k] for k in ("kind", "name", "cubby", "path") if k in c} for c in hits]
            return self._env(action, "success", where="local", source=source, query=q or None,
                             matches=len(hits), total=len(cands),
                             by_kind={k: sum(1 for c in cands if c["kind"] == k)
                                      for k in {x["kind"] for x in cands}},
                             results=view[:50])
        if action == "cubby_egg":
            slug = (kwargs.get("cubby") or "").strip()
            cubby = os.path.join(root, slug)
            if not _SLUG_RE.match(slug) or not os.path.isdir(cubby):
                return self._env(action, "error", error=f"no local cubby '{slug}'")
            buf = io.BytesIO()
            files = 0
            with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
                z.writestr("manifest.json", json.dumps({
                    "schema": CUBBY_EGG_SCHEMA, "type": "cubby", "version": "1.0",
                    "slug": slug, "cubby_schema": CUBBY_SCHEMA, "minted_at": _now(),
                    "anatomy": list(CUBBY_ANATOMY),
                    "organism": ("A digital organism carved from a rapp estate — a "
                                 "coherent slice (its own anatomy) that lives on in its "
                                 "own cubby, hatchable anywhere (Article XXXVII).")}, indent=2))
                z.writestr("HATCH.md", f"# Cubby egg: {slug}\nHatch local with "
                           "`cubby_import path=<egg>`, or land it in a neighborhood "
                           "cubby with `hatch path=<egg>`.\n")
                for dp, _d, fns in os.walk(cubby):
                    for fn in fns:
                        ap = os.path.join(dp, fn)
                        z.writestr("cubby/" + os.path.relpath(ap, cubby), open(ap, "rb").read())
                        files += 1
            blob = buf.getvalue()
            out = kwargs.get("path") or os.path.join(ctx["home"], ".brainstem", "eggs", f"cubby-{slug}.egg")
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "wb").write(blob)
            return self._env(action, "success", cubby=slug, egg=out, files=files,
                             sha256=hashlib.sha256(blob).hexdigest(), size_bytes=len(blob))
        if action == "cubby_import":
            return self._hatch_egg(kwargs.get("path"), os.path.join(root, "{slug}"),
                                   action, ctx, local=True)
        if action == "cubby_collect":
            return self._collect(kwargs, ctx, root)
        return self._env(action, "error", error="unknown cubby op")

    def _local_candidates(self, root, bs, source):
        """Your whole local estate as candidates (abs paths): organized cubbies
        + the live brainstem (agents/organs/senses/rapps/neighborhoods/eggs)."""
        cands = []
        if source in ("cubbies", "all"):
            for e in _build_super_rar(root):
                cands.append({**e, "abs": os.path.join(root, e["path"])})
        if source in ("brainstem", "all"):
            for kind, (sub, pat) in SUPER_RAR_KINDS.items():
                for p in sorted(glob.glob(os.path.join(bs, sub, pat))):
                    nm = os.path.basename(p)
                    if nm.startswith(".") or not os.path.isfile(p):
                        continue
                    cands.append({"kind": kind, "name": nm, "cubby": "(brainstem)",
                                  "path": os.path.relpath(p, bs), "abs": p})
        return cands

    def _collect(self, kwargs, ctx, root):
        """Assemble a new local cubby from a super-RAR search across everything
        on-device. The natural-language move: 'put the X for this project in its
        own cubby' → search local stack for X, copy the matches into a fresh
        cubby (ready to egg + mirror to a neighborhood)."""
        slug = (kwargs.get("slug") or kwargs.get("cubby") or "").strip()
        q = (kwargs.get("query") or "").strip().lower()
        if not _SLUG_RE.match(slug):
            return self._env("cubby_collect", "error", error="pass slug=<new cubby name>")
        if not q:
            return self._env("cubby_collect", "error", error="pass query=<what to collect>")
        source = (kwargs.get("source") or "all").lower()   # cubbies | brainstem | all
        bs = kwargs.get("_brainstem_dir") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        # gather candidates across the whole local estate; don't recollect target
        candidates = [c for c in self._local_candidates(root, bs, source) if c.get("cubby") != slug]
        # filter by the query — search on ANYTHING (metadata + file content)
        matched, skipped = [], []
        for c in candidates:
            meta = {k: c.get(k) for k in ("kind", "name", "path", "cubby")}
            if not _q_match(q, meta, c["abs"]):
                continue
            if _SECRET_NAME_RE.search(c["name"]):
                skipped.append({"name": c["name"], "why": "secret-shaped"}); continue
            matched.append(c)
        if not matched:
            return self._env("cubby_collect", "empty", query=q,
                             searched=len(candidates),
                             note="nothing matched — try `super_rar where=local query=…` to see what exists.")
        # create the cubby + copy the matches in (dedupe by name within a kind)
        cubby = os.path.join(root, slug)
        for d in CUBBY_ANATOMY:
            os.makedirs(os.path.join(cubby, d), exist_ok=True)
        if not os.path.isfile(os.path.join(cubby, "cubby.json")):
            _write_json(os.path.join(cubby, "cubby.json"), {
                "schema": CUBBY_SCHEMA, "github_login": ctx["handle"], "slug": slug,
                "display_name": slug, "what_im_cooking": kwargs.get("what", f"collected: {q}"),
                "created_at": _now(), "estate": {"anatomy": list(CUBBY_ANATOMY)},
                "streamable": {"agents": True},
                "collected_from": {"query": q, "source": source, "at": _now()}})
        kind_dir = {"agent": "agents", "organ": "organs", "sense": "senses",
                    "rapplication": "rapplications", "neighborhood": "neighborhoods", "egg": "eggs"}
        collected = []
        for c in matched:
            sub = kind_dir.get(c["kind"], "agents")
            dst = os.path.join(cubby, sub, c["name"])
            if os.path.exists(dst):
                continue
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(c["abs"], dst)
            collected.append({"kind": c["kind"], "name": c["name"],
                              "from": c["cubby"], "into": f"cubbies/{slug}/{sub}/{c['name']}"})
        return self._env("cubby_collect", "success", cubby=slug, query=q,
                         collected=collected, count=len(collected),
                         skipped_secrets=skipped,
                         is_organism=True,
                         note=("you just carved a digital organism out of your estate — a "
                               "coherent slice that now lives in its own cubby and can be "
                               "egged + hatched anywhere."),
                         next=("now: `cubby_egg cubby=%s` to pack the organism, then `hatch "
                               "path=<egg>` (after `mount`) to mirror it into your "
                               "neighborhood cubby." % slug))

    # ══════════════════════════════════════════════════════════════════════
    # FORK A NAMED OWNED CUBBY (fractal) + POP A TWIN CHAT FROM ITS AGENTS.
    # A new neighborhood cubby is fractal: it lives INSIDE the owner's cubby at
    # cubbies/<me>/cubbies/<slug>/ — so the repo's cubby-guard (which scopes a
    # member's writes to cubbies/<me>/) passes and ownership is unambiguous. The
    # operator can also pop a twin: a child brainstem booted from JUST a cubby's
    # agents, used INSTEAD of the global brainstem.
    # ══════════════════════════════════════════════════════════════════════
    def _make_sub_cubby(self, cubby_dir, owner, slug, what, forked_from=None):
        """Create the anatomy + cubby.json for an owned (sub-)cubby. Ownership:
        github_login stays the OWNER; a neighborhood sub-cubby is fractal."""
        for d in CUBBY_ANATOMY:
            os.makedirs(os.path.join(cubby_dir, d), exist_ok=True)
            gk = os.path.join(cubby_dir, d, ".gitkeep")
            if not os.path.exists(gk):
                open(gk, "w").close()
        is_sub = bool(forked_from is not None or owner not in (None, "local"))
        meta = {"schema": CUBBY_SCHEMA, "github_login": owner or "local", "slug": slug,
                "parent_cubby": owner if (forked_from is not None and owner != "local") else None,
                "is_sub_cubby": bool(forked_from is not None and owner != "local"),
                "display_name": slug, "what_im_cooking": what or "",
                "created_at": _now(), "estate": {"anatomy": list(CUBBY_ANATOMY)},
                "streamable": {"agents": True}}
        if forked_from is not None:
            meta["forked_from"] = forked_from
        _write_json(os.path.join(cubby_dir, "cubby.json"), meta)
        return meta

    _KIND_DIR = {"agent": "agents", "organ": "organs", "sense": "senses",
                 "rapplication": "rapplications", "neighborhood": "neighborhoods", "egg": "eggs"}

    def _content_set(self, kwargs, ctx, bs, root):
        """Resolve the fork/twin content set → list of {kind, name, abs}. Secret
        files are refused. Sources: non-kernel-agents · brainstem · a search ·
        a local cubby (cubby:<slug>) · explicit path/paths."""
        frm = (kwargs.get("from") or "").strip().lower()
        items, skipped = [], []

        def add(kind, abs_path):
            nm = os.path.basename(abs_path)
            if nm.startswith(".") or not os.path.isfile(abs_path):
                return
            if _SECRET_NAME_RE.search(nm):
                skipped.append({"name": nm, "why": "secret-shaped"}); return
            items.append({"kind": kind, "name": nm, "abs": abs_path})

        explicit = list(kwargs.get("paths") or [])
        if kwargs.get("path"):
            explicit.append(kwargs.get("path"))
        if explicit:
            for p in explicit:
                if os.path.isfile(p):
                    kind = ("organ" if p.endswith("_organ.py") else "egg" if p.endswith(".egg")
                            else "agent")
                    add(kind, p)
        elif kwargs.get("query"):
            q = (kwargs.get("query") or "").strip().lower()
            source = (kwargs.get("source") or "all").lower()
            for c in self._local_candidates(root, bs, source):
                meta = {k: c.get(k) for k in ("kind", "name", "path", "cubby")}
                if _q_match(q, meta, c["abs"]):
                    add(c["kind"], c["abs"])
        elif frm.startswith("cubby:"):
            sub = _slugify(frm.split(":", 1)[1])
            base = os.path.join(root, sub)
            for kind, (d, pat) in SUPER_RAR_KINDS.items():
                for p in sorted(glob.glob(os.path.join(base, d, pat))):
                    add(kind, p)
        elif frm in ("brainstem",):
            agents = os.path.join(bs, "agents")
            for p in sorted(glob.glob(os.path.join(agents, "*_agent.py"))):
                add("agent", p)
        else:   # default: non-kernel-agents
            agents = os.path.join(bs, "agents")
            for p in sorted(glob.glob(os.path.join(agents, "*_agent.py"))):
                if os.path.basename(p) in KERNEL_AGENTS:
                    continue
                add("agent", p)
            for p in sorted(glob.glob(os.path.join(agents, "*_organ.py"))):
                add("organ", p)
        # dedupe by (kind, name)
        seen, deduped = set(), []
        for it in items:
            key = (it["kind"], it["name"])
            if key in seen:
                continue
            seen.add(key)
            deduped.append(it)
        return deduped, skipped

    def _pack_cubby_egg(self, cubby_dir, slug, owner):
        """Pack a cubby into a brainstem-egg/2.3-cubby self-backup zip (EXCLUDING
        its own eggs/ to avoid recursion). Returns (blob, manifest, file_count)."""
        buf = io.BytesIO()
        files, manifest_files = 0, []
        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as z:
            for dp, dirs, fns in os.walk(cubby_dir):
                rel_dir = os.path.relpath(dp, cubby_dir)
                if rel_dir == "eggs" or rel_dir.startswith("eggs" + os.sep):
                    continue   # don't pack the egg shelf into the egg (recursion)
                for fn in fns:
                    ap = os.path.join(dp, fn)
                    rel = os.path.relpath(ap, cubby_dir)
                    body = open(ap, "rb").read()
                    z.writestr("cubby/" + rel, body)
                    manifest_files.append({"path": rel,
                                           "sha256": hashlib.sha256(body).hexdigest()})
                    files += 1
            manifest = {"schema": CUBBY_EGG_SCHEMA, "type": "cubby", "version": "1.0",
                        "slug": slug, "owner": owner, "cubby_schema": CUBBY_SCHEMA,
                        "anatomy": list(CUBBY_ANATOMY), "files": manifest_files,
                        "packed_at": _now()}
            z.writestr("manifest.json", json.dumps(manifest, indent=2))
            z.writestr("HATCH.md", f"# Cubby egg: {slug}\nA self-backup of an owned "
                       "cubby. Hatch local with `cubby_import path=<egg>`, or land it "
                       "in a neighborhood cubby with `hatch path=<egg>`.\n")
        return buf.getvalue(), manifest, files

    def _cubby_fork(self, kwargs, ctx):
        """Egg-and-cubby a content set into a NEW owned cubby. Neighborhood forks
        are fractal (cubbies/<me>/cubbies/<slug>/ — inside the owner's path so the
        guard passes); local forks live at ~/.brainstem/cubbies/<slug>/."""
        slug = _slugify((kwargs.get("slug") or "").strip())
        if not (kwargs.get("slug") or "").strip() or not _SLUG_RE.match(slug):
            return self._env("cubby_fork", "error", error="pass slug=<new cubby name>")
        where = (kwargs.get("where") or "neighborhood").lower()
        root = ctx["cubby_root_local"]
        bs = self._bs_dir(kwargs)
        items, skipped = self._content_set(kwargs, ctx, bs, root)

        # resolve the target dir + ownership
        if where == "local":
            me = "local"
            cubby_dir = os.path.join(root, slug)
            cubby_label = cubby_dir
            forked_from = None
        else:
            mounted = ctx["repo_dir"] and os.path.isdir(ctx["repo_dir"]) and \
                os.path.exists(os.path.join(ctx["repo_dir"], "neighborhood.json"))
            if not mounted:
                return self._env("cubby_fork", "error",
                                 error="not mounted — mount + join the neighborhood first (or where=local).")
            me = ctx["handle"]
            if not me or not _HANDLE_RE.match(me):
                return self._env("cubby_fork", "error", error="run `gh auth login` (or pass _handle).")
            cubby_dir = os.path.join(ctx["repo_dir"], "cubbies", me, "cubbies", slug)
            cubby_label = f"cubbies/{me}/cubbies/{slug}/"
            forked_from = {"by": me, "from": (kwargs.get("from") or kwargs.get("query")
                                              or "non-kernel-agents"), "at": _now()}

        what = kwargs.get("what") or (
            "forked: " + (kwargs.get("from") or kwargs.get("query") or "non-kernel-agents"))
        if where == "local":
            self._make_sub_cubby(cubby_dir, "local", slug, what)
        else:
            self._make_sub_cubby(cubby_dir, me, slug, what, forked_from=forked_from)

        # copy the content into the right anatomy subdir (dedupe, secret-refused already)
        collected = []
        for it in items:
            sub = self._KIND_DIR.get(it["kind"], "agents")
            dst = os.path.join(cubby_dir, sub, it["name"])
            if os.path.exists(dst):
                continue
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(it["abs"], dst)
            collected.append({"kind": it["kind"], "name": it["name"],
                              "into": f"{sub}/{it['name']}"})

        # pack a self-backup egg into the new cubby's eggs/ (default true)
        egg_rel = None
        if kwargs.get("egg", True):
            blob, _mani, _fc = self._pack_cubby_egg(cubby_dir, slug, me)
            egg_path = os.path.join(cubby_dir, "eggs", f"{slug}.egg")
            os.makedirs(os.path.dirname(egg_path), exist_ok=True)
            open(egg_path, "wb").write(blob)
            egg_rel = os.path.relpath(egg_path, cubby_dir if where == "local" else ctx["repo_dir"])

        git = {}
        if where != "local":
            git = self._commit_push(ctx, f"cubby({me}): fork {slug} ({len(collected)} items)",
                                    kwargs.get("push", True))

        env = {"cubby": cubby_label, "owner": me, "where": where, "count": len(collected),
               "collected": collected, "skipped_secrets": skipped, "egg": egg_rel,
               "is_organism": True,
               "note": ("a named cubby you OWN — fractal, inside your cubby; the egg inside "
                        "it is a self-backup."),
               "next": f"`twin cubby={slug}` to pop a chat from just these agents."}
        env.update(git)

        # twin=true → also pop a twin from the fresh cubby and merge the result
        if kwargs.get("twin"):
            twin = json.loads(self._twin({"cubby": slug, "where": where,
                                          "name": kwargs.get("name") or f"twin-{slug}",
                                          "soul": kwargs.get("soul"),
                                          "_brainstem_dir": kwargs.get("_brainstem_dir"),
                                          "_repo_dir": kwargs.get("_repo_dir"),
                                          "_handle": kwargs.get("_handle"),
                                          "_home_dir": kwargs.get("_home_dir")}, ctx))
            env["twin"] = twin
            env["twin_url"] = twin.get("twin_url")
        return self._env("cubby_fork", "success", **env)

    def _twin(self, kwargs, ctx):
        """Pop a twin chat: build a workspace from a cubby's agents (+ the KERNEL
        agents so it boots), write a soul, boot a child brainstem on a free port,
        return its chat URL. Offline-safe — never crashes; if the brainstem source
        is missing it returns the workspace as 'degraded'."""
        bs = self._bs_dir(kwargs)
        root = ctx["cubby_root_local"]
        cubby = _slugify((kwargs.get("cubby") or "").strip()) if kwargs.get("cubby") else None
        where = (kwargs.get("where") or "").lower()
        name = _slugify(kwargs.get("name") or (f"twin-{cubby}" if cubby else "twin"))

        # resolve the agents source → a directory of *_agent.py
        agent_src = None
        if cubby:
            if where == "neighborhood" or (where != "local" and ctx.get("repo_dir") and ctx.get("handle")):
                me = ctx.get("handle")
                if me:
                    cand = os.path.join(ctx["repo_dir"], "cubbies", me, "cubbies", cubby, "agents")
                    if os.path.isdir(cand):
                        agent_src = cand
            if agent_src is None:
                cand = os.path.join(root, cubby, "agents")
                if os.path.isdir(cand):
                    agent_src = cand

        # assemble the agent file list (non-kernel from the cubby, or non-kernel-agents)
        agent_files = []   # (name, abs)
        if agent_src:
            for p in sorted(glob.glob(os.path.join(agent_src, "*_agent.py"))):
                nm = os.path.basename(p)
                if nm in KERNEL_AGENTS or _SECRET_NAME_RE.search(nm):
                    continue
                agent_files.append((nm, p))
        else:   # fall back to the live brainstem's non-kernel agents
            for p in sorted(glob.glob(os.path.join(bs, "agents", "*_agent.py"))):
                nm = os.path.basename(p)
                if nm in KERNEL_AGENTS or _SECRET_NAME_RE.search(nm):
                    continue
                agent_files.append((nm, p))

        # build the twin workspace ~/.brainstem/twins/<name>/
        workspace = os.path.join(ctx["home"], ".brainstem", "twins", name)
        ws_agents = os.path.join(workspace, "agents")
        os.makedirs(ws_agents, exist_ok=True)
        loaded = []
        for nm, p in agent_files:
            shutil.copy2(p, os.path.join(ws_agents, nm))
            loaded.append(nm)
        # ALSO copy the kernel agents from bs/agents/ so it boots as a real brainstem
        kernel_copied = []
        for kn in sorted(KERNEL_AGENTS):
            kp = os.path.join(bs, "agents", kn)
            if os.path.isfile(kp) and not os.path.exists(os.path.join(ws_agents, kn)):
                shutil.copy2(kp, os.path.join(ws_agents, kn))
                kernel_copied.append(kn)
        # write the soul
        soul = kwargs.get("soul") or (
            "You are a focused brainstem running a curated agent loadout: "
            + (", ".join(loaded) or "(none)") + ". Operate them through natural "
            "language. This is a twin the operator uses instead of the global brainstem.")
        soul_path = os.path.join(workspace, "soul.md")
        with open(soul_path, "w") as f:
            f.write(soul + "\n")

        # find start.sh; allocate a free port; boot a child brainstem (best-effort)
        start_sh = None
        for cand in (os.path.join(ctx["home"], ".brainstem", "src", "rapp_brainstem", "start.sh"),
                     os.path.join(os.path.dirname(bs), "start.sh"),
                     os.path.join(bs, "start.sh")):
            if os.path.isfile(cand):
                start_sh = cand
                break
        if not start_sh or kwargs.get("_no_boot"):
            return self._env("twin", "degraded", workspace=workspace,
                             agents_loaded=loaded, kernel_agents=kernel_copied,
                             soul=soul_path,
                             note=("workspace built; boot needs the brainstem source / a "
                                   "backend. Point a brainstem at AGENTS_PATH=%s to run this "
                                   "loadout." % ws_agents))
        port = self._free_port()
        src_dir = os.path.dirname(start_sh)
        # share the brainstem's Copilot session if present (best-effort)
        for tk in (".copilot_token", ".copilot_session"):
            sp, dp = os.path.join(src_dir, tk), None
            host_tk = os.path.join(bs, tk)
            if not os.path.isfile(sp) and os.path.isfile(host_tk):
                try:
                    shutil.copy2(host_tk, sp)
                except OSError:
                    pass
        env = {**os.environ, "SOUL_PATH": soul_path, "AGENTS_PATH": ws_agents,
               "PORT": str(port)}
        try:
            subprocess.Popen(["bash", start_sh], cwd=workspace, env=env,
                             start_new_session=True,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        except OSError as e:
            return self._env("twin", "degraded", workspace=workspace,
                             agents_loaded=loaded, kernel_agents=kernel_copied,
                             soul=soul_path,
                             note=f"workspace built; boot failed to launch ({e}).")
        twin_url = f"http://127.0.0.1:{port}/"
        self._twin_liveness(port)
        return self._env("twin", "success", twin_url=twin_url, workspace=workspace,
                         agents_loaded=loaded, kernel_agents=kernel_copied, soul=soul_path,
                         port=port,
                         note=("your twin is up — open the url and use it INSTEAD of the "
                               "global brainstem. If it can't auth, it shares the brainstem's "
                               "Copilot session (re-login at /login on the main brainstem)."))

    @staticmethod
    def _free_port(lo=7081, hi=7200):
        import socket
        for p in range(lo, hi):
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            try:
                s.bind(("127.0.0.1", p))
                s.close()
                return p
            except OSError:
                s.close()
                continue
        return lo

    @staticmethod
    def _twin_liveness(port, seconds=10):
        import time
        import urllib.request
        deadline = time.time() + seconds
        while time.time() < deadline:
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}/health", timeout=1):
                    return True
            except Exception:
                time.sleep(0.5)
        return False

    # ── neighborhood ops (the shared-neighborhood flow (generic; cover-safe)) ──
    def _neighborhood(self, action, kwargs, ctx):
        mounted = ctx["repo_dir"] and os.path.isdir(ctx["repo_dir"]) and \
            os.path.exists(os.path.join(ctx["repo_dir"], "neighborhood.json"))

        if action == "qr":
            from urllib.parse import quote
            num = kwargs.get("rappid") or ctx["repo"]
            return self._env(action, "success", door=ctx["repo"],
                             dial_url=f"{PAYPHONE_URL}?dial={quote(num, safe='')}",
                             share_url=f"{PAYPHONE_URL}?share={quote(num, safe='')}",
                             how_to="open share_url → scannable QR to hand out; scanners dial pre-filled.")
        if action == "enter":
            return self._env(action, "success", lobby_url=LOBBY_URL, payphone_url=PAYPHONE_URL,
                             note=("the live E2E room is a browser surface — open the "
                                   "payphone, sign in with GitHub, it hands you into the room."))
        if action == "mount":
            if ctx["offline"]:
                return self._env(action, "success", mounted=mounted, clone=ctx["repo_dir"], note="test/offline")
            if mounted:
                rc, _, err = _run(["git", "-C", ctx["repo_dir"], "pull", "--ff-only"])
                return self._env(action, "success" if rc == 0 else "degraded",
                                 mounted=True, clone=ctx["repo_dir"],
                                 note=None if rc == 0 else f"pull failed ({err[:120]}) — serving cache")
            os.makedirs(os.path.dirname(ctx["repo_dir"]), exist_ok=True)
            rc, _, err = _run(["gh", "repo", "clone", ctx["repo"], ctx["repo_dir"]])
            if rc != 0:
                return self._env(action, "error",
                                 error=f"clone failed: {err[:240]}. Collaborator access on {ctx['repo']}?")
            return self._env(action, "success", mounted=True, clone=ctx["repo_dir"])

        if not mounted:
            return self._env(action, "error", error="not mounted — run action=mount first")
        rd = ctx["repo_dir"]

        if action == "browse":
            cubbies = []
            root = os.path.join(rd, "cubbies")
            for entry in sorted(os.listdir(root) if os.path.isdir(root) else []):
                if entry.startswith(("_", ".")) or not os.path.isdir(os.path.join(root, entry)):
                    continue   # skip index.json + any stray files — cubbies are dirs
                c = _read_json(os.path.join(root, entry, "cubby.json")) or {}
                agents = sorted(f for f in (os.listdir(os.path.join(root, entry, "agents"))
                                if os.path.isdir(os.path.join(root, entry, "agents")) else [])
                                if f.endswith("_agent.py"))
                cubbies.append({"github_login": c.get("github_login", entry),
                                "what_im_cooking": c.get("what_im_cooking", ""), "agents": agents})
            return self._env(action, "success", cubbies=cubbies, count=len(cubbies))

        if action == "super_rar":   # where=neighborhood (default)
            croot = os.path.join(rd, "cubbies")
            entries = _build_super_rar(croot)
            q = (kwargs.get("query") or "").strip().lower()
            hits = [e for e in entries if _q_match(q, e, os.path.join(croot, e["path"]))] if q else entries
            return self._env(action, "success", where="neighborhood", query=q or None,
                             matches=len(hits), total=len(entries),
                             by_kind={k: sum(1 for e in entries if e["kind"] == k)
                                      for k in {x["kind"] for x in entries}},
                             results=hits[:50],
                             hint="stream an agent hit with action=load cubby=<its cubby>.")

        if not ctx["handle"]:
            return self._env(action, "error", error="run `gh auth login` (or pass _handle).")
        me = ctx["handle"]
        if not _HANDLE_RE.match(me):
            return self._env(action, "error", error=f"unsafe handle {me!r}")
        my_cubby = os.path.join(rd, "cubbies", me)

        if action == "join":
            existed = os.path.isfile(os.path.join(my_cubby, "cubby.json"))
            for d in CUBBY_ANATOMY:
                os.makedirs(os.path.join(my_cubby, d), exist_ok=True)
            if not existed:
                _write_json(os.path.join(my_cubby, "cubby.json"), {
                    "schema": CUBBY_SCHEMA, "github_login": me, "rappid": ctx["rappid"],
                    "display_name": me, "what_im_cooking": kwargs.get("what", "just moved in"),
                    "created_at": _now(), "estate": {"anatomy": list(CUBBY_ANATOMY)},
                    "streamable": {"agents": True}})
            members = _read_json(os.path.join(rd, "members.json")) or \
                {"schema": "rapp-neighborhood-members/1.0", "members": []}
            if not any(m.get("github_login") == me for m in members["members"]):
                members["members"].append({"github_login": me, "rappid": ctx["rappid"],
                    "role": "member", "joined_at": _now(), "via": "cubby-join"})
                _write_json(os.path.join(rd, "members.json"), members)
            git = self._commit_push(ctx, f"cubby: {me} joins", kwargs.get("push", True))
            return self._env(action, "already_joined" if existed else "success",
                             cubby=f"cubbies/{me}/", **git)

        if action == "stash":
            src = kwargs.get("path")
            if not src or not os.path.isfile(src):
                return self._env(action, "error", error="pass path=<existing file>")
            # destination: your cubby, OR a sub-cubby you OWN (cubbies/<me>/cubbies/<slug>/).
            target_root, rel_root = my_cubby, f"cubbies/{me}"
            cval = (kwargs.get("cubby") or "").strip()
            if cval and cval != me:
                if "/" in cval or ".." in cval:
                    return self._env(action, "refused",
                                     error=f"cubbies are isolated — you write only in cubbies/{me}/.")
                sub_slug = _slugify(cval)
                target_root = os.path.join(my_cubby, "cubbies", sub_slug)
                rel_root = f"cubbies/{me}/cubbies/{sub_slug}"
                if not os.path.isfile(os.path.join(target_root, "cubby.json")):
                    self._make_sub_cubby(target_root, me, sub_slug, kwargs.get("what", ""))
            base = os.path.basename(src)
            if _SECRET_NAME_RE.search(base):
                return self._env(action, "refused", error=f"'{base}' is secret-shaped — bones, not substance.")
            sub = ("agents" if base.endswith("_agent.py") else "organs" if base.endswith("_organ.py")
                   else "eggs" if base.endswith(".egg") else "show-and-tell")
            dst = os.path.join(target_root, sub, base)
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            shutil.copy2(src, dst)
            git = self._commit_push(ctx, f"cubby({me}): stash {sub}/{base}", kwargs.get("push", True))
            return self._env(action, "success", stashed=f"{rel_root}/{sub}/{base}", **git)

        if action == "hatch":
            res = self._hatch_egg(kwargs.get("path"), my_cubby, action, ctx, local=False)
            if isinstance(res, dict) and res.get("_ok"):
                git = self._commit_push(ctx, f"cubby({me}): hatch egg ({len(res['landed'])} files)",
                                        kwargs.get("push", True))
                return self._env(action, "success", landed=res["landed"],
                                 refused_secrets=res["refused"], cubby=f"cubbies/{me}/", **git)
            return res  # already an error envelope

        if action == "load":
            return self._load(kwargs, ctx, rd, me)
        if action == "unload":
            return self._unload(kwargs, ctx)
        if action == "show_and_tell":
            return self._show_and_tell(kwargs, ctx, rd, me)
        if action == "sync":
            if not ctx["offline"]:
                _run(["git", "-C", rd, "pull", "--ff-only"])
            return self._env(action, "success", note="pulled latest; browse / super_rar to see what's new.")
        if action == "branch":
            topic = _slugify(kwargs.get("topic") or "wip", "wip")
            branch = f"cubby/{me}/{topic}"
            if ctx["offline"]:
                return self._env(action, "dry_run", branch=branch)
            rc, _, err = _run(["git", "-C", rd, "checkout", "-b", branch])
            if rc != 0:
                return self._env(action, "error", error=err[:200])
            _run(["git", "-C", rd, "push", "-u", "origin", branch])
            return self._env(action, "success", branch=branch, note="yours — never must merge to main.")
        if action == "invite":
            login = kwargs.get("github_login")
            if not login:
                return self._env(action, "error", error="pass github_login=<who>")
            cmd = ["gh", "api", "-X", "PUT", f"repos/{ctx['repo']}/collaborators/{login}",
                   "--field", "permission=push"]
            if not kwargs.get("confirm"):
                return self._env(action, "dry_run", command=" ".join(cmd),
                                 note="re-run with confirm=true to invite.")
            rc, _, err = _run(cmd)
            return self._env(action, "success" if rc == 0 else "error",
                             **({"invited": login} if rc == 0 else {"error": err[:240]}))
        return self._env(action, "error", error="unreachable")

    # ── shared egg hatch (into a local cubby slug-dir or a neighborhood cubby) ──
    def _hatch_egg(self, src, dest_template, action, ctx, local):
        if not src or not os.path.isfile(src):
            return self._env(action, "error", error="pass path=<a .egg file>")
        try:
            z = zipfile.ZipFile(src)
        except zipfile.BadZipFile:
            return self._env(action, "error", error="not a valid .egg (zip)")
        mani = {}
        try:
            mani = json.loads(z.read("manifest.json"))
        except (KeyError, ValueError):
            pass
        if any(n.startswith("cubby/") for n in z.namelist()):
            prefix = "cubby/"
        elif any(n.startswith("repo/") for n in z.namelist()):
            prefix = "repo/"
        else:
            return self._env(action, "refused", error="unrecognized egg layout — refusing to guess.")
        if local:
            slug = mani.get("slug") or "imported"
            if not _SLUG_RE.match(slug):
                slug = "imported"
            dest = dest_template.replace("{slug}", slug)
        else:
            dest = dest_template
        landed, refused = [], []
        for n in z.namelist():
            if not n.startswith(prefix) or n.endswith("/"):
                continue
            rel = n[len(prefix):]
            base = os.path.basename(rel)
            if base in (".gitkeep",):
                continue
            if _SECRET_NAME_RE.search(base):
                refused.append(rel); continue
            top = rel.split("/", 1)[0]
            if top not in CUBBY_ANATOMY:
                if base.endswith("_agent.py"):
                    rel = "agents/" + base
                else:
                    refused.append(rel); continue
            target = os.path.normpath(os.path.join(dest, rel))
            if not target.startswith(os.path.normpath(dest) + os.sep):
                refused.append(rel); continue
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "wb") as f:
                f.write(z.read(n))
            landed.append(target if local else os.path.relpath(target, ctx["repo_dir"]))
        if local:
            return self._env(action, "success", cubby=os.path.basename(dest),
                             path=dest, landed=len(landed), refused_secrets=refused)
        return {"_ok": True, "landed": landed, "refused": refused}

    # ── load / unload (git-invisible streaming) ──
    def _load(self, kwargs, ctx, rd, me):
        def has_agents(h):
            d = os.path.join(rd, "cubbies", h, "agents")
            return os.path.isdir(d) and any(f.endswith("_agent.py") for f in os.listdir(d))
        src_cubby = kwargs.get("cubby") or (me if has_agents(me) else None)
        if not src_cubby:
            return self._env("load", "error", error="pass cubby=<whose agents to stream>")
        if not _HANDLE_RE.match(src_cubby):
            return self._env("load", "error", error=f"unsafe cubby {src_cubby!r}")
        src = os.path.join(rd, "cubbies", src_cubby, "agents")
        if not os.path.isdir(src):
            return self._env("load", "error", error=f"no agents/ in cubbies/{src_cubby}/")
        bs = kwargs.get("_brainstem_dir") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        target = os.path.join(bs, "agents")
        os.makedirs(target, exist_ok=True)
        # verify=true (default): every streamed file must match the neighborhood
        # rar manifest's sha256 pin — refuse to load drift (a tampered cubby file).
        verify = kwargs.get("verify", True)
        pins = {}
        if verify:
            ridx = _read_json(os.path.join(rd, "rar", "index.json")) or {}
            for a in ridx.get("agents", []):
                if a.get("path") and a.get("sha256"):
                    pins[os.path.basename(a["path"])] = a["sha256"]
        loadout = _read_json(ctx["loadout_path"]) or {"schema": "rapp-loadout/1.0", "loaded": []}
        known = {e["file"] for e in loadout["loaded"]}
        loaded, skipped = [], []
        for fn in sorted(os.listdir(src)):
            if not _AGENT_FILE_RE.match(fn):
                continue
            if fn in KERNEL_AGENTS:
                skipped.append({"file": fn, "why": "kernel — never overwritten"}); continue
            src_file = os.path.join(src, fn)
            if verify and fn in pins:
                got = _sha256_file(src_file)
                if got != pins[fn]:
                    skipped.append({"file": fn, "why": f"sha256 drift vs rar manifest "
                                    f"({got[:12]}… != {pins[fn][:12]}…) — refused"}); continue
            dst = os.path.join(target, fn)
            if os.path.exists(dst) and fn not in known and _sha256_file(dst) != _sha256_file(src_file):
                skipped.append({"file": fn, "why": "your own file — won't overwrite"}); continue
            shutil.copy2(src_file, dst)
            loadout["loaded"] = [e for e in loadout["loaded"] if e["file"] != fn] + \
                [{"file": fn, "sha256": _sha256_file(dst), "from_cubby": src_cubby,
                  "loaded_at": _now(), "target": target}]
            loaded.append(fn)
        excluded = self._register_excludes(bs, target, loaded)
        _write_json(ctx["loadout_path"], loadout)
        return self._env("load", "success", from_cubby=src_cubby, loaded=loaded,
                         skipped=skipped, git_excluded=excluded,
                         note="streamed + git-invisible (.git/info/exclude) — zero commit risk.")

    def _unload(self, kwargs, ctx):
        loadout = _read_json(ctx["loadout_path"]) or {"loaded": []}
        bs = kwargs.get("_brainstem_dir")
        removed, kept, remaining = [], [], []
        for e in loadout.get("loaded", []):
            fn, target = e.get("file", ""), e.get("target", "")
            if fn in KERNEL_AGENTS or not _AGENT_FILE_RE.match(fn):
                remaining.append(e); kept.append(f"{fn} (refused)"); continue
            if bs and os.path.normpath(target) != os.path.normpath(os.path.join(bs, "agents")):
                remaining.append(e); kept.append(fn); continue
            p = os.path.join(target, fn)
            if os.path.basename(p) == fn and os.path.exists(p):
                os.remove(p)
            removed.append(fn)
            self._unregister_exclude(os.path.dirname(target), target, fn)
        loadout["loaded"] = remaining
        _write_json(ctx["loadout_path"], loadout)
        return self._env("unload", "success", removed=removed, kept=kept)

    def _show_and_tell(self, kwargs, ctx, rd, me):
        title = kwargs.get("title") or "show and tell"
        text = kwargs.get("text") or ""
        date = datetime.now(timezone.utc).strftime("%Y-%m-%d")
        rel = f"cubbies/{me}/show-and-tell/{date}-{_slugify(title)}.md"
        p = os.path.join(rd, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(f"# {title}\n\n*{_now()} — @{me}*\n\n{text}\n")
        ev = {"schema": EVENT_SCHEMA, "kind": "show-and-tell", "from": ctx["rappid"],
              "ts": _now(), "cubby": me, "body": {"title": title, "text": text[:4096], "artifact": rel}}
        fp = hashlib.sha256(ctx["rappid"].encode()).hexdigest()[:16]
        ev_rel = f"events/{fp}-{ev['ts'].replace('-', '').replace(':', '')}.json"
        _write_json(os.path.join(rd, ev_rel), ev)
        git = self._commit_push(ctx, f"show-and-tell({me}): {title[:50]}", kwargs.get("push", True))
        return self._env("show_and_tell", "success", artifact=rel, event=ev_rel, **git)

    # ── git-invisibility helpers ──
    @staticmethod
    def _git_top(start):
        rc, out, _ = _run(["git", "-C", start, "rev-parse", "--show-toplevel"])
        return out if rc == 0 and out else None

    def _register_excludes(self, bs, target, files):
        top = self._git_top(bs)
        if not top:
            return []
        ex = os.path.join(top, ".git", "info", "exclude")
        os.makedirs(os.path.dirname(ex), exist_ok=True)
        existing = open(ex).read() if os.path.exists(ex) else ""
        add = [os.path.relpath(os.path.join(target, fn), top) for fn in files
               if os.path.relpath(os.path.join(target, fn), top) not in existing.splitlines()]
        if add:
            with open(ex, "a") as f:
                if existing and not existing.endswith("\n"):
                    f.write("\n")
                f.write("# streamed in (rapp load) — git-invisible by design\n" + "\n".join(add) + "\n")
        return add

    def _unregister_exclude(self, bs, target, fn):
        top = self._git_top(bs)
        if not top:
            return
        ex = os.path.join(top, ".git", "info", "exclude")
        if not os.path.exists(ex):
            return
        rel = os.path.relpath(os.path.join(target, fn), top)
        lines = [l for l in open(ex).read().splitlines() if l.strip() != rel]
        with open(ex, "w") as f:
            f.write("\n".join(lines) + ("\n" if lines else ""))


if __name__ == "__main__":
    a = RappAgent()
    print(a.perform(action="help"))
    print("\n--- spec ---\n")
    print(a.perform(action="spec")[:600])
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
