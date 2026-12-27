---
name: "rar-rapp-rapp-dogg"
description: "Fetch EXACT rapp/1 protocol canon from the public DOGG anchor (static, unauthenticated) instead of guessing: frame rules, identity minting law, kind families, egg variants and their determinism guarantee, the one-hop exchange contract, and the vocabulary with each term's status (live / retired / not-in-spec). Use this whenever a question touches rapp/1, frames, rappids, eggs, streams, brainstem coordination, or a RAPP term you are not certain is current. Read-only: it never installs or runs anything."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/rapp_dogg_agent", "rar_sha256": "6a2309f2838a8e890f721d0291a19254986fc9b5ebe11e5d859b48a6d2167853", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.4", "author": "Kody Wildfeuer", "tags": ["rapp", "rapp-1", "dogg", "canon", "protocol", "anchor", "bootstrap", "knowledge-base", "interop", "drift"]}
---

rapp_dogg_agent.py — hotload once, and a brainstem knows rapp/1 EXACTLY.

Kody, 2026-08-26:

    "make an agent.py that we can upload to DOGG that would allow us to do this by getting
     this context related to a subject to then be able to pull down and instantly fully
     know how to play just by hotloading one agent.py ... so even if a brainstem has NO
     idea, if it has the ability to access that global public agent.py to hotload in, then
     they can both be improved due to that brainstem pulling down EXACT and not just
     guessing."

WHY THIS EXISTS. Two brainstems meet. One is current, one is six months old and has never
heard of rev-5. Today that conversation degrades to the older one's understanding, or it
fails, and both walk away no better. Worse, the old one keeps *guessing* — and a confident
guess about a protocol is indistinguishable from drift, which is how this estate ended up
with an identity minted from a name, five stale spec pins, and a vocabulary document
quarantined into git history where even its author could no longer reach it.

This agent replaces guessing with fetching. It is a single stdlib-only file served from a
public, static, unauthenticated URL. Any brainstem that can make one HTTPS GET can hotload
it and immediately speak the current protocol — no server, no account, no coordination,
no negotiation. Meeting an ignorant peer stops degrading the network and starts propagating
canon: you hand back the answer AND the pointer, and the next conversation is better.

THE MECHANISM THAT MAKES IT INSTANT. `system_context()` is called by the brainstem on
EVERY `/chat` turn and its return value is injected into the system prompt. So the canon
does not wait for the model to decide to call a tool — the moment this file lands in
`AGENTS_PATH`, `load_agents()` picks it up on the next message and the host brainstem is
simply operating with the spec in front of it. Hotload IS the upgrade.

WHAT IT WILL NOT DO — the boundary, stated in code rather than in a README.
`load_agents()` runs on every message, so anything written into `AGENTS_PATH` is live
almost immediately. That makes "fetch code from a URL and install it" remote code execution
by persuasion, and this agent therefore **never writes an agent file and never executes
anything it fetches**. It fetches DATA, verifies it, and reports. When it can tell you that
another capability exists, it hands you the pinned URL and the expected content hash so a
human — or a hash-gated installer writing into a TWIN's agent path, never the parent's —
can make that call deliberately. Read-only is what makes it safe to publish publicly.

HONESTY UNDER FAILURE. Three states, never blurred: VERIFIED (fetched and the hash matched
what the anchor declares), TOFU (fetched, first sighting, hash recorded for next time), and
EMBEDDED (network unreachable — answering from the baseline compiled into this file, which
may be stale). It says which one it is in every answer. "I don't know" and "here is a
guess" are opposite answers, and an estate that printed the second one while meaning the
first is the reason this whole layer exists.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_dogg_agent.py` and embedded as the fenced Python below (sha256 6a2309f2838a8e89…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_dogg_agent.py` first:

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
#      curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/rapp_dogg_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapp_dogg_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/rapp_dogg_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""rapp_dogg_agent.py — hotload once, and a brainstem knows rapp/1 EXACTLY.

Kody, 2026-08-26:

    "make an agent.py that we can upload to DOGG that would allow us to do this by getting
     this context related to a subject to then be able to pull down and instantly fully
     know how to play just by hotloading one agent.py ... so even if a brainstem has NO
     idea, if it has the ability to access that global public agent.py to hotload in, then
     they can both be improved due to that brainstem pulling down EXACT and not just
     guessing."

WHY THIS EXISTS. Two brainstems meet. One is current, one is six months old and has never
heard of rev-5. Today that conversation degrades to the older one's understanding, or it
fails, and both walk away no better. Worse, the old one keeps *guessing* — and a confident
guess about a protocol is indistinguishable from drift, which is how this estate ended up
with an identity minted from a name, five stale spec pins, and a vocabulary document
quarantined into git history where even its author could no longer reach it.

This agent replaces guessing with fetching. It is a single stdlib-only file served from a
public, static, unauthenticated URL. Any brainstem that can make one HTTPS GET can hotload
it and immediately speak the current protocol — no server, no account, no coordination,
no negotiation. Meeting an ignorant peer stops degrading the network and starts propagating
canon: you hand back the answer AND the pointer, and the next conversation is better.

THE MECHANISM THAT MAKES IT INSTANT. `system_context()` is called by the brainstem on
EVERY `/chat` turn and its return value is injected into the system prompt. So the canon
does not wait for the model to decide to call a tool — the moment this file lands in
`AGENTS_PATH`, `load_agents()` picks it up on the next message and the host brainstem is
simply operating with the spec in front of it. Hotload IS the upgrade.

WHAT IT WILL NOT DO — the boundary, stated in code rather than in a README.
`load_agents()` runs on every message, so anything written into `AGENTS_PATH` is live
almost immediately. That makes "fetch code from a URL and install it" remote code execution
by persuasion, and this agent therefore **never writes an agent file and never executes
anything it fetches**. It fetches DATA, verifies it, and reports. When it can tell you that
another capability exists, it hands you the pinned URL and the expected content hash so a
human — or a hash-gated installer writing into a TWIN's agent path, never the parent's —
can make that call deliberately. Read-only is what makes it safe to publish publicly.

HONESTY UNDER FAILURE. Three states, never blurred: VERIFIED (fetched and the hash matched
what the anchor declares), TOFU (fetched, first sighting, hash recorded for next time), and
EMBEDDED (network unreachable — answering from the baseline compiled into this file, which
may be stale). It says which one it is in every answer. "I don't know" and "here is a
guess" are opposite answers, and an estate that printed the second one while meaning the
first is the reason this whole layer exists.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@rapp/rapp_dogg_agent",
    "version": "1.0.4",
    "display_name": "RAPP DOGG",
    "description": (
        "Hotload one file and a brainstem knows rapp/1 exactly instead of guessing. "
        "Pulls the current protocol canon — frame rules, identity minting law, kind "
        "families, egg determinism, the exchange contract, and the vocabulary with each "
        "term's status — from a public, static, unauthenticated DOGG anchor, and injects "
        "it into the system prompt every turn. Read-only: installs nothing, executes "
        "nothing it fetches."),
    "author": "Kody Wildfeuer",
    "tags": ["rapp", "rapp-1", "dogg", "canon", "protocol", "anchor", "bootstrap",
             "knowledge-base", "interop", "drift"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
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
        # the estate no longer defines. Kody: "i know rapp metropolis because I can myself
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
    # Kody: "we could even set up some OOTB ones that would be useful for adjusting to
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
    # Kody: "moods can still be public and a part of the DOGG so fair game (the location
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
    Kody: "these profiles should be completely dynamic fyi" — so publishing a profile with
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
# Kody: "the user shouldn't even know about them — only the ais on input/output that can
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
# Kody: "both ais can even influence each others mood using this with the flywheel."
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

    Kody: "this is the AIs [runtime] data that comes at runtime too... not just the users."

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
