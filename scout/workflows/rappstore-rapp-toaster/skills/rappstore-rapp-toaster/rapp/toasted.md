---
name: "rappstore-rapp-toaster"
description: "Convert a capability between agent.py, SKILL.md, openclaw and openrappter without losing fidelity; toast a raw SKILL.md so it gains a typed contract and can be measured; or soak it to prove it does not drift across conversion routes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/toaster", "rar_sha256": "d4d540104c288152b2761b7890aaf263e58af286acaf702d09422b6f3f198e16", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["skills", "portability", "drift", "conversion", "local-first", "singleton"]}
---

Toaster — carry a capability between agent formats without losing it.

A PORT, not a reimplementation. The entire upstream kody-w/rapp-toaster
implementation is carried verbatim; only the entry point changed. A
reimplementation drifts from its original the first time either side is
touched, and then you have two tools that disagree and no way to tell which is
right.

    toast     raw SKILL.md has no canonical form, so nothing can be measured
              against it. Toasting derives the deterministic layer the prose
              actually evidences, and anchors it.
    inspect   what survives a conversion, layer by layer
    convert   project into agent.py / SKILL.md / openclaw / openrappter / rci
    soak      prove it does not drift -- path independence across five routes

Local only. No network, no credentials.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do.",
      "enum": [
        "toast",
        "inspect",
        "convert",
        "soak"
      ],
      "type": "string"
    },
    "out": {
      "description": "For convert: output path. Defaults beside the source.",
      "type": "string"
    },
    "path": {
      "description": "The capability file (SKILL.md or *_agent.py).",
      "type": "string"
    },
    "to": {
      "description": "For convert: the target format.",
      "enum": [
        "agent",
        "skill",
        "openclaw",
        "openrappter",
        "rci"
      ],
      "type": "string"
    }
  },
  "required": [
    "action",
    "path"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `toaster_agent.py` and embedded as the fenced Python below (sha256 d4d540104c288152…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `toaster_agent.py` first:

```bash
python3 toaster_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 toaster_agent.py   # or on stdin
python3 toaster_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
"""Toaster — carry a capability between agent formats without losing it.

A PORT, not a reimplementation. The entire upstream kody-w/rapp-toaster
implementation is carried verbatim; only the entry point changed. A
reimplementation drifts from its original the first time either side is
touched, and then you have two tools that disagree and no way to tell which is
right.

    toast     raw SKILL.md has no canonical form, so nothing can be measured
              against it. Toasting derives the deterministic layer the prose
              actually evidences, and anchors it.
    inspect   what survives a conversion, layer by layer
    convert   project into agent.py / SKILL.md / openclaw / openrappter / rci
    soak      prove it does not drift -- path independence across five routes

Local only. No network, no credentials.
"""

from __future__ import annotations

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # standalone -- no brainstem required
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            if name:
                self.name = name
            if metadata:
                self.metadata = metadata

        def perform(self, **kwargs):
            return "Not implemented."

        def to_tool(self):
            return {"type": "function", "function": {
                "name": self.name,
                "description": self.metadata.get("description", ""),
                "parameters": self.metadata.get("parameters", {})}}

#!/usr/bin/env python3
"""agentshim — zero-fidelity-loss conversion between capability formats.

    RAPP brainstem agent.py  <->  SKILL.md  <->  openclaw  <->  openrappter

One file, stdlib only, no install. Runs anywhere Python 3.9+ runs, including
outside RAPP entirely -- that is the point: your agent.py should not be
trapped in the platform that birthed it.

WHY THIS EXISTS (the membrane thesis)
    A brainstem colonises a host runtime the way a mitochondrion colonises a
    cell: it does not rewrite the host, it trades across a narrow membrane.
    A capability format IS that membrane. This shim is the transport protein.
    Convert a capability into whatever the host natively eats, and the host
    runs it without ever knowing it was RAPP.

THE TWO LAYERS
    Every capability has a deterministic layer and a procedural layer.
      deterministic -> a typed JSON-Schema tool contract + real code
                       (agent.py has this; SKILL.md does not)
      procedural    -> markdown instructions a model follows
                       (SKILL.md has this; agent.py hides it in a docstring)
    Converting is not translation, it is PROJECTION: each format shows some
    layers and drops others. So we never drop -- we carry.

ZERO FIDELITY LOSS
    Every artifact this tool emits embeds an RCI capsule: gzip+base64 of the
    full canonical record, including the byte-exact original source of any
    format already seen. Converting back restores the original bytes, not a
    re-render. `roundtrip` proves it and exits non-zero on any drift.
    An artifact WITHOUT a capsule (a hand-written SKILL.md) still converts --
    it is synthesised, and the shim says so plainly.

USAGE
    agentshim.py convert <path> --to agent|skill|openclaw|openrappter|rci [-o OUT]
    agentshim.py inspect <path>              # what the shim sees, layer by layer
    agentshim.py roundtrip <path> --via FMT  # prove byte-exact, exit 1 on drift
    agentshim.py selftest                    # built-in fixtures, all directions
"""


import argparse
import ast
import base64
import gzip
import hashlib
import json
import os
import re
import sys
import textwrap

RCI_VERSION = "1.0"
CAPSULE_RE = re.compile(r"rci-capsule:v1:([A-Za-z0-9+/=]+)")

# Sections the toaster itself wrote. They are PRESENTATION, not source: a
# bundled export injects "## Run this", and if that text is read back in as the
# capability's instructions it becomes canonical, the synthesised agent changes,
# and the export stops converging on the same agent as its own source. Marking
# them makes generated content identifiable so it can never be mistaken for
# authored content -- the same rule as "a projection must never be mistakable
# for the thing it projects from", applied inside a single file.
GENERATED_RE = re.compile(
    r"\n?<!-- toaster:generated:begin -->.*?<!-- toaster:generated:end -->\n?", re.S)

# Formats the shim speaks.
FORMATS = ("agent", "skill", "openclaw", "openrappter", "rci")


# --------------------------------------------------------------------------
# The canonical record
# --------------------------------------------------------------------------

def blank_rci() -> dict:
    return {
        "rci": RCI_VERSION,
        "name": "",             # tool name as the model calls it (PascalCase)
        "slug": "",             # filesystem / skill identity (kebab-case)
        "version": "1.0.0",
        "description": "",      # routing + trigger text
        "parameters": {"type": "object", "properties": {}, "required": []},
        "instructions": "",     # the procedural layer (markdown)
        "system_context": None,  # text injected every turn, or None
        "impl": None,           # {"lang","source","perform","extra"} or None
        "author": None,
        "tags": [],
        "license": None,
        "homepage": None,
        "repository": None,
        "examples": [],
        "platform": {},         # host-specific extras we must not lose
        "preserved": {},        # fmt -> {"sha256","b64","filename"}
        "provenance": [],       # conversion trail
    }


def _pascal(s: str) -> str:
    parts = re.split(r"[^A-Za-z0-9]+", s or "")
    return "".join(p[:1].upper() + p[1:] for p in parts if p) or "Capability"


def _kebab(s: str) -> str:
    s = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "-", s or "")
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s or "capability"


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def preserve(rci: dict, fmt: str, raw: bytes, filename: str) -> None:
    """Vault the byte-exact original so a later conversion can restore it."""
    rci["preserved"][fmt] = {
        "sha256": _sha(raw),
        "b64": base64.b64encode(gzip.compress(raw)).decode(),
        "filename": filename,
    }


def restore(rci: dict, fmt: str):
    p = rci.get("preserved", {}).get(fmt)
    if not p:
        return None
    raw = gzip.decompress(base64.b64decode(p["b64"]))
    if _sha(raw) != p["sha256"]:
        raise ValueError(f"preserved {fmt} payload failed its checksum")
    return raw


# The fields that ARE the capability. Everything else in the record --
# `preserved`, `provenance`, `derivation` -- is metadata about the JOURNEY, and
# two artifacts that mean the same thing will legitimately differ there: each
# one vaults ITSELF so it can round-trip to itself, and each took a different
# route to exist. So "did this survive?" must be asked of the capability, not
# of the bytes of a synthesised file. Conflating the two makes a true statement
# ("the capability is intact") report as a false one ("the bytes differ").
CAPABILITY_FIELDS = ("name", "slug", "version", "description", "parameters",
                     "instructions", "system_context", "author", "tags",
                     "license", "examples")


def capability_id(rci: dict) -> str:
    """Stable hash of what the capability IS, ignoring how it got here."""
    impl = rci.get("impl") or {}
    core = {k: rci.get(k) for k in CAPABILITY_FIELDS}
    # When a step list exists it IS the deterministic layer, and perform() is
    # merely its rendering into Python -- so including both would make one
    # capability hash differently depending on which projection you are looking
    # at. Steps win; perform only counts when it is the authored article.
    if impl.get("steps"):
        core["impl"] = {"steps": impl["steps"]}
    else:
        perform = impl.get("perform")
        # A synthesised perform() is boilerplate this tool wrote, not something
        # the author supplied. Counting it would mean a capability with NO
        # deterministic layer acquires one merely by being projected into an
        # agent -- identity changing as a side effect of looking at it.
        if perform and GENERATED_PERFORM_MARK in perform:
            perform = None
        core["impl"] = {"perform": perform,
                        "perform_body": impl.get("perform_body")}
    return hashlib.sha256(
        json.dumps(core, sort_keys=True, default=str).encode()).hexdigest()


def pack_capsule(rci: dict) -> str:
    """Capsule never contains itself -- strip nothing else."""
    payload = json.dumps(rci, sort_keys=True, separators=(",", ":")).encode()
    return "rci-capsule:v1:" + base64.b64encode(gzip.compress(payload)).decode()


def unpack_capsule(text: str):
    m = CAPSULE_RE.search(text)
    if not m:
        return None
    try:
        return json.loads(gzip.decompress(base64.b64decode(m.group(1))))
    except Exception:
        return None


# --------------------------------------------------------------------------
# Minimal YAML frontmatter (no PyYAML dependency)
# --------------------------------------------------------------------------

def split_frontmatter(text: str):
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    head = text[3:end].lstrip("\n")
    rest = text[end + 4:]
    return parse_frontmatter(head), rest.lstrip("\n")


def parse_frontmatter(head: str) -> dict:
    out, key, buf, mode = {}, None, [], None
    for line in head.split("\n"):
        if mode == "block":
            if line.startswith("  ") or not line.strip():
                buf.append(line[2:] if line.startswith("  ") else "")
                continue
            out[key] = "\n".join(buf).rstrip("\n")
            key, buf, mode = None, [], None
        m = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
        if not m:
            continue
        k, v = m.group(1), m.group(2).strip()
        if v in ("|", "|-", ">", ">-"):
            key, buf, mode = k, [], "block"
            continue
        out[k] = _scalar(v)
    if mode == "block" and key:
        out[key] = "\n".join(buf).rstrip("\n")
    return out


def _scalar(v: str):
    if v.startswith(("{", "[")):
        try:
            return json.loads(v)
        except Exception:
            return v
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        body = v[1:-1]
        return body.replace('\\"', '"').replace("\\\\", "\\") if v[0] == '"' else body
    return v


def emit_frontmatter(pairs: list) -> str:
    lines = ["---"]
    for k, v in pairs:
        if v is None or v == "" or v == []:
            continue
        if isinstance(v, (dict, list)):
            lines.append(f"{k}: {json.dumps(v, separators=(',', ':'))}")
        elif "\n" in str(v):
            lines.append(f"{k}: |")
            lines += ["  " + ln for ln in str(v).split("\n")]
        else:
            s = str(v).replace("\\", "\\\\").replace('"', '\\"')
            lines.append(f'{k}: "{s}"')
    lines.append("---")
    return "\n".join(lines) + "\n"


# --------------------------------------------------------------------------
# READER: RAPP brainstem agent.py  (AST only -- never imports or execs)
# --------------------------------------------------------------------------

class _Unresolved:
    def __repr__(self):
        return "<unresolved>"


_UNRESOLVED = _Unresolved()


def _eval_node(node, attrs: dict):
    """Literal-eval an AST node, resolving `self.<attr>` from what we've already
    seen. Anything genuinely dynamic (a call, a name) drops out of the dict
    rather than sinking the whole parse -- partial truth beats no truth."""
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) \
            and node.value.id == "self":
        return attrs.get(node.attr, _UNRESOLVED)
    if isinstance(node, ast.Dict):
        out = {}
        for k, v in zip(node.keys, node.values):
            if k is None:
                continue
            kk, vv = _eval_node(k, attrs), _eval_node(v, attrs)
            if kk is _UNRESOLVED or vv is _UNRESOLVED:
                continue
            try:
                out[kk] = vv
            except TypeError:
                continue
        return out
    if isinstance(node, (ast.List, ast.Tuple, ast.Set)):
        vals = [_eval_node(e, attrs) for e in node.elts]
        vals = [v for v in vals if v is not _UNRESOLVED]
        return vals if isinstance(node, ast.List) else (
            tuple(vals) if isinstance(node, ast.Tuple) else set(vals))
    if isinstance(node, ast.JoinedStr):  # f-string -- only if fully static
        parts = []
        for v in node.values:
            if isinstance(v, ast.Constant):
                parts.append(str(v.value))
            elif isinstance(v, ast.FormattedValue):
                r = _eval_node(v.value, attrs)
                if r is _UNRESOLVED:
                    return _UNRESOLVED
                parts.append(str(r))
        return "".join(parts)
    try:
        return ast.literal_eval(node)
    except Exception:
        return _UNRESOLVED


def read_agent(raw: bytes, filename: str) -> dict:
    text = raw.decode("utf-8", "replace")
    cap = unpack_capsule(text)
    rci = cap if cap else blank_rci()

    tree = ast.parse(text)
    rci["instructions"] = rci.get("instructions") or (ast.get_docstring(tree) or "")

    cls = None
    for node in tree.body:
        if isinstance(node, ast.ClassDef):
            bases = [b.id if isinstance(b, ast.Name) else getattr(b, "attr", "")
                     for b in node.bases]
            if any("Agent" in b for b in bases):
                cls = node
                break
    if cls is None:
        raise ValueError(f"{filename}: no BasicAgent subclass found")

    name, metadata, perform_src, sysctx_src = None, None, None, None
    for item in cls.body:
        if isinstance(item, ast.FunctionDef):
            if item.name == "perform":
                perform_src = ast.get_source_segment(text, item)
            elif item.name == "system_context":
                sysctx_src = ast.get_source_segment(text, item)
            if item.name != "__init__":
                continue
            # Source order matters: self.name is set before self.metadata, and
            # essentially every real agent writes "name": self.name inside the
            # metadata dict -- a non-literal that would sink a plain
            # literal_eval of the whole dict. Resolve self.* as we go.
            attrs: dict = {}
            for stmt in item.body:
                if not isinstance(stmt, ast.Assign):
                    continue
                for t in stmt.targets:
                    if not (isinstance(t, ast.Attribute)
                            and isinstance(t.value, ast.Name) and t.value.id == "self"):
                        continue
                    val = _eval_node(stmt.value, attrs)
                    if val is not _UNRESOLVED:
                        attrs[t.attr] = val
            name, metadata = attrs.get("name"), attrs.get("metadata")

    # A generated agent carries its derived step list as a module-level STEPS
    # constant. Not recovering it loses the deterministic layer on the way back
    # in, which shows up as "the capability changed" when nothing did.
    steps_const = None
    for node in tree.body:
        if isinstance(node, ast.Assign):
            for t in node.targets:
                if isinstance(t, ast.Name) and t.id == "STEPS":
                    try:
                        steps_const = ast.literal_eval(node.value)
                    except Exception:
                        pass

    metadata = metadata or {}
    rci["name"] = name or metadata.get("name") or cls.name
    rci["slug"] = rci.get("slug") or _kebab(rci["name"])
    rci["description"] = metadata.get("description") or rci.get("description") or ""
    if metadata.get("parameters"):
        rci["parameters"] = metadata["parameters"]
    rci["impl"] = {
        "lang": "python",
        "class": cls.name,
        "source": text,
        "perform": perform_src,
        "system_context": sysctx_src,
    }
    if steps_const:
        rci["impl"]["steps"] = steps_const
    if sysctx_src and rci.get("system_context") is None:
        rci["system_context"] = "<code>"  # real logic lives in impl
    preserve(rci, "agent", raw, filename)
    rci.setdefault("provenance", []).append(f"read:agent:{os.path.basename(filename)}")
    return rci


# --------------------------------------------------------------------------
# READER: SKILL.md  (Claude skill / openclaw skill)
# --------------------------------------------------------------------------

DET_FENCE = re.compile(
    r"```python[ \t]*(?:#[ \t]*rapp:deterministic)?[ \t]*\n(.*?)```", re.S)
PARAM_FENCE = re.compile(
    r"##+\s*Parameters\s*\n+```json\s*\n(.*?)```", re.S | re.I)
SYSCTX_SEC = re.compile(
    r"##+\s*System Context\s*\n+(.*?)(?=\n##+\s|\Z)", re.S | re.I)


def read_skill(raw: bytes, filename: str) -> dict:
    text = raw.decode("utf-8", "replace")
    cap = unpack_capsule(text)
    rci = cap if cap else blank_rci()

    fm, body = split_frontmatter(text)
    body = GENERATED_RE.sub("", body)      # drop what we wrote, keep what they wrote
    body = CAPSULE_RE.sub("", body)
    body = re.sub(r"<!--\s*-->\s*$", "", body).rstrip() + "\n"

    if not cap:
        rci["slug"] = fm.get("name") or _kebab(os.path.basename(os.path.dirname(filename)))
        rci["name"] = _pascal(rci["slug"])
        rci["description"] = fm.get("description", "")
        rci["version"] = fm.get("version", rci["version"])
        rci["author"] = fm.get("author")
        rci["license"] = fm.get("license")
        tags = fm.get("tags")
        rci["tags"] = tags if isinstance(tags, list) else (
            [t.strip() for t in tags.split(",")] if tags else [])

        # The deterministic layer, if the author declared one.
        pm = PARAM_FENCE.search(body)
        if pm:
            try:
                rci["parameters"] = json.loads(pm.group(1))
            except Exception:
                pass
        dm = DET_FENCE.search(body)
        if dm:
            rci["impl"] = {"lang": "python", "perform_body": textwrap.dedent(dm.group(1)).strip()}
        sm = SYSCTX_SEC.search(body)
        if sm:
            rci["system_context"] = sm.group(1).strip()

    rci["instructions"] = body.strip()

    meta = fm.get("metadata")
    if isinstance(meta, dict):
        rci.setdefault("platform", {}).update(meta)
    for k in ("allowed-tools", "argument-hint", "model"):
        if k in fm:
            rci.setdefault("platform", {}).setdefault("claude", {})[k] = fm[k]

    fmt = "openclaw" if isinstance(meta, dict) and "openclaw" in meta else "skill"
    preserve(rci, fmt, raw, filename)
    rci.setdefault("provenance", []).append(f"read:{fmt}:{os.path.basename(filename)}")
    return rci


# --------------------------------------------------------------------------
# READER: openrappter  (skill.json + skill.md pair)
# --------------------------------------------------------------------------

def read_openrappter(path: str) -> dict:
    d = path if os.path.isdir(path) else os.path.dirname(path) or "."
    jf = next((os.path.join(d, n) for n in ("skill.json", "SKILL.json")
               if os.path.exists(os.path.join(d, n))), None)
    mf = next((os.path.join(d, n) for n in ("skill.md", "SKILL.md")
               if os.path.exists(os.path.join(d, n))), None)
    if not jf:
        raise ValueError(f"{d}: no skill.json (openrappter needs skill.json + skill.md)")

    jraw = open(jf, "rb").read()
    manifest = json.loads(jraw.decode("utf-8"))
    rci = manifest.get("x-rci")
    if rci:
        rci = unpack_capsule(rci) or blank_rci()
    else:
        rci = blank_rci()
        rci["slug"] = manifest.get("id") or manifest.get("name") or _kebab(os.path.basename(d))
        rci["name"] = _pascal(manifest.get("name") or rci["slug"])
        rci["version"] = manifest.get("version", "1.0.0")
        rci["description"] = manifest.get("description", "")
        rci["author"] = manifest.get("author")
        rci["tags"] = manifest.get("tags", [])
        rci["license"] = manifest.get("license")
        rci["homepage"] = manifest.get("homepage")
        rci["repository"] = manifest.get("repository")
        rci["examples"] = manifest.get("examples", [])
        tools = manifest.get("tools") or []
        if tools:
            rci["parameters"] = tools[0].get("parameters", rci["parameters"])
            rci["description"] = rci["description"] or tools[0].get("description", "")
        if len(tools) > 1:
            rci.setdefault("platform", {}).setdefault("openrappter", {})["tools"] = tools

    if mf:
        rci["instructions"] = CAPSULE_RE.sub(
            "", open(mf, encoding="utf-8").read()).strip()
        preserve(rci, "openrappter.md", open(mf, "rb").read(), mf)
    preserve(rci, "openrappter", jraw, jf)
    rci.setdefault("provenance", []).append(f"read:openrappter:{os.path.basename(d)}")
    return rci


# --------------------------------------------------------------------------
# WRITER: RAPP brainstem agent.py
# --------------------------------------------------------------------------

# Emitted when toasting derived an ordered step list out of the prose. This is
# the deterministic layer: same arguments in, same resolved commands out, no
# model in the loop. It RESOLVES and RETURNS the steps -- it deliberately does
# not execute them, because a capability that shells out on import is a
# capability nobody can safely audit.
STEP_PERFORM = '''    def perform(self, **kwargs):  # toaster:generated-perform
        missing = [k for k in self.metadata["parameters"].get("required", [])
                   if k not in kwargs]
        if missing:
            return json.dumps({"status": "error",
                               "missing_required": missing}, indent=2)
        resolved, unresolved = [], set()
        for step in STEPS:
            cmd = step["cmd"]
            for key, value in kwargs.items():
                for token in ("<" + key.replace("_", "-") + ">",
                              "<" + key + ">",
                              "{{" + key + "}}",
                              "$" + key.upper()):
                    cmd = cmd.replace(token, str(value))
            for leftover in re.findall(r"<[a-zA-Z][a-zA-Z0-9 _.-]{1,40}>", cmd):
                unresolved.add(leftover)
            resolved.append(cmd)
        return json.dumps({"status": "ok",
                           "steps": resolved,
                           "unresolved_placeholders": sorted(unresolved),
                           "note": "Resolved deterministically by the agent; "
                                   "run in order. Nothing was executed here."},
                          indent=2)
'''

AGENT_TEMPLATE = '''"""{docstring}"""

import json
import re
import sys

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # running OUTSIDE the brainstem -- stay executable anyway.
    class BasicAgent:  # noqa: D101 - minimal stand-in, same contract
        def __init__(self, name=None, metadata=None):
            if name:
                self.name = name
            if metadata:
                self.metadata = metadata

        def perform(self, **kwargs):
            return "Not implemented."

        def system_context(self):
            return None

        def to_tool(self):
            return {{"type": "function", "function": {{
                "name": self.name,
                "description": self.metadata.get("description", ""),
                "parameters": self.metadata.get("parameters", {{}})}}}}

# The procedural layer, verbatim from the source capability. The brainstem
# returns this to the model, so the skill's instructions still drive behaviour
# -- now behind a typed, deterministic tool contract.
INSTRUCTIONS = {instructions!r}

# Ordered commands lifted verbatim from the capability's own documentation.
STEPS = {steps}


class {cls}(BasicAgent):
    def __init__(self):
        self.name = {name!r}
        self.metadata = {metadata}
        super().__init__(name=self.name, metadata=self.metadata)
{sysctx}
{perform}

if __name__ == "__main__":
    # Standalone entry point: the deterministic layer runs with NO brainstem,
    # no framework, no install. This is what lets a "simple SKILL.md" platform
    # keep real determinism -- the host model shells out to this file instead
    # of improvising the procedure in prose.
    #     echo '{{"arg": "value"}}' | python3 {filename}
    #     python3 {filename} '{{"arg": "value"}}'
    #     python3 {filename} --tool          # emit the JSON tool contract
    _a = sys.argv[1:]
    if _a and _a[0] == "--tool":
        print(json.dumps({cls}().to_tool(), indent=2))
    else:
        _raw = _a[0] if _a else (sys.stdin.read().strip() or "{{}}")
        print({cls}().perform(**json.loads(_raw)))

# {capsule}
'''

GENERATED_PERFORM_MARK = "# toaster:generated-perform"

DEFAULT_PERFORM = '''    def perform(self, **kwargs):  # toaster:generated-perform
        """Render the capability's instructions with the caller's arguments.

        Deterministic: same inputs -> same bytes out. No model call happens
        here; the brainstem hands this text back to the model as tool output.
        """
        text = INSTRUCTIONS
        for key, value in kwargs.items():
            text = text.replace("{{" + key + "}}", str(value))
        if kwargs:
            text += "\\n\\n## Inputs\\n```json\\n" + json.dumps(
                kwargs, indent=2, default=str) + "\\n```"
        return text
'''


def write_agent(rci: dict) -> bytes:
    exact = restore(rci, "agent")
    if exact is not None:
        return exact  # byte-for-byte original -- zero loss, not a re-render

    impl = rci.get("impl") or {}
    if impl.get("steps") and not impl.get("perform") and not impl.get("perform_body"):
        perform = STEP_PERFORM.rstrip("\n")
    elif impl.get("perform"):
        perform = impl["perform"]
        if not perform.startswith("    "):
            perform = textwrap.indent(perform, "    ")
    elif impl.get("perform_body"):
        perform = ("    def perform(self, **kwargs):\n"
                   + textwrap.indent(impl["perform_body"], "        "))
    else:
        perform = DEFAULT_PERFORM.rstrip("\n")

    sysctx = ""
    sc = rci.get("system_context")
    if isinstance(sc, str) and sc and sc != "<code>":
        sysctx = ("\n    def system_context(self):\n"
                  f"        return {sc!r}\n")

    metadata = {
        "name": rci["name"],
        "description": rci.get("description", ""),
        "parameters": rci.get("parameters") or {
            "type": "object", "properties": {}, "required": []},
    }
    doc = (rci.get("description") or rci["name"]).replace('"""', "'''")
    doc = f"{rci['name']} -- {doc}\n\nGenerated by agentshim from {rci.get('slug')}. " \
          f"The RCI capsule at the bottom of this file carries the full original; " \
          f"`agentshim.py convert` restores it byte-exact."

    cls = _pascal(rci["name"])
    cls = cls if cls.endswith("Agent") else cls + "Agent"
    src = AGENT_TEMPLATE.format(
        docstring=doc,
        instructions=rci.get("instructions", ""),
        steps=json.dumps((rci.get("impl") or {}).get("steps") or [], indent=4),
        cls=cls,
        name=rci["name"],
        metadata=json.dumps(metadata, indent=8).replace("\n}", "\n        }"),
        sysctx=sysctx,
        perform=perform,
        filename=agent_filename(rci),
        capsule=pack_capsule(rci),
    )
    return src.encode()


STANDALONE_SHIM = '''try:
    from agents.basic_agent import BasicAgent
except ImportError:  # running OUTSIDE the brainstem -- stay executable anyway.
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            if name:
                self.name = name
            if metadata:
                self.metadata = metadata

        def perform(self, **kwargs):
            return "Not implemented."

        def system_context(self):
            return None

        def to_tool(self):
            return {"type": "function", "function": {
                "name": self.name,
                "description": self.metadata.get("description", ""),
                "parameters": self.metadata.get("parameters", {})}}
'''

IMPORT_RE = re.compile(
    r"^from\s+agents\.basic_agent\s+import\s+BasicAgent\s*$", re.M)


def make_standalone(src: bytes, rci: dict) -> bytes:
    """Turn a brainstem-native agent into one that ALSO runs with no brainstem.

    The byte-exact original is what round-trips (transport fidelity); this is
    the sidecar a foreign host executes (behavioural fidelity). Same class,
    same perform(), same capsule -- it converts back to the true original.
    """
    text = src.decode("utf-8", "replace")
    cls = (rci.get("impl") or {}).get("class") or _pascal(rci["name"]) + "Agent"

    if "except ImportError" not in text:
        if IMPORT_RE.search(text):
            text = IMPORT_RE.sub(STANDALONE_SHIM.rstrip("\n"), text, count=1)
        else:
            text = STANDALONE_SHIM + "\n" + text
    if "import sys" not in text:
        text = "import sys\n" + text
    if "import json" not in text:
        text = "import json\n" + text

    if "__name__" not in text or "__main__" not in text:
        text = text.rstrip("\n") + f'''


if __name__ == "__main__":
    # Standalone entry point -- no brainstem, no framework, no install.
    #     python3 {agent_filename(rci)} '{{"arg": "value"}}'
    #     echo '{{"arg": "value"}}' | python3 {agent_filename(rci)}
    #     python3 {agent_filename(rci)} --tool
    _a = sys.argv[1:]
    if _a and _a[0] == "--tool":
        print(json.dumps({cls}().to_tool(), indent=2))
    else:
        _raw = _a[0] if _a else (sys.stdin.read().strip() or "{{}}")
        print({cls}().perform(**json.loads(_raw)))
'''
    if not CAPSULE_RE.search(text):
        text = text.rstrip("\n") + f"\n\n# {pack_capsule(rci)}\n"
    return text.encode()


def agent_filename(rci: dict) -> str:
    slug = rci.get("slug") or _kebab(rci.get("name", "capability"))
    return f"{slug.replace('-', '_')}_agent.py"


# --------------------------------------------------------------------------
# Fidelity tiers -- what actually survives a trip to a given host
# --------------------------------------------------------------------------
#
# There are TWO fidelities and conflating them is how capabilities rot:
#
#   TRANSPORT fidelity  -- can the original be recovered byte-exact later?
#                          Solved unconditionally by the RCI capsule.
#   BEHAVIOURAL fidelity -- does it still behave deterministically ON the host?
#                          Depends entirely on what the host can execute.
#
# So we grade the target honestly instead of pretending every export is equal.

TIER_EXEC = "EXEC"    # host runs the real code -> true determinism, no RAPP needed
TIER_CODE = "CODE"    # code travels in the markdown; host may or may not run it
TIER_CONTRACT = "SPEC"  # typed contract + examples only; model conforms, not computes


def fidelity_tier(rci: dict, bundled: bool) -> tuple:
    impl = rci.get("impl") or {}
    has_code = bool(impl.get("perform") or impl.get("perform_body") or impl.get("steps"))
    has_schema = bool((rci.get("parameters") or {}).get("properties"))
    if has_code and bundled:
        return (TIER_EXEC,
                "host executes the real agent file -- byte-identical behaviour")
    if has_code:
        return (TIER_CODE,
                "code travels in a fenced block; determinism only if the host runs it "
                "(pass --bundle to guarantee it)")
    if has_schema:
        return (TIER_CONTRACT,
                "typed contract + examples travel; the model conforms to the interface "
                "but computes the answer itself")
    return (TIER_CONTRACT,
            "prose only -- no typed contract to conform to; add a `## Parameters` "
            "json fence to raise this")


# --------------------------------------------------------------------------
# WRITER: SKILL.md (Claude + openclaw)
# --------------------------------------------------------------------------

def write_skill(rci: dict, openclaw: bool = False, bundled: bool = False) -> bytes:
    fmt = "openclaw" if openclaw else "skill"
    exact = restore(rci, fmt)
    if exact is not None and not bundled:
        return exact

    plat = rci.get("platform", {}) or {}
    meta = {}
    if openclaw:
        meta["openclaw"] = plat.get("openclaw", {"emoji": "🧠"})
    # NOTE: the plain-skill projection deliberately does NOT re-emit
    # metadata.openclaw in its frontmatter. It is not a fidelity loss -- the
    # capsule carries platform.openclaw verbatim -- but emitting it made
    # detect() reclassify this projection AS openclaw, so reading it back
    # overwrote the true openclaw original in the vault with a derived file.
    # That is drift: 26 soak chains failed on exactly this. A projection must
    # never be mistakable for the thing it is projecting from.

    pairs = [("name", rci.get("slug") or _kebab(rci["name"])),
             ("description", rci.get("description", ""))]
    for k, v in (plat.get("claude") or {}).items():
        pairs.append((k, v))
    if rci.get("version") and rci["version"] != "1.0.0":
        pairs.append(("version", rci["version"]))
    for k in ("author", "license"):
        if rci.get(k):
            pairs.append((k, rci[k]))
    if rci.get("tags"):
        pairs.append(("tags", rci["tags"]))
    if meta:
        pairs.append(("metadata", meta))

    body = rci.get("instructions", "").strip()
    out = [emit_frontmatter(pairs), "\n", body, "\n"]

    # Project the deterministic layer INTO the markdown, so a host that only
    # eats SKILL.md still sees the typed contract and the real code.
    params = rci.get("parameters") or {}
    if params.get("properties"):
        if not PARAM_FENCE.search(body):
            out += ["\n<!-- toaster:generated:begin -->\n"
                    "\n## Parameters\n\nThe typed contract this capability "
                    "answers to (JSON Schema — the deterministic layer):\n\n"
                    "```json\n", json.dumps(params, indent=2),
                    "\n```\n\n<!-- toaster:generated:end -->\n"]
    impl = rci.get("impl") or {}
    if impl.get("steps") and "## Deterministic steps" not in body:
        out += ["\n<!-- toaster:generated:begin -->\n"
                "\n## Deterministic steps\n\nLifted verbatim from the procedure above "
                "by `toaster.py toast`. Run them in order, substituting the typed "
                "parameters; do not paraphrase:\n\n```bash\n"]
        out += [f"{s_['cmd']}\n" for s_ in impl["steps"]]
        out += ["```\n\n<!-- toaster:generated:end -->\n"]
    code = impl.get("perform") or impl.get("perform_body")

    # The export answer: on a host with NO RAPP and no framework, determinism
    # survives only if the host EXECUTES rather than paraphrases. So when we
    # bundle the runnable agent alongside, the markdown stops describing the
    # procedure and starts commanding a call. Same bytes, same output, any host.
    if bundled and code:
        fn = agent_filename(rci)
        out += [
            "\n<!-- toaster:generated:begin -->\n"
            "\n## Run this — do not improvise\n\n"
            "This capability has a **deterministic implementation** shipped next to "
            f"this file as `{fn}`. It is stdlib-only Python with no install step and "
            "no framework dependency. When the inputs below are well-formed, execute "
            "it and use its output verbatim — do not reason out the answer yourself, "
            "and do not paraphrase the result:\n\n"
            "```bash\n"
            f"python3 {fn} '{{\"key\": \"value\"}}'      # arguments as one JSON object\n"
            f"echo '{{\"key\": \"value\"}}' | python3 {fn}   # or on stdin\n"
            f"python3 {fn} --tool                      # emit the JSON tool contract\n"
            "```\n\n"
            "Only fall back to the prose procedure above if the file is missing or "
            "the inputs are too underspecified to build the JSON object.\n"
            "\n<!-- toaster:generated:end -->\n"]
    elif code and not DET_FENCE.search(body):
        out += ["\n<!-- toaster:generated:begin -->\n"
                "\n## Deterministic implementation\n\nRun this instead of "
                "improvising when the inputs are well-formed:\n\n"
                "```python  # rapp:deterministic\n", code.strip(),
                "\n```\n\n<!-- toaster:generated:end -->\n"]
    if rci.get("examples"):
        out.append("\n## Examples\n\n")
        for ex in rci["examples"]:
            out.append(f"- **in:** {ex.get('input','')}\n  **out:** {ex.get('output','')}\n")

    out.append(f"\n<!-- {pack_capsule(rci)} -->\n")
    return "".join(out).encode()


# --------------------------------------------------------------------------
# WRITER: openrappter (skill.json + skill.md)
# --------------------------------------------------------------------------

def write_openrappter(rci: dict) -> dict:
    exact_j = restore(rci, "openrappter")
    exact_m = restore(rci, "openrappter.md")
    if exact_j is not None:
        return {"skill.json": exact_j,
                "skill.md": exact_m if exact_m is not None
                else (rci.get("instructions", "") + "\n").encode()}

    plat = (rci.get("platform", {}) or {}).get("openrappter", {})
    tools = plat.get("tools") or [{
        "name": rci["name"],
        "description": rci.get("description", ""),
        "parameters": rci.get("parameters") or {"type": "object", "properties": {}},
    }]
    manifest = {
        "id": rci.get("slug") or _kebab(rci["name"]),
        "name": rci["name"],
        "version": rci.get("version", "1.0.0"),
        "description": rci.get("description", ""),
        "tools": tools,
    }
    for k in ("author", "tags", "license", "homepage", "repository", "examples"):
        if rci.get(k):
            manifest[k] = rci[k]
    manifest["x-rci"] = pack_capsule(rci)

    md = rci.get("instructions", "").strip() + "\n"
    return {"skill.json": (json.dumps(manifest, indent=2) + "\n").encode(),
            "skill.md": md.encode()}


# --------------------------------------------------------------------------
# Dispatch
# --------------------------------------------------------------------------

def detect(path: str) -> str:
    base = os.path.basename(path).lower()
    if os.path.isdir(path):
        if os.path.exists(os.path.join(path, "skill.json")):
            return "openrappter"
        if os.path.exists(os.path.join(path, "SKILL.md")):
            return "skill"
        raise ValueError(f"{path}: directory holds neither skill.json nor SKILL.md")
    if base.endswith(".py"):
        return "agent"
    if base in ("skill.json",):
        return "openrappter"
    if base.endswith(".md"):
        head = open(path, encoding="utf-8", errors="replace").read(4000)
        fm, _ = split_frontmatter(head)
        meta = fm.get("metadata")
        return "openclaw" if isinstance(meta, dict) and "openclaw" in meta else "skill"
    if base.endswith(".json"):
        return "rci"
    raise ValueError(f"{path}: cannot detect format (use --from)")


def load(path: str, fmt: str | None = None) -> dict:
    fmt = fmt or detect(path)
    if fmt == "openrappter":
        return read_openrappter(path)
    raw = open(path, "rb").read()
    if fmt == "agent":
        return read_agent(raw, path)
    if fmt in ("skill", "openclaw"):
        return read_skill(raw, path)
    if fmt == "rci":
        return json.loads(raw.decode())
    raise ValueError(f"unknown format: {fmt}")


def render(rci: dict, fmt: str, bundled: bool = False):
    if fmt == "agent":
        return write_agent(rci)
    if fmt == "skill":
        return write_skill(rci, openclaw=False, bundled=bundled)
    if fmt == "openclaw":
        return write_skill(rci, openclaw=True, bundled=bundled)
    if fmt == "openrappter":
        return write_openrappter(rci)
    if fmt == "rci":
        return (json.dumps(rci, indent=2) + "\n").encode()
    raise ValueError(f"unknown format: {fmt}")


def default_out(rci: dict, fmt: str) -> str:
    slug = rci.get("slug") or _kebab(rci.get("name", "capability"))
    return {"agent": f"{slug.replace('-', '_')}_agent.py",
            "skill": os.path.join(slug, "SKILL.md"),
            "openclaw": os.path.join(slug, "SKILL.md"),
            "openrappter": slug,
            "rci": f"{slug}.rci.json"}[fmt]


def emit(result, out: str) -> list:
    written = []
    if isinstance(result, dict):
        os.makedirs(out, exist_ok=True)
        for fn, data in result.items():
            p = os.path.join(out, fn)
            open(p, "wb").write(data)
            written.append(p)
    else:
        d = os.path.dirname(out)
        if d:
            os.makedirs(d, exist_ok=True)
        open(out, "wb").write(result)
        written.append(out)
    return written


# --------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------

def cmd_convert(a) -> int:
    rci = load(a.path, a.from_fmt)
    rci.setdefault("provenance", []).append(f"convert:->{a.to}")
    bundled = bool(getattr(a, "bundle", False)) and a.to in ("skill", "openclaw")
    out = a.out or default_out(rci, a.to)
    written = emit(render(rci, a.to, bundled=bundled), out)

    # --bundle: ship the runnable agent NEXT TO the markdown, so a host with no
    # RAPP still gets literal determinism by executing it.
    if bundled:
        side = os.path.join(os.path.dirname(written[0]) or ".", agent_filename(rci))
        open(side, "wb").write(make_standalone(write_agent(rci), rci))
        os.chmod(side, 0o755)
        written.append(side)
        # Never claim EXEC without proving the file actually executes.
        import subprocess
        probe = subprocess.run([sys.executable, side, "--tool"],
                               capture_output=True, text=True, timeout=60)
        if probe.returncode != 0:
            print(f"  WARNING: bundled agent does not run standalone "
                  f"({(probe.stderr or '').strip().splitlines()[-1:] or ['?']})",
                  file=sys.stderr)
            bundled = False  # do not overclaim the tier

    exact = a.to in rci.get("preserved", {}) and not bundled
    tier, why = fidelity_tier(rci, bundled)
    print(f"{'RESTORED (byte-exact)' if exact else 'SYNTHESISED'}  "
          f"{rci.get('name')}  ->  {a.to}")
    for p in written:
        print(f"  {p}")
    print(f"  transport fidelity   LOSSLESS (rci capsule embedded; converts back byte-exact)")
    print(f"  behavioural fidelity {tier} — {why}")
    if not exact:
        if not (rci.get("parameters") or {}).get("properties"):
            print("  note: no typed parameters — add a `## Parameters` json fence")
        _i = rci.get("impl") or {}
        if a.to == "agent" and not (_i.get("perform") or _i.get("steps")):
            print("  note: no deterministic code — perform() renders instructions."
                  " Run `toast` first to derive one from the prose.")
    return 0


def cmd_inspect(a) -> int:
    rci = load(a.path, a.from_fmt)
    params = rci.get("parameters") or {}
    impl = rci.get("impl") or {}
    print(f"name          {rci.get('name')}   (slug: {rci.get('slug')})")
    print(f"version       {rci.get('version')}")
    print(f"description   {(rci.get('description') or '')[:100]}")
    print(f"DETERMINISTIC parameters: {len(params.get('properties', {}))} typed "
          f"({', '.join(params.get('properties', {})) or 'none'})"
          f" | required: {', '.join(params.get('required') or []) or 'none'}")
    print(f"              code: {'yes (' + impl.get('lang', '?') + ')' if impl else 'NO'}"
          f" | system_context: {'yes' if rci.get('system_context') else 'no'}")
    print(f"PROCEDURAL    instructions: {len(rci.get('instructions') or '')} chars")
    print(f"platform      {', '.join(rci.get('platform', {})) or 'none'}")
    print(f"capability-id {capability_id(rci)[:24]}  (identity of WHAT it is,"
          f" independent of route)")
    print(f"preserved     {', '.join(rci.get('preserved', {})) or 'none'} "
          f"(these convert back byte-exact)")
    print(f"provenance    {' -> '.join(rci.get('provenance', []))}")
    return 0


def cmd_roundtrip(a) -> int:
    src_fmt = a.from_fmt or detect(a.path)
    original = (open(a.path, "rb").read() if not os.path.isdir(a.path)
                else open(os.path.join(a.path, "skill.json"), "rb").read())
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        mid = emit(render(load(a.path, src_fmt), a.via),
                   os.path.join(td, default_out(load(a.path, src_fmt), a.via)))
        mid_path = mid[0] if a.via != "openrappter" else os.path.dirname(mid[0])
        back = render(load(mid_path, a.via), src_fmt)
        back = back["skill.json"] if isinstance(back, dict) else back
    ok = back == original
    print(f"{src_fmt} -> {a.via} -> {src_fmt}: "
          f"{'IDENTICAL' if ok else 'DRIFT'}  "
          f"({len(original)}B -> {len(back)}B)")
    if not ok:
        print(f"  sha in  {_sha(original)[:16]}\n  sha out {_sha(back)[:16]}")
    return 0 if ok else 1


# --------------------------------------------------------------------------
# soak -- the anti-drift harness
# --------------------------------------------------------------------------
#
# A single clean round trip proves almost nothing. ".md drift disease" is an
# ACCUMULATION failure: each hop is individually plausible, the artifact bends
# a little, and twenty hops later the tool contract has quietly rotted. So we
# test three properties a single round trip cannot see:
#
#   1. FIXED POINT   -- after one normalising pass, repeated conversion must
#                       stop changing bytes. If cycle 7 != cycle 6, it drifts.
#   2. PATH INDEPENDENCE -- agent->skill->agent and
#                       agent->openrappter->openclaw->rci->agent must land on
#                       the SAME bytes. If the route changes the destination,
#                       the format is lying about being a projection.
#   3. IDEMPOTENCE   -- converting to a format twice in a row is a no-op.
#
# Any of these failing is drift, even when every individual hop "looks fine".

def _hop(path: str, src_fmt: str, dst_fmt: str, workdir: str, tag: str) -> str:
    rci = load(path, src_fmt)
    out = os.path.join(workdir, tag, default_out(rci, dst_fmt))
    written = emit(render(rci, dst_fmt), out)
    return os.path.dirname(written[0]) if dst_fmt == "openrappter" else written[0]


def _bytes_of(path: str, fmt: str) -> bytes:
    if fmt == "openrappter":
        return open(os.path.join(path, "skill.json"), "rb").read()
    return open(path, "rb").read()


def _chains(src: str, depth: int) -> list:
    """Every ordered route of length 1..depth through the other formats."""
    import itertools
    others = [f for f in FORMATS if f != src]
    routes = []
    for d in range(1, depth + 1):
        for combo in itertools.permutations(others, d):
            routes.append(list(combo))
    return routes


def cmd_soak(a) -> int:
    import tempfile
    targets = a.paths
    depth = a.depth
    cycles = a.cycles
    total_hops = 0
    failures = []

    skipped = []
    raw = [p for p in targets if is_raw(p)]
    if raw and not getattr(a, "allow_raw", False):
        print("RAW BREAD -- toast it first, or the soak measures the wrong thing:")
        for p in raw:
            print(f"  {p}")
        print("  run:  toaster.py toast <path>...   (then re-run soak)")
        return 2
    for path in targets:
        try:
            src_fmt = detect(path)
            load(path, src_fmt)  # must be readable before we soak it
        except Exception as e:
            skipped.append((os.path.basename(path), str(e).split(":")[-1].strip()))
            continue
        origin = _bytes_of(path, src_fmt)
        label = os.path.basename(path if not os.path.isdir(path) else path.rstrip("/"))
        routes = _chains(src_fmt, depth)
        bad = 0

        with tempfile.TemporaryDirectory() as td:
            # --- 2. PATH INDEPENDENCE: every route must land on the same bytes
            for i, route in enumerate(routes):
                cur, cur_fmt = path, src_fmt
                try:
                    for j, nxt in enumerate(route):
                        cur = _hop(cur, cur_fmt, nxt, td, f"r{i}h{j}")
                        cur_fmt = nxt
                        total_hops += 1
                    back = _hop(cur, cur_fmt, src_fmt, td, f"r{i}back")
                    total_hops += 1
                    got = _bytes_of(back, src_fmt)
                    if got != origin:
                        bad += 1
                        failures.append((label, f"{src_fmt}->" + "->".join(route)
                                         + f"->{src_fmt}", len(origin), len(got)))
                except Exception as e:
                    bad += 1
                    failures.append((label, f"{src_fmt}->" + "->".join(route)
                                     + f" RAISED {type(e).__name__}: {e}", 0, 0))

            # --- 1. FIXED POINT: hammer one route N times, bytes must freeze
            alt = [f for f in FORMATS if f != src_fmt][0]
            cur, cur_fmt, prev, frozen_at = path, src_fmt, None, None
            for c in range(cycles):
                cur = _hop(cur, cur_fmt, alt, td, f"fp{c}a")
                cur = _hop(cur, alt, src_fmt, td, f"fp{c}b")
                cur_fmt = src_fmt
                total_hops += 2
                now = _bytes_of(cur, src_fmt)
                if prev is not None and now != prev:
                    bad += 1
                    failures.append((label, f"FIXED-POINT broke at cycle {c} "
                                     f"(via {alt})", len(prev), len(now)))
                    break
                if prev is not None and frozen_at is None:
                    frozen_at = c
                prev = now
            if prev is not None and prev != origin:
                bad += 1
                failures.append((label, f"{cycles}x round trip via {alt} != original",
                                 len(origin), len(prev)))

            # --- 3. IDEMPOTENCE: render->read->render must be a no-op
            for fmt in FORMATS:
                if fmt == src_fmt:
                    continue
                one = _hop(path, src_fmt, fmt, td, f"id1-{fmt}")
                two = _hop(one, fmt, fmt, td, f"id2-{fmt}")
                total_hops += 2
                if _bytes_of(one, fmt) != _bytes_of(two, fmt):
                    bad += 1
                    failures.append((label, f"NOT IDEMPOTENT in {fmt}", 0, 0))

        status = "CLEAN" if bad == 0 else f"{bad} DRIFT"
        print(f"  {'ok  ' if bad == 0 else 'DRIFT'} {label:<34} "
              f"{len(routes)} routes x depth<={depth} + {cycles} cycles  -> {status}")

    print(f"\n{total_hops} conversions across {len(targets)} artifact(s)")
    if failures:
        print(f"\n{len(failures)} DRIFT EVENT(S):")
        for lbl, chain, a_len, b_len in failures[:40]:
            print(f"  {lbl}: {chain}" + (f"  ({a_len}B -> {b_len}B)" if a_len else ""))
        return 1
    print("NO DRIFT — path-independent, idempotent, and fixed-point stable "
          "in every direction.")
    return 0


FIXTURE_AGENT = '''"""Weather lookup, deterministic."""

from agents.basic_agent import BasicAgent


class WeatherAgent(BasicAgent):
    def __init__(self):
        self.name = 'Weather'
        self.metadata = {
            "name": self.name,
            "description": "Look up the forecast for a city.",
            "parameters": {
                "type": "object",
                "properties": {"city": {"type": "string", "description": "City name."}},
                "required": ["city"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        return "forecast for " + str(kwargs.get("city"))
'''

FIXTURE_SKILL = '''---
name: release-notes
description: Draft release notes from a git log. Use when the user says "cut a release" or "write release notes".
---

# Release notes

Group commits by type, drop noise, lead with user-visible change.

## Parameters

```json
{"type":"object","properties":{"tag":{"type":"string","description":"Git tag."}},"required":["tag"]}
```
'''


def cmd_selftest(a) -> int:
    import tempfile
    fails = 0
    with tempfile.TemporaryDirectory() as td:
        ap = os.path.join(td, "weather_agent.py")
        open(ap, "w").write(FIXTURE_AGENT)
        sp = os.path.join(td, "release-notes", "SKILL.md")
        os.makedirs(os.path.dirname(sp))
        open(sp, "w").write(FIXTURE_SKILL)

        # 1. readers pull the deterministic layer out of both shapes
        ra, rs = load(ap), load(sp)
        checks = [
            ("agent: name", ra["name"] == "Weather"),
            ("agent: typed params", "city" in ra["parameters"]["properties"]),
            ("agent: code captured", bool((ra["impl"] or {}).get("perform"))),
            ("skill: slug", rs["slug"] == "release-notes"),
            ("skill: typed params found in md", "tag" in rs["parameters"]["properties"]),
            ("skill: instructions", "Group commits" in rs["instructions"]),
        ]
        # 2. every round trip is byte-exact through every other format
        for src, path in (("agent", ap), ("skill", sp)):
            for via in ("skill", "openclaw", "openrappter", "agent", "rci"):
                if via == src:
                    continue
                orig = open(path, "rb").read()
                mid_out = os.path.join(td, f"rt-{src}-{via}", default_out(load(path), via))
                mid = emit(render(load(path), via), mid_out)
                mp = mid[0] if via != "openrappter" else os.path.dirname(mid[0])
                back = render(load(mp, via), src)
                back = back["skill.json"] if isinstance(back, dict) else back
                checks.append((f"roundtrip {src}->{via}->{src}", back == orig))
        # 3. synthesis: a skill with no code still becomes a runnable agent
        agent_src = render(load(sp), "agent").decode()
        checks.append(("synthesis: valid python", _compiles(agent_src)))
        checks.append(("synthesis: typed contract survived", '"tag"' in agent_src))
        checks.append(("synthesis: instructions carried", "Group commits" in agent_src))

        for label, ok in checks:
            print(f"  {'PASS' if ok else 'FAIL'}  {label}")
            fails += 0 if ok else 1
    print(f"\n{len(checks) - fails}/{len(checks)} passed")
    return 0 if fails == 0 else 1


def _compiles(src: str) -> bool:
    try:
        ast.parse(src)
        return True
    except SyntaxError as e:
        print(f"      syntax error: {e}")
        return False


# --------------------------------------------------------------------------
# The reaction: deriving a deterministic layer out of prose
# --------------------------------------------------------------------------
#
# Toasting is a CHEMICAL CHANGE, not a wrapper. Raw bread is prose: a human
# reads it and improvises. Toast has a typed contract and an ordered, resolved
# step list -- the same instructions, now machine-addressable.
#
# The reaction is deliberately EVIDENCE-BASED and conservative. Every derived
# parameter must appear inside an actual command, and every derived step must
# be a real command line lifted verbatim from the document. Nothing is
# invented, because a contract the author never implied is worse than no
# contract: it silently changes what the capability claims to accept.
# Each derivation records where it came from, so toast is auditable.

CMD_HEADS = ("git","gh","curl","wget","python","python3","pip","npm","npx","node",
             "bash","sh","zsh","make","docker","kubectl","az","aws","open","cd",
             "mkdir","cp","mv","grep","sed","awk","jq","pytest","cargo","go")

INLINE_CODE = re.compile(r"`([^`\n]{2,400})`")
FENCED = re.compile(r"```[a-zA-Z0-9_+-]*[ \t]*\n(.*?)```", re.S)
PLACEHOLDER_PATTERNS = [
    (re.compile(r"<([a-zA-Z][a-zA-Z0-9 _.-]{1,40})>"), "angle"),
    (re.compile(r"\{\{\s*([a-zA-Z_][a-zA-Z0-9_]{0,40})\s*\}\}"), "mustache"),
    (re.compile(r"\$\{?([A-Z][A-Z0-9_]{2,40})\}?"), "envvar"),
]


def _is_command(line: str) -> bool:
    t = line.strip().lstrip("$ ").split()
    return bool(t) and t[0] in CMD_HEADS


def derive_layer(instructions: str) -> dict:
    """Scan prose -> (typed params, ordered steps, provenance). Pure function."""
    spans, steps = [], []
    for m in INLINE_CODE.finditer(instructions):
        spans.append((m.group(1), instructions[:m.start()].count("\n") + 1))
    for m in FENCED.finditer(instructions):
        base = instructions[:m.start()].count("\n") + 1
        for i, ln in enumerate(m.group(1).split("\n")):
            if ln.strip():
                spans.append((ln, base + i + 1))

    for text, line in spans:
        if _is_command(text):
            steps.append({"cmd": text.strip(), "line": line})

    # A parameter counts only if it appears inside a command span -- a
    # placeholder mentioned in a sentence is documentation, not an input.
    props, prov = {}, []
    cmd_text = "\n".join(s["cmd"] for s in steps)
    for text, line in spans:
        for rx, kind in PLACEHOLDER_PATTERNS:
            for m in rx.finditer(text):
                raw = m.group(1).strip()
                name = _kebab(raw).replace("-", "_")
                if not name or name in props:
                    continue
                if raw not in cmd_text and text not in cmd_text:
                    continue
                props[name] = {
                    "type": "string",
                    "description": f"Derived from `{m.group(0)}` used in the "
                                   f"documented command at line {line}.",
                }
                prov.append({"param": name, "token": m.group(0),
                             "kind": kind, "line": line})
    return {"properties": props, "steps": steps, "provenance": prov}


def toast_rci(rci: dict) -> dict:
    """Apply the reaction to a capability record, in place. Returns a report."""
    body = rci.get("instructions", "") or ""
    d = derive_layer(body)
    params = rci.get("parameters") or {"type": "object", "properties": {}, "required": []}
    before = len(params.get("properties", {}))

    # An explicit `## Parameters` fence is the author speaking; never override
    # it. Derived params only FILL GAPS.
    props = dict(params.get("properties", {}))
    for k, v in d["properties"].items():
        props.setdefault(k, v)
    params["type"] = "object"
    params["properties"] = props
    params.setdefault("required", [])
    rci["parameters"] = params

    impl = rci.get("impl") or {}
    if d["steps"] and not impl.get("perform") and not impl.get("perform_body"):
        impl = dict(impl)
        impl["lang"] = impl.get("lang") or "python"
        impl["steps"] = d["steps"]
        rci["impl"] = impl

    rci.setdefault("provenance", []).append(
        f"toast:derived params={len(props) - before} steps={len(d['steps'])}")
    rci["derivation"] = d["provenance"]
    return {"params_before": before, "params_after": len(props),
            "steps": len(d["steps"]), "provenance": d["provenance"]}


# --------------------------------------------------------------------------
# toast -- raw bread must be toasted before it enters the loop
# --------------------------------------------------------------------------
#
# A hand-written SKILL.md is RAW BREAD. It carries no RCI capsule, so there is
# nothing to restore from: every conversion has to SYNTHESISE, and synthesis is
# a re-render, not a recovery. That is why raw bread cannot round-trip
# byte-exact and must not be fed straight into the loop -- you would be testing
# whether two renders agree, not whether fidelity held.
#
# Toasting is the one-time normalising pass that turns bread into toast: it
# gives the artifact a capsule (so it has a canonical form to restore) and
# surfaces whatever deterministic layer it declared. After toasting, every
# guarantee in this file applies -- byte-exact round trips, path independence,
# fixed point. Before toasting, none of them do.
#
# Toast is idempotent: toasting toast is a no-op.

def is_raw(path: str, fmt: str = None) -> bool:
    """Raw bread = no capsule = nothing canonical to restore from."""
    try:
        fmt = fmt or detect(path)
    except Exception:
        return True
    if fmt == "openrappter":
        d = path if os.path.isdir(path) else os.path.dirname(path) or "."
        f = os.path.join(d, "skill.json")
        try:
            return "x-rci" not in json.load(open(f))
        except Exception:
            return True
    try:
        return unpack_capsule(open(path, encoding="utf-8", errors="replace").read()) is None
    except Exception:
        return True


def cmd_toast(a) -> int:
    rc = 0
    for path in a.paths:
        fmt = detect(path)
        if not is_raw(path, fmt) and not a.force:
            print(f"  already toast   {path}")
            continue
        rci = load(path, fmt)
        # Drop the vaulted copy of the RAW input before rendering. Otherwise
        # render() faithfully restores the very bytes we are trying to replace
        # and toasting silently no-ops -- which is exactly what it did until
        # the idempotence check caught it. Toast becomes the new canonical
        # form for this format; the raw original is superseded, not lost
        # (every other format's preserved entry survives in the capsule).
        rci.setdefault("preserved", {}).pop(fmt, None)
        report = toast_rci(rci)          # <-- the reaction: prose -> contract
        out = render(rci, fmt)           # now carries a capsule AND a layer
        target = path if fmt != "openrappter" else path
        emit(out, target)
        # prove it: the freshly toasted artifact must round-trip byte-exact
        again = render(load(target, fmt), fmt)
        again = again["skill.json"] if isinstance(again, dict) else again
        cur = _bytes_of(target, fmt)
        ok = (again == cur)
        b, aft, st = report["params_before"], report["params_after"], report["steps"]
        print(f"  {'toasted' if ok else 'TOASTED-BUT-UNSTABLE'}  {path}")
        print(f"     typed params  {b} -> {aft}"
              + (f"   (+{aft - b} derived)" if aft > b else "   (nothing derivable)"))
        print(f"     steps lifted  {st}")
        for d in report["provenance"][:6]:
            print(f"       {d['param']:<22} <- {d['token']} (line {d['line']}, {d['kind']})")
        if aft == b and st == 0:
            print("     NOTE: no deterministic layer was recoverable from this prose."
                  "\n           It is toast (loop-safe) but still SPEC tier -- add a"
                  "\n           `## Parameters` json fence or documented commands to raise it.")
        if not ok:
            print("     round trip did not stabilise -- do not feed this to the loop")
            rc = 1
    return rc


def main() -> int:
    p = argparse.ArgumentParser(
        prog="agentshim",
        description="Zero-fidelity-loss conversion: agent.py <-> SKILL.md <-> openclaw <-> openrappter")
    sub = p.add_subparsers(dest="cmd", required=True)

    def common(sp):
        sp.add_argument("path")
        sp.add_argument("--from", dest="from_fmt", choices=FORMATS,
                        help="override format detection")

    c = sub.add_parser("convert", help="convert a capability into another format")
    common(c)
    c.add_argument("--to", required=True, choices=FORMATS)
    c.add_argument("-o", "--out", help="output file or directory")
    c.add_argument("--bundle", action="store_true",
                   help="ship the runnable agent alongside the markdown, and tell the "
                        "host to execute it — keeps determinism on plain SKILL.md hosts")
    c.set_defaults(fn=cmd_convert)

    t = sub.add_parser("toast", help="normalise raw bread (a capsule-less SKILL.md) "
                                     "so it can enter the loop; idempotent")
    t.add_argument("paths", nargs="+")
    t.add_argument("--force", action="store_true", help="re-toast even if already toast")
    t.set_defaults(fn=cmd_toast)

    k = sub.add_parser("soak", help="hammer conversions in every direction; "
                                    "catches accumulated drift a single round trip misses")
    k.add_argument("paths", nargs="+")
    k.add_argument("--depth", type=int, default=3,
                   help="max intermediate hops per route (default 3)")
    k.add_argument("--allow-raw", action="store_true", dest="allow_raw",
                   help="soak capsule-less artifacts anyway (expect synthesis, not recovery)")
    k.add_argument("--cycles", type=int, default=25,
                   help="fixed-point cycles (default 25)")
    k.set_defaults(fn=cmd_soak)

    i = sub.add_parser("inspect", help="show what the shim sees, layer by layer")
    common(i)
    i.set_defaults(fn=cmd_inspect)

    r = sub.add_parser("roundtrip", help="prove byte-exact conversion; exit 1 on drift")
    common(r)
    r.add_argument("--via", required=True, choices=FORMATS)
    r.set_defaults(fn=cmd_roundtrip)

    s = sub.add_parser("selftest", help="built-in fixtures, all directions")
    s.set_defaults(fn=cmd_selftest)

    a = p.parse_args()
    try:
        return a.fn(a)
    except Exception as e:
        print(f"error: {e}", file=sys.stderr)
        return 2




__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/toaster",
    "tier": "core",
    "trust": "community",
    "version": "1.0.0",
    "tags": ["skills", "portability", "drift", "conversion", "local-first", "singleton"],
    "example_call": {
        "args": {"action": "toast", "path": "my-skill/SKILL.md"},
        "note": "Derive a deterministic layer from a prose skill and anchor it.",
    },
}


class ToasterAgent(BasicAgent):
    def __init__(self):
        self.name = "Toaster"
        self.metadata = {
            "name": self.name,
            "description": (
                "Convert a capability between agent.py, SKILL.md, openclaw and "
                "openrappter without losing fidelity; toast a raw SKILL.md so it "
                "gains a typed contract and can be measured; or soak it to prove "
                "it does not drift across conversion routes."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["toast", "inspect", "convert", "soak"],
                               "description": "What to do."},
                    "path": {"type": "string",
                             "description": "The capability file (SKILL.md or *_agent.py)."},
                    "to": {"type": "string",
                           "enum": ["agent", "skill", "openclaw", "openrappter", "rci"],
                           "description": "For convert: the target format."},
                    "out": {"type": "string",
                            "description": "For convert: output path. Defaults beside the source."},
                },
                "required": ["action", "path"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action = kwargs.get("action")
        path = kwargs.get("path")
        if not path or not os.path.exists(path):
            return json.dumps({"status": "error",
                               "message": f"not found: {path}"}, indent=2)
        try:
            if action == "inspect":
                rci = load(path)
                params = rci.get("parameters") or {}
                impl = rci.get("impl") or {}
                return json.dumps({
                    "status": "ok", "name": rci.get("name"), "slug": rci.get("slug"),
                    "description": (rci.get("description") or "")[:200],
                    "typed_parameters": sorted(params.get("properties", {})),
                    "has_code": bool(impl.get("perform") or impl.get("perform_body")),
                    "derived_steps": len(impl.get("steps") or []),
                    "instruction_chars": len(rci.get("instructions") or ""),
                    "is_raw_bread": is_raw(path),
                    "capability_id": capability_id(rci)[:24],
                    "preserved_formats": sorted(rci.get("preserved", {})),
                }, indent=2)

            if action == "toast":
                if not is_raw(path):
                    rci = load(path)
                    return json.dumps({"status": "ok", "already_toast": True,
                                       "capability_id": capability_id(rci)[:24],
                                       "note": "toasting is idempotent"}, indent=2)
                fmt = detect(path)
                rci = load(path, fmt)
                rci.setdefault("preserved", {}).pop(fmt, None)
                report = toast_rci(rci)
                emit(render(rci, fmt), path)
                back = load(path, fmt)
                nothing = (report["params_after"] == report["params_before"]
                           and report["steps"] == 0)
                return json.dumps({
                    "status": "ok", "toasted": True,
                    "typed_parameters": {"before": report["params_before"],
                                         "after": report["params_after"]},
                    "steps_derived": report["steps"],
                    "derivation": report["provenance"][:12],
                    "capability_id": capability_id(back)[:24],
                    "note": ("nothing machine-recoverable in this prose — it is "
                             "now loop-safe but still SPEC tier") if nothing else
                            "a deterministic layer was derived and anchored",
                }, indent=2)

            if action == "convert":
                to = kwargs.get("to")
                if to not in FORMATS:
                    return json.dumps({"status": "error",
                                       "message": f"`to` must be one of {list(FORMATS)}"},
                                      indent=2)
                rci = load(path)
                out = kwargs.get("out") or os.path.join(
                    os.path.dirname(path) or ".", default_out(rci, to))
                written = emit(render(rci, to), out)
                exact = to in rci.get("preserved", {})
                tier, why = fidelity_tier(rci, False)
                return json.dumps({
                    "status": "ok", "wrote": written,
                    "mode": "restored byte-exact" if exact else "synthesised",
                    "transport_fidelity": "LOSSLESS (rci capsule embedded)",
                    "behavioural_fidelity": {"tier": tier, "why": why},
                }, indent=2)

            if action == "soak":
                if is_raw(path):
                    return json.dumps({
                        "status": "refused",
                        "reason": "raw bread — nothing canonical to measure against",
                        "fix": "run action=toast first; soaking bread compares two "
                               "renders and tells you nothing",
                    }, indent=2)
                import tempfile
                want = capability_id(load(path))
                fmt = detect(path)
                fails = []
                routes = (["agent"], ["openclaw"], ["openrappter"], ["rci"],
                          ["agent", "rci", "openclaw"])
                with tempfile.TemporaryDirectory() as td:
                    for route in routes:
                        cur, curf = path, fmt
                        for i, nxt in enumerate(route):
                            cur = _hop(cur, curf, nxt, td, f"r{i}{nxt}")
                            curf = nxt
                        if capability_id(load(cur, curf)) != want:
                            fails.append("->".join([fmt] + route))
                return json.dumps({
                    "status": "ok", "routes_checked": len(routes),
                    "capability_preserved": not fails,
                    "failed_routes": fails,
                    "capability_id": want[:24],
                    "note": "a single round trip cannot see accumulation; these "
                            "routes test path independence",
                }, indent=2)

            return json.dumps({"status": "error",
                               "message": f"unknown action {action!r}",
                               "valid": ["toast", "inspect", "convert", "soak"]}, indent=2)
        except Exception as e:
            return json.dumps({"status": "error",
                               "message": f"{type(e).__name__}: {e}"}, indent=2)


if __name__ == "__main__":
    _a = sys.argv[1:]
    if _a and _a[0] == "--tool":
        print(json.dumps(ToasterAgent().to_tool(), indent=2))
    else:
        _raw = _a[0] if _a else (sys.stdin.read().strip() or "{}")
        print(ToasterAgent().perform(**json.loads(_raw)))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
