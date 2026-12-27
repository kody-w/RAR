---
name: "rar-kody-w-ez-sharpen"
description: "Recursively GROW the fidelity of commons frame recordings using the EZsharpen / dream-catcher pattern: generate in-between detail for a frame, but keep ONLY the generated detail that does not contradict the signed data in the previous or next frame \u2014 the original resolution is preserved and only polished. Use when the user wants to: sharpen / upscale / enhance / interpolate / 'grow' a captured frame or a whole recording (from CommonsShow capture/record), fill motion between sparse frames, or add detail without losing or faking the real signed evidence. ACTIONS: 'sharpen' polishes ONE frame given its previous/current/next frames (entities = {id:{v:[numbers], kind, signed:bool}}); optional host-LLM 'candidates' are filtered the same way. 'grow' EZsharpens EVERY interior frame of a recording (pass 'recording' = a dir of frameNN.state.json + manifest, or inline 'frames'), with optional recursive 'subdivide' to synthesize finer-resolution sub-frames. 'demo' runs a built-in self-test. The dream catcher keeps consistent detail and reports every rejection with its reason; signed records are immutable and never overwritten."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/ez_sharpen_agent", "rar_sha256": "066d314a213177a5f0b8b0fac69652e5190b6980e5a6a6ae0a9b51b41d57420c", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["frames", "interpolation", "dream-catcher", "fidelity", "ezsharpen"]}
---

EZSharpen — a recursive FRAME GROWER for the commons recordings. It upgrades the fidelity of a
captured frame by GENERATING in-between detail, but only where that detail does NOT contradict the
real signed data in the previous or next frame. The original resolution is never lost — it's only
polished. (The "dream catcher" pattern: the host LLM, or deterministic interpolation, DREAMS
candidate detail; this agent CATCHES only the dreams consistent with the signed evidence and merges
them as an additive layer; contradictions fall through and are discarded.)

THE EZsharpen ALGORITHM (per interior frame F_i, with neighbors F_{i-1}, F_{i+1}):
  1. For every entity present in both neighbors, propose an interpolated state at F_i's time
     (linear tween between the neighbors) — and/or accept host-LLM-proposed candidates.
  2. DREAM CATCHER: keep a candidate ONLY if it (a) stays within the bound implied by the two
     neighbors (no over/undershoot) and (b) does not conflict with any SIGNED record in F_i itself.
     Signed records are immutable ground truth and are never overwritten.
  3. Merge kept candidates into F_i as an additive `dream` layer (marked generated + confidence).
  4. RECURSIVE GROWTH: optionally subdivide — synthesize sub-frames between frames at finer time
     steps, each filtered the same way — growing temporal resolution without contradicting the record.

So in a brainstem this becomes an autonomous frame grower: point it at a recording and it builds
out detail frame by frame, bounded by the neighbors, never inventing anything the data forbids.

Drop-in (BasicAgent), pure stdlib, no core changes, no PII.

Actions:
  sharpen  one frame: given prev/cur/next (+ optional candidates) -> kept dream layer + rejects
  grow     a whole recording: EZsharpen every interior frame (optionally recursive subdivision)
  demo     run a built-in self-test proving consistent detail is kept and contradictions rejected

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "sharpen = polish one frame vs its neighbors; grow = sharpen every interior frame of a recording (recursive frame grower); compete = run MULTIPLE engines that compete to add non-conflicting detail, judged + self-improved over passes (glitches shrink, winners merge); demo = self-test. Default demo.",
      "enum": [
        "sharpen",
        "grow",
        "compete",
        "demo"
      ],
      "type": "string"
    },
    "candidates": {
      "description": "Optional host-LLM-proposed enhancement records for cur: [{id, v:[numbers], kind, note}]. Each is filtered by the dream catcher.",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "cur": {
      "description": "For sharpen: the frame to polish (same shape). Its signed entities are immutable.",
      "type": "object"
    },
    "frames": {
      "description": "For grow: an inline ordered list of frames [{ts, entities:{...}}] to grow.",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "next": {
      "description": "For sharpen: the next frame (same shape).",
      "type": "object"
    },
    "passes": {
      "description": "For compete: how many judge-and-improve rounds to run (engines nudge toward the winner each pass). Default 3.",
      "type": "integer"
    },
    "prev": {
      "description": "For sharpen: the previous frame {ts, entities:{id:{v:[..], kind, signed}}}.",
      "type": "object"
    },
    "recording": {
      "description": "For grow: path to a recording dir (frameNN.state.json + manifest.json from CommonsShow record) to grow instead of inline frames.",
      "type": "string"
    },
    "subdivide": {
      "description": "For grow: synthesize this many interpolated sub-frames between each pair (recursive growth). Default 0 (none).",
      "type": "integer"
    },
    "tolerance": {
      "description": "Slack allowed beyond the neighbor bound before a candidate is judged contradictory. Default 0 (strict).",
      "type": "number"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ez_sharpen_agent.py` and embedded as the fenced Python below (sha256 066d314a213177a5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ez_sharpen_agent.py` first:

```bash
python3 ez_sharpen_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ez_sharpen_agent.py   # or on stdin
python3 ez_sharpen_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/ez_sharpen_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ez_sharpen_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/ez_sharpen_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
EZSharpen — a recursive FRAME GROWER for the commons recordings. It upgrades the fidelity of a
captured frame by GENERATING in-between detail, but only where that detail does NOT contradict the
real signed data in the previous or next frame. The original resolution is never lost — it's only
polished. (The "dream catcher" pattern: the host LLM, or deterministic interpolation, DREAMS
candidate detail; this agent CATCHES only the dreams consistent with the signed evidence and merges
them as an additive layer; contradictions fall through and are discarded.)

THE EZsharpen ALGORITHM (per interior frame F_i, with neighbors F_{i-1}, F_{i+1}):
  1. For every entity present in both neighbors, propose an interpolated state at F_i's time
     (linear tween between the neighbors) — and/or accept host-LLM-proposed candidates.
  2. DREAM CATCHER: keep a candidate ONLY if it (a) stays within the bound implied by the two
     neighbors (no over/undershoot) and (b) does not conflict with any SIGNED record in F_i itself.
     Signed records are immutable ground truth and are never overwritten.
  3. Merge kept candidates into F_i as an additive `dream` layer (marked generated + confidence).
  4. RECURSIVE GROWTH: optionally subdivide — synthesize sub-frames between frames at finer time
     steps, each filtered the same way — growing temporal resolution without contradicting the record.

So in a brainstem this becomes an autonomous frame grower: point it at a recording and it builds
out detail frame by frame, bounded by the neighbors, never inventing anything the data forbids.

Drop-in (BasicAgent), pure stdlib, no core changes, no PII.

Actions:
  sharpen  one frame: given prev/cur/next (+ optional candidates) -> kept dream layer + rejects
  grow     a whole recording: EZsharpen every interior frame (optionally recursive subdivision)
  demo     run a built-in self-test proving consistent detail is kept and contradictions rejected
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/ez_sharpen_agent",
    "version": "1.0.1",
    "display_name": "EZSharpen",
    "author": "kody-w",
    "category": "analysis",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ],
    "description": "Grows in-between detail for recorded commons frames by bounded interpolation, keeping only candidates consistent with signed neighbor frames.",
    "tags": [
        "frames",
        "interpolation",
        "dream-catcher",
        "fidelity",
        "ezsharpen"
    ]
}

import os, json


try:
    from agents.basic_agent import BasicAgent  # RAR layout
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        try:
            from openrappter.agents.basic_agent import BasicAgent
        except Exception:
            class BasicAgent:
                def __init__(self, name=None, metadata=None):
                    if name is not None: self.name = name
                    if metadata is not None: self.metadata = metadata
                def perform(self, **k): return "Not implemented."


def _num(v):
    return [float(x) for x in v] if isinstance(v, (list, tuple)) else [float(v)]


def _interp(a, b, f):
    return [a[i] + (b[i] - a[i]) * f for i in range(min(len(a), len(b)))]


def _within(v, lo, hi, tol=1e-6):
    return all(lo[i] - tol <= v[i] <= hi[i] + tol for i in range(len(v)))


class EZSharpenAgent(BasicAgent):
    def __init__(self):
        self.name = "EZSharpen"
        self.metadata = {
            "name": self.name,
            "description": (
                "Recursively GROW the fidelity of commons frame recordings using the EZsharpen / dream-catcher "
                "pattern: generate in-between detail for a frame, but keep ONLY the generated detail that does not "
                "contradict the signed data in the previous or next frame — the original resolution is preserved and "
                "only polished. Use when the user wants to: sharpen / upscale / enhance / interpolate / 'grow' a "
                "captured frame or a whole recording (from CommonsShow capture/record), fill motion between sparse "
                "frames, or add detail without losing or faking the real signed evidence. ACTIONS: 'sharpen' polishes "
                "ONE frame given its previous/current/next frames (entities = {id:{v:[numbers], kind, signed:bool}}); "
                "optional host-LLM 'candidates' are filtered the same way. 'grow' EZsharpens EVERY interior frame of "
                "a recording (pass 'recording' = a dir of frameNN.state.json + manifest, or inline 'frames'), with "
                "optional recursive 'subdivide' to synthesize finer-resolution sub-frames. 'demo' runs a built-in "
                "self-test. The dream catcher keeps consistent detail and reports every rejection with its reason; "
                "signed records are immutable and never overwritten."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["sharpen", "grow", "compete", "demo"],
                               "description": "sharpen = polish one frame vs its neighbors; grow = sharpen every interior frame of a recording (recursive frame grower); compete = run MULTIPLE engines that compete to add non-conflicting detail, judged + self-improved over passes (glitches shrink, winners merge); demo = self-test. Default demo."},
                    "passes": {"type": "integer", "description": "For compete: how many judge-and-improve rounds to run (engines nudge toward the winner each pass). Default 3."},
                    "prev": {"type": "object", "description": "For sharpen: the previous frame {ts, entities:{id:{v:[..], kind, signed}}}."},
                    "cur": {"type": "object", "description": "For sharpen: the frame to polish (same shape). Its signed entities are immutable."},
                    "next": {"type": "object", "description": "For sharpen: the next frame (same shape)."},
                    "candidates": {"type": "array", "description": "Optional host-LLM-proposed enhancement records for cur: [{id, v:[numbers], kind, note}]. Each is filtered by the dream catcher.",
                                   "items": {"type": "object"}},
                    "frames": {"type": "array", "description": "For grow: an inline ordered list of frames [{ts, entities:{...}}] to grow.", "items": {"type": "object"}},
                    "recording": {"type": "string", "description": "For grow: path to a recording dir (frameNN.state.json + manifest.json from CommonsShow record) to grow instead of inline frames."},
                    "subdivide": {"type": "integer", "description": "For grow: synthesize this many interpolated sub-frames between each pair (recursive growth). Default 0 (none)."},
                    "tolerance": {"type": "number", "description": "Slack allowed beyond the neighbor bound before a candidate is judged contradictory. Default 0 (strict)."},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ---- the DREAM CATCHER: is this candidate consistent with the neighbors + self signed truth? ----
    def _judge(self, ent_id, cand_v, prev, cur, nxt, tol):
        pe = (prev.get("entities") or {}).get(ent_id)
        ne = (nxt.get("entities") or {}).get(ent_id)
        ce = (cur.get("entities") or {}).get(ent_id)
        # ground truth: if cur already has a SIGNED state for this entity, never override it.
        if ce and ce.get("signed"):
            if cand_v != _num(ce.get("v", cand_v)):
                return False, "contradicts a SIGNED record in the current frame"
            return False, "already signed (authoritative) — nothing to polish"
        # need both neighbors to bound an interpolation.
        if not (pe and ne):
            return False, "no bounding neighbors (entity missing in prev or next)"
        a, b = _num(pe.get("v", [])), _num(ne.get("v", []))
        if len(a) != len(b) or not a:
            return False, "neighbor states not comparable"
        lo = [min(a[i], b[i]) - tol for i in range(len(a))]
        hi = [max(a[i], b[i]) + tol for i in range(len(a))]
        if len(cand_v) != len(a):
            return False, "candidate dimensionality mismatch"
        if not _within(cand_v, lo, hi):
            return False, "outside the bound implied by prev->next (would over/undershoot the record)"
        return True, "consistent with both neighbors; no signed contradiction"

    def _conf(self, prev, nxt, ent_id):
        # confidence shrinks as the neighbors disagree more (bigger gap = more guesswork).
        pe = (prev.get("entities") or {}).get(ent_id); ne = (nxt.get("entities") or {}).get(ent_id)
        try:
            a, b = _num(pe["v"]), _num(ne["v"])
            d = sum((a[i] - b[i]) ** 2 for i in range(len(a))) ** 0.5
            return round(max(0.4, 1.0 / (1.0 + d * 0.05)), 3)
        except Exception:
            return 0.5

    def sharpen(self, prev, cur, nxt, candidates, tol):
        prev = prev or {"entities": {}}; nxt = nxt or {"entities": {}}; cur = cur or {"entities": {}}
        ts = cur.get("ts")
        # time fraction for the interpolation (default midpoint if no ts).
        f = 0.5
        try:
            f = (ts - prev["ts"]) / (nxt["ts"] - prev["ts"])
            f = max(0.0, min(1.0, f))
        except Exception:
            pass
        kept, rejected = [], []
        # 1) host-LLM candidates (if any) — filtered as-is.
        for c in (candidates or []):
            eid = c.get("id"); v = _num(c.get("v", []))
            ok, why = self._judge(eid, v, prev, cur, nxt, tol)
            (kept if ok else rejected).append({"id": eid, "v": v, "kind": c.get("kind", "state"),
                                               "source": "llm", "note": c.get("note", ""),
                                               "generated": True, "confidence": self._conf(prev, nxt, eid),
                                               "reason": why})
        # 2) deterministic interpolation: tween every entity present in both neighbors + absent/unsigned in cur.
        # Only defer to a KEPT llm candidate; if the llm glitched (rejected), interp still gets to try.
        proposed_ids = set((prev.get("entities") or {})) & set((nxt.get("entities") or {}))
        kept_ids = {k["id"] for k in kept}
        for eid in sorted(proposed_ids):
            if eid in kept_ids:
                continue
            a = _num(prev["entities"][eid].get("v", [])); b = _num(nxt["entities"][eid].get("v", []))
            if len(a) != len(b) or not a:
                continue
            v = [round(x, 4) for x in _interp(a, b, f)]
            ok, why = self._judge(eid, v, prev, cur, nxt, tol)
            (kept if ok else rejected).append({"id": eid, "v": v, "kind": prev["entities"][eid].get("kind", "state"),
                                               "source": "interp", "generated": True,
                                               "confidence": self._conf(prev, nxt, eid), "reason": why})
        # 3) merge — additive dream layer; signed/original entities untouched.
        merged = {"ts": ts, "entities": dict(cur.get("entities") or {}),
                  "dream": [k for k in kept]}
        for k in kept:
            if k["id"] not in merged["entities"]:   # never overwrite existing (incl. signed)
                merged["entities"][k["id"]] = {"v": k["v"], "kind": k["kind"], "signed": False, "generated": True}
        return {"kept": kept, "rejected": rejected, "merged": merged,
                "preserved_signed": [eid for eid, e in (cur.get("entities") or {}).items() if e.get("signed")]}

    def grow(self, frames, subdivide, tol):
        out_frames, total_kept, total_rej = [], 0, 0
        n = len(frames)
        for i, cur in enumerate(frames):
            if i == 0 or i == n - 1:
                out_frames.append({"ts": cur.get("ts"), "entities": cur.get("entities", {}), "dream": [], "edge": True})
                continue
            r = self.sharpen(frames[i - 1], cur, frames[i + 1], None, tol)
            total_kept += len(r["kept"]); total_rej += len(r["rejected"])
            out_frames.append(r["merged"])
        # recursive growth: synthesize finer sub-frames between each pair, each consistency-filtered.
        subframes = []
        if subdivide and subdivide > 0:
            for i in range(n - 1):
                a, b = frames[i], frames[i + 1]
                for s in range(1, subdivide + 1):
                    f = s / (subdivide + 1)
                    ts = None
                    try: ts = a["ts"] + (b["ts"] - a["ts"]) * f
                    except Exception: pass
                    sub = {"ts": ts, "entities": {}}
                    r = self.sharpen(a, sub, b, None, tol)
                    sub_merged = r["merged"]; sub_merged["synthetic"] = True; sub_merged["between"] = [i, i + 1]
                    subframes.append(sub_merged)
                    total_kept += len(r["kept"])
        return {"frames": out_frames, "subframes": subframes,
                "stats": {"input_frames": n, "interior_sharpened": max(0, n - 2),
                          "detail_kept": total_kept, "detail_rejected": total_rej,
                          "subframes_grown": len(subframes)}}

    # ---- COMPETING ENGINES: each proposes detail; the dream catcher accepts only non-conflicting
    #      proposals (a conflict = "a glitch in the matrix"); a judge scores them; losers are nudged
    #      toward the winner each pass = recursive automated improvement. Merge all winners = build
    #      out the world frame. -----------------------------------------------------------------------
    def _engine_propose(self, name, a, b, f, aggr):
        if name == "interp":  ff = f
        elif name == "ease":  ff = f * f * (3 - 2 * f)                  # smoothstep
        elif name == "hold":  ff = 0.0 if f < 0.5 else 1.0             # nearest neighbor
        elif name == "extrap": ff = f + aggr                           # overshoot by aggr (glitch-prone)
        else: ff = f
        return [round(x, 4) for x in _interp(a, b, ff)]

    def compete(self, frames, passes, tol):
        engines = {"interp": {"aggr": 0.0}, "ease": {"aggr": 0.0},
                   "hold": {"aggr": 0.0}, "extrap": {"aggr": 0.7}}   # extrap starts glitch-prone; it improves
        board = {e: {"kept": 0, "glitches": 0, "wins": 0, "score": 0.0} for e in engines}
        history, n = [], len(frames)
        final_frames = None
        for p in range(max(1, passes)):
            tally = {e: {"kept": 0, "glitches": 0, "wins": 0} for e in engines}
            glitch_log, built = [], []
            for i, cur in enumerate(frames):
                if i == 0 or i == n - 1:
                    built.append({"ts": cur.get("ts"), "entities": cur.get("entities", {}), "dream": [], "edge": True})
                    continue
                prev, nxt = frames[i - 1], frames[i + 1]
                try:
                    f = max(0.0, min(1.0, (cur["ts"] - prev["ts"]) / (nxt["ts"] - prev["ts"])))
                except Exception:
                    f = 0.5
                merged = {"ts": cur.get("ts"), "entities": dict(cur.get("entities") or {}), "dream": []}
                ids = set((prev.get("entities") or {})) & set((nxt.get("entities") or {}))
                for eid in sorted(ids):
                    ce = (cur.get("entities") or {}).get(eid)
                    if ce and ce.get("signed"):
                        continue  # immutable ground truth — engines don't touch it
                    a = _num(prev["entities"][eid].get("v", [])); b = _num(nxt["entities"][eid].get("v", []))
                    if len(a) != len(b) or not a:
                        continue
                    winners = []  # (engine, v, conf)
                    for ename, cfg in engines.items():
                        v = self._engine_propose(ename, a, b, f, cfg["aggr"])
                        ok, why = self._judge(eid, v, prev, cur, nxt, tol)
                        if ok:
                            tally[ename]["kept"] += 1
                            winners.append((ename, v, self._conf(prev, nxt, eid)))
                        else:
                            tally[ename]["glitches"] += 1
                            glitch_log.append({"frame": i, "entity": eid, "engine": ename, "reason": why})
                    if winners:
                        # the winner is the consistent engine with the best standing score (tie -> confidence).
                        winners.sort(key=lambda w: (board[w[0]]["score"], w[2]), reverse=True)
                        we, wv, wc = winners[0]
                        tally[we]["wins"] += 1
                        merged["entities"][eid] = {"v": wv, "kind": prev["entities"][eid].get("kind", "state"),
                                                   "signed": False, "generated": True, "by": we, "confidence": wc}
                        merged["dream"].append({"id": eid, "v": wv, "by": we, "confidence": wc})
                built.append(merged)
            # JUDGE + accumulate the scoreboard
            for e in engines:
                board[e]["kept"] += tally[e]["kept"]; board[e]["glitches"] += tally[e]["glitches"]
                board[e]["wins"] += tally[e]["wins"]
                board[e]["score"] = board[e]["kept"] * 2 + board[e]["wins"] - board[e]["glitches"]
            ranked = sorted(board.items(), key=lambda kv: kv[1]["score"], reverse=True)
            winner = ranked[0][0]
            # AUTONOMOUS IMPROVEMENT: nudge every engine's aggressiveness toward the winner's (losers
            # that glitch a lot converge toward consistent behavior — glitches shrink each pass).
            target = engines[winner]["aggr"]
            adjustments = {}
            for e in engines:
                if e == winner:
                    continue
                old = engines[e]["aggr"]
                engines[e]["aggr"] = round(old + (target - old) * 0.5, 4)
                if abs(engines[e]["aggr"] - old) > 1e-9:
                    adjustments[e] = {"from": old, "to": engines[e]["aggr"]}
            history.append({"pass": p, "winner": winner,
                            "scoreboard": {e: dict(board[e]) for e in engines},
                            "glitches_this_pass": sum(tally[e]["glitches"] for e in engines),
                            "adjustments": adjustments})
            final_frames = built
        return {"frames": final_frames, "passes": history,
                "winner": history[-1]["winner"] if history else None,
                "engines_final": {e: engines[e]["aggr"] for e in engines},
                "stats": {"input_frames": n,
                          "glitches_first_pass": history[0]["glitches_this_pass"] if history else 0,
                          "glitches_last_pass": history[-1]["glitches_this_pass"] if history else 0}}

    def _load_recording(self, path):
        """Build frames from a CommonsShow record dir: residents' positions per beat = entities."""
        path = os.path.expanduser(path)
        mpath = os.path.join(path, "manifest.json")
        frames = []
        if os.path.exists(mpath):
            man = json.loads(open(mpath).read())
            for b in man.get("beats", []):
                ents = {}
                for r in ((b.get("receipts") or {}).get("residents") or []):
                    pos = r.get("pos") or {}
                    if isinstance(pos, dict) and "x" in pos:
                        ents["res:" + str(r.get("from") or r.get("name"))] = {
                            "v": [pos.get("x", 0), pos.get("y", 0), pos.get("z", 0)], "kind": "resident", "signed": False}
                # signed events at this beat pin authoritative facts (immutable)
                for s in ((b.get("receipts") or {}).get("signed") or []):
                    ents["sig:" + str(s.get("sig8"))] = {"v": [float(s.get("ts") or 0)], "kind": s.get("kind", "event"), "signed": True}
                frames.append({"ts": b.get("t") if b.get("t") is not None else b.get("i"), "entities": ents})
        return frames

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "demo").strip().lower()
        tol = float(kwargs.get("tolerance") or 0.0)

        if action == "sharpen":
            r = self.sharpen(kwargs.get("prev"), kwargs.get("cur"), kwargs.get("next"),
                             kwargs.get("candidates"), tol)
            return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "sharpen",
                               "status": "success", "kept": r["kept"], "rejected": r["rejected"],
                               "merged_frame": r["merged"], "preserved_signed": r["preserved_signed"],
                               "persona_directive": ("Explain that you POLISHED the frame: list what generated detail "
                                "was kept (consistent with both neighbors) vs rejected (would contradict the record), "
                                "and stress the original signed resolution was preserved, never overwritten — only "
                                "in-between detail was added.")}, indent=2)

        if action == "grow":
            frames = kwargs.get("frames")
            if isinstance(frames, str):
                try: frames = json.loads(frames)
                except Exception: frames = None
            if not frames and kwargs.get("recording"):
                frames = self._load_recording(kwargs["recording"])
            if not frames or len(frames) < 3:
                return json.dumps({"status": "error", "error": "need >=3 frames (inline 'frames' or a 'recording' dir) to grow interior frames."})
            r = self.grow(frames, int(kwargs.get("subdivide") or 0), tol)
            return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "grow",
                               "status": "success", "stats": r["stats"],
                               "frames": r["frames"], "subframes": r["subframes"],
                               "persona_directive": ("Report the recording grew in fidelity: how many interior frames "
                                "were sharpened, how much detail was kept vs rejected by the dream catcher, and how "
                                "many finer sub-frames were synthesized — all bounded by the signed neighbors so "
                                "nothing contradicts the record. Initial resolution preserved; only polished.")}, indent=2)

        if action == "compete":
            frames = kwargs.get("frames")
            if isinstance(frames, str):
                try: frames = json.loads(frames)
                except Exception: frames = None
            if not frames and kwargs.get("recording"):
                frames = self._load_recording(kwargs["recording"])
            if not frames or len(frames) < 3:
                return json.dumps({"status": "error", "error": "need >=3 frames (inline 'frames' or a 'recording' dir) for engines to compete."})
            r = self.compete(frames, int(kwargs.get("passes") or 3), tol)
            return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "compete",
                               "status": "success", "winner": r["winner"], "stats": r["stats"],
                               "engines_final": r["engines_final"], "passes": r["passes"], "frames": r["frames"],
                               "persona_directive": ("Narrate the competition: multiple engines proposed detail, the "
                                "dream catcher accepted only the non-conflicting proposals (conflicts = glitches in the "
                                "matrix), a judge scored them, and the losers were nudged toward the winner each pass — "
                                "so glitches shrank from the first pass to the last while the merged frame gained "
                                "non-conflicting resolution. Report the winner, the glitch drop, and that the world's "
                                "established frames were built out without ever contradicting the signed record.")}, indent=2)

        # demo / self-test — prove a consistent tween is kept and a contradiction is rejected.
        prev = {"ts": 0, "entities": {"pip": {"v": [0, 0, 0], "kind": "resident", "signed": False}}}
        cur  = {"ts": 1, "entities": {}}
        nxt  = {"ts": 2, "entities": {"pip": {"v": [10, 0, 0], "kind": "resident", "signed": False}}}
        # an LLM candidate that OVERSHOOTS (teleport past the next frame) must be rejected; an in-bound one kept.
        cands = [{"id": "pip", "v": [99, 0, 0], "kind": "resident", "note": "wild guess"}]
        r1 = self.sharpen(prev, cur, nxt, cands, tol)
        # signed-immutability check: cur has a SIGNED pip; any different candidate must be rejected.
        cur2 = {"ts": 1, "entities": {"pip": {"v": [5, 0, 0], "kind": "resident", "signed": True}}}
        r2 = self.sharpen(prev, cur2, nxt, [{"id": "pip", "v": [5.0001, 0, 0]}], tol)
        interp_kept = any(k["source"] == "interp" and k["id"] == "pip" for k in r1["kept"])
        overshoot_rejected = any(rj["id"] == "pip" and rj["source"] == "llm" for rj in r1["rejected"])
        signed_protected = (len(r2["kept"]) == 0 and "pip" in r2["preserved_signed"])
        ok = interp_kept and overshoot_rejected and signed_protected
        return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "demo",
                           "status": "success" if ok else "degraded", "self_test_pass": ok,
                           "interp_tween_kept": interp_kept, "overshoot_rejected": overshoot_rejected,
                           "signed_resolution_protected": signed_protected,
                           "example_kept": r1["kept"], "example_rejected": r1["rejected"],
                           "persona_directive": ("Show the user the dream catcher working: a midpoint tween between two "
                            "frames was KEPT (consistent), an overshoot 'dream' was REJECTED, and a signed frame was "
                            "left untouched. EZsharpen grows fidelity only where the record allows.")}, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
