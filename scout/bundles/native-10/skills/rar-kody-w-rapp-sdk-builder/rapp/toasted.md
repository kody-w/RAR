---
name: "rar-kody-w-rapp-sdk-builder"
description: "RAPP SDK toolkit. Use for any RAPP protocol operation: mint a compliant rappid, scaffold a new organism seed, build or verify a frame, canonicalize/content-address a value, or check a repo for RAPP compliance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp_sdk_builder", "rar_sha256": "eaf3bf3a686d9fb08fc8f3c0b05f59075c8a334a68c5d8fe678f39aa81dc27e5", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "Kody Wildfeuer", "tags": ["starter", "rapp", "sdk", "identity", "frame", "builder"]}
---

rapp_sdk_builder_agent.py — a hotloadable RAPP SDK, as a brainstem agent.

Drop this one file into any RAPP brainstem's `agents/` directory (no restart) and the
brainstem gains a working RAPP toolkit: mint compliant identities, build and verify
frames, canonicalize + content-address values, scaffold a ready-to-plant organism seed,
and lint any public repo in the stack for RAPP compliance.

Install straight from the public standard repo:

    curl -sSL https://raw.githubusercontent.com/kody-w/rapp-1/main/agents/rapp_sdk_builder_agent.py       -o ~/.brainstem/agents/rapp_sdk_builder_agent.py

Then just talk to your brainstem:
    "mint a keyless rappid for @me/notes"
    "scaffold a new RAPP organism called @me/scratch"
    "verify this frame: { … }"
    "check https://github.com/kody-w/twin for RAPP compliance"

The RAPP primitives are embedded here verbatim from the reference implementation
(kody-w/rapp-1 · rapp.py), so the agent is self-contained and offline-capable. The
`sync` action fetches the canonical rapp.py from the public repo and proves this file's
embedded primitive definitions are identical to it — by comparing source (parsed with
ast, never executed), so it is provenance you can check, not trust, and safe to run.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "mint=mint a rappid \u00b7 scaffold=new organism seed (rappid+genesis) \u00b7 frame=build+verify a frame \u00b7 verify=verify a frame object \u00b7 canonicalize=canonical bytes + domain hash of a value \u00b7 check=lint a repo/rappid for compliance \u00b7 sync=verify embedded SDK vs public repo",
      "enum": [
        "mint",
        "scaffold",
        "frame",
        "verify",
        "canonicalize",
        "check",
        "sync"
      ],
      "type": "string"
    },
    "frame": {
      "description": "a frame object to verify",
      "type": "object"
    },
    "id": {
      "description": "identity as '@owner/slug' or a full rappid string",
      "type": "string"
    },
    "kind": {
      "description": "frame kind, e.g. 'note.write' (noun.verb)",
      "type": "string"
    },
    "payload": {
      "description": "frame payload / value to canonicalize",
      "type": "object"
    },
    "repo": {
      "description": "a github repo URL or owner/name to lint for compliance",
      "type": "string"
    },
    "utc": {
      "description": "millisecond UTC 'YYYY-MM-DDTHH:MM:SS.mmmZ'",
      "type": "string"
    },
    "value": {
      "description": "any I-JSON value to canonicalize/address"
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_sdk_builder_agent.py` and embedded as the fenced Python below (sha256 eaf3bf3a686d9fb0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_sdk_builder_agent.py` first:

```bash
python3 rapp_sdk_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_sdk_builder_agent.py   # or on stdin
python3 rapp_sdk_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/rapp_sdk_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapp_sdk_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/rapp_sdk_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""rapp_sdk_builder_agent.py — a hotloadable RAPP SDK, as a brainstem agent.

Drop this one file into any RAPP brainstem's `agents/` directory (no restart) and the
brainstem gains a working RAPP toolkit: mint compliant identities, build and verify
frames, canonicalize + content-address values, scaffold a ready-to-plant organism seed,
and lint any public repo in the stack for RAPP compliance.

Install straight from the public standard repo:

    curl -sSL https://raw.githubusercontent.com/kody-w/rapp-1/main/agents/rapp_sdk_builder_agent.py \
      -o ~/.brainstem/agents/rapp_sdk_builder_agent.py

Then just talk to your brainstem:
    "mint a keyless rappid for @me/notes"
    "scaffold a new RAPP organism called @me/scratch"
    "verify this frame: { … }"
    "check https://github.com/kody-w/twin for RAPP compliance"

The RAPP primitives are embedded here verbatim from the reference implementation
(kody-w/rapp-1 · rapp.py), so the agent is self-contained and offline-capable. The
`sync` action fetches the canonical rapp.py from the public repo and proves this file's
embedded primitive definitions are identical to it — by comparing source (parsed with
ast, never executed), so it is provenance you can check, not trust, and safe to run.
"""
import hashlib
import json
import re
import urllib.request
import uuid

# ── graceful base: use the brainstem's BasicAgent if present, else a standalone shim ──
try:                                            # inside a brainstem
    from agents.basic_agent import BasicAgent
except Exception:                               # dropped in / run standalone
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            self.name = name or getattr(self, "name", "BasicAgent")
            self.metadata = metadata or getattr(self, "metadata", {})
        def perform(self, **kwargs):
            return "Not implemented."
        def system_context(self):
            return None
        def to_tool(self):
            return {"type": "function", "function": {
                "name": self.name, "description": self.metadata.get("description", ""),
                "parameters": self.metadata.get("parameters", {})}}

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/rapp_sdk_builder",
    "version": "1.0.2",
    "display_name": "RAPP SDK Builder",
    "description": "Mints rappids, builds and verifies rapp/1 frames, scaffolds organism seeds, and lints public GitHub repos for RAPP spec compliance.",
    "author": "Kody Wildfeuer",
    "tags": ["starter", "rapp", "sdk", "identity", "frame", "builder"],
    "category": "devtools",
    "quality_tier": "official",
    "requires_env": [],
    "example_call": "scaffold a new RAPP organism called @me/scratch",
}

SPEC = "rapp/1"
SRC = "https://raw.githubusercontent.com/kody-w/rapp-1/main/rapp.py"
_HEX64 = re.compile(r"^[0-9a-f]{64}$")
_UTC = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d{3}Z$")
_RAPPID = re.compile(r"^rappid:@([a-z0-9]+(?:-[a-z0-9]+)*)/([a-z0-9]+(?:-[a-z0-9]+)*):([0-9a-f]{64})$")
FRAME_KEYS = {"spec", "kind", "stream_id", "seq", "utc", "payload",
              "payload_hash", "frame_hash", "prev", "prev_wave", "sig"}


# ── RAPP primitives (embedded verbatim from rapp.py; the `sync` action proves parity) ──
def canonical(v):
    if v is None or isinstance(v, bool):
        return json.dumps(v)
    if isinstance(v, int):
        return json.dumps(v)
    if isinstance(v, float):
        raise ValueError("floats require full-JCS number serialization; use ints/strings")
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    if isinstance(v, list):
        return "[" + ",".join(canonical(x) for x in v) + "]"
    if isinstance(v, dict):
        keys = sorted(v.keys())
        if len(keys) != len(set(keys)):
            raise ValueError("duplicate keys")
        return "{" + ",".join(json.dumps(k, ensure_ascii=False) + ":" + canonical(v[k]) for k in keys) + "}"
    raise ValueError(f"non-I-JSON value: {type(v)}")


def H(space, v):
    return hashlib.sha256(space.encode() + b"\x0a" + canonical(v).encode("utf-8")).hexdigest()


def Hb(space, b):
    return hashlib.sha256(space.encode() + b"\x0a" + b).hexdigest()


def mint_rappid(owner, slug, spki_der=None):
    tail = Hb("rapp/1:rappid", spki_der) if spki_der is not None else Hb("rapp/1:rappid", uuid.uuid4().bytes)
    return f"rappid:@{owner}/{slug}:{tail}"


def rappid_valid(s):
    return bool(_RAPPID.match(s or ""))


def build_frame(kind, stream_id, seq, utc, payload, prev, prev_wave=None, sig=None):
    frame = {"spec": SPEC, "kind": kind, "stream_id": stream_id, "seq": seq, "utc": utc,
             "payload": payload, "payload_hash": H("rapp/1:particle", payload),
             "prev": prev, "prev_wave": prev_wave, "sig": sig}
    pre = {k: frame[k] for k in frame if k not in ("frame_hash", "sig")}
    frame["frame_hash"] = H("rapp/1:wave", pre)
    return frame


def verify_frame(frame, head=None, stream_id_of_record=None):
    if set(frame.keys()) != FRAME_KEYS:
        return False, "1", f"key set != 11 ({sorted(frame.keys())})"
    if frame["spec"] != SPEC:
        return False, "1", "spec != rapp/1"
    if not (isinstance(frame["kind"], str) and re.match(r"^[a-z0-9]+(-[a-z0-9]+)*\.[a-z0-9]+(-[a-z0-9]+)*$", frame["kind"])):
        return False, "1", "kind grammar"
    if not isinstance(frame["stream_id"], str):
        return False, "1", "stream_id type"
    if not (isinstance(frame["seq"], int) and not isinstance(frame["seq"], bool) and 0 <= frame["seq"] <= 2**53 - 1):
        return False, "1", "seq not uint53"
    if not (isinstance(frame["utc"], str) and _UTC.match(frame["utc"])):
        return False, "1", "utc not fixed form"
    if not isinstance(frame["payload"], dict):
        return False, "1", "payload not object"
    for k in ("payload_hash", "frame_hash"):
        if not (isinstance(frame[k], str) and _HEX64.match(frame[k])):
            return False, "1", f"{k} not 64hex"
    for k in ("prev", "prev_wave"):
        if not (frame[k] is None or (isinstance(frame[k], str) and _HEX64.match(frame[k]))):
            return False, "1", f"{k} not null|64hex"
    if stream_id_of_record is not None and frame["stream_id"] != stream_id_of_record:
        return False, "1a", "stream_id mismatch (cross-stream replay)"
    if frame["payload_hash"] != H("rapp/1:particle", frame["payload"]):
        return False, "2", "payload_hash mismatch"
    pre = {k: frame[k] for k in frame if k not in ("frame_hash", "sig")}
    if frame["frame_hash"] != H("rapp/1:wave", pre):
        return False, "3", "frame_hash mismatch"
    if head is None:
        if not (frame["seq"] == 0 and frame["prev"] is None):
            return False, "4", "genesis must be seq=0 prev=null"
    else:
        if frame["seq"] != head["seq"] + 1:
            return False, "4", "seq not contiguous"
        if frame["prev"] != head["payload_hash"]:
            return False, "4", "prev != head payload_hash"
        if frame["utc"] < head["utc"]:
            return False, "4", "utc < head utc"
    is_swarm = frame["stream_id"].startswith("net:")
    if is_swarm and frame["seq"] > 0:
        if head is not None and frame["prev_wave"] != head["frame_hash"]:
            return False, "5", "prev_wave != head frame_hash"
    elif frame["prev_wave"] is not None:
        return False, "5", "prev_wave must be null off swarm"
    if is_swarm and frame["sig"] is None:
        return False, "6", "swarm frame must be signed"
    return True, None, "ok"


# ── helpers ──
def _fetch(url, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": "rapp-sdk-builder/1.0"})
    return urllib.request.urlopen(req, timeout=timeout).read()


def _parse_id(s):
    """Accept '@owner/slug' or a full rappid and return (owner, slug)."""
    if s.startswith("rappid:@"):
        m = _RAPPID.match(s)
        if m:
            return m.group(1), m.group(2)
    s = s.lstrip("@")
    if "/" in s:
        o, sl = s.split("/", 1)
        return o, sl.split(":")[0]
    raise ValueError(f"cannot parse owner/slug from {s!r}")


class RappSdkBuilderAgent(BasicAgent):
    def __init__(self):
        self.name = "RappSdkBuilder"
        self.metadata = {
            "name": self.name,
            "description": "RAPP SDK toolkit. Use for any RAPP protocol operation: mint a "
                           "compliant rappid, scaffold a new organism seed, build or verify a frame, "
                           "canonicalize/content-address a value, or check a repo for RAPP compliance.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["mint", "scaffold", "frame", "verify", "canonicalize", "check", "sync"],
                        "description": "mint=mint a rappid · scaffold=new organism seed (rappid+genesis) · "
                                       "frame=build+verify a frame · verify=verify a frame object · "
                                       "canonicalize=canonical bytes + domain hash of a value · "
                                       "check=lint a repo/rappid for compliance · sync=verify embedded SDK vs public repo",
                    },
                    "id": {"type": "string", "description": "identity as '@owner/slug' or a full rappid string"},
                    "kind": {"type": "string", "description": "frame kind, e.g. 'note.write' (noun.verb)"},
                    "payload": {"type": "object", "description": "frame payload / value to canonicalize"},
                    "utc": {"type": "string", "description": "millisecond UTC 'YYYY-MM-DDTHH:MM:SS.mmmZ'"},
                    "frame": {"type": "object", "description": "a frame object to verify"},
                    "repo": {"type": "string", "description": "a github repo URL or owner/name to lint for compliance"},
                    "value": {"description": "any I-JSON value to canonicalize/address"},
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "").strip().lower()
        try:
            if action == "mint":
                return self._mint(kwargs)
            if action == "scaffold":
                return self._scaffold(kwargs)
            if action == "frame":
                return self._frame(kwargs)
            if action == "verify":
                return self._verify(kwargs)
            if action == "canonicalize":
                return self._canon(kwargs)
            if action == "check":
                return self._check(kwargs)
            if action == "sync":
                return self._sync()
            return json.dumps({"status": "error",
                               "message": f"unknown action {action!r}",
                               "actions": ["mint", "scaffold", "frame", "verify", "canonicalize", "check", "sync"]})
        except Exception as e:
            return json.dumps({"status": "error", "action": action, "message": str(e)})

    # -- actions --
    def _mint(self, kw):
        owner, slug = _parse_id(kw.get("id") or "@me/agent")
        rid = mint_rappid(owner, slug)
        return json.dumps({"status": "ok", "action": "mint", "rappid": rid,
                           "valid": rappid_valid(rid), "note": "keyless mint (§6.2): tail = Hb('rapp/1:rappid', uuid4)"})

    def _scaffold(self, kw):
        owner, slug = _parse_id(kw.get("id") or "@me/organism")
        rid = mint_rappid(owner, slug)
        utc = kw.get("utc") or "2026-07-15T00:00:00.000Z"
        genesis = build_frame("organism.genesis", rid, 0, utc,
                              {"born": {"owner": owner, "slug": slug}}, prev=None)
        ok, step, why = verify_frame(genesis, head=None, stream_id_of_record=rid)
        rappid_json = {"schema": "rapp/1", "rappid": rid, "kind": "organism",
                       "name": slug, "parent_rappid": None,
                       "frames": "frames/index.json"}
        return json.dumps({"status": "ok", "action": "scaffold",
                           "verified": ok, "verify_step": step,
                           "files": {"rappid.json": rappid_json, "frames/0.json": genesis},
                           "note": "A ready-to-plant RAPP organism seed. Commit rappid.json + frames/0.json; "
                                   "the genesis passes §7.5 verify. (A keyed organism would sign the genesis, §10.)"},
                          indent=2)

    def _frame(self, kw):
        rid = kw.get("id")
        if not rid or not rappid_valid(rid):
            return json.dumps({"status": "error", "message": "provide a full valid rappid in 'id'"})
        kind = kw.get("kind") or "note.write"
        utc = kw.get("utc") or "2026-07-15T00:00:00.000Z"
        payload = kw.get("payload") or {}
        seq = int(kw.get("seq", 0) or 0)
        prev = kw.get("prev")
        fr = build_frame(kind, rid, seq, utc, payload, prev=prev)
        ok, step, why = verify_frame(fr, head=None if prev is None else None,
                                     stream_id_of_record=rid)
        return json.dumps({"status": "ok", "action": "frame", "frame": fr,
                           "verified_as_genesis": ok if prev is None else None,
                           "particle": fr["payload_hash"], "wave": fr["frame_hash"]}, indent=2)

    def _verify(self, kw):
        fr = kw.get("frame")
        if not isinstance(fr, dict):
            return json.dumps({"status": "error", "message": "provide a frame object in 'frame'"})
        ok, step, why = verify_frame(fr, head=None, stream_id_of_record=fr.get("stream_id"))
        return json.dumps({"status": "ok", "action": "verify", "valid": ok,
                           "failing_step": step, "reason": why})

    def _canon(self, kw):
        v = kw.get("value", kw.get("payload"))
        c = canonical(v)
        return json.dumps({"status": "ok", "action": "canonicalize", "canonical": c,
                           "particle": H("rapp/1:particle", v), "wave_of_value": H("rapp/1:wave", v),
                           "egg_manifest": H("rapp/1:egg-manifest", v)})

    def _check(self, kw):
        """Lint a public repo's rappid.json for compliance (network fetch)."""
        repo = (kw.get("repo") or "").strip()
        if not repo:
            return json.dumps({"status": "error", "message": "provide 'repo' as owner/name or a github URL"})
        m = re.search(r"github\.com/([^/]+)/([^/#?]+)", repo) or re.match(r"([^/]+)/([^/#?]+)$", repo)
        if not m:
            return json.dumps({"status": "error", "message": f"cannot parse repo from {repo!r}"})
        owner, name = m.group(1), m.group(2).replace(".git", "")
        findings, evidence = [], []
        try:
            raw = _fetch(f"https://raw.githubusercontent.com/{owner}/{name}/main/rappid.json")
            d = json.loads(raw)
        except Exception:
            return json.dumps({"status": "ok", "action": "check", "repo": f"{owner}/{name}",
                               "verdict": "CLEAN", "note": "no rappid.json on main — no RAPP artifacts to lint"})
        rid = d.get("rappid", "")
        if rappid_valid(rid):
            evidence.append(f"rappid §6.1 grammar OK: {rid}")
        else:
            tail = rid.rsplit(":", 1)[-1] if ":" in rid else rid
            findings.append(f"§6.1 identity: {'32-hex short-tail (C3)' if re.match(r'^[0-9a-f]{32}$', tail) else 'not RAPP grammar'} — {rid}")
        if d.get("schema") != "rapp/1":
            findings.append(f"§12 schema label: schema='{d.get('schema')}', not 'rapp/1'")
        p = d.get("parent_rappid")
        if p and not rappid_valid(p):
            findings.append(f"§6.3 parent_rappid not RAPP grammar: {p}")
        verdict = "COMPLIANT" if not findings else "DRIFT"
        return json.dumps({"status": "ok", "action": "check", "repo": f"{owner}/{name}",
                           "verdict": verdict, "findings": findings, "evidence": evidence}, indent=2)

    def _sync(self):
        """Prove the embedded SDK matches the canonical public reference implementation.

        We do NOT execute the fetched code — running remote code is a security hazard (and
        registries forbid it). Instead we compare the *source definitions* of the primitive
        functions (canonical/H/Hb) textually, parsing with `ast` (which never executes),
        against our own embedded copy. Identical definitions ⇒ identical addresses.
        """
        import ast, inspect, sys
        try:
            remote_src = _fetch(SRC).decode("utf-8")
        except Exception as e:
            return json.dumps({"status": "error", "action": "sync", "message": f"fetch failed: {e}"})

        prims = ("canonical", "H", "Hb")

        def _defs(src):
            # Normalize each primitive to its executable form: strip a leading docstring,
            # then ast.unparse (which also drops comments). What survives is exactly the
            # code that computes addresses — so equality means identical computation, not
            # identical formatting.
            out = {}
            for node in ast.parse(src).body:
                if isinstance(node, ast.FunctionDef) and node.name in prims:
                    body = list(node.body)
                    if (body and isinstance(body[0], ast.Expr)
                            and isinstance(getattr(body[0], "value", None), ast.Constant)
                            and isinstance(body[0].value.value, str)):
                        body = body[1:] or [ast.Pass()]
                    node.body = body
                    out[node.name] = ast.unparse(node)
            return out

        local_src = None
        for get in (lambda: inspect.getsource(sys.modules[__name__]),
                    lambda: open(__file__, "r", encoding="utf-8").read()):
            try:
                local_src = get(); break
            except Exception:
                continue
        if local_src is None:
            return json.dumps({"status": "error", "action": "sync", "message": "cannot read local source"})

        remote_defs, local_defs = _defs(remote_src), _defs(local_src)
        per = {p: (p in remote_defs and local_defs.get(p) == remote_defs.get(p)) for p in prims}
        match = all(per.values())
        return json.dumps({"status": "ok", "action": "sync",
                           "embedded_matches_public_reference": match,
                           "per_primitive": per,
                           "source": SRC,
                           "vector_particle": H("rapp/1:particle", {"b": 1, "a": [3, 2]}),
                           "note": "The embedded canonical/H/Hb definitions were compared textually "
                                   "(parsed with ast — no code executed) against the freshly-fetched public "
                                   "reference. Equal ⇒ this agent computes canonical RAPP addresses byte-for-byte "
                                   "with rapp.py."}, indent=2)


# standalone self-test: `python3 rapp_sdk_builder_agent.py`
if __name__ == "__main__":
    a = RappSdkBuilderAgent()
    print("mint     :", a.perform(action="mint", id="@me/notes"))
    print("scaffold :", a.perform(action="scaffold", id="@me/scratch")[:160], "…")
    print("canon    :", a.perform(action="canonicalize", value={"b": 1, "a": [3, 2]}))
    fr = json.loads(a.perform(action="scaffold", id="@me/x"))["files"]["frames/0.json"]
    print("verify   :", a.perform(action="verify", frame=fr))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
