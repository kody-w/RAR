---
name: "rar-rapter-hive-shape"
description: "Look at every cubby in a hive at once and report its SHAPE \u2014 divergence (who disagrees about what the world is), silence (who did not answer, always named), mass (where the population actually lives), and spread (how unlike each other the members are). Private by construction: publishes nothing, writes no frame, and leaves the picture on the operator's machine."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapter/hive_shape_agent", "rar_sha256": "a1c3e6b99c86bf1a8622779c5900fd17ef4c9b1a9feb93affb436e32fdaa4836", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "RapterBox", "tags": ["hive", "fleet", "shape", "divergence", "drift", "census", "observability", "private"]}
---

hive_shape_agent.py — see the SHAPE of a fleet, every member at once, privately.

WHY SHAPE AND NOT A DASHBOARD. Counting machines is easy and nearly useless. What you need to
know is the SHAPE: where the mass sits, who has drifted away from everyone else, who has gone
quiet, and whether the thing is one mind or several pretending. A number that says "3 healthy"
hides the failure that actually hurts — a member operating confidently on a different reality
while every individual health check reads green.

Four things, in the order they bite:

    DIVERGENCE  who disagrees with the rest about what the world is — a different protocol
                revision, a different anchor, different canon. One member on a stale
                specification is not a rounding error; it will act confidently on it.
    SILENCE     who did not answer. Named, always, as a row of its own. A fleet of five where
                two are unreachable is NOT a fleet of three — it is a fleet of five with a
                hole in it, and any summary that quietly reports three is lying.
    MASS        where the population actually lives. Averages hide this; one machine holding
                80% of everything is a single point of failure wearing a healthy number.
    SPREAD      how unlike each other the members are. A fleet whose members are each
                slightly different in different ways is drifting apart, even when every
                individual reading looks fine.

STATIC FIRST, MODEL NEVER. It reads each member's static census — plain bytes, no model call,
no authentication dance, and no dependence on any particular transport being open. Asking a
language model to restate facts already on disk is slow, non-deterministic and unverifiable.

PRIVATE BY CONSTRUCTION. This agent PUBLISHES NOTHING. It reads, it composes, it hands the
shape to whoever asked, and it writes no frame, no file, and makes no remote call carrying
what it saw. The capability is generic and safe to hand anyone; the picture belongs to the
operator and stays on the operator's machine.

TEMPLATE. The member list, what is asked of each, and what counts as divergence are inputs,
not constants. Point it at any set of machines. Nothing here knows anything about a
particular fleet.

HONESTY. Unreachable is not absent. Unparseable is not empty. Busy is not dead — a slow
thinker and a refused connection are different facts, and collapsing them loses the only
distinction that tells you whether to go fix something or wait. None of these is ever folded
into a healthy count: unknown must never read as healthy.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "cubbies": {
      "description": "Hosts or IPs to look at. Omit to use the HIVE_PEERS setting, or this machine alone. This agent never scans a network it was not pointed at.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "raw": {
      "description": "Return the composed shape as JSON instead of prose.",
      "type": "boolean"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `hive_shape_agent.py` and embedded as the fenced Python below (sha256 a1c3e6b99c86bf1a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `hive_shape_agent.py` first:

```bash
python3 hive_shape_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 hive_shape_agent.py   # or on stdin
python3 hive_shape_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapter/hive_shape_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/hive_shape_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapter/hive_shape_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""hive_shape_agent.py — see the SHAPE of a fleet, every member at once, privately.

WHY SHAPE AND NOT A DASHBOARD. Counting machines is easy and nearly useless. What you need to
know is the SHAPE: where the mass sits, who has drifted away from everyone else, who has gone
quiet, and whether the thing is one mind or several pretending. A number that says "3 healthy"
hides the failure that actually hurts — a member operating confidently on a different reality
while every individual health check reads green.

Four things, in the order they bite:

    DIVERGENCE  who disagrees with the rest about what the world is — a different protocol
                revision, a different anchor, different canon. One member on a stale
                specification is not a rounding error; it will act confidently on it.
    SILENCE     who did not answer. Named, always, as a row of its own. A fleet of five where
                two are unreachable is NOT a fleet of three — it is a fleet of five with a
                hole in it, and any summary that quietly reports three is lying.
    MASS        where the population actually lives. Averages hide this; one machine holding
                80% of everything is a single point of failure wearing a healthy number.
    SPREAD      how unlike each other the members are. A fleet whose members are each
                slightly different in different ways is drifting apart, even when every
                individual reading looks fine.

STATIC FIRST, MODEL NEVER. It reads each member's static census — plain bytes, no model call,
no authentication dance, and no dependence on any particular transport being open. Asking a
language model to restate facts already on disk is slow, non-deterministic and unverifiable.

PRIVATE BY CONSTRUCTION. This agent PUBLISHES NOTHING. It reads, it composes, it hands the
shape to whoever asked, and it writes no frame, no file, and makes no remote call carrying
what it saw. The capability is generic and safe to hand anyone; the picture belongs to the
operator and stays on the operator's machine.

TEMPLATE. The member list, what is asked of each, and what counts as divergence are inputs,
not constants. Point it at any set of machines. Nothing here knows anything about a
particular fleet.

HONESTY. Unreachable is not absent. Unparseable is not empty. Busy is not dead — a slow
thinker and a refused connection are different facts, and collapsing them loses the only
distinction that tells you whether to go fix something or wait. None of these is ever folded
into a healthy count: unknown must never read as healthy.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapter/hive_shape_agent",
    "version": "1.0.0",
    "display_name": "Hive Shape",
    "description": (
        "Look at every cubby in a hive at once and report its SHAPE — divergence (who "
        "disagrees about what the world is), silence (who did not answer, always named), "
        "mass (where the population actually lives), and spread (how unlike each other "
        "the members are). Private by construction: publishes nothing, writes no frame, "
        "and leaves the picture on the operator's machine."),
    "author": "RapterBox",
    "tags": ["hive", "fleet", "shape", "divergence", "drift", "census", "observability",
             "private"],
    "category": "core",
    "quality_tier": "verified",
    "requires_env": [],
    "dependencies": ["@rapter/basic_agent"],
}

import concurrent.futures as _cf
import json
import os
import socket
import subprocess
import urllib.error
import urllib.request

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


DEFAULT_PORTS = (7071, 7081, 7082, 7077)
# An LLM-backed /chat turn can take far longer than a socket handshake. The first cut used
# one 20s budget for both and reported three LIVE peers as UNREACHABLE — a false negative,
# which is the unknown-vs-unhealthy confusion running in the other direction and just as
# dishonest. So liveness and thinking get separate budgets, and BUSY is its own state.
PROBE_S = int(os.getenv("HIVE_PROBE_TIMEOUT", "6"))     # is anyone home
THINK_S = int(os.getenv("HIVE_TIMEOUT", "120"))         # is anyone answering


def _ask(host, port, prompt, timeout=None):
    """One cubby, one question. Any failure is a NAMED state, never an empty answer."""
    url = f"http://{host}:{port}/chat"
    body = json.dumps({"user_input": prompt}).encode()
    req = urllib.request.Request(url, data=body,
                                 headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout or THINK_S) as r:
            raw = r.read().decode(errors="ignore")
    except Exception as e:
        # A refused connection and a slow thinker are DIFFERENT facts. Collapsing them
        # loses the only distinction that tells you whether to go fix a box or wait.
        name = type(e).__name__
        blob = f"{name}: {e}".lower()
        if "timed out" in blob or "timeout" in name.lower():
            return {"state": "BUSY", "why": "answered the socket but not in time"}
        return {"state": "UNREACHABLE", "why": name}
    try:
        d = json.loads(raw)
    except Exception:
        return {"state": "UNREADABLE", "why": "response was not JSON"}
    return {"state": "OK", "response": str(d.get("response", ""))[:2000]}


def _discover(hosts=None):
    """Which cubbies to look at. Explicit list wins; otherwise just this machine —
    this agent never scans a network it was not pointed at."""
    if hosts:
        return [h.strip() for h in hosts if str(h).strip()]
    env = os.getenv("HIVE_PEERS")
    if env:
        return [h.strip() for h in env.split(",") if h.strip()]
    return ["127.0.0.1"]


def _probe(host):
    """Find the port a cubby actually answers on. The estate has been bitten by assuming
    a port: a watcher reported 'brainstem unreachable' for four days while the brainstem
    was alive on a different port the whole time."""
    best = {"state": "UNREACHABLE", "why": f"no listener on {DEFAULT_PORTS}"}
    for port in DEFAULT_PORTS:
        # A cheap HTTP touch settles "is anyone home" without spending an LLM turn.
        # ANY status back — even 400 or 404 — proves a server is listening there.
        try:
            req = urllib.request.Request(f"http://{host}:{port}/health")
            with urllib.request.urlopen(req, timeout=PROBE_S) as r:
                if r.status:
                    return port, {"state": "OK"}
        except urllib.error.HTTPError:
            return port, {"state": "OK"}          # it answered; it is home
        except Exception as e:
            if "timed out" in str(e).lower():
                best = {"state": "BUSY", "why": f"port {port} accepted but did not reply"}
            continue
    return None, best


CENSUS_ASK = (
    "Answer as compact JSON only, no prose, no code fence. Keys exactly: "
    '{"rev": <the rapp/1 revision you operate under or "unknown">, '
    '"anchor": <first 12 chars of the spec hash you have, or "unknown">, '
    '"residents": <integer count of AI units you host, 0 if unknown>, '
    '"posture": <your current posture/profile name, or "unknown">, '
    '"trust": <your canon trust state, or "unknown">}'
)


def _parse(resp):
    """Pull the JSON a cubby was asked for. A cubby that answered prose is UNREADABLE —
    we do not guess at what it meant."""
    t = resp.strip()
    if "```" in t:
        t = t.split("```")[1] if len(t.split("```")) > 1 else t
        t = t.lstrip("json").strip()
    i, j = t.find("{"), t.rfind("}")
    if i == -1 or j == -1:
        return None
    try:
        return json.loads(t[i:j + 1])
    except Exception:
        return None



CENSUS_FILE = os.getenv("HIVE_CENSUS_PATH", "~/.rapp-census.json")


def _static_census(host):
    """Read a peer's census as STATIC DATA — no model, no HTTP, no auth dance.

    has so there is no need for an llm call to even serve it each way (dynamic data
    sloshing)". Yes. Every field is already a fact on that box's disk. Spending a language
    model turn to reformat it was the whole reason the first survey was slow, flaky, and
    unverifiable — and why three live peers were reported unreachable.

    This also sidesteps a real blocker found the same day: brainstems refuse LAN HTTP with
    "Invalid Host header. Use localhost, a loopback address, or an explicitly configured
    LAN host." Static bytes do not care what transport carried them, so the census travels
    over whatever already works.
    """
    if host in ("127.0.0.1", "localhost", socket.gethostname()):
        try:
            with open(os.path.expanduser(CENSUS_FILE)) as f:
                return {"state": "OK", "via": "local", **json.load(f)}
        except FileNotFoundError:
            return {"state": "NO-CENSUS", "why": "box has not emitted one yet"}
        except Exception as e:
            return {"state": "UNREADABLE", "why": type(e).__name__}
    try:
        r = subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=8",
                            host, f"cat {CENSUS_FILE}"],
                           capture_output=True, text=True, timeout=30)
    except Exception as e:
        return {"state": "UNREACHABLE", "why": type(e).__name__}
    if r.returncode != 0:
        err = (r.stderr or "").strip().lower()
        if "no such file" in err:
            return {"state": "NO-CENSUS", "why": "box has not emitted one yet"}
        return {"state": "UNREACHABLE", "why": (r.stderr or "ssh failed").strip()[:60]}
    try:
        return {"state": "OK", "via": "ssh", **json.loads(r.stdout)}
    except Exception:
        return {"state": "UNREADABLE", "why": "census was not valid JSON"}


def survey(hosts=None):
    cubbies = _discover(hosts)
    out = {}

    def one(h):
        # STATIC FIRST. A model turn is the fallback, not the path.
        stat = _static_census(h)
        if stat["state"] == "OK":
            return h, stat
        port, alive = _probe(h)
        if port is None:
            return h, {"state": alive["state"], "why": alive["why"]}
        r = _ask(h, port, CENSUS_ASK)
        if r["state"] != "OK":
            return h, {"state": r["state"], "why": r.get("why", ""), "port": port}
        parsed = _parse(r["response"])
        if parsed is None:
            return h, {"state": "UNREADABLE", "port": port,
                       "why": "answered, but not in the shape asked for"}
        return h, {"state": "OK", "port": port, **parsed}

    with _cf.ThreadPoolExecutor(max_workers=8) as ex:
        for h, rec in ex.map(one, cubbies):
            out[h] = rec
    return out


def shape(survey_result):
    """Compose the four things that actually matter."""
    ok = {h: r for h, r in survey_result.items() if r.get("state") == "OK"}
    missing = {h: r for h, r in survey_result.items() if r.get("state") != "OK"}

    def spread_of(field):
        vals = {}
        for h, r in ok.items():
            vals.setdefault(str(r.get(field, "unknown")), []).append(h)
        return vals

    revs, anchors = spread_of("rev"), spread_of("anchor")
    residents = {h: int(r.get("residents") or 0) for h, r in ok.items()}
    total = sum(residents.values())

    # DIVERGENCE: the majority reading is the hive's reality; anyone else is diverged.
    def odd_ones(vals):
        if len(vals) <= 1:
            return []
        big = max(vals.values(), key=len)
        return [(v, hs) for v, hs in vals.items() if hs is not big]

    return {
        "cubbies": len(survey_result),
        "answered": len(ok),
        "divergence": {"revision": odd_ones(revs), "anchor": odd_ones(anchors)},
        "silence": [{"cubby": h, "state": r.get("state"), "why": r.get("why", "")}
                    for h, r in missing.items()],
        "busy": [h for h, r in missing.items() if r.get("state") == "BUSY"],
        "mass": {"total_residents": total,
                 "by_cubby": dict(sorted(residents.items(), key=lambda kv: -kv[1])),
                 "concentration": (f"{max(residents.values()) * 100 // total}% in one cubby"
                                   if total and residents else "unknown")},
        "spread": {"revisions": {k: len(v) for k, v in revs.items()},
                   "postures": {k: len(v) for k, v in spread_of("posture").items()},
                   "trust": {k: len(v) for k, v in spread_of("trust").items()}},
    }


def render(sh):
    L = [f"HIVE SHAPE — {sh['answered']} of {sh['cubbies']} cubbies answered"]
    d = sh["divergence"]
    if d["revision"] or d["anchor"]:
        L.append("\nDIVERGENCE — members operating on a different reality:")
        for field in ("revision", "anchor"):
            for val, hosts in d[field]:
                L.append(f"  {field}={val}: {', '.join(hosts)}")
    else:
        L.append("\nDIVERGENCE: none — every answering cubby agrees on revision and anchor")
    if sh["silence"]:
        # Named individually and never netted out of the totals above.
        L.append("\nSILENCE — a hole in the hive, not a smaller hive:")
        for s in sh["silence"]:
            L.append(f"  {s['cubby']}: {s['state']} ({s['why']})")
    else:
        L.append("\nSILENCE: none")
    m = sh["mass"]
    L.append(f"\nMASS — {m['total_residents']} residents, {m['concentration']}")
    for h, n in list(m["by_cubby"].items())[:8]:
        L.append(f"  {h}: {n}")
    sp = sh["spread"]
    L.append("\nSPREAD — how unlike each other the members are:")
    for k, v in sp.items():
        L.append(f"  {k}: " + ", ".join(f"{val}×{n}" for val, n in v.items()))
    L.append("\n(private: nothing here was published, written to a frame, or sent anywhere)")
    return "\n".join(L)


class HiveShapeAgent(BasicAgent):
    def __init__(self):
        self.name = "hive_shape"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "cubbies": {
                        "type": "array", "items": {"type": "string"},
                        "description": ("Hosts or IPs to look at. Omit to use the "
                                        "HIVE_PEERS setting, or this machine alone. This "
                                        "agent never scans a network it was not pointed at."),
                    },
                    "raw": {
                        "type": "boolean",
                        "description": "Return the composed shape as JSON instead of prose.",
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        s = survey(kwargs.get("cubbies"))
        sh = shape(s)
        return json.dumps(sh, indent=2) if kwargs.get("raw") else render(sh)


if __name__ == "__main__":
    print(HiveShapeAgent().perform())
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
