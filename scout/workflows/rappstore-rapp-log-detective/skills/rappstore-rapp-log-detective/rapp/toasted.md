---
name: "rappstore-rapp-log-detective"
description: "Summarise a log file, cluster near-identical errors into signatures, build a timeline of events per bucket, or grep with context. Reads plain text and JSON-lines. Never uploads anything."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/log-detective", "rar_sha256": "5d3b06228dddc510fb3a84a30b1e3517387d52388cdf66e6879e4be9e5c7a81f", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["logs", "debugging", "observability", "local-first", "singleton"]}
---

Log Detective — turn a wall of log lines into the three things you needed.

    summarise   level counts, time span, busiest minute, top error signatures
    signatures  cluster near-identical errors by shape, not text
    timeline    events per bucket, so a spike has a timestamp
    grep        filtered lines with surrounding context

No network, no credentials, no parsing config. Handles plain text, and reads
JSON-lines logs structurally when it detects them.

WHY IT CLUSTERS BY SIGNATURE INSTEAD OF COUNTING LINES

Ten thousand errors are usually four errors. Raw counts hide that: every line
differs by a request id, a timestamp, a port number, so nothing groups and you
scroll. Normalising the variable parts — numbers, hex ids, UUIDs, paths, quoted
strings — collapses them into a handful of shapes, and the shape is the bug.

WHY 'BUSIEST MINUTE' IS ITS OWN NUMBER

An incident is a spike, and a spike is invisible in a total. Knowing that 80% of
the day's errors landed inside one minute changes what you go and look at.

WHY IT NEVER PHONES HOME

Logs are the single most PII-dense artifact most systems produce. Anything that
uploads them to be "analysed" is a data-egress decision disguised as a feature.
This reads local files and returns local results.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "What to do.",
      "enum": [
        "summarise",
        "signatures",
        "timeline",
        "grep"
      ],
      "type": "string"
    },
    "context": {
      "description": "For grep: lines of context. Default 1.",
      "type": "integer"
    },
    "path": {
      "description": "Path to the log file.",
      "type": "string"
    },
    "pattern": {
      "description": "For grep: a regular expression.",
      "type": "string"
    },
    "top": {
      "description": "How many signatures/buckets. Default 10.",
      "type": "integer"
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `log_detective_agent.py` and embedded as the fenced Python below (sha256 5d3b06228dddc510…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `log_detective_agent.py` first:

```bash
python3 log_detective_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 log_detective_agent.py   # or on stdin
python3 log_detective_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
"""Log Detective — turn a wall of log lines into the three things you needed.

    summarise   level counts, time span, busiest minute, top error signatures
    signatures  cluster near-identical errors by shape, not text
    timeline    events per bucket, so a spike has a timestamp
    grep        filtered lines with surrounding context

No network, no credentials, no parsing config. Handles plain text, and reads
JSON-lines logs structurally when it detects them.

WHY IT CLUSTERS BY SIGNATURE INSTEAD OF COUNTING LINES

Ten thousand errors are usually four errors. Raw counts hide that: every line
differs by a request id, a timestamp, a port number, so nothing groups and you
scroll. Normalising the variable parts — numbers, hex ids, UUIDs, paths, quoted
strings — collapses them into a handful of shapes, and the shape is the bug.

WHY 'BUSIEST MINUTE' IS ITS OWN NUMBER

An incident is a spike, and a spike is invisible in a total. Knowing that 80% of
the day's errors landed inside one minute changes what you go and look at.

WHY IT NEVER PHONES HOME

Logs are the single most PII-dense artifact most systems produce. Anything that
uploads them to be "analysed" is a data-egress decision disguised as a feature.
This reads local files and returns local results.
"""

import json
import os
import re
import sys
from collections import Counter, defaultdict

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
    "name": "@rapp/log-detective",
    "tier": "core",
    "trust": "community",
    "version": "1.0.0",
    "tags": ["logs", "debugging", "observability", "local-first", "singleton"],
    "example_call": {
        "args": {"action": "signatures", "path": "app.log"},
        "note": "Cluster near-identical errors by shape.",
    },
}

MAX_BYTES = 512 * 1024 * 1024
LEVEL = re.compile(r"\b(TRACE|DEBUG|INFO|NOTICE|WARN(?:ING)?|ERROR|ERR|FATAL|CRITICAL)\b", re.I)
TS = re.compile(
    r"(\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2})"          # 2026-07-25 04:10:11
    r"|(\d{2}/\w{3}/\d{4}:\d{2}:\d{2}:\d{2})"             # apache
    r"|(\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})")            # syslog

# Order matters: UUID before hex before plain number, or the general rules eat
# the specific ones and every signature collapses into the same mush.
NORMALISERS = [
    (re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I), "<uuid>"),
    (re.compile(r"\b0x[0-9a-f]+\b", re.I), "<hex>"),
    (re.compile(r"\b[0-9a-f]{16,}\b", re.I), "<hash>"),
    (re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b"), "<ip>"),
    (re.compile(r"[\"'][^\"']{1,80}[\"']"), "<str>"),
    (re.compile(r"(/[\w.\-]+){2,}"), "<path>"),
    # Numbers carry unit suffixes in real logs (815ms, 30s, 5KB, db-7). A
    # trailing \b never matches between a digit and a letter, so "815ms" kept
    # its number and every line became its own signature -- 96 clusters where
    # there were 3. Consume an optional unit so the shape actually groups.
    (re.compile(r"\b\d+(?:\.\d+)?(?:ms|s|m|h|d|kb|mb|gb|b|%)?\b", re.I), "<n>"),
]


def _norm(line):
    s = LEVEL.sub("", TS.sub("", line)).strip()
    for rx, rep in NORMALISERS:
        s = rx.sub(rep, s)
    return re.sub(r"\s+", " ", s).strip()[:200]


def _lines(path, cap=2_000_000):
    if os.path.getsize(path) > MAX_BYTES:
        raise ValueError(f"file larger than {MAX_BYTES} bytes")
    out = []
    with open(path, encoding="utf-8", errors="replace") as fh:
        for i, ln in enumerate(fh):
            if i >= cap:
                break
            ln = ln.rstrip("\n")
            if ln.strip():
                out.append(ln)
    return out


def _structured(line):
    """A JSON-lines log carries level and message as fields; using them beats
    regexing text that was already structured."""
    t = line.lstrip()
    if not t.startswith("{"):
        return None
    try:
        d = json.loads(t)
    except Exception:
        return None
    if not isinstance(d, dict):
        return None
    lvl = d.get("level") or d.get("severity") or d.get("lvl")
    msg = d.get("message") or d.get("msg") or d.get("event")
    return {"level": str(lvl).upper() if lvl else None,
            "message": str(msg) if msg else None,
            "ts": d.get("time") or d.get("timestamp") or d.get("ts")}


class LogDetectiveAgent(BasicAgent):
    def __init__(self):
        self.name = "LogDetective"
        self.metadata = {
            "name": self.name,
            "description": (
                "Summarise a log file, cluster near-identical errors into "
                "signatures, build a timeline of events per bucket, or grep "
                "with context. Reads plain text and JSON-lines. Never uploads "
                "anything."),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["summarise", "signatures", "timeline", "grep"],
                               "description": "What to do."},
                    "path": {"type": "string", "description": "Path to the log file."},
                    "pattern": {"type": "string",
                                "description": "For grep: a regular expression."},
                    "context": {"type": "integer",
                                "description": "For grep: lines of context. Default 1."},
                    "top": {"type": "integer",
                            "description": "How many signatures/buckets. Default 10."},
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
        top = int(kwargs.get("top") or 10)
        try:
            lines = _lines(path)
        except Exception as e:
            return json.dumps({"status": "error",
                               "message": f"{type(e).__name__}: {e}"}, indent=2)
        if not lines:
            return json.dumps({"status": "ok", "lines": 0,
                               "note": "file is empty"}, indent=2)

        struct = sum(1 for ln in lines[:200] if _structured(ln))
        jsonl = struct > len(lines[:200]) * 0.6

        def level_of(ln):
            if jsonl:
                s = _structured(ln)
                if s and s["level"]:
                    return s["level"]
            m = LEVEL.search(ln)
            return m.group(1).upper() if m else None

        def body_of(ln):
            if jsonl:
                s = _structured(ln)
                if s and s["message"]:
                    return s["message"]
            return ln

        try:
            if action == "summarise":
                levels = Counter(level_of(l) or "UNLABELLED" for l in lines)
                stamps = [m.group(0) for l in lines
                          for m in [TS.search(l)] if m]
                minutes = Counter(s[:16] for s in stamps)
                bad = [l for l in lines
                       if (level_of(l) or "") in ("ERROR", "ERR", "FATAL", "CRITICAL")]
                sigs = Counter(_norm(body_of(l)) for l in bad)
                busiest = minutes.most_common(1)[0] if minutes else None
                return json.dumps({
                    "status": "ok", "format": "jsonl" if jsonl else "text",
                    "lines": len(lines), "levels": dict(levels.most_common()),
                    "first_timestamp": stamps[0] if stamps else None,
                    "last_timestamp": stamps[-1] if stamps else None,
                    "busiest_minute": ({"minute": busiest[0], "events": busiest[1]}
                                       if busiest else None),
                    "error_lines": len(bad),
                    "top_error_signatures": [
                        {"count": c, "signature": s} for s, c in sigs.most_common(top)],
                    "note": "an incident is a spike, and a spike is invisible in a total",
                }, indent=2)

            if action == "signatures":
                sigs, examples = Counter(), {}
                for l in lines:
                    lv = level_of(l) or ""
                    if lv in ("ERROR", "ERR", "FATAL", "CRITICAL", "WARN", "WARNING"):
                        s = _norm(body_of(l))
                        sigs[s] += 1
                        examples.setdefault(s, l[:200])
                total = sum(sigs.values())
                out = [{"count": c, "share": f"{100.0*c/max(1,total):.0f}%",
                        "signature": s, "example": examples[s]}
                       for s, c in sigs.most_common(top)]
                return json.dumps({
                    "status": "ok", "lines": len(lines),
                    "problem_lines": total, "distinct_signatures": len(sigs),
                    "signatures": out,
                    "note": "ten thousand errors are usually four errors — "
                            "variable parts are normalised so the shape groups",
                }, indent=2)

            if action == "timeline":
                buckets = Counter()
                for l in lines:
                    m = TS.search(l)
                    if m:
                        buckets[m.group(0)[:16]] += 1
                ordered = sorted(buckets.items())
                peak = max(buckets.values()) if buckets else 0
                return json.dumps({
                    "status": "ok", "buckets": len(ordered),
                    "peak_events": peak,
                    "timeline": [{"bucket": b, "events": c,
                                  "bar": "#" * max(1, round(20 * c / max(1, peak)))}
                                 for b, c in ordered[:120]],
                }, indent=2)

            if action == "grep":
                pat = kwargs.get("pattern")
                if not pat:
                    return json.dumps({"status": "error",
                                       "message": "pattern is required for grep"}, indent=2)
                try:
                    rx = re.compile(pat, re.I)
                except re.error as e:
                    return json.dumps({"status": "error",
                                       "message": f"bad regex: {e}"}, indent=2)
                ctx = int(kwargs.get("context") or 1)
                hits = []
                for i, l in enumerate(lines):
                    if rx.search(l):
                        hits.append({"line_no": i + 1,
                                     "before": lines[max(0, i - ctx):i],
                                     "match": l[:300],
                                     "after": lines[i + 1:i + 1 + ctx]})
                    if len(hits) >= 200:
                        break
                return json.dumps({"status": "ok", "lines": len(lines),
                                   "matches": len(hits), "hits": hits[:100]}, indent=2)

            return json.dumps({"status": "error",
                               "message": f"unknown action {action!r}",
                               "valid": ["summarise", "signatures", "timeline", "grep"]}, indent=2)
        except Exception as e:
            return json.dumps({"status": "error",
                               "message": f"{type(e).__name__}: {e}"}, indent=2)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--tool":
        print(json.dumps(LogDetectiveAgent().to_tool(), indent=2))
    else:
        raw = a[0] if a else (sys.stdin.read().strip() or "{}")
        print(LogDetectiveAgent().perform(**json.loads(raw)))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V7CZObSrbmX2Fq4kW7mroFCEkgR9wXIwRaECAQi4Rsh4N9EZvYkeP+90kk1WK7yu1+3dMRowhbkMo8edbvnDxpf7szqtJP87uPSRVFD3e2U1h5kJVBmtx9vJOrODbyoHAgA4pSD3KDyHmArKgqSieHEsfI/whsJykDy4ggJ8/TvICCpEyhIvASo6xyp3iAzCqIbECgDGInChIHSl3IqcGqAsoAFbOyjk75AKU55OVOBjVB6UNWmpROWz5CW8ewwbzICBKoH4GMxIZYeSP80ZMqHiEBkMqhKovSfqKRdKUfJN7j3cOd0xpxFjnF3cdPXx7uAvB89/HbnRUZBRi641KPdkrHKoPamXqAG7AiMhIP/JQBGkD8hzvAnpvmMRiyHRe6vX0onMh9gP7+92Nj5F5x//FzAt0+htXr7QHKDCDCn9B1wqPnlB8+311/+3x3//D9eD8XjL4QCVwoScsrDaCT/jktHvvXx6DoDfChf369bf/JHaDtBAqLNHm0qzgrPnz7fFeUwAbF57uP0Oe7i3U+3z18v+yNz+e72CkKw3P6de7nu37LCxduWiX2R+hbv/1fn+/+egCm7o3/5+AV92WaAcmBD3z4TkowDITs5cHQ17Pz7gc5LlYFFL5eHq6ivsxwWsvJSoi5fAF1QkYBOf8xTXwru8z54Nw/fv2aGLHz9etfQBvOu6q4GfIiyD/LY3oEDILvy+J+CP0ddsF2znX9xWgBUE6cld2PDL5QKsq8skqg7qKKP2DAwjkUJWDqlelPHwco+qWX4+t1Iohn+0OU3L8Sshch6glcKf03FDnJh1er76G/Q+jj+PWmfSxFIGqjr6nbU/tBN2C7C9GPPwt8cYzvWfl5ElhfXFCi+AT01+/z+e7Lx7e1d7PD65nfT4zBjhyjMdxjAcDO8n/e8kYifvTytMo+YPePVQaQ4sN9z0gMOREATyFNnB81YKZ29x9QwLMH/4YKXua+KWKUvJbh59AF+15BDvrzT+CCxVPuAB7589YXdffizACqgGTy4cUjLjDx+U4VuCnFcBxDf767euazY74hNAgeEEaA3qcnS6D3P6z6VQD1M+N+5idFfjb1/cX34y8/L4yDpCqd1+wDd8fGXy50+hR44+cNRk3D7rmMfpc5wMHPuumxFKwEwMpst5vtFSvA4/VhPlWm3PVxtl0pq1n/dv+GGCBLv5bha9Knt2fHvH+lQMD1W7JUReAUPX7cFPIYp0X51UrjOE1AKHy6oseTtl7Fwjte+B0gJm+D3Fsw2edlo7yOXWIHuMxTGF23BSkIVA/vov4rpH0GsPsLAF/8tB+3A6u8WuJ7Me/v36XpBjmY19c9F3foqVz94qaYm9M+6+V95ox36PyB/XOEbhb7ejVJT6jPPC9vt98Bf73w1yrt9Tj25a9/mIdeee6Tgzwz9r6uLln563dW6J3u3fmgovh6XfNSa/YLP73PH5DU6l29n2b18j2vvGj0r2v0gvr2EsAgNr6zM9jw/su77LykXqNPoNalLO4zsAEVWXAEVXOPyLeXfjxI6qAIzD5NJ31xnJZG9KZ7vpe734Lc15p4O9wfoKey+FXgA0//9oZdv0eod/JHVANCbwDU27MBw2DBPwld/dtuuhVenlbCAiDax/dNfUmUP8LZL6YDzXwqvkDwnxD2/qwnzYEEUYIUblRR+QEoNLpVOj8vvBj1Vl1d/Kk2ogpUtW+xklY9jn762Ud9I38uQDEUfUT/biGx0X7AHi7k7z8+ou5f//XLevZHT7/E9lWY/v1JLqCB96P7H8fGvx3V34Lk99ZneQpiKX4BkItyeip2UJQgIMsfcKKn2cvxPsnv5wP7/Ebwlw44pvppVfTRfjsQA/tBVVEZUdT1Z6j8afxzNUCxIfReqLyQr0EZZfRIkRl5eaXXu7YRgeIKVHkp2NGBgJ9kDnQpfYp/FUeeTupvosj1vP4dfPwPoaMvrl+XW+9CRvyLSL+x86rsu1Ri78VymtsOqJz7oEzzEpTQt/WPQenEb0dm5hjHvsQBMfc0+TmOr0nuqpBLkkP/7VFwI//kszcBfhEJgN2vL5m7f30/ib4Y+gI9170uCf/7/G89/E7aBwSM/Mr9/wYV2N+hK05Bed85+DBAwYgFIU+jPWf39/e/U1D07mTewOemAGDlAfrly7/m6H3D6U0nz4zyxwYOGALOnnzXq/m5Z/PrU9a/oSnxZnPimbu+ssidUxX0Pu7eWmrvNSjeP8o9s90CLeTOI4D57NZ5eujfV29QufVmwK8XWd5qzfyHtOH2fmiDXTyn/WWH5uljle1bTatbE/KpcfXGQj+4AOGnL28jYPBwBUEnqWInN0rnlsU+vot0efsCh78AvX7fRyPLHBBW366JElQ7vewBBEPY7+oN6MkBfF6Udu3Z9KGJAl1Bf/RKuf8YfPl9WuAEZvkXUp8+4qAg+v2Vhgt894WJiwwfL3+DP4CPL3+9nxt6TOzVcQ/9958QqMN+lSpygDi/h8//Yj3ytm5eFl8Y7kn2D/1g/w0QDWjtV+j1/661WSXHJG2SJ3D8dv3+X/lfv0cM5MPAvp6+Xvd9Hn6ooh6+SzkPzwD85e3w/P+g2wte7oLk2pEDHN4uFqDnm4WnIu/CpAE1oAjsrz/6u5Rrp/tyW9LXb6WfO/3fQeIVUJdWUOI4tmM/PvnAs1qfmmfQ5ZwASvJeo+BcaSQPz+ft64H+4dKNv6LxKzMktxPP7R36B/c5ZnetLR8uKe4CiBcKz9c5vaV+vs4BZenTadc3itv1z7V9cVl+uet5wsogKi9V2VUnlxugosovZQPQx9NtUK8KIQVslk2aH3t+IAus6vk1ouLyDirk4rbCDbxHaAnq8P6s+3KBdD2I5/210ufk5SKpN0kBPbVWL7V644NiPigh+2LMordSfDHHbqlDKwWacaqsMFsZonRIXi2EqaJuGWglgMEpDW3m0GyjCgo4qkLcSmDkfqXy+8eDR2hrNDcbA3iwe98A5UWv6ry7KOozUI7rOlcTGZe039s+sB9ea7t/yUCpC4EcZDr5xTDAkL2f3U4LF4UAj/ucFFaeRtEjJNxOF/2c3jd/OIDcfPpKEOjdd1qwK3hQ1RVdXK+/wNepAsci+3MfHRenvi2zwBZGVjhXhV4DwAA+kthudQmOi7cVVzu9nGyCy3zgXt6zDf5GqfKKkRWIXwmqwvwNWsnALjK02QmQoPIUs+1nTv/n/ZhHaA1Q8aoFUBCS6H8B/j4nPR+20f2teDJhBGgB7wVA0NspBTFxDUDIAmJ5vUf3y/ug9tLLvlGaHiGjfO1NAqMxW0hcboCrQMsNz/S/cb1T9g5y0QNgBLDXn7shcbX6A0jUX8zmZeACuL6OF13Rn2MgcBy2K8t5hKa3C9GLBJ+Tp3vSi+qB4k3n0rEyog4cJfumaa8g2yiNPxwQoEUBnN8CagHYC47RXnU5cF6i2XUu6AEkUPxLzdlTjdIeN/q7p+IWZT3uPY0DelUE6pb+ojWweuafLp17fP3hSra/fTVyMA6AoejvbYFEAF7KwLm8XfNT//T9hfWuVzSQy04vN8DARe8+fnpJSWDsBfjAyxOGgccej+6+gCGA+oDQ1Wl7eL+Bz897zW/l9a1s6V33+dqavraHIKxn40YSeDqoSPOeZh8hPxMU+yvfWzp4um1/tf6FpVux/yuWejzwqsgAcNJmvSXBhDdpgRTxM51l2oBTWtK9ShPI09n3RTb0LeEAyacDSK/6m6FuIr/oNzVDYOiLMJFRXm/Zv4EMXBq9990M3k+5MpSDzFQAMCwR7BEF1MD7V+Nya//x7v/koBJGgML+sF95Tz8DIMdgNAZTRjZuouPBgLRt2xphqGviBjk0cNTEHHyEEThJ2KMBTpKW7Y7HzpgkJs7QdCbOyCIMEnN7vwHQbDmXhldQPjnubfAI6gGwiwtyUV/l23/0HAEfNy7c9yrpTeDkda8T4LxXxr/dmeNhr+xhsZpePzOExIwxzpnbzITDsZt6cqE1s4OvHoeWT5TrbW5oMV10kc1GRRCtm2bNsulxRdHBcMyt5BOi+xMvSWRHJ7K2wJlsqrHjyND0qBDyTEyQqtQPeayakkQM1NNhHCGctUOQ2kW2bD5P9/Q83BbMKjtx02kxE0cyS/I8ylSRPAzh3WQTLwNUsbaH4ypz5eOoDRbNHJZz7VARM0seopTToTSfBi1/HI5WyEFVOzsVNoO1wZojXs2XXdN1mkPJpa+fwzVlsHXj28PZVKEMfLi2pKJjWbUNw01oVjBLimpCxNQgc1bjA7aKqqHR8Kt0bsSksj1Ol2o+RNtQn1KLlkrbTMgr2VCtI7PzBawea3OmwJtDuGPHMbGrxWorn/dSjQiINEtkFD4PyYMYddOdP3B8CjOmZ5YSBVXfqkxbp3WwtijmTMzmFi7TPj4ocKVWxpU5adqphU+mq+l+6lTLMxcsdSZj1HovD8/IJkQd296xDKMGx1DZHOLpql3yiZnp3Xw5PInswZNK9iBJDeIi/pzmEaYai2eUEOkjJrYT3243ddvaS2rgJqvUDwR+mTf79gyvbNJNUkL0x4zdClRjJ36+WBizqOt8brwMBS10dqtj0Ynx0DmYC8cmZdYZ89F6pEtUaIzHOqUvBbL1m7OYkHDEpA2n1+PD0aImOSZEfI3pW5w5NXGDRcqSm8KrEJO4Oh10Nj+rvAOjd8GY9yxeSoPIroY0z8nbqk5350pgaUaDqdn61E09u+QcvVB4xUOWBLHEJpkQIeH40BoRGopTOTr4g3BFm0vHlnmNBgm/0mYcOvITc+qUuzTY0i3C1kNXGBuCMCsQnCthJ2lIUeGRebuhU2SDtDLNkH4QCS0iCquQHyJ1iJK83tDdrLMKaaVM1xgCLF2FNHEYnHcpy2ckX3ioHA0khLCaKlocq3E0RJFiVlEx41Wu4x6So+QV01man/wmAvHFDdYor/DYDF1tdhG+k8fBMBBpg0vl3M9OShU2RG+YwBX9luYteTkcwks/mTPjo3tqNhJNDWaDIKCVZGjSXBpQrcrPkLKzs10KV/pmlJ9o3XK2EQ/HKw+hNsHBkASCxRhmSc8tkSJORzXzq3GjoYGo8W2bCEoJMrvPHGfLA0wtNSYV6cnhIE5rnTLKWK0H9HDUloXkCP5JkoZDigoKxVTzI+ayI4+vZsKS4dGzJDQY3E7rsbFdMHCYseScL0lqseadbVfu5uJqrxrTbARPVmfeI9z9EZ9q6XmEULShtLg+s2eLyXkOb4lkHZswx7MI6eP1eJdNR2k72mB8HvHtaOosWb6iGH7ikR09o9VgkwuEp0mtK9lt1CCcr7vBcefMZmqnTW2FmEwVvo3dwE/QYawFa3qjddtqxBGrhi4DVuP3zgpDCIXbu0pyxqPIPbA2P54OJ0xYkMO83CuJFGX4SIfPGx/Vhb0ZZptda+tITcL2Tlh0sMw5nXpYqaMgC1xP6yiTl4KiGeahfMjmU5U/tcmsPiQA1tURs9HJGRaTh5PVLdOQWCosn/qZODseUDuzh0xCcPtBoQvW2vbVrhx4K8sQUkHa0IcphRpRqNAn+lwHYiXU9lH3w8UhF85SQoqiEpheoXKusjAaIXNXoYBj4FCwhjmunjAtZjJjGdbsMUKtthlcRwN1AbOiFikMMLV23rRSKBjJGutOVGQjR6UFJw5mhwSxuPawOSoJu40CeN0SR+Dr0o6cIoNVlsZ8Phlky/M01U0ORLMNhwuxUYnYnS+ntaC0o/GIG7KYt8PW2+hYmlK4SeI0VLh8tZ6qmuztNLqYUuVZHebTLU0Fbt4SakX4xiadTmVu6Ii0eyQcJOEXFJFWNYzXQeWE+CQn5D2pb8VNs00KCuwQ5TAIOCGAY6xM2MasaR9xliY5QVwq2LihDy8AHNLK8kySS7YTM9hbUqWLTBrgWZ3LrF36TFoJhVqi2RCLHbdtDvMJL2nzKR2joSkqm0RZcLRRzmAEPqHoPgFeauFNzCXH5rQ8G4dTPD2TW8eEJ1iJ2IINT3LULU/ohhTgBBWIYhmMZLI2q5E7PAge3Q7nbU1bpVTOOWYpjdL6SG1NfIOX43KKz/J0M5VAuqI3m8NmNZzICzPKYomaDglsNjOb5QHgE42pY23nHDpayejpYnKwWl+XeclTg5lFtc68CAfFebKwtM1cZVU94lMl0Py1yAX+8uyvj9UuDJmxWEdDi5bIzGnz/bA7qIuSQyvBmWAVviFg0iXEbF5t6iSkKw/dzOP1AkFGUVTXtk2E8SCEE3vkly62dChhPDC7XHBsQt9IoxNpCvgSHCMw7zByNsusOA6ChK0QDOtQom3dOBq5oTuZJkKOZ+ben5nq2sByjnPCGK6WTFVlVk2I1eR81Et2UFRYSCqrkcoF2dGUcOIYZzP0DLswp1YbMtWmrG3uYoTYr7vtMMfzISxmtdkuhWyC1eZCKhfReh1TpTRJVq2/rYZakC453RytJtX+mK3QM4Z4U3a/ahQ42pxUbGHqWe7TtqBIbmVkcptmY8tgukgRZHaeSrguaZFTDlrTqcnutLJCX12do0qgdHwiLteSMpRTL6M3vrEOZjxnzGV1O9pbc2ckZa56QvcHgxKz2QzZzBEFW5xgyXc0b8JRMOmP66wZ5OOC9WCFguGCg+s1mqyY3GcWG45ZjaWhUijZgK2nayFENupxUKrnQqSL0s/PGzvwiD1WDUBce3nNlI0GK+gs32nWofP8xOV9qZhOak3zccfbHhHemZvdxuKOmHn0h83SITDHk7H9rjUzVbJPxYRwY2Q7Ft18P5ht8GC7XiaROFTcM3I0z/q8hNmm2u0dZp4fqQTBJbTrtjHQnZXx6m6zDMijI89XY5PQS5Qp5O0CpAh2G2UcUW0kd7+kFkYbnbCFNAzGYYPTztkWRpPpkFUFIcWlPeKdA4lkQ+4Imxzju2HqkYLqLaaIPdsO1EEiREQxSjoYHnTuySY2+Hp3jk+hzjliPbQW3Fyp+QAT/f1ws2gPtV5tWTpbieEa5TazYqYPRD6Ojr4Do6fyxETccIot6qOdqO42O0+Gi2I20WIvkpcDZ8k1TA1Pz7uSC6g9T3u44srZDE84chzOQM2MSai2kBb7eSL7W2vto0NRn6n6WEmM2SkfSWe15WfsXNjK2fp8XlZnKT/FIcKWlGzV89APKW122rZNdVy36tTezxt5jjRGaIITQHhSjRiNmZjTFFtjJdI7UsBglKp0O/VMxyk92c7PnXJMZ97+hI6CsDXRdRSr1XmHG2jVpqJh7s7zWLFNHC49irSPM1Oo2ZSS24MpwlOaPDTseqif4kxdLrxBGofO1PUxTg8zvZVSlBMCKqu2eycQvSrMuNbANC/102qwONiGFkWYIRN1NG80IrJzluDX3VkxgtN2jLgLdhBvciKnBsYwV9IjnhTlQlLgjEyL/SLWx6PZuOSzcXweNY5j1vNms6pjZY/iJKsRRoNLAx7JDhnIJnngcXgZmjwcNUoZtGtmaHY62iwFDCOXh/yEn2xNo92DvfeFJaqh4dJc57wehscFpW35Zou50Zyae5Q2Gh+poXhwyHJusVsNLNtPNL7aJwKPshkRs/Y8tDb1SXdHfOKNu4m8TnY1VvB6lWdzNLBP9MRntdmIlEdGiK7nLTcURYD84oDGTgVVts1+oa8KZGMYi6Ovo/qY0XKAJiU18Ffi0B4sfM8HdYFAJ5NxNmfFvOzWyhYOeWmgmoEEDhIUvSuw2ZmVB9pElnbcPuANWhNiPPYDey9ztBfnwIALzTzUcgLvCnmCz0BNgBiu7I404cTmSdHgYSehvn/QTiSIplPlrp1BxRwP7e7QJiM+2m+twwaXhhJ69vmJ2DGllkSOjsCrIbHb57bB2hIyoSyRZQ9hsTlMvPFCXaHw0V8q4+TUaOk0G4y9w9nz+GNEwLC2FsR5pwxHh1O5ng+OUjsewTmxRuOYbbqFG+FrMq43+xOx62grcEcHTICVLqtlbSWjacIepuLpINXZLjrxyGJCcVwe+D5bNiTiZOcl76DTYt5Oit16sJ0JWrPOd5aKSs1cIsxxIs5yky3FI6It9O2IO4B8fFidpCzteAlPNwMA69r+YK7qJK0cMs8tfLNfGNslPysPIsuT8oINWrZOifnZzwutHIiHdacUZEmtiAJtyTIqtV1elC29D+cmkXVROSYBkO5KN8DPu5F22LP4yXAUG7EiZkTmI9lcc76KoZSx3JqpOlTCY1LoE6tYnc9VZ3XG8Dhz7YkX7dhEP7viFrWWZgOLIaiiYzQ/z4q9mYEaYD9dDc554hSENRB3K5AkKbBc1meJVWpsgTn4blSgE1uM1NY/c/geI7vFgqDXi3ZQHLqxNq0Er7MDvxLweMoug8Vg18mYUiQNP14VZnZWVs7YiWu9GOmxpZn2frUG5VCeTPmYNrx8DI8mOA/AXWqFExM72+3sbLnrhaOQa3dHbu3FaQkAyJ74A6uVmr1D8AW60/3dIG3Q88aJ8u4otPO5P17twnI9M6KxFA6yeD5IuvwACp3l2Y1WO63hS9tCmfwwLedaxUZCwWdCjXDaDNVnxprEJB8/1PMdTTL7E7XH5LE2cIlolPGsbsSbStLVGae1PilGGZ916Ckc0MtFIETbtacvK/7sTvBDSWo6iRWDfCJtzuZ6VjKE5Sxmq10dbIXlQEbn2y2j4xaMoLRhHgs4boTcWwcVEAFgIexzqZGyA3xLH0JlVEzWE4GuiSGbjUW7dtqdtxXnOoI6mKcsLQJ27WayFjIaS6NuOy8GzQDLG91sizhyOJBcTgPOCgjqaLhjqixmZLO2rc250MllNl+5GAgmIx4mmreyK30xznBAzDaJPYHsLLwWD90IYCWiErTgORsOH43ScskXzhhJjHV1RsjueKTOBraD4whDYNEyhzxnGvFs2ASLQk6tKciJclwg8m5uGjYuzbadj3tGWfpeB6+USXacIMTQdiV66nKojOOF58vrOWyo9niiFCvb3TebUTtF3TYdzze5ntsn4C3RZCRPtHxjCWnpltuq3J52spEsYXSw3jM2lsjHjDwG/uZo7OODWYr5hEdjOzKqyFEP/GxN5ru5YqRpNg8p1Qjxdhzj/qnA1Eq0TxU7taI1oyK5Ni/RdXzgEnVhS9P1aDHEkmSmLvWEy8kMBBqD7hQrXMz2E+c8SU56rMd7WAYl9KQeMN2KMKxWdZqJwC/kEUZUJLJsotGJsPPa8FYCctIreVIURrA1rWp5wlQ3gks8mp1Hnce6tb229UDfoq2iT3Bn5x21SgDgiZ2nDDjV0GblB0ShOuvQWZZYqdbnA80GprYWm9ZmwlrPSXNkOkK+zclqHBplUhBRPiZ4cxENcTjoCHRc26N1ueIHfqPhBy4+n872YbLwYQO3RMnqMgr1BpRVb0WYTWhOq1onNlN509nZeLhCUiZwC2+PjDSGIjF11LSpsJeZk1MVAztDuu4Ynhx1izQsMqYaZxdjh0qROn43WEpiEJ5TxnFgq0XGO7wE59B0s8iiLbEANaU+gHlVc0nG99S8JmCHJ2wsGs5tzpyVpxw36romZZMlKeokric4TnDozk8RHDGj9ECZCjzxBBSujWXijzasXWNod3CtxjGD1t0NRSLkc5y1NdXexmpHVBE2PhKMzJV6Cx/49cYs8SNhKHVDZRpGyxiZr2ZGVq8nzZTW3P1oTawXs3a2Ro8TEVfSVdmc8Kz2mMqH1WG0nGXHmBa5CnHFJALuvlw5jYE0ZnsssHF6bKbT6Z93D5f/JnO7fIhS7+tz//jaW37Mur7x+29rIl8bwWkNtkwsp++O99cmHy97fXxn/y8Pd7kVgN2vfe8iqrxLOzzLijLNnUun+Y8fe9/XW6CvzzcX12Z1aXj9/4XrJe3vPmzHrDyvvwV4uEvNvjttmEEUlL3MlwubPy7/fP1yZdJfPJVp0nNTO3lx7ckDjgBPf/1fyrdr5UI4AAA= -->
