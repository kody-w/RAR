---
name: "rappstore-rapp-json-doctor"
description: "Inspect, validate, diff or query a JSON/JSONL file. Infers the shape with per-field coverage, points at the exact line and column of a syntax error, compares two files structurally, and pulls values out by dotted path."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/json-doctor", "rar_sha256": "e532be574326b108ede0dbbd7d3c012cf275c9f2aee51793864c45546938f20e", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["data", "json", "schema", "diff", "local-first", "singleton"]}
---

JSON Doctor — understand, validate and compare JSON without opening it.

Four things you actually need when a JSON file is too big to read:

    inspect   what shape is this? (inferred schema, key coverage, sample values)
    validate  is it well-formed, and where exactly does it break?
    diff      what changed between two of them, structurally?
    query     pull a value out by dotted path, including through arrays

Works on .json and .jsonl. No network, no credentials, no dependencies.

WHY IT REPORTS COVERAGE, NOT JUST KEYS

A key that appears in 3% of records is a different fact from one that appears in
100%, and the difference is usually the bug. A schema that says {"id": "string"}
hides that half the records have no id at all. So every inferred field carries
how often it was actually present, and optional fields are named as optional.

WHY VALIDATION POINTS AT A LINE AND COLUMN

"Invalid JSON" is a useless error on a 40MB file. json.JSONDecodeError already
knows the position; this surfaces it with the surrounding text so you can see
the trailing comma rather than go hunting for it.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do.",
      "enum": [
        "inspect",
        "validate",
        "diff",
        "query"
      ],
      "type": "string"
    },
    "key": {
      "description": "Dotted path for action=query, e.g. users.0.name",
      "type": "string"
    },
    "other": {
      "description": "Second file, for action=diff.",
      "type": "string"
    },
    "path": {
      "description": "Path to the JSON/JSONL file.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `json_doctor_agent.py` and embedded as the fenced Python below (sha256 e532be574326b108…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `json_doctor_agent.py` first:

```bash
python3 json_doctor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 json_doctor_agent.py   # or on stdin
python3 json_doctor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""JSON Doctor — understand, validate and compare JSON without opening it.

Four things you actually need when a JSON file is too big to read:

    inspect   what shape is this? (inferred schema, key coverage, sample values)
    validate  is it well-formed, and where exactly does it break?
    diff      what changed between two of them, structurally?
    query     pull a value out by dotted path, including through arrays

Works on .json and .jsonl. No network, no credentials, no dependencies.

WHY IT REPORTS COVERAGE, NOT JUST KEYS

A key that appears in 3% of records is a different fact from one that appears in
100%, and the difference is usually the bug. A schema that says {"id": "string"}
hides that half the records have no id at all. So every inferred field carries
how often it was actually present, and optional fields are named as optional.

WHY VALIDATION POINTS AT A LINE AND COLUMN

"Invalid JSON" is a useless error on a 40MB file. json.JSONDecodeError already
knows the position; this surfaces it with the surrounding text so you can see
the trailing comma rather than go hunting for it.
"""

import json
import os
import sys

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # standalone — no brainstem required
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


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/json-doctor",
    "tier": "core",
    "trust": "community",
    "version": "1.0.0",
    "tags": ["data", "json", "schema", "diff", "local-first", "singleton"],
    "example_call": {
        "args": {"action": "inspect", "path": "data.json"},
        "note": "Infer the shape of a JSON file, with per-field coverage.",
    },
}

MAX_BYTES = 64 * 1024 * 1024


def _typename(v):
    if v is None:
        return "null"
    if isinstance(v, bool):
        return "bool"
    if isinstance(v, int):
        return "int"
    if isinstance(v, float):
        return "float"
    if isinstance(v, str):
        return "string"
    if isinstance(v, list):
        return "array"
    if isinstance(v, dict):
        return "object"
    return type(v).__name__


def _load(path):
    """Returns (records, mode). JSONL becomes a list of records so the same
    shape-inference works for both without a special case downstream."""
    if os.path.getsize(path) > MAX_BYTES:
        raise ValueError(f"file larger than {MAX_BYTES} bytes")
    text = open(path, encoding="utf-8").read()
    if path.endswith((".jsonl", ".ndjson")):
        recs = []
        for i, line in enumerate(text.splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            try:
                recs.append(json.loads(line))
            except json.JSONDecodeError as e:
                raise ValueError(f"line {i}: {e.msg} at column {e.colno}")
        return recs, "jsonl"
    return json.loads(text), "json"


def _infer(records):
    """Field -> {types, present_in, coverage}. Coverage is the point: a key in
    3% of records is a different fact from one in 100%."""
    if isinstance(records, dict):
        records = [records]
    if not isinstance(records, list):
        return {"_root": {"types": [_typename(records)], "present_in": 1,
                          "coverage": "100%"}}
    objs = [r for r in records if isinstance(r, dict)]
    total = len(records)
    if not objs:
        kinds = sorted({_typename(r) for r in records})
        return {"_items": {"types": kinds, "present_in": total, "coverage": "100%"}}
    fields = {}
    for r in objs:
        for k, v in r.items():
            f = fields.setdefault(k, {"types": set(), "present_in": 0, "sample": None})
            f["types"].add(_typename(v))
            f["present_in"] += 1
            if f["sample"] is None and v not in (None, "", [], {}):
                s = v if not isinstance(v, (dict, list)) else _typename(v)
                f["sample"] = (s[:60] + "…") if isinstance(s, str) and len(s) > 60 else s
    out = {}
    for k, f in sorted(fields.items(), key=lambda x: -x[1]["present_in"]):
        pct = 100.0 * f["present_in"] / max(1, len(objs))
        out[k] = {"types": sorted(f["types"]), "present_in": f["present_in"],
                  "coverage": f"{pct:.0f}%", "sample": f["sample"]}
        if pct < 100:
            out[k]["optional"] = True
    return out


def _walk(obj, path):
    cur = obj
    for part in [p for p in path.split(".") if p]:
        if isinstance(cur, list):
            try:
                cur = cur[int(part)]
                continue
            except (ValueError, IndexError):
                return None, f"no index {part!r} in array of {len(cur)}"
        if isinstance(cur, dict):
            if part not in cur:
                return None, f"no key {part!r}; available: {sorted(cur)[:8]}"
            cur = cur[part]
            continue
        return None, f"cannot descend into {_typename(cur)} at {part!r}"
    return cur, None


class JsonDoctorAgent(BasicAgent):
    def __init__(self):
        self.name = "JsonDoctor"
        self.metadata = {
            "name": self.name,
            "description": (
                "Inspect, validate, diff or query a JSON/JSONL file. Infers the "
                "shape with per-field coverage, points at the exact line and "
                "column of a syntax error, compares two files structurally, and "
                "pulls values out by dotted path."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["inspect", "validate", "diff", "query"],
                               "description": "What to do."},
                    "path": {"type": "string", "description": "Path to the JSON/JSONL file."},
                    "other": {"type": "string",
                              "description": "Second file, for action=diff."},
                    "key": {"type": "string",
                            "description": "Dotted path for action=query, e.g. users.0.name"},
                },
                "required": ["action", "path"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action = kwargs.get("action")
        path = kwargs.get("path")
        if not path or not os.path.isfile(path):
            return json.dumps({"status": "error",
                               "message": f"file not found: {path}"}, indent=2)
        try:
            if action == "validate":
                try:
                    data, mode = _load(path)
                except (json.JSONDecodeError, ValueError) as e:
                    detail = {"status": "ok", "valid": False, "error": str(e)}
                    if isinstance(e, json.JSONDecodeError):
                        text = open(path, encoding="utf-8").read()
                        lo = max(0, e.pos - 60)
                        detail.update({"line": e.lineno, "column": e.colno,
                                       "context": text[lo:e.pos + 60]})
                    return json.dumps(detail, indent=2)
                n = len(data) if isinstance(data, list) else 1
                return json.dumps({"status": "ok", "valid": True, "mode": mode,
                                   "records": n,
                                   "root_type": _typename(data)}, indent=2)

            data, mode = _load(path)

            if action == "inspect":
                n = len(data) if isinstance(data, list) else 1
                return json.dumps({
                    "status": "ok", "mode": mode, "root_type": _typename(data),
                    "records": n, "bytes": os.path.getsize(path),
                    "fields": _infer(data),
                    "note": "coverage is the share of records containing the "
                            "field; anything under 100% is marked optional",
                }, indent=2)

            if action == "query":
                key = kwargs.get("key") or ""
                val, err = _walk(data, key)
                if err:
                    return json.dumps({"status": "error", "path": key,
                                       "message": err}, indent=2)
                return json.dumps({"status": "ok", "path": key,
                                   "type": _typename(val), "value": val}, indent=2)

            if action == "diff":
                other = kwargs.get("other")
                if not other or not os.path.isfile(other):
                    return json.dumps({"status": "error",
                                       "message": f"second file not found: {other}"}, indent=2)
                b, _ = _load(other)
                fa, fb = _infer(data), _infer(b)
                added = sorted(set(fb) - set(fa))
                removed = sorted(set(fa) - set(fb))
                changed = []
                for k in sorted(set(fa) & set(fb)):
                    if fa[k]["types"] != fb[k]["types"]:
                        changed.append({"field": k, "from": fa[k]["types"],
                                        "to": fb[k]["types"]})
                    elif fa[k]["coverage"] != fb[k]["coverage"]:
                        changed.append({"field": k, "coverage":
                                        f"{fa[k]['coverage']} -> {fb[k]['coverage']}"})
                return json.dumps({
                    "status": "ok",
                    "identical_shape": not (added or removed or changed),
                    "fields_added": added, "fields_removed": removed,
                    "fields_changed": changed,
                    "records": {"a": len(data) if isinstance(data, list) else 1,
                                "b": len(b) if isinstance(b, list) else 1},
                }, indent=2)

            return json.dumps({"status": "error",
                               "message": f"unknown action {action!r}",
                               "valid": ["inspect", "validate", "diff", "query"]}, indent=2)
        except Exception as e:
            return json.dumps({"status": "error",
                               "message": f"{type(e).__name__}: {e}"}, indent=2)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--tool":
        print(json.dumps(JsonDoctorAgent().to_tool(), indent=2))
    else:
        raw = a[0] if a else (sys.stdin.read().strip() or "{}")
        print(JsonDoctorAgent().perform(**json.loads(raw)))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
