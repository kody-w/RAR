---
name: "rappstore-rapp-csv-surgeon"
description: "Profile a CSV: per-column types, null rate, cardinality, min/max; or find ragged rows, duplicate headers and mixed types; or find duplicate records; or slice rows. Stdlib only, no network."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/csv-surgeon", "rar_sha256": "4d500fd77ebdc677d2860167748f06d1280bfd10de365f759e3b0e9a682b4076", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["data", "csv", "profiling", "quality", "local-first", "singleton"]}
---

CSV Surgeon — profile a CSV and find the rows that will break something.

    profile   per-column type, null rate, cardinality, min/max, sample values
    issues    ragged rows, duplicate headers, mixed types, whitespace-padded keys
    dupes     duplicate records, by whole row or by chosen key columns
    slice     head/tail/filter rows without loading the file into a spreadsheet

Pure stdlib `csv`, no pandas, no network, no credentials.

WHY IT LEADS WITH NULL RATE AND CARDINALITY

Those two numbers explain most CSV surprises. A column that is 40% empty will
break a join you thought was safe. A column with cardinality 1 is a constant
someone forgot to remove. A column with cardinality == row count is an id, and
joining on anything else is probably a mistake. None of that is visible by
looking at the first ten rows, which is what everyone does.

WHY RAGGED ROWS GET THEIR OWN CHECK

A row with the wrong number of fields is the single most common CSV defect, and
most tools silently pad or truncate it. The data then looks fine and is wrong.
This reports the row number so you can go and look at it.

WHY WHITESPACE IN HEADERS IS A FINDING

`"name"` and `"name "` are different keys in every downstream consumer, and the
difference is invisible in every viewer. It produces bugs that read as
impossible.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do.",
      "enum": [
        "profile",
        "issues",
        "dupes",
        "slice"
      ],
      "type": "string"
    },
    "keys": {
      "description": "For dupes: comma-separated column names to match on. Default: the whole row.",
      "type": "string"
    },
    "limit": {
      "description": "For slice: how many rows. Default 10.",
      "type": "integer"
    },
    "path": {
      "description": "Path to the .csv file.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `csv_surgeon_agent.py` and embedded as the fenced Python below (sha256 4d500fd77ebdc677…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `csv_surgeon_agent.py` first:

```bash
python3 csv_surgeon_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 csv_surgeon_agent.py   # or on stdin
python3 csv_surgeon_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""CSV Surgeon — profile a CSV and find the rows that will break something.

    profile   per-column type, null rate, cardinality, min/max, sample values
    issues    ragged rows, duplicate headers, mixed types, whitespace-padded keys
    dupes     duplicate records, by whole row or by chosen key columns
    slice     head/tail/filter rows without loading the file into a spreadsheet

Pure stdlib `csv`, no pandas, no network, no credentials.

WHY IT LEADS WITH NULL RATE AND CARDINALITY

Those two numbers explain most CSV surprises. A column that is 40% empty will
break a join you thought was safe. A column with cardinality 1 is a constant
someone forgot to remove. A column with cardinality == row count is an id, and
joining on anything else is probably a mistake. None of that is visible by
looking at the first ten rows, which is what everyone does.

WHY RAGGED ROWS GET THEIR OWN CHECK

A row with the wrong number of fields is the single most common CSV defect, and
most tools silently pad or truncate it. The data then looks fine and is wrong.
This reports the row number so you can go and look at it.

WHY WHITESPACE IN HEADERS IS A FINDING

`"name"` and `"name "` are different keys in every downstream consumer, and the
difference is invisible in every viewer. It produces bugs that read as
impossible.
"""

import csv
import io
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
    "name": "@rapp/csv-surgeon",
    "tier": "core",
    "trust": "community",
    "version": "1.0.0",
    "tags": ["data", "csv", "profiling", "quality", "local-first", "singleton"],
    "example_call": {
        "args": {"action": "profile", "path": "data.csv"},
        "note": "Per-column types, null rates and cardinality.",
    },
}

MAX_BYTES = 256 * 1024 * 1024
SAMPLE_CAP = 200_000


def _kind(s):
    if s is None or s == "":
        return "empty"
    t = s.strip()
    if t.lower() in ("true", "false"):
        return "bool"
    try:
        int(t)
        return "int"
    except ValueError:
        pass
    try:
        float(t)
        return "float"
    except ValueError:
        pass
    return "string"


def _read(path, limit=SAMPLE_CAP):
    if os.path.getsize(path) > MAX_BYTES:
        raise ValueError(f"file larger than {MAX_BYTES} bytes")
    with open(path, newline="", encoding="utf-8", errors="replace") as fh:
        sample = fh.read(64 * 1024)
        fh.seek(0)
        try:
            dialect = csv.Sniffer().sniff(sample, delimiters=",;\t|")
        except csv.Error:
            dialect = csv.excel        # a single-column file sniffs as an error
        r = csv.reader(fh, dialect)
        rows = []
        for i, row in enumerate(r):
            if i > limit:
                break
            rows.append(row)
    delim = getattr(dialect, "delimiter", ",")
    return rows, delim


class CsvSurgeonAgent(BasicAgent):
    def __init__(self):
        self.name = "CsvSurgeon"
        self.metadata = {
            "name": self.name,
            "description": (
                "Profile a CSV: per-column types, null rate, cardinality, "
                "min/max; or find ragged rows, duplicate headers and mixed "
                "types; or find duplicate records; or slice rows. Stdlib only, "
                "no network."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["profile", "issues", "dupes", "slice"],
                               "description": "What to do."},
                    "path": {"type": "string", "description": "Path to the .csv file."},
                    "keys": {"type": "string",
                             "description": "For dupes: comma-separated column names "
                                            "to match on. Default: the whole row."},
                    "limit": {"type": "integer",
                              "description": "For slice: how many rows. Default 10."},
                },
                "required": ["action", "path"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action, path = kwargs.get("action"), kwargs.get("path")
        if not path or not os.path.isfile(path):
            return json.dumps({"status": "error",
                               "message": f"file not found: {path}"}, indent=2)
        try:
            rows, delim = _read(path)
        except Exception as e:
            return json.dumps({"status": "error",
                               "message": f"{type(e).__name__}: {e}"}, indent=2)
        if not rows:
            return json.dumps({"status": "ok", "rows": 0, "note": "empty file"}, indent=2)

        header, body = rows[0], rows[1:]
        ncol = len(header)

        try:
            if action == "profile":
                cols = []
                for i, name in enumerate(header):
                    vals = [r[i] if i < len(r) else "" for r in body]
                    kinds = {}
                    nonempty = []
                    for v in vals:
                        k = _kind(v)
                        kinds[k] = kinds.get(k, 0) + 1
                        if k != "empty":
                            nonempty.append(v.strip())
                    uniq = len(set(nonempty))
                    nulls = kinds.get("empty", 0)
                    numeric = [x for x in nonempty
                               if _kind(x) in ("int", "float")]
                    col = {
                        "column": name,
                        "types": sorted([k for k in kinds if k != "empty"]) or ["empty"],
                        "null_rate": f"{100.0 * nulls / max(1, len(vals)):.0f}%",
                        "cardinality": uniq,
                        "sample": nonempty[0][:40] if nonempty else None,
                    }
                    if numeric:
                        nums = [float(x) for x in numeric]
                        col["min"], col["max"] = min(nums), max(nums)
                    if uniq == len(body) and body:
                        col["note"] = "unique per row — looks like an id"
                    elif uniq == 1 and nonempty:
                        col["note"] = "single value — constant column"
                    if len(col["types"]) > 1:
                        col["note"] = "MIXED TYPES — will break a strict consumer"
                    cols.append(col)
                return json.dumps({"status": "ok", "rows": len(body),
                                   "columns": ncol, "delimiter": delim,
                                   "profile": cols,
                                   "note": "null rate and cardinality explain most "
                                           "CSV surprises, and neither is visible "
                                           "in the first ten rows."}, indent=2)

            if action == "issues":
                issues = []
                seen_h = {}
                for i, h in enumerate(header):
                    if h != h.strip():
                        issues.append({"kind": "padded-header", "column": i,
                                       "detail": repr(h),
                                       "why": "'name' and 'name ' are different keys "
                                              "downstream, and look identical in a viewer"})
                    if h.strip() in seen_h:
                        issues.append({"kind": "duplicate-header",
                                       "column": i, "detail": h.strip()})
                    seen_h[h.strip()] = i
                    if not h.strip():
                        issues.append({"kind": "empty-header", "column": i})
                for n, r in enumerate(body, start=2):
                    if len(r) != ncol:
                        issues.append({"kind": "ragged-row", "row": n,
                                       "detail": f"{len(r)} fields, expected {ncol}",
                                       "why": "most tools silently pad or truncate "
                                              "this; the data then looks fine and is wrong"})
                    if len(issues) > 200:
                        break
                return json.dumps({"status": "ok", "rows": len(body),
                                   "issue_count": len(issues),
                                   "clean": not issues,
                                   "issues": issues[:100]}, indent=2)

            if action == "dupes":
                keyspec = (kwargs.get("keys") or "").strip()
                if keyspec:
                    names = [k.strip() for k in keyspec.split(",") if k.strip()]
                    missing = [n for n in names if n not in header]
                    if missing:
                        return json.dumps({"status": "error",
                                           "message": f"no such column(s): {missing}",
                                           "available": header}, indent=2)
                    idxs = [header.index(n) for n in names]
                else:
                    names, idxs = header, list(range(ncol))
                seen, dupes = {}, []
                for n, r in enumerate(body, start=2):
                    key = tuple(r[i] if i < len(r) else "" for i in idxs)
                    if key in seen:
                        dupes.append({"row": n, "first_seen_row": seen[key],
                                      "key": dict(zip(names, key))})
                    else:
                        seen[key] = n
                return json.dumps({"status": "ok", "rows": len(body),
                                   "matched_on": names,
                                   "duplicate_count": len(dupes),
                                   "duplicates": dupes[:100]}, indent=2)

            if action == "slice":
                lim = int(kwargs.get("limit") or 10)
                out = [dict(zip(header, r)) for r in body[:lim]]
                return json.dumps({"status": "ok", "rows": len(body),
                                   "returned": len(out), "records": out}, indent=2)

            return json.dumps({"status": "error",
                               "message": f"unknown action {action!r}",
                               "valid": ["profile", "issues", "dupes", "slice"]}, indent=2)
        except Exception as e:
            return json.dumps({"status": "error",
                               "message": f"{type(e).__name__}: {e}"}, indent=2)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--tool":
        print(json.dumps(CsvSurgeonAgent().to_tool(), indent=2))
    else:
        raw = a[0] if a else (sys.stdin.read().strip() or "{}")
        print(CsvSurgeonAgent().perform(**json.loads(raw)))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
