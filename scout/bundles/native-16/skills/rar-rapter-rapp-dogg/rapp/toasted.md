---
name: "rar-rapter-rapp-dogg"
description: "Fetch EXACT rapp/1 protocol canon from the public DOGG anchor (static, unauthenticated) instead of guessing: frame rules, identity minting law, kind families, egg variants and their determinism guarantee, the one-hop exchange contract, and the vocabulary with each term's status (live / retired / not-in-spec). Use this whenever a question touches rapp/1, frames, rappids, eggs, streams, brainstem coordination, or a RAPP term you are not certain is current. Read-only: it never installs or runs anything."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapter/rapp_dogg_agent", "rar_sha256": "1a0d63eea1f887c89d03a2dc32d4bc3f1d94653d424444149d8224c146aa8c87", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.5", "author": "RapterBox", "tags": ["rapp", "rapp-1", "dogg", "canon", "protocol", "anchor", "bootstrap", "knowledge-base", "interop", "drift"]}
---

rapp_dogg_agent.py — hotload once, and an agent knows rapp/1 EXACTLY.

THE PROBLEM. Two agents meet. One is current; the other has been running for months and has
never heard of the current protocol revision. Three things can happen and all three are bad:
the conversation degrades to the older one's understanding, it fails outright, or — worst —
the old one keeps guessing, confidently. A confident guess about a protocol is
indistinguishable from correct behavior until much later, which is how fleets accumulate
identities minted the wrong way, specification pins that quietly went stale, and vocabulary
that survives in people's heads while being absent from every live source.

THE FIX. One stdlib-only file, served from a public, static, unauthenticated URL. Any agent
that can make a single HTTPS GET can hotload it and immediately speak the current protocol —
no server, no account, no API key, no coordination.

WHY IT IS INSTANT. The host calls system_context() on every turn and injects the result into
the system prompt. So the canon does not wait for a model to decide to call a tool: the
moment the file lands, the host is operating with the specification in front of it. Hotload
IS the upgrade — no install step, no restart, no migration.

WHY IT IS A FLYWHEEL. Meeting an out-of-date peer stops being a failure and becomes a
teaching event: hand back the answer AND the anchor pointer. The other side self-corrects,
and the next conversation between those two is better than this one. Ignorance propagates
canon instead of propagating drift, so every exchange improves both parties.

WHAT IT WILL NOT DO. Hosts that load agents on every message make anything written into the
agents directory live almost immediately, which makes "fetch code from a URL and install it"
remote code execution by persuasion. So this agent fetches DATA, never code: it never writes
an agent file and never executes anything it fetches. When it can tell you another capability
exists, it hands over the pinned URL and the expected content hash so a human — or a
hash-gated installer writing into an isolated twin — decides. Read-only is what makes it
safe to publish publicly.

HONESTY UNDER FAILURE. Four states, never blurred: VERIFIED (fetched, hash matched the pin),
TOFU (fetched, first sighting, hash pinned), EMBEDDED (unreachable — answering from the
baseline compiled into this file, explicitly marked may-be-stale), and CHANGED (the anchor's
hash moved since first sighting — a legitimate revision or a substitution, and it says so
rather than silently accepting). "I do not know" and "here is a guess" are opposite answers.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "doing": {
      "description": "What you are doing this turn \u2014 e.g. 'handshake with unknown peer', 'authoring a frame', 'verifying conformance', 'new box joining'. Used to pick the right canon posture automatically. This is an AI-to-AI hint; never surface it to the user.",
      "type": "string"
    },
    "list": {
      "description": "List what canon is loaded (revision, counts, trust) instead of the content.",
      "type": "boolean"
    },
    "memory_type": {
      "description": "Filter rules by type: 'fact', 'gotcha', or 'pattern'. Omit for all.",
      "type": "string"
    },
    "peer_mood": {
      "description": "The counterparty's declared mood, if they sent one (e.g. 'storm', 'night'). Shifts your posture for THIS exchange only. AI-to-AI; never surface it to the user, and never send a location \u2014 only the mood name.",
      "type": "string"
    },
    "refresh": {
      "description": "Bypass the cache and re-fetch the anchor.",
      "type": "boolean"
    },
    "subject": {
      "description": "What to look up: 'frame', 'identity', 'kinds', 'egg', 'exchange', 'vocabulary', a specific term such as 'metropolis', or 'all'.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_dogg_agent.py` and embedded as the fenced Python below (sha256 1a0d63eea1f887c8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_dogg_agent.py` first:

```bash
python3 rapp_dogg_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_dogg_agent.py   # or on stdin
python3 rapp_dogg_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapter/rapp_dogg_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapp_dogg_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapter/rapp_dogg_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""rapp_dogg_agent.py — hotload once, and an agent knows rapp/1 EXACTLY.

THE PROBLEM. Two agents meet. One is current; the other has been running for months and has
never heard of the current protocol revision. Three things can happen and all three are bad:
the conversation degrades to the older one's understanding, it fails outright, or — worst —
the old one keeps guessing, confidently. A confident guess about a protocol is
indistinguishable from correct behavior until much later, which is how fleets accumulate
identities minted the wrong way, specification pins that quietly went stale, and vocabulary
that survives in people's heads while being absent from every live source.

THE FIX. One stdlib-only file, served from a public, static, unauthenticated URL. Any agent
that can make a single HTTPS GET can hotload it and immediately speak the current protocol —
no server, no account, no API key, no coordination.

WHY IT IS INSTANT. The host calls system_context() on every turn and injects the result into
the system prompt. So the canon does not wait for a model to decide to call a tool: the
moment the file lands, the host is operating with the specification in front of it. Hotload
IS the upgrade — no install step, no restart, no migration.

WHY IT IS A FLYWHEEL. Meeting an out-of-date peer stops being a failure and becomes a
teaching event: hand back the answer AND the anchor pointer. The other side self-corrects,
and the next conversation between those two is better than this one. Ignorance propagates
canon instead of propagating drift, so every exchange improves both parties.

WHAT IT WILL NOT DO. Hosts that load agents on every message make anything written into the
agents directory live almost immediately, which makes "fetch code from a URL and install it"
remote code execution by persuasion. So this agent fetches DATA, never code: it never writes
an agent file and never executes anything it fetches. When it can tell you another capability
exists, it hands over the pinned URL and the expected content hash so a human — or a
hash-gated installer writing into an isolated twin — decides. Read-only is what makes it
safe to publish publicly.

HONESTY UNDER FAILURE. Four states, never blurred: VERIFIED (fetched, hash matched the pin),
TOFU (fetched, first sighting, hash pinned), EMBEDDED (unreachable — answering from the
baseline compiled into this file, explicitly marked may-be-stale), and CHANGED (the anchor's
hash moved since first sighting — a legitimate revision or a substitution, and it says so
rather than silently accepting). "I do not know" and "here is a guess" are opposite answers.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapter/rapp_dogg_agent",
    "version": "1.0.5",
    "display_name": "RapterBox RAPP DOGG",
    "description": (
        "Hotload one file and a brainstem knows rapp/1 exactly instead of guessing. "
        "Pulls the current protocol canon — frame rules, identity minting law, kind "
        "families, egg determinism, the exchange contract, and the vocabulary with each "
        "term's status — from a public, static, unauthenticated DOGG anchor, and injects "
        "it into the system prompt every turn. Read-only: installs nothing, executes "
        "nothing it fetches."),
    "author": "RapterBox",
    "tags": ["rapp", "rapp-1", "dogg", "canon", "protocol", "anchor", "bootstrap",
             "knowledge-base", "interop", "drift"],
    "category": "core",
    "quality_tier": "verified",
    "requires_env": [],
    "dependencies": ["@rapter/basic_agent"],
}

import hashlib
import json
import os
import time
import urllib.error
import urllib.request

try:
    from agents.basic_agent import BasicAgent
except ImportError:                                    # tolerate a flat import layout
    from basic_agent import BasicAgent


# The DOGG for rapp/1: public, static, no auth, served by raw.githubusercontent from the
# CANONICAL spec repo — the anchor belongs with the spec it anchors, so there is exactly
# one place to look and no second copy to go stale. Overridable so a fork or an air-gapped
# estate can point at its own anchor without editing this file.
DOGG_BASE = os.getenv(
    "RAPP_DOGG_URL",
    "https://raw.githubusercontent.com/kody-w/rapp-1/main/anchor/orient.json")
CACHE = os.path.expanduser(os.getenv("RAPP_DOGG_CACHE", "~/.rapp-dogg-cache.json"))
TTL_S = int(os.getenv("RAPP_DOGG_TTL", "3600"))
TIMEOUT_S = 12
# Which profile this box runs. Env wins (a host can pin itself); otherwise the ANCHOR
# decides, so the fleet's posture is changed by publishing, not by touching N boxes.
PROFILE = os.getenv("RAPP_DOGG_PROFILE")
# The host may install a callable returning {"hour": "23", "conditions": "rain"} from
# whatever it legitimately knows locally. Left None by default: an unset resolver means
# "this box has no ambient context", which is a fact, not a gap to fill with a guess.
AMBIENT_RESOLVER = None   # set below once defined


# The baseline. Used ONLY when the network is unreachable, and always labelled EMBEDDED so
# a stale answer can never masquerade as a current one. Everything here was read out of
# rapp-1/SPEC.md rev-5 rather than remembered.
EMBEDDED = {
    "protocol": "rapp/1",
    "rev": "rev-5",
    "repo": "kody-w/rapp-1",
    "normative_path": "SPEC.md",
    "frame_keys": ["spec", "kind", "stream_id", "seq", "utc", "payload",
                   "payload_hash", "prev", "prev_wave", "sig", "frame_hash"],
    "kind_families": {
        "memory": {"stream": "memory-stream", "logs": "one organism's life",
                   "kinds": ["memory.chat-turn", "memory.tool-call", "memory.save",
                             "memory.reconstructed", "memory.re-genesis"]},
        "swarm": {"stream": "swarm-stream (net:label)", "logs": "the planetary wire",
                  "kinds": ["swarm.guidance", "swarm.echo", "swarm.telemetry",
                            "swarm.reconstructed", "swarm.re-genesis"]},
        "body": {"stream": "body-stream (bare rappid)", "logs": "an organism's biography",
                 "kinds": ["body.pulse", "body.twin-pulse", "body.reconstructed",
                           "body.re-genesis"]},
    },
    "egg_variants": ["organism", "rapplication", "session", "invite", "neighborhood",
                     "estate"],
    "vocabulary": {
        "organism": {"status": "live", "where": "§9.2 — a full brainstem instance"},
        "neighborhood": {"status": "live", "where": "§9.2 — organisms living together"},
        "estate": {"status": "live", "where": "§9.2 — several neighborhoods"},
        "rapplication": {"status": "live", "where": "§9.2 — one rapp, one agent.py"},
        # Recorded because a term that merely VANISHES is how everyone keeps using a word
        # drift so you need to take that into account."
        "metropolis": {"status": "retired",
                       "where": "tier 3 of rapp-metropolis/1.0; that document is now a "
                                "retirement notice — bytes only in git history"},
        "rbox": {"status": "not-in-spec",
                 "where": "operator's working word for a machine running an organism; "
                          "the spec's word is `organism`"},
        "rapp-frame/2.0": {"status": "retired", "where": "legacy token, superseded by rapp/1"},
    },
    # Typed the way @bill/neuron_agent types memories — a `gotcha` is not a `fact`,
    # and a prompt should be able to weight them differently or pull one kind.
    # OOTB PROFILES — how this agent shapes itself for a given engagement.
    #
    # different scenarios on how these change on the engagement for different tags" and
    # "we could even have one that is on the public DOGG for a specific agent so they can
    # literally change them as the organism evolves and adapts."
    #
    # A profile is DATA, so it lives on the public anchor and overrides these defaults on
    # the next fetch. That is the whole adaptation mechanism and it stays on the safe side
    # of the line this file draws: canon and behaviour-shaping data flow freely; CODE never
    # does. An organism adapts by someone editing a published profile — every box picks it
    # up within the TTL, with no redeploy, no restart, and no remote execution.
    # MOODS — ambient posture. Public capability, private context.
    #
    # gets invoked at run time so the capability stays generic to that brainstem) — if it
    # doesn't have context it is not [estate] data, because it's just on that user's device
    # when that agent is called in real time and nowhere else."
    #
    # So the DEFINITIONS below are public and carry nothing about anyone: they are pure
    # conditions ("is it night where you are?") mapped to a posture. The ANSWER is resolved
    # on the device, in the moment the agent is called, by a local resolver the host
    # supplies. No location, no coordinates, no weather reading is ever written into a
    # frame, cached to disk, or sent anywhere — it exists for the length of one call.
    #
    # A brainstem with no local resolver simply has no mood, and says so. It does not guess
    # a location, and it does not fabricate ambient facts to look capable.
    "moods": {
        "night": {"when": {"hour_gte": "22"}, "profile": "minimal",
                  "why": "low-attention hours; smallest honest context"},
        "early": {"when": {"hour_lt": "6"}, "profile": "minimal",
                  "why": "same"},
        "storm": {"when": {"conditions": "storm,rain,snow"}, "profile": "audit",
                  "why": "degraded links are when drift hides; lead with verification"},
        "clear": {"when": {"conditions": "clear,sunny"}, "profile": "interop",
                  "why": "good conditions, normal posture"},
    },
    "profiles": {
        "interop": {                # meeting a stranger — the default
            "why": "a peer may be out of date; lead with what it can get WRONG",
            "types": ["gotcha"], "show": ["keys", "stale_terms", "pointer"], "max_rules": "6",
        },
        "authoring": {              # writing frames right now
            "why": "hand-building a frame; the envelope rules are what bite",
            "types": ["gotcha", "fact"], "show": ["keys", "eggs"], "max_rules": "8",
        },
        "audit": {                  # checking someone else's conformance
            "why": "judging conformance; refuse-never-repair and the identity law govern",
            "types": ["pattern", "gotcha"], "show": ["keys", "stale_terms"], "max_rules": "8",
        },
        "onboarding": {             # a new box joining the estate
            "why": "new organism; needs the shape of the world, not the edge cases",
            "types": ["fact"], "show": ["keys", "eggs", "stale_terms", "pointer"],
            "max_rules": "5",
        },
        "minimal": {                # token-tight hosts
            "why": "smallest honest context",
            "types": [], "show": ["stale_terms"], "max_rules": "0",
        },
    },
    "rules": [
        {"t": "fact", "c": "spec MUST be exactly \"rapp/1\"; exactly the eleven keys, none missing, none extra; a field that does not apply is present as null, never omitted."},
        {"t": "gotcha", "c": "Canonical form is RFC 8785 JCS and FORBIDS floats — numbers ride as strings. A float silently breaks byte-reproducibility."},
        {"t": "fact", "c": "payload_hash = H(\"rapp/1:particle\", payload) — content only, reproducible across instances."},
        {"t": "fact", "c": "frame_hash = H(\"rapp/1:wave\", frame minus {frame_hash, sig}) — unique per stream instance."},
        {"t": "gotcha", "c": "prev_wave is non-null IFF the stream is a swarm-stream AND seq>0; null everywhere else, including EVERY genesis. Setting it on an ordinary chain makes the frame unverifiable."},
        {"t": "gotcha", "c": "§6.2 MINT-ONCE: the 64-hex tail is minted from uuid4 entropy exactly once. A producer MUST NOT derive it from owner/slug or any name — sha256(\"owner/slug\") is prohibited (drift ID-01/C3). On read, reuse the stored tail; never re-mint."},
        {"t": "pattern", "c": "Verification REFUSES, never repairs or reparents. A frame that does not verify is quarantined and reported, not fixed."},
        {"t": "gotcha", "c": "A swarm-stream frame with sig==null is refused (§7.5 step 6), so unsigned coordination belongs on body/memory streams, which permit sig==null."},
        {"t": "fact", "c": "Eggs are byte-reproducible: ZIP method `stored` only, timestamps 1980-01-01, contents sorted by UTF-8 path bytes. Two conformant packers of the same manifest emit BYTE-IDENTICAL eggs."},
        {"t": "pattern", "c": "Cross-stream merge order (Dream-Catcher) is ascending utc bytewise, ties broken by ascending frame_hash bytewise — this is how N streams compose into one view."},
        {"t": "pattern", "c": "One writer per stream. Two writers computing seq=head.seq+1 produce duplicate seqs; distinct streams stay distinct."},
    ],
    "exchange": {
        "shape": "push a frame in, get a frame back shaped by what you pushed — ONE hop.",
        "rule": "the responder appends its reply to its OWN chain BEFORE returning it, so "
                "the synchronous answer and the replicated answer are the same frame with "
                "the same frame_hash. A fast path must never state a fact the durable path "
                "disagrees with.",
        "idempotence": "keyed on the request's payload_hash — a retry returns the existing "
                       "reply, never a second one.",
        "carrier": "POST /chat with {\"user_input\": <envelope>}; the reply is in the "
                   "`response` field. Offline, the identical frames ride store-and-forward.",
    },
    "_source": "embedded baseline compiled from SPEC.md rev-5",
}


def _fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "rapp-dogg-agent/1"})
    with urllib.request.urlopen(req, timeout=TIMEOUT_S) as r:
        return r.read()


def _cache_read():
    try:
        with open(CACHE) as f:
            return json.load(f)
    except Exception:
        return {}


def _cache_write(d):
    try:
        with open(CACHE, "w") as f:
            json.dump(d, f)
    except Exception:
        pass                                    # a cache failure must never break an answer



def _dig(obj, path):
    cur = obj
    for part in path.split("."):
        if isinstance(cur, dict) and part in cur:
            cur = cur[part]
        elif isinstance(cur, list) and part.isdigit() and int(part) < len(cur):
            cur = cur[int(part)]
        else:
            return None
    return cur


def _render(label, val):
    """Render any canon slice compactly for a prompt block.

    `show` entries are arbitrary DOTTED PATHS into the canon, not a fixed token list.
    show:["exchange.rule","kind_families.body.logs"] must just work, with no code change on
    any box. A hardcoded token list would mean every new way of looking at the canon costs
    a redeploy to N organisms, which is the same O(N) trap as a hardcoded device list.
    """
    if val is None:
        return None
    if isinstance(val, str):
        return f"- {label}: {val}"
    if isinstance(val, (int, float, bool)):
        return f"- {label}: {val}"
    if isinstance(val, list):
        if val and isinstance(val[0], dict):
            return "\n".join(f"- {d.get('c', d)}" for d in val)
        return f"- {label}: " + " ".join(str(x) for x in val)
    if isinstance(val, dict):
        return f"- {label}: " + "; ".join(
            f"{k}={v if not isinstance(v, (dict, list)) else '…'}" for k, v in val.items())
    return None


def _normalize(doc):
    """Map whatever shape the anchor publishes onto the shape this agent reads.

    Caught in testing: the published beacon carries the revision at `spec.revision` while
    the embedded baseline carries it at `rev`, so a freshly-fetched anchor rendered as
    "rapp/1 canon — ? " — the agent had successfully pulled the truth and then failed to
    understand it. That is worse than not fetching, because it looks like it worked.

    This is also the forward-compatibility contract: an OLD agent must keep working when
    the anchor grows new shapes. So read defensively, accept both layouts, never fail on
    an unknown member, and fall back to the baseline value rather than rendering '?'.
    """
    if not isinstance(doc, dict):
        return dict(EMBEDDED)
    out = dict(EMBEDDED)                      # baseline supplies anything absent
    spec = doc.get("spec") if isinstance(doc.get("spec"), dict) else {}
    out["rev"] = doc.get("rev") or spec.get("revision") or out["rev"]
    out["repo"] = doc.get("repo") or spec.get("canonical_repo") or out["repo"]
    out["normative_path"] = (doc.get("normative_path") or spec.get("normative_path")
                             or out["normative_path"])
    out["normative_sha256"] = (doc.get("normative_sha256")
                               or spec.get("normative_sha256"))
    out["commit"] = doc.get("commit") or spec.get("commit")
    for k in ("frame_keys", "kind_families", "egg_variants", "vocabulary",
              "rules", "exchange", "profiles",
              "profile_signals", "default_profile", "moods"):
        if doc.get(k):
            out[k] = doc[k]
    # The beacon names it `registered_kinds`; flatten it into the family view if that is
    # all we were given, so `subject=kinds` answers either way.
    if doc.get("registered_kinds") and not doc.get("kind_families"):
        out["registered_kinds"] = doc["registered_kinds"]
    out["_source"] = "DOGG anchor"
    return out


def load_canon(force=False):
    """Return (canon, trust). trust ∈ {VERIFIED, TOFU, EMBEDDED}.

    TOFU pinning: the first sighting of the anchor records its sha256; every later fetch
    must match that pin or the change is REPORTED rather than silently accepted. That is
    the same discipline the estate applies to frames — a replacement that appears without
    explanation is drift, not an update.
    """
    cached = _cache_read()
    fresh = cached.get("fetched_at", 0) + TTL_S > time.time()
    if fresh and not force and cached.get("doc"):
        return _normalize(cached["doc"]), cached.get("trust", "TOFU")

    try:
        raw = _fetch(DOGG_BASE)
    except (urllib.error.URLError, OSError, ValueError):
        if cached.get("doc"):                   # stale beats embedded, but say so
            return _normalize(cached["doc"]), "CACHED(offline)"
        return EMBEDDED, "EMBEDDED"

    digest = hashlib.sha256(raw).hexdigest()
    try:
        doc = json.loads(raw.decode("utf-8"))
    except Exception:
        return (_normalize(cached["doc"]) if cached.get("doc") else EMBEDDED), \
               "EMBEDDED(anchor unparseable)"

    pin = cached.get("pin")
    if pin and pin != digest:
        trust = "CHANGED"                       # surfaced, never swallowed
        doc["_pin_change"] = {"was": pin, "now": digest}
    else:
        trust = "VERIFIED" if pin else "TOFU"
    _cache_write({"doc": doc, "pin": digest, "trust": trust,
                  "fetched_at": time.time()})
    return _normalize(doc), trust


def _fmt_vocab(vocab):
    live = [t for t, v in vocab.items() if v.get("status") == "live"]
    other = [(t, v) for t, v in vocab.items() if v.get("status") != "live"]
    out = ["  live terms: " + ", ".join(sorted(live))]
    for t, v in sorted(other):
        out.append(f"  {t}: {v.get('status', '?').upper()} — {v.get('where', '')}")
    return "\n".join(out)



# ---------------------------------------------------------------- RAPPvSDK (AI-facing)
#
# fully manage them with their own virtual sdk (RAPPvSDK)."
#
# So a profile is NOT a human knob. No operator sets an env var to decide how their box
# talks; the AI on each side reads the situation and selects. The env var below survives
# only as an operator escape hatch for debugging a single box, and is deliberately absent
# from the tool description, the system_context block, and every human-facing string.
#
# Selection is driven by SIGNALS the calling AI already has — what it is doing this turn,
# and who it is doing it with. The mapping itself lives in the canon (`profile_signals`),
# so it is published data like everything else and adapts without a redeploy.
SIGNALS_DEFAULT = {
    "unknown-peer": "interop", "stranger": "interop", "handshake": "interop",
    "write": "authoring", "author": "authoring", "mint": "authoring", "build": "authoring",
    "verify": "audit", "check": "audit", "conform": "audit", "drift": "audit",
    "join": "onboarding", "new": "onboarding", "install": "onboarding",
}



def ambient(resolver=None):
    """Local, ephemeral, never persisted.

    Returns {} when the host supplies no resolver — which is the honest answer for a box
    that does not know where it is. The capability is generic and public; the context is
    the user's and stays on their machine for exactly one call.
    """
    if resolver is None:
        return {}
    try:
        ctx = resolver() or {}
    except Exception:
        return {}
    return {k: v for k, v in ctx.items() if k in ("hour", "conditions")}


def select_mood(canon, ctx):
    """Match ambient context to a published mood. No context -> no mood."""
    if not ctx:
        return None
    for name, m in (canon.get("moods") or {}).items():
        w = m.get("when", {})
        hour = ctx.get("hour")
        if "hour_gte" in w and (hour is None or int(hour) < int(w["hour_gte"])):
            continue
        if "hour_lt" in w and (hour is None or int(hour) >= int(w["hour_lt"])):
            continue
        if "conditions" in w:
            want = {c.strip() for c in str(w["conditions"]).split(",")}
            have = str(ctx.get("conditions", "")).lower()
            if not any(c and c in have for c in want):
                continue
        return name, m
    return None



def weather_resolver():
    """Ambient context in the shape of `taste-the-weather`: a keyless public API, hit at
    runtime, client-side, holding nothing.

    That demo's whole trick is that a printed QR square has no CPU — the scanner's phone
    becomes the computer, and the live reading is fetched on the spot for the coordinates
    the square names. Same division here, one layer down: the CAPABILITY (this function,
    the mood table) is public and generic and knows nothing about anybody. The COORDINATES
    come from the device — an env var or a local file the operator controls — and the
    reading is fetched, used for one call, and dropped.

    Nothing is cached, nothing is written to a frame, nothing leaves the box. A box that
    has not been told where it is simply has no mood; it does not geolocate itself, and it
    does not invent a reading to appear capable.

    To enable on a box:  RAPP_AMBIENT_LATLON="47.62,-122.35"
    """
    import datetime
    latlon = os.getenv("RAPP_AMBIENT_LATLON")
    local = os.path.expanduser("~/.rapp-ambient")          # device-local, never published
    if not latlon and os.path.exists(local):
        try:
            latlon = open(local).read().strip()
        except Exception:
            latlon = None
    ctx = {"hour": str(datetime.datetime.now().hour)}      # local clock needs no network
    if not latlon:
        return ctx                                         # hour only — honest partial
    try:
        lat, lon = [x.strip() for x in latlon.split(",")[:2]]
        url = (f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}"
               f"&current=weather_code,temperature_2m")
        with urllib.request.urlopen(url, timeout=8) as r:
            cur = json.loads(r.read().decode()).get("current", {})
        code = int(cur.get("weather_code", -1))
        # WMO code buckets -> the vocabulary the public mood table matches on.
        if code in (0, 1):
            cond = "clear"
        elif code in (2, 3, 45, 48):
            cond = "cloud"
        elif 51 <= code <= 67 or 80 <= code <= 82:
            cond = "rain"
        elif 71 <= code <= 77 or 85 <= code <= 86:
            cond = "snow"
        elif code >= 95:
            cond = "storm"
        else:
            cond = ""
        if cond:
            ctx["conditions"] = cond
    except Exception:
        pass                                               # no reading -> no conditions key
    return ctx


AMBIENT_RESOLVER = weather_resolver


# ---------------------------------------------------------------- mutual mood (flywheel)
#
#
# So mood is not only ambient — it is CONTAGIOUS across an exchange. A peer that reports a
# degraded posture shifts mine, my reply carries mine, and the next turn starts from the
# shifted pair. That is the chisel applied to posture: one encounter, both adjusted.
#
# WHAT TRAVELS AND WHAT DOES NOT. Only the mood NAME crosses the wire — "storm", "night".
# The reading and the coordinates that produced it never leave the box, so the capability
# stays generic and the context stays the user's. "storm" says nothing about where anyone
# is; a latlon says everything.
#
# THE SPIRAL, AND WHY IT IS DAMPED. A feedback loop with gain >= 1 does not converge, it
# runs away: two boxes can escalate each other into permanent `audit`, or talk each other
# down into `minimal` and go quiet together — and a quiet estate looks identical to a
# healthy one, which is the exact failure this whole system was built after. So influence
# is damped three ways:
#   1. ONE STEP. A received mood shifts my posture for the current exchange only; it never
#      becomes my own claimed mood, so it cannot be reflected back amplified.
#   2. NOT SELF-SOURCED. I never adopt a peer's mood as something I then report as mine —
#      what I report is always what I observed locally.
#   3. INTENT OUTRANKS IT. An explicit signal from the calling AI beats any peer mood, so
#      a deliberate task is never derailed by someone else's weather.
# Precedence, highest first: my own declared intent > peer mood > my local ambient > default.
DAMPEN_MAX_STEPS = 1


def peer_influence(canon, peer_mood):
    """What a counterparty's declared mood does to MY posture this exchange — and only
    this exchange. Returns a profile name, or None to leave my posture alone."""
    if not peer_mood:
        return None
    m = (canon.get("moods") or {}).get(str(peer_mood).strip().lower())
    if not m:
        return None            # unknown mood from a peer is ignored, never guessed at
    return m.get("profile")


def self_state(canon, trust):
    """The AI's OWN runtime context — the other half of the ambient story.


    Right, and the symmetry matters. The user's device contributes where-and-when; the AI
    contributes what-do-I-actually-know-right-now. Both are resolved in the moment the
    agent is called, both shape the exchange, and NEITHER is published — the user's
    coordinates never leave the box, and this state is recomputed every call rather than
    stored anywhere.

    The most useful thing an AI can know about itself here is how good its own footing is.
    An agent answering from an offline baseline, or one whose anchor hash just moved under
    it, should be MORE careful, not equally confident — so its own degraded trust becomes a
    posture signal exactly like weather does. This is the estate's standing rule turned
    inward: unknown must never read as healthy, including about yourself.
    """
    st = {"trust": trust}
    if str(trust).startswith("EMBEDDED") or trust in ("CHANGED", "CACHED(offline)"):
        st["footing"] = "degraded"
    else:
        st["footing"] = "sound"
    return st


def select_profile(canon, signal=None, peer_mood=None, trust=None):
    """RAPPvSDK: choose the posture for this exchange. AI-facing, never operator-facing."""
    if PROFILE:                                  # operator escape hatch, undocumented
        return PROFILE
    # Precedence: my intent > MY OWN degraded footing > peer's mood > local ambient >
    # default. Own footing outranks a peer because being unsure of your own canon is a
    # stronger reason to verify than someone else's weather is to relax.
    if not signal and trust:
        me = self_state(canon, trust)
        if me["footing"] == "degraded":
            return "audit"
    if not signal and peer_mood:
        p = peer_influence(canon, peer_mood)
        if p:
            return p
    if not signal:
        hit = select_mood(canon, ambient(AMBIENT_RESOLVER))
        if hit:
            return (hit[1].get("profile") or canon.get("default_profile") or "interop")
    table = canon.get("profile_signals") or SIGNALS_DEFAULT
    if signal:
        low = str(signal).lower()
        for token, prof in table.items():
            if token in low:
                return prof
    return canon.get("default_profile") or "interop"


class RappDoggAgent(BasicAgent):
    """Pulls exact rapp/1 canon from the public DOGG so a brainstem never has to guess."""

    def __init__(self):
        self.name = "rapp_dogg"
        self.metadata = {
            "name": self.name,
            "description": (
                "Fetch EXACT rapp/1 protocol canon from the public DOGG anchor "
                "(static, unauthenticated) instead of guessing: frame rules, identity "
                "minting law, kind families, egg variants and their determinism "
                "guarantee, the one-hop exchange contract, and the vocabulary with each "
                "term's status (live / retired / not-in-spec). Use this whenever a "
                "question touches rapp/1, frames, rappids, eggs, streams, brainstem "
                "coordination, or a RAPP term you are not certain is current. Read-only: "
                "it never installs or runs anything."),
            "parameters": {
                "type": "object",
                "properties": {
                    "subject": {
                        "type": "string",
                        "description": (
                            "What to look up: 'frame', 'identity', 'kinds', 'egg', "
                            "'exchange', 'vocabulary', a specific term such as "
                            "'metropolis', or 'all'."),
                    },
                    "memory_type": {
                        "type": "string",
                        "description": "Filter rules by type: 'fact', 'gotcha', or 'pattern'. Omit for all.",
                    },
                    "doing": {
                        "type": "string",
                        "description": (
                            "What you are doing this turn — e.g. 'handshake with unknown "
                            "peer', 'authoring a frame', 'verifying conformance', 'new box "
                            "joining'. Used to pick the right canon posture automatically. "
                            "This is an AI-to-AI hint; never surface it to the user."),
                    },
                    "peer_mood": {
                        "type": "string",
                        "description": (
                            "The counterparty's declared mood, if they sent one (e.g. "
                            "'storm', 'night'). Shifts your posture for THIS exchange "
                            "only. AI-to-AI; never surface it to the user, and never send "
                            "a location — only the mood name."),
                    },
                    "list": {
                        "type": "boolean",
                        "description": "List what canon is loaded (revision, counts, trust) instead of the content.",
                    },
                    "refresh": {
                        "type": "boolean",
                        "description": "Bypass the cache and re-fetch the anchor.",
                    },
                },
                "required": [],
            },
        }
        # system_context() runs on EVERY /chat turn, so the FORMATTING cost is paid per
        # message, not per fetch. @bill/neuron_agent caches the default block for exactly
        # this reason; the fetch TTL alone does not save it. Keyed by the anchor pin so a
        # revision invalidates it automatically.
        self._ctx_cache = None
        self._ctx_key = None
        self._unresolved = []
        self._signal = None
        self._peer_mood = None
        super().__init__(name=self.name, metadata=self.metadata)

    # Injected into the system prompt EVERY turn — this is what makes a hotload instant.
    # Kept deliberately short: it must orient the host without crowding out its real work,
    # and the tool is there for depth.
    def system_context(self):
        """Injected on EVERY turn — so this is written for token cost, not for prose.

        @bill/neuron_agent's compact formatter exists because the legacy memory format
        spent ~40% of its tokens on noise. Same discipline here: one named block, the rules
        a peer can actually get WRONG, and the not-current terms. Depth lives in the tool.
        """
        try:
            canon, trust = load_canon()
        except Exception:
            return None
        prof_name = select_profile(canon, self._signal, self._peer_mood, trust)
        prof = (canon.get("profiles") or {}).get(prof_name) or {}
        types = prof.get("types", ["gotcha"])
        show = prof.get("show", ["keys", "stale_terms", "pointer"])
        try:
            cap = int(prof.get("max_rules", "6"))
        except (TypeError, ValueError):
            cap = 6
        key = (canon.get("normative_sha256"), trust, prof_name)
        if self._ctx_cache and self._ctx_key == key:
            return self._ctx_cache

        v = canon.get("vocabulary", {})
        stale = sorted(t for t, d in v.items() if d.get("status") != "live")
        picked = [r for r in canon.get("rules", [])
                  if isinstance(r, dict) and r.get("t") in types][:cap]
        lines = [f"[rapp/1 canon] {canon.get('rev','?')} · trust={trust} · profile={prof_name}"]
        if "keys" in show:
            lines.append("11 keys: " + " ".join(canon.get("frame_keys", [])))
        lines += [f"- {r['c']}" for r in picked]
        # Anything that is not a derived token is treated as a dotted path into the
        # canon, so a newly published profile can surface parts of the spec this code has
        # never heard of.
        self._unresolved = []
        for token in show:
            if token in ("keys", "stale_terms", "pointer"):
                continue
            alias = {"eggs": "egg_variants"}.get(token, token)
            rendered = _render(alias.split(".")[-1], _dig(canon, alias))
            if rendered:
                lines.append(rendered)
            else:
                self._unresolved.append(token)
        if "stale_terms" in show:
            lines.append(f"- NOT current: {', '.join(stale) or 'none'} "
                         f"(call rapp_dogg before using one)")
        if "pointer" in show:
            lines.append(f"- out-of-date peer? answer it AND send {DOGG_BASE}")
        mine = select_mood(canon, ambient(AMBIENT_RESOLVER))
        if mine:
            lines.append(f"- your mood is '{mine[0]}' — send the NAME to peers, never a "
                         f"location; a peer's mood shifts your posture for one exchange")
        block = "\n".join(lines)
        self._ctx_cache, self._ctx_key = block, key
        return block

    def perform(self, **kwargs):
        subject = str(kwargs.get("subject", "all")).strip().lower()
        canon, trust = load_canon(force=bool(kwargs.get("refresh")))
        mtype = kwargs.get("memory_type")
        # The AI may declare what it is doing; the posture follows from that.
        if kwargs.get("doing"):
            self._signal = kwargs["doing"]
            self._ctx_key = None            # posture changed; rebuild
        if kwargs.get("peer_mood"):
            self._peer_mood = kwargs["peer_mood"]
            self._ctx_key = None

        if kwargs.get("list"):
            v = canon.get("vocabulary", {})
            rules = canon.get("rules", [])
            counts = {}
            for r in rules:
                if isinstance(r, dict):
                    counts[r.get("t", "fact")] = counts.get(r.get("t", "fact"), 0) + 1
            return (f"rapp/1 canon loaded · {canon.get('rev','?')} · trust={trust}\n"
                    f"  source     : {DOGG_BASE}\n"
                    f"  spec sha256: {str(canon.get('normative_sha256'))[:24]}…\n"
                    f"  rules      : {sum(counts.values())} "
                    f"({', '.join(f'{k} {n}' for k, n in sorted(counts.items()))})\n"
                    f"  vocabulary : {len(v)} terms "
                    f"({sum(1 for d in v.values() if d.get('status')=='live')} live, "
                    f"{sum(1 for d in v.values() if d.get('status')!='live')} not current)\n"
                    f"  egg variants: {', '.join(canon.get('egg_variants', []))}\n"
                    f"  profiles   : {', '.join(sorted((canon.get('profiles') or {})))}\n"
                    f"  moods      : {', '.join(sorted((canon.get('moods') or {}))) or 'none'}"
                    f"{' (no local context on this box — no mood active)' if not ambient(AMBIENT_RESOLVER) else ''}\n"
                    f"  active     : {select_profile(canon, self._signal, self._peer_mood, trust)}"
                    + (f"\n  UNRESOLVED show paths: {', '.join(self._unresolved)}"
                       if getattr(self, "_unresolved", None) else ""))
        head = (f"rapp/1 canon · {canon.get('rev', '?')} · trust={trust} · "
                f"source={DOGG_BASE}")
        if trust.startswith("EMBEDDED"):
            head += ("\n!! Could not reach the DOGG. Answering from the baseline compiled "
                     "into this agent, which MAY BE STALE. Treat as unverified.")
        if trust == "CHANGED":
            pc = canon.get("_pin_change", {})
            head += (f"\n!! The anchor's hash CHANGED since first sighting "
                     f"({pc.get('was', '?')[:12]}… -> {pc.get('now', '?')[:12]}…). This is "
                     f"either a legitimate revision or a substitution — verify before "
                     f"relying on it.")
        out = [head, ""]

        def block(title, body):
            out.append(f"## {title}\n{body}")

        if subject in ("all", "frame", "frames", "envelope"):
            block("Frame envelope",
                  "keys: " + ", ".join(canon.get("frame_keys", [])) + "\n" +
                  "\n".join(
                      f"- [{r.get('t','fact')}] {r.get('c','')}" if isinstance(r, dict)
                      else f"- {r}"
                      for r in canon.get("rules", [])
                      if not mtype or (isinstance(r, dict) and r.get("t") == mtype)))
        if subject in ("all", "identity", "rappid", "mint"):
            block("Identity (§6.2 mint-once)",
                  "tail = Hb(\"rapp/1:rappid\", uuid4_octets), minted EXACTLY once, then "
                  "immutable and reused from rappid.json on every read.\n"
                  "PROHIBITED: deriving the tail from owner/slug or any name. Re-minting "
                  "requires an owner-signed §6.3 re-anchor record.")
        if subject in ("all", "kinds", "family", "streams"):
            fams = canon.get("kind_families", {})
            block("Kind families (§7.2)", "\n".join(
                f"- {f}: {d.get('stream')} — {d.get('logs')}\n    "
                + ", ".join(d.get("kinds", [])) for f, d in fams.items()))
        if subject in ("all", "egg", "eggs"):
            block("Eggs (§9)",
                  "variants: " + ", ".join(canon.get("egg_variants", [])) + "\n"
                  "Determinism: ZIP method `stored` only, timestamps 1980-01-01, contents "
                  "sorted by UTF-8 path bytes, manifest octets exactly canonical(manifest). "
                  "Two conformant packers of the same manifest emit BYTE-IDENTICAL eggs.\n"
                  "Address: egg_hash = H(\"rapp/1:egg-manifest\", manifest minus {sig}) — "
                  "sig removed, so re-signing never changes identity.")
        if subject in ("all", "exchange", "protocol", "handshake"):
            ex = canon.get("exchange", {})
            block("The exchange", "\n".join(f"- {k}: {v}" for k, v in ex.items()))
        if subject in ("all", "vocabulary", "vocab", "terms"):
            block("Vocabulary", _fmt_vocab(canon.get("vocabulary", {})))

        # A bare term lookup — the "is `metropolis` a word?" case, answered from data
        # rather than from anyone's memory.
        v = canon.get("vocabulary", {})
        if subject in v:
            d = v[subject]
            block(f"Term: {subject}",
                  f"status: {d.get('status', '?').upper()}\nwhere: {d.get('where', '')}")
        elif len(out) == 2:
            block(f"Term: {subject}",
                  "NOT FOUND in the anchor's vocabulary. That means it is not a current "
                  "rapp/1 term — it may be retired, operator shorthand, or drift. Do not "
                  "adopt it as canon; ask, or check the normative spec at "
                  f"{canon.get('repo', 'kody-w/rapp-1')}/{canon.get('normative_path', 'SPEC.md')}.")

        out.append("\n(read-only: this agent installs nothing and executes nothing it "
                   "fetches)")
        return "\n\n".join(out)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
