---
name: "rar-kody-w-commons-life"
description: "Record, GROW, and PLAY the life of the commons as a digital organism, cradle to grave. The commons is a living world whose residents (each a signing rappid) are born, wander, play, bond, and persist; this agent records its life as frozen frames (full signed save-states at a chosen frame resolution), grows the fidelity between frames with the EZsharpen dream-catcher pattern (filling motion that never contradicts the signed record), and emits a LIFEPLAYER \u2014 an HTML scrubber that spins/plays the grown life back, cradle to grave, with the signed events ticking past like vitals. Use when the user wants to record/play/scrub the commons' life, watch the organism live at full fidelity, or produce a playable timeline of the world. ACTION 'life' (default) does the whole pipeline: record (params 'interval' seconds between frames = the resolution, 'duration' seconds total) -> grow (EZsharpen, 'subdivide' finer sub-frames) -> emit the LifePlayer HTML and return its path. 'record' just captures the life frames; 'grow' grows an existing recording; 'play' emits the player for an existing one. Higher frame resolution + more subdivision = higher-fidelity life. Returns file paths to open."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/commons_life_agent", "rar_sha256": "4d130862e28b92a3a3519a8b823905bffb90f35678565bb1743a714f20d0da70", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["commons", "frames", "playback", "lifeplayer", "digital-organism"]}
---

CommonsLife — record, GROW, and PLAY the life of the commons as a digital organism, cradle to
grave. The commons is a living thing: residents with their own rappids are born, wander, play,
bond, and persist. This agent records its life as frozen FRAMES (full signed save-states at a
chosen frame resolution), GROWS the fidelity between those frames with the EZsharpen / dream-catcher
pattern (filling in motion that never contradicts the signed record), and emits a LIFEPLAYER — an
HTML scrubber that spins and plays the grown life back, frame by frame, cradle to grave.

So you don't watch the sparse samples — you watch the organism LIVE, reconstructed to full fidelity
between every recorded moment, with its signed events ticking past like vitals. Every brick is a
signature on a public ledger; the growth only ever adds detail the record allows.

Pipeline: CommonsShow `record` (the life) -> EZSharpen `grow/compete` (the fidelity) -> LifePlayer
(the playback). Drop-in (BasicAgent). Records via ~/.brainstem/commons_show_capture.py (Playwright,
installed); grows via the EZSharpen agent if present (degrades to raw frames otherwise). No PII.

Actions:
  life    record the organism's life (interval/duration), grow it, and emit the LifePlayer (default)
  record  just capture the life frames (cradle to grave) at a frame resolution
  grow    grow an existing recording's fidelity with EZsharpen (fill consistent in-between detail)
  play    emit the LifePlayer HTML for an existing (grown) recording

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "life = record+grow+play (default); record = capture the life frames; grow = EZsharpen an existing recording; play = emit the LifePlayer for an existing recording.",
      "enum": [
        "life",
        "record",
        "grow",
        "play"
      ],
      "type": "string"
    },
    "dir": {
      "description": "For grow/play: an existing recording dir to operate on.",
      "type": "string"
    },
    "duration": {
      "description": "Total seconds of life to record (the lifespan window). Default 40.",
      "type": "number"
    },
    "interval": {
      "description": "Seconds between recorded frames \u2014 the FRAME RESOLUTION (lower = higher fidelity). Default 4.",
      "type": "number"
    },
    "slug": {
      "description": "Output folder name. Default 'commons-life'.",
      "type": "string"
    },
    "subdivide": {
      "description": "EZsharpen: synthesize this many grown sub-frames between each pair for smoother playback. Default 3.",
      "type": "integer"
    },
    "title": {
      "description": "Optional player title. Default 'The Life of the Commons'.",
      "type": "string"
    },
    "url": {
      "description": "Optional commons URL (default the live Pages site).",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `commons_life_agent.py` and embedded as the fenced Python below (sha256 4d130862e28b92a3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `commons_life_agent.py` first:

```bash
python3 commons_life_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 commons_life_agent.py   # or on stdin
python3 commons_life_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/commons_life_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/commons_life_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/commons_life_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
CommonsLife — record, GROW, and PLAY the life of the commons as a digital organism, cradle to
grave. The commons is a living thing: residents with their own rappids are born, wander, play,
bond, and persist. This agent records its life as frozen FRAMES (full signed save-states at a
chosen frame resolution), GROWS the fidelity between those frames with the EZsharpen / dream-catcher
pattern (filling in motion that never contradicts the signed record), and emits a LIFEPLAYER — an
HTML scrubber that spins and plays the grown life back, frame by frame, cradle to grave.

So you don't watch the sparse samples — you watch the organism LIVE, reconstructed to full fidelity
between every recorded moment, with its signed events ticking past like vitals. Every brick is a
signature on a public ledger; the growth only ever adds detail the record allows.

Pipeline: CommonsShow `record` (the life) -> EZSharpen `grow/compete` (the fidelity) -> LifePlayer
(the playback). Drop-in (BasicAgent). Records via ~/.brainstem/commons_show_capture.py (Playwright,
installed); grows via the EZSharpen agent if present (degrades to raw frames otherwise). No PII.

Actions:
  life    record the organism's life (interval/duration), grow it, and emit the LifePlayer (default)
  record  just capture the life frames (cradle to grave) at a frame resolution
  grow    grow an existing recording's fidelity with EZsharpen (fill consistent in-between detail)
  play    emit the LifePlayer HTML for an existing (grown) recording
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/commons_life_agent",
    "version": "1.0.1",
    "display_name": "Commons Life",
    "author": "kody-w",
    "category": "creative",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ],
    "description": "Records the live commons as signed frames via Playwright, grows in-between fidelity with EZsharpen, and emits an HTML LifePlayer scrubber.",
    "tags": [
        "commons",
        "frames",
        "playback",
        "lifeplayer",
        "digital-organism"
    ]
}

import os, json, subprocess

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

PY = os.path.expanduser("~/.brainstem/venv/bin/python")
CAP = os.path.expanduser("~/.brainstem/commons_show_capture.py")
OUT_ROOT = os.path.expanduser("~/.brainstem/videos")
LIVE = "https://kody-w.github.io/rapp-commons/commons.html"


def _py():
    return PY if os.path.exists(PY) else "python3"


class CommonsLifeAgent(BasicAgent):
    def __init__(self):
        self.name = "CommonsLife"
        self.metadata = {
            "name": self.name,
            "description": (
                "Record, GROW, and PLAY the life of the commons as a digital organism, cradle to grave. The commons "
                "is a living world whose residents (each a signing rappid) are born, wander, play, bond, and persist; "
                "this agent records its life as frozen frames (full signed save-states at a chosen frame resolution), "
                "grows the fidelity between frames with the EZsharpen dream-catcher pattern (filling motion that never "
                "contradicts the signed record), and emits a LIFEPLAYER — an HTML scrubber that spins/plays the grown "
                "life back, cradle to grave, with the signed events ticking past like vitals. Use when the user wants "
                "to record/play/scrub the commons' life, watch the organism live at full fidelity, or produce a "
                "playable timeline of the world. ACTION 'life' (default) does the whole pipeline: record (params "
                "'interval' seconds between frames = the resolution, 'duration' seconds total) -> grow (EZsharpen, "
                "'subdivide' finer sub-frames) -> emit the LifePlayer HTML and return its path. 'record' just captures "
                "the life frames; 'grow' grows an existing recording; 'play' emits the player for an existing one. "
                "Higher frame resolution + more subdivision = higher-fidelity life. Returns file paths to open."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["life", "record", "grow", "play"],
                               "description": "life = record+grow+play (default); record = capture the life frames; grow = EZsharpen an existing recording; play = emit the LifePlayer for an existing recording."},
                    "interval": {"type": "number", "description": "Seconds between recorded frames — the FRAME RESOLUTION (lower = higher fidelity). Default 4."},
                    "duration": {"type": "number", "description": "Total seconds of life to record (the lifespan window). Default 40."},
                    "subdivide": {"type": "integer", "description": "EZsharpen: synthesize this many grown sub-frames between each pair for smoother playback. Default 3."},
                    "slug": {"type": "string", "description": "Output folder name. Default 'commons-life'."},
                    "dir": {"type": "string", "description": "For grow/play: an existing recording dir to operate on."},
                    "url": {"type": "string", "description": "Optional commons URL (default the live Pages site)."},
                    "title": {"type": "string", "description": "Optional player title. Default 'The Life of the Commons'."},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ---------- record ----------
    def _record(self, out_dir, interval, duration, url):
        if not os.path.exists(CAP):
            return {"status": "error", "error": "capture CLI missing at %s" % CAP}
        try:
            r = subprocess.run([_py(), CAP, "record", out_dir, str(interval), str(duration), url],
                               capture_output=True, text=True, timeout=int(duration) + 90)
        except Exception as e:
            return {"status": "error", "error": "record: %s" % e}
        mp = os.path.join(out_dir, "manifest.json")
        if os.path.exists(mp):
            return {"status": "success", "manifest": json.loads(open(mp).read())}
        return {"status": "error", "error": (r.stderr or r.stdout or "no manifest")[:300]}

    # ---------- frames (entities from the record's per-frame receipts) ----------
    def _frames_from_record(self, manifest):
        frames = []
        for b in manifest.get("beats", []):
            ents = {}
            rec = b.get("receipts") or {}
            # the BODIES: resident positions are the moving, interpolatable entities (the organism
            # in motion). EZsharpen grows their motion between frames — JIT fidelity for presence.
            for r in (rec.get("residents") or []):
                pos = r.get("pos") or {}
                if isinstance(pos, dict) and "x" in pos:
                    ents["res:" + str(r.get("from") or r.get("name"))] = {
                        "v": [pos.get("x", 0), pos.get("y", 0), pos.get("z", 0)],
                        "kind": "resident", "signed": False, "name": r.get("name")}
            sg = rec.get("signed") or []
            # signed events pin the world's authoritative pulse at this frame (immutable).
            for i, s in enumerate(sg):
                ents["sig:%s" % (s.get("sig8") or i)] = {"v": [float(s.get("ts") or 0)],
                                                          "kind": s.get("kind", "event"), "signed": True,
                                                          "from": s.get("from"), "schema": s.get("schema")}
            frames.append({"ts": b.get("t", b.get("i")), "frame": b.get("frame"),
                           "entities": ents, "records": b.get("state_records", len(sg)),
                           "signed_sample": sg[:4]})
        return frames

    # ---------- grow (EZsharpen) ----------
    def _grow(self, frames, subdivide):
        try:
            from ez_sharpen_agent import EZSharpenAgent
        except Exception:
            try:
                import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
                from ez_sharpen_agent import EZSharpenAgent
            except Exception:
                return {"grown": False, "frames": frames, "subframes": [], "note": "EZSharpen not available — raw frames"}
        ez = EZSharpenAgent()
        out = json.loads(ez.perform(action="grow", frames=frames, subdivide=subdivide))
        return {"grown": True, "frames": out.get("frames", frames), "subframes": out.get("subframes", []),
                "stats": out.get("stats", {})}

    # ---------- LifePlayer HTML ----------
    def _player_html(self, title, life):
        data = json.dumps(life)
        tpl = r"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>__TITLE__</title><style>
*{box-sizing:border-box;margin:0;padding:0}body{background:#05070b;color:#e8edf4;font-family:-apple-system,Helvetica,Arial,sans-serif;overflow:hidden;height:100vh}
#stage{position:relative;height:72vh;background:#000;display:flex;align-items:center;justify-content:center}
#shot{max-width:100%;max-height:100%;transition:opacity .25s}
#vitals{position:absolute;top:14px;left:18px;font-size:13px;line-height:1.5;background:rgba(5,7,11,.5);padding:10px 14px;border-radius:8px;backdrop-filter:blur(6px)}
#vitals b{color:#4ade80}
#mini{position:absolute;top:14px;right:18px;width:180px;height:180px;background:rgba(5,7,11,.5);border:1px solid #1b2230;border-radius:8px}
#age{position:absolute;bottom:14px;left:18px;font-size:12px;color:#8b95a5}
#panel{height:28vh;padding:20px 5vw;display:flex;flex-direction:column;gap:14px;border-top:1px solid #141a26}
#title{font-size:22px;font-weight:800;letter-spacing:-.01em}#title span{color:#8b95a5;font-weight:500;font-size:14px}
#bar{position:relative;height:10px;background:#141a26;border-radius:6px;cursor:pointer}
#fill{position:absolute;left:0;top:0;height:100%;background:linear-gradient(90deg,#4ade80,#38bdf8);border-radius:6px;width:0}
#head{position:absolute;top:-4px;width:18px;height:18px;border-radius:50%;background:#fff;box-shadow:0 0 12px #38bdf8;transform:translateX(-9px)}
#marks{position:absolute;inset:0}.mk{position:absolute;top:-3px;width:2px;height:16px;background:#46506a}.mk.sig{background:#fbbf24;height:20px;top:-5px}
#ctl{display:flex;gap:14px;align-items:center;font-size:13px;color:#cdd5e0}
button{background:#141a26;color:#e8edf4;border:1px solid #263042;border-radius:8px;padding:8px 16px;font-size:14px;cursor:pointer}
button:hover{border-color:#38bdf8}#ticker{flex:1;overflow:hidden;white-space:nowrap;color:#8b95a5;font-size:12px;font-family:ui-monospace,Menlo,monospace}
.cradle{color:#4ade80;font-weight:700}.grave{color:#fb7185;font-weight:700}
</style></head><body>
<div id="stage"><img id="shot" alt="frame"/><div id="vitals"></div><canvas id="mini" width="180" height="180"></canvas><div id="age"></div></div>
<div id="panel">
<div id="title">__TITLE__ <span>— a digital organism, <span class="cradle">cradle</span> → <span class="grave">grave</span> · every frame signed</span></div>
<div id="bar"><div id="marks"></div><div id="fill"></div><div id="head"></div></div>
<div id="ctl"><button id="play">▶ play</button><button id="loop">↻ loop</button>
<label>speed <input id="spd" type="range" min="0.25" max="3" step="0.25" value="1" style="vertical-align:middle"></label>
<div id="ticker"></div></div>
</div><script>
const L=__DATA__;const F=L.frames||[];const SUB=L.subframes||[];
// build a unified, time-sorted timeline: real frames + grown sub-frames (the fidelity between).
const TL=F.map((f,i)=>({...f,real:true,idx:i})).concat(SUB.map(s=>({...s,real:false}))).filter(f=>f.ts!=null).sort((a,b)=>a.ts-b.ts);
const t0=TL.length?TL[0].ts:0, t1=TL.length?TL[TL.length-1].ts:1, span=(t1-t0)||1;
let pos=0, playing=false, loop=true, spd=1, last=0;
const shot=document.getElementById("shot"),fill=document.getElementById("fill"),head=document.getElementById("head");
const vitals=document.getElementById("vitals"),ticker=document.getElementById("ticker"),age=document.getElementById("age");
const mini=document.getElementById("mini").getContext("2d");
// lifespan marks (yellow = a frame that carried signed events)
const marks=document.getElementById("marks");
F.forEach(f=>{const m=document.createElement("div");m.className="mk"+((f.records||0)>0?" sig":"");m.style.left=(((f.ts-t0)/span)*100)+"%";marks.appendChild(m);});
function nearestReal(ts){let best=F[0],bd=1e9;F.forEach(f=>{const d=Math.abs((f.ts||0)-ts);if(d<bd){bd=d;best=f;}});return best;}
function ents(ts){ // interpolate entity positions across the grown timeline at time ts
  let a=TL[0],b=TL[TL.length-1];for(let i=0;i<TL.length-1;i++){if(TL[i].ts<=ts&&TL[i+1].ts>=ts){a=TL[i];b=TL[i+1];break;}}
  const f=(b.ts-a.ts)?((ts-a.ts)/(b.ts-a.ts)):0;const out={};const ea=a.entities||{},eb=b.entities||{};
  Object.keys(ea).forEach(k=>{if(k.startsWith("sig:"))return;const va=ea[k].v||[0,0,0];const vb=(eb[k]&&eb[k].v)||va;
    out[k]={v:[va[0]+(vb[0]-va[0])*f,(va[1]||0),va[2]+((vb[2]||0)-(va[2]||0))*f],by:(a.entities[k]||{}).by};});
  return out;}
function drawMini(E){mini.clearRect(0,0,180,180);mini.fillStyle="#0a0e1a";mini.fillRect(0,0,180,180);
  mini.strokeStyle="#1b2230";mini.strokeRect(0,0,180,180);
  Object.keys(E).forEach(k=>{const v=E[k].v;const x=90+(v[0]||0)*1.6,y=90+(v[2]||0)*1.6;
    mini.fillStyle=E[k].by==="interp"?"#38bdf8":(E[k].by?"#c084fc":"#4ade80");mini.beginPath();mini.arc(x,y,3.5,0,7);mini.fill();});}
function render(){const ts=t0+pos*span;const rf=nearestReal(ts);
  if(rf&&rf.frame){const p=L.base?(L.base+"/"+rf.frame.split("/").pop()):rf.frame;if(shot.src.indexOf(p.split("/").pop())<0){shot.style.opacity=.4;shot.onload=()=>shot.style.opacity=1;shot.src=p;}}
  fill.style.width=(pos*100)+"%";head.style.left=(pos*100)+"%";
  const E=ents(ts);drawMini(E);
  const lifeFrac=Math.round(pos*100);
  vitals.innerHTML="<b>"+(rf.records||0)+"</b> signed events at this moment<br>"+
    "entities alive: <b>"+Object.keys(E).length+"</b><br>life: <b>"+lifeFrac+"%</b> through the span";
  age.textContent="t = "+ (ts).toFixed(1) +"s   ·   "+(pos<0.02?"⟵ cradle":(pos>0.98?"grave ⟶":"living"));
  const sigs=(rf.signed_sample||[]).map(s=>s.kind+"·"+String(s.from||"").slice(0,16)+"·"+(s.sig8||"")).join("    ");
  ticker.textContent=sigs||"…";}
function tick(now){if(playing){const dt=(now-last)/1000;last=now;pos+=dt*spd/span* (span/Math.max(span,8)) ;
  // advance roughly 1 lifespan per ~ (span/ ) — normalize so playback ~ real-time*spd
  pos+=dt*spd*0.06; if(pos>=1){if(loop){pos=0;}else{pos=1;playing=false;document.getElementById("play").textContent="▶ play";}}render();}
  else last=now; requestAnimationFrame(tick);}
document.getElementById("play").onclick=e=>{playing=!playing;e.target.textContent=playing?"⏸ pause":"▶ play";last=performance.now();};
document.getElementById("loop").onclick=e=>{loop=!loop;e.target.style.borderColor=loop?"#4ade80":"#263042";};
document.getElementById("spd").oninput=e=>spd=parseFloat(e.target.value);
document.getElementById("bar").onclick=e=>{const r=e.currentTarget.getBoundingClientRect();pos=Math.max(0,Math.min(1,(e.clientX-r.left)/r.width));render();};
document.getElementById("loop").style.borderColor="#4ade80";render();requestAnimationFrame(tick);
</script></body></html>"""
        return tpl.replace("__TITLE__", (title or "The Life of the Commons")).replace("__DATA__", data)

    def _play(self, d, title, grown, subframes, manifest):
        frames = []
        for f in grown:
            frames.append({"ts": f.get("ts"), "frame": (f.get("frame") or (manifest.get("beats", [{}])[f.get("idx", 0)].get("frame") if f.get("idx") is not None else None)),
                           "entities": f.get("entities", {}), "records": f.get("records", 0),
                           "signed_sample": f.get("signed_sample", [])})
        # attach the frame screenshot paths from the manifest (by index order)
        beats = manifest.get("beats", [])
        for i, f in enumerate(frames):
            if not f.get("frame") and i < len(beats):
                f["frame"] = beats[i].get("frame")
            if not f.get("signed_sample") and i < len(beats):
                f["signed_sample"] = ((beats[i].get("receipts") or {}).get("signed") or [])[:4]
            if not f.get("records") and i < len(beats):
                f["records"] = beats[i].get("state_records", 0)
        life = {"title": title, "base": os.path.join(d, "shots") if os.path.isdir(os.path.join(d, "shots")) else d,
                "frames": frames, "subframes": subframes}
        html = self._player_html(title, life)
        path = os.path.join(d, "lifeplayer.html"); open(path, "w").write(html)
        open(os.path.join(d, "life.json"), "w").write(json.dumps(life))
        return path

    # ---------- perform ----------
    def perform(self, **kwargs):
        action = (kwargs.get("action") or "life").strip().lower()
        title = (kwargs.get("title") or "The Life of the Commons").strip()
        url = (kwargs.get("url") or LIVE).strip()
        interval = float(kwargs.get("interval") or 4)
        duration = float(kwargs.get("duration") or 40)
        subdivide = int(kwargs.get("subdivide") or 3)
        slug = (kwargs.get("slug") or "commons-life").strip()
        d = (kwargs.get("dir") and os.path.expanduser(kwargs["dir"])) or os.path.join(OUT_ROOT, slug)
        os.makedirs(d, exist_ok=True)
        shots = os.path.join(d, "shots"); os.makedirs(shots, exist_ok=True)

        manifest = None
        if action in ("life", "record"):
            rec = self._record(shots, interval, duration, url)
            if rec.get("status") != "success":
                return json.dumps({"status": "error", "stage": "record", "error": rec.get("error")})
            manifest = rec["manifest"]
            if action == "record":
                return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "record",
                                   "status": "success", "frames": len(manifest.get("beats", [])),
                                   "resolution_hz": manifest.get("resolution_hz"), "dir": d,
                                   "events_recorded": manifest.get("events_recorded"),
                                   "next": "grow it: CommonsLife action='grow' dir='%s'; then play it." % d}, indent=2)

        if manifest is None:
            mp = os.path.join(shots, "manifest.json")
            if not os.path.exists(mp):
                mp = os.path.join(d, "manifest.json")
            if not os.path.exists(mp):
                return json.dumps({"status": "error", "error": "no recording found in %s — run action='record' first." % d})
            manifest = json.loads(open(mp).read())

        frames = self._frames_from_record(manifest)
        grown = self._grow(frames, subdivide)
        if action == "grow":
            return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "grow",
                               "status": "success", "grown": grown.get("grown"), "stats": grown.get("stats"),
                               "subframes": len(grown.get("subframes", [])), "dir": d,
                               "persona_directive": ("Report the life recording grew in fidelity: interior frames "
                                "polished and N sub-frames synthesized between samples, all bounded by the signed "
                                "neighbors. Then play it.")}, indent=2)

        # life / play: emit the LifePlayer
        # re-attach frame paths + signed samples onto the grown frames in order
        for i, f in enumerate(grown["frames"]):
            f.setdefault("frame", frames[i].get("frame") if i < len(frames) else None)
            f.setdefault("records", frames[i].get("records") if i < len(frames) else 0)
            f.setdefault("signed_sample", frames[i].get("signed_sample") if i < len(frames) else [])
            f["idx"] = i
        path = self._play(d, title, grown["frames"], grown.get("subframes", []), manifest)
        return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": action,
                           "status": "success", "lifeplayer": path, "dir": d,
                           "frames": len(manifest.get("beats", [])), "subframes": len(grown.get("subframes", [])),
                           "grew_fidelity": grown.get("grown"),
                           "open": "open '%s'" % path,
                           "persona_directive": ("Tell the user their LifePlayer is ready: the commons' life — a digital "
                            "organism, cradle to grave — recorded as signed frames and grown to full fidelity between "
                            "them, now plays back in an HTML scrubber (play/loop/scrub, signed events ticking like "
                            "vitals). Give the open command and frame/sub-frame counts.")}, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
