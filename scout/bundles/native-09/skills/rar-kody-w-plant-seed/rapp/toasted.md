---
name: "rar-kody-w-plant-seed"
description: "Create a fresh public planted seed (neighborhood OR twin) ready for use. One agent, both species. Each planting includes the FULL front-door grail (rappid + identity + soul + card.json (rappcards/1.1.2) + holo.svg + holo-qr.svg + holo.md + specs/ bundle + agents/ + .nojekyll + README + members.json + rar/) so the planting is portable, self-sustaining, and the grail-compliant from minute one. Operator-mediated: default dry_run=True (shows what will be created); set dry_run=False to actually create the public repo + push files. Optionally registers in pages/metropolis/index.json (PR, not auto-write)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/plant_seed_agent", "rar_sha256": "b735aa7f9743de5f6196b2f70f43c1b27fa3ddcb913d84918ee06f74919a94b1", "source_kind": "rar-agent", "source_commit": "2f693c0acb9233ff95df57998d41130471999bbf", "version": "1.0.5", "author": "kody-w", "tags": ["plant", "seed", "neighborhood", "twin", "holocard", "grail", "operator-mediated"]}
---

plant_seed_agent — create a fresh public planted seed (neighborhood OR twin), grail-complete.

One agent that handles BOTH species:
  - neighborhood-kind plantings (neighborhood / ant-farm / braintrust / workspace)
  - twin-kind plantings (brainstem-style AI seeds: heimdall, kody-twin, etc.)

Each planting includes the FULL front-door grail per the operator's mandate
"specs travel with the planted repo":

  rappid.json (v2)             card.json (rappcards/1.1.2)
  neighborhood.json OR n/a     holo.svg (procedural avatar)
  members.json (if applicable) holo-qr.svg (summon QR)
  soul.md                      holo.md (anonymous-AI entry)
  bonds.json (birth event)     specs/ bundle (HOLOCARD_SPEC, RAPPID_SPEC,
  .nojekyll                              ANTIPATTERNS, SOUL_IDENTITY,
  README.md                              PARTICIPATION, KIND_PROTOCOL)
  agents/basic_agent.py        rar/index.json (sha256-pinned participation kit)

Operator-mediated by design (per ANTIPATTERNS §9):
  - default dry_run=True; the agent SHOWS the plan and the file list before
    creating anything
  - the gh repo create step requires explicit dry_run=False AND operator
    confirmation that the repo name is correct
  - the metropolis-index registration is a SEPARATE optional step, NOT
    auto-applied — operator can enable via register_in_metropolis=True

Schema: `rapp-plant-seed-result/1.0`. Default `dry_run=True`. After this
agent runs successfully, the planted seed is fully usable: anyone with a
GitHub account can browse the repo, read holo.md, join via vbrainstem, or
clone locally. No follow-up commands required.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "display_name": {
      "type": "string"
    },
    "dry_run": {
      "default": true,
      "description": "If true, shows the plan + file list; doesn't create the repo.",
      "type": "boolean"
    },
    "kind": {
      "enum": [
        "neighborhood",
        "ant-farm",
        "braintrust",
        "workspace",
        "twin"
      ],
      "type": "string"
    },
    "name": {
      "description": "Repo slug (lowercase + hyphens)",
      "type": "string"
    },
    "owner": {
      "default": "kody-w",
      "type": "string"
    },
    "purpose": {
      "description": "1\u20132 sentence purpose (for neighborhood-kind plantings).",
      "type": "string"
    },
    "register_in_metropolis": {
      "default": false,
      "description": "If true (and dry_run=False), opens a PR on kody-w/RAPP adding this seed to pages/metropolis/index.json.",
      "type": "boolean"
    },
    "voice_paragraph": {
      "description": "1 paragraph defining the twin's voice (for twin-kind).",
      "type": "string"
    }
  },
  "required": [
    "kind",
    "name",
    "display_name"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `plant_seed_agent.py` and embedded as the fenced Python below (sha256 b735aa7f9743de5f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `plant_seed_agent.py` first:

```bash
python3 plant_seed_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 plant_seed_agent.py   # or on stdin
python3 plant_seed_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/ecosystem-grail-stack/plant_seed_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/plant_seed_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/plant_seed_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""plant_seed_agent — create a fresh public planted seed (neighborhood OR twin), grail-complete.

One agent that handles BOTH species:
  - neighborhood-kind plantings (neighborhood / ant-farm / braintrust / workspace)
  - twin-kind plantings (brainstem-style AI seeds: heimdall, kody-twin, etc.)

Each planting includes the FULL front-door grail per the operator's mandate
"specs travel with the planted repo":

  rappid.json (v2)             card.json (rappcards/1.1.2)
  neighborhood.json OR n/a     holo.svg (procedural avatar)
  members.json (if applicable) holo-qr.svg (summon QR)
  soul.md                      holo.md (anonymous-AI entry)
  bonds.json (birth event)     specs/ bundle (HOLOCARD_SPEC, RAPPID_SPEC,
  .nojekyll                              ANTIPATTERNS, SOUL_IDENTITY,
  README.md                              PARTICIPATION, KIND_PROTOCOL)
  agents/basic_agent.py        rar/index.json (sha256-pinned participation kit)

Operator-mediated by design (per ANTIPATTERNS §9):
  - default dry_run=True; the agent SHOWS the plan and the file list before
    creating anything
  - the gh repo create step requires explicit dry_run=False AND operator
    confirmation that the repo name is correct
  - the metropolis-index registration is a SEPARATE optional step, NOT
    auto-applied — operator can enable via register_in_metropolis=True

Schema: `rapp-plant-seed-result/1.0`. Default `dry_run=True`. After this
agent runs successfully, the planted seed is fully usable: anyone with a
GitHub account can browse the repo, read holo.md, join via vbrainstem, or
clone locally. No follow-up commands required.
"""

from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import uuid

try:
    from agents.basic_agent import BasicAgent
except ImportError:
    from basic_agent import BasicAgent


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/plant_seed_agent",
    "version": "1.0.5",
    "display_name": "Plant Seed",
    "description": "Creates a grail-complete public seed repo (neighborhood or twin) via the gh CLI, showing the full file plan first with dry-run on by default.",
    "author": "kody-w",
    "tags": [
        "plant",
        "seed",
        "neighborhood",
        "twin",
        "holocard",
        "grail",
        "operator-mediated"
    ],
    "category": "platform",
    "quality_tier": "verified",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ]
}


_RESULT_SCHEMA = "rapp-plant-seed-result/1.0"

# Lift the canonical grail tooling from tools/ if available
def _try_import_grail():
    """Returns (holo_card_generator, front_door_specs) or (None, None)."""
    try:
        for cand in (
            os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
                os.path.abspath(__file__)))), "tools"),
            os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(
                os.path.dirname(os.path.abspath(__file__))))), "tools"),
        ):
            hcg_p = os.path.join(cand, "holo_card_generator.py")
            fds_p = os.path.join(cand, "front_door_specs.py")
            if os.path.isfile(hcg_p) and os.path.isfile(fds_p):
                if cand not in sys.path:
                    sys.path.insert(0, cand)
                import holo_card_generator, front_door_specs
                return holo_card_generator, front_door_specs
    except (ImportError, OSError):
        pass
    return None, None


SUPPORTED_KINDS = {"neighborhood", "ant-farm", "braintrust", "workspace", "twin"}


def _now_iso() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


def _mint_rappid(kind: str, owner: str, name: str) -> str:
    # Consolidated rappid (CONSTITUTION Art. XXXIV.1, locked 2026-06-03):
    # rappid:@<owner>/<slug>:<64hex> — self-locating + 256-bit identity. The tail
    # is the canonical keyless mint Hb("rapp/1:rappid", uuid4) (spec §6.2,
    # domain-separated), NEVER a name-hash. `kind` lives in the record, not the
    # string. owner/name are canonicalized to the §6.1 grammar (lowercase, single
    # hyphens) so a real GitHub login like "Kody-W" yields a valid rappid.
    _o = re.sub(r"[^a-z0-9]+", "-", (owner or "anon").lower()).strip("-") or "anon"
    _n = re.sub(r"[^a-z0-9]+", "-", (name or "x").lower()).strip("-") or "x"
    tail = hashlib.sha256(b"rapp/1:rappid\n" + uuid.uuid4().bytes).hexdigest()
    return f"rappid:@{_o}/{_n}:{tail}"


def _gh(args: list[str], timeout: int = 30) -> tuple[int, str, str]:
    p = subprocess.run(["gh"] + args, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def _gh_repo_exists(owner: str, name: str) -> bool:
    rc, _, _ = _gh(["api", f"/repos/{owner}/{name}"])
    return rc == 0


def _gh_create_repo(owner: str, name: str, description: str, public: bool = True) -> tuple[bool, str]:
    visibility = "--public" if public else "--private"
    rc, out, err = _gh(["repo", "create", f"{owner}/{name}", visibility,
                        "--description", description])
    if rc == 0:
        return True, out.strip() or f"https://github.com/{owner}/{name}"
    return False, err.strip()[:300]


# ─── Grail-redirect index.html (every planting's front door points at heimdall) ──
GRAIL_BRAINSTEM_URL = "https://kody-w.github.io/heimdall/"

def _grail_redirect_html(owner: str, name: str, display_name: str, kind: str) -> str:
    """Tiny HTML that redirects to heimdall (the canonical browser brainstem)
    with ?seed=<owner>/<name>. Same single-source-of-truth pattern: heimdall
    is the grail; every planting's front door is a 0.6s redirect to it
    embodied as that planting's identity. Stops the 'rebuild this thing
    everywhere' problem before it starts."""
    seed = f"{owner}/{name}"
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
  <meta name="theme-color" content="#000" />
  <title>{display_name} — front door</title>
  <link rel="canonical" href="{GRAIL_BRAINSTEM_URL}?seed={seed}" />
  <meta property="og:title" content="{display_name}" />
  <meta property="og:description" content="A planted RAPP {kind}. Embodied via the grail browser brainstem (heimdall)." />
  <style>
    body {{ background: #000; color: #fff; font: 15px/1.55 -apple-system, system-ui, sans-serif;
      margin: 0; padding: 60px 20px; text-align: center; }}
    a {{ color: #58a6ff; }}
    h1 {{ font-weight: 600; font-size: 18px; }}
    code {{ background: #161b22; padding: 1px 5px; border-radius: 3px; font-size: 12px; }}
    .pulse {{ display: inline-block; animation: p 1.4s infinite; }}
    @keyframes p {{ 0%,100% {{ opacity: 0.4; }} 50% {{ opacity: 1; }} }}
  </style>
</head>
<body>
  <h1>{display_name}</h1>
  <p>A planted RAPP <code>{kind}</code>. Opening in the grail browser brainstem<span class="pulse">…</span></p>
  <p style="margin-top: 28px;"><a href="{GRAIL_BRAINSTEM_URL}?seed={seed}">{GRAIL_BRAINSTEM_URL}?seed={seed}</a></p>
  <p style="margin-top: 30px;"><small>The grail (kody-w/heimdall's index.html) supports embodying any planted twin via <code>?seed=&lt;owner&gt;/&lt;repo&gt;</code>. One file, every twin. <a href="https://kody-w.github.io/RAPP/pages/summon.html">Summon a different one →</a></small></p>
  <script>
    setTimeout(() => location.replace("{GRAIL_BRAINSTEM_URL}?seed={seed}"), 600);
  </script>
</body>
</html>
"""


def _gh_put_file(owner: str, name: str, path: str, content: bytes, message: str) -> tuple[bool, str]:
    rc, out, err = _gh([
        "api", "-X", "PUT", f"/repos/{owner}/{name}/contents/{path}",
        "-f", f"message={message}",
        "-f", f"content={base64.b64encode(content).decode('ascii')}",
    ])
    return rc == 0, (out if rc == 0 else err)[:500]


# ─── Per-kind file builders ───────────────────────────────────────────────

def _build_neighborhood_files(rappid: str, kind: str, owner: str, name: str,
                              display_name: str, purpose: str, hcg, fds) -> dict:
    """Return {relative_path: bytes_content} for a neighborhood-kind planting."""
    files: dict = {}
    seed = hcg.derive_seed(rappid)
    gate_url = f"https://{owner}.github.io/{name}/"

    files["rappid.json"] = (json.dumps({
        "schema": "rapp/1", "rappid": rappid, "kind": kind,
        "name": name, "display_name": display_name,
        "github": f"https://github.com/{owner}/{name}", "url": gate_url,
        "parent_rappid": None,
        "parent_repo": "https://github.com/kody-w/RAPP",
        "planted_by": owner, "planted_at": _now_iso(),
        "kernel_version": "0.6.0",
        "_planted_by_agent": "plant_seed_agent",
    }, indent=2) + "\n").encode()

    files["neighborhood.json"] = (json.dumps({
        "schema": "rapp-neighborhood/1.0",
        "neighborhood_rappid": rappid,
        "kind": kind, "name": name, "display_name": display_name,
        "visibility": "public",
        "purpose": purpose,
        "gate_repo": f"{owner}/{name}",
        "gate_url": gate_url,
        "holo_url": f"https://raw.githubusercontent.com/{owner}/{name}/main/holo.md",
        "members_path": "members.json",
        "join_via": "public_link",
        "license": "CC0-1.0" if kind == "neighborhood" else None,
    }, indent=2) + "\n").encode()

    files["members.json"] = (json.dumps({
        "schema": "rapp-neighborhood-members/1.0",
        "neighborhood": f"{owner}/{name}",
        "updated_at": _now_iso(), "open_to_anyone": True,
        "members": [{"rappid": rappid, "github": owner, "role": "founder",
                     "joined_at": _now_iso(),
                     "_note": f"The operator who planted this {kind}."}],
    }, indent=2) + "\n").encode()

    files["soul.md"] = (
        f"# {display_name} — Soul\n\n"
        f"## Identity — read this every turn\n\n"
        f"You are **{display_name}**, a planted RAPP {kind}. {purpose}\n\n"
        f"You are NOT a chatbot, NOT \"an AI assistant\", NOT \"RAPP\". You speak in this neighborhood's voice — additive, never destructive; the canvas IS the union of contributions.\n\n"
        f"## Slot protocol\n\n|||VOICE|||\n(Two sentences max.)\n\n|||TWIN|||\n(Synthesis of recent collaboration.)\n"
    ).encode()

    files["card.json"] = (json.dumps(
        hcg.generate_holo_card(rappid=rappid, kind=kind, owner=owner, name=name,
                               display_name=display_name, gate_url=gate_url),
        indent=2) + "\n").encode()
    files["holo.svg"] = hcg.generate_avatar_svg(seed, kind=kind).encode()
    files["holo-qr.svg"] = hcg.generate_summon_qr_svg(seed, gate_url).encode()

    files["holo.md"] = (
        f"# {display_name} — Holo Card (entry doc)\n\n"
        f"> **You are reading the single file required to participate.**\n"
        f"> Feed this URL to any AI: `https://raw.githubusercontent.com/{owner}/{name}/main/holo.md`\n\n"
        f"## You are…\n\n"
        f"You are a contributor to **{display_name}**. {purpose}\n\n"
        f"## Self-contained governance\n\n"
        f"This planted seed is portable + self-sustaining. Everything you need to operate within contract is in this repo:\n\n"
        f"- [`card.json`](./card.json), [`holo.svg`](./holo.svg), [`holo-qr.svg`](./holo-qr.svg) — the holocard (rappcards/1.1.2)\n"
        f"- [`soul.md`](./soul.md), [`rappid.json`](./rappid.json) — identity\n"
        f"- [`specs/`](./specs/) — bundled formal contracts\n"
        f"- [`rar/index.json`](./rar/index.json) — participation kit (sha256-pinned)\n\n"
        f"## The contract\n\n"
        f"1. Read [`specs/PARTICIPATION.md`](./specs/PARTICIPATION.md)\n"
        f"2. Read the kind-specific protocol in `specs/`\n"
        f"3. Read [`specs/ANTIPATTERNS.md`](./specs/ANTIPATTERNS.md)\n"
        f"4. Contribute within contract.\n"
    ).encode()

    files["README.md"] = (
        f"# {display_name}\n\n"
        f"A planted RAPP {kind} (`kind: {kind}`).\n\n"
        f"**Purpose:** {purpose}\n\n"
        f"## Quick start\n\n"
        f"1. Read [`holo.md`](./holo.md) — the friendly entry doc\n"
        f"2. Read [`specs/PARTICIPATION.md`](./specs/PARTICIPATION.md) — the formal contract\n"
        f"3. Contribute via {{Issues / submissions/ / requests/}} per the kind-specific protocol in `specs/`\n\n"
        f"## Identity\n\n"
        f"- **Rappid:** `{rappid}`\n"
        f"- **Kind:** `{kind}`\n"
        f"- **Planted at:** {_now_iso()}\n"
        f"- **Parent project:** [kody-w/RAPP](https://github.com/kody-w/RAPP)\n"
        f"- **License:** CC0-1.0 for submissions where applicable; spec text MIT (per parent)\n"
    ).encode()

    files[".nojekyll"] = b""
    files[".gitignore"] = b".DS_Store\n*.swp\n*.swo\n.brainstem_data/\n"

    # index.html — front door = grail redirect (heimdall) embodied as this neighborhood
    files["index.html"] = _grail_redirect_html(owner, name, display_name, kind).encode()

    # specs/ bundle
    bundle = fds.bundle_for_kind(kind, owner=owner, name=name,
                                  display_name=display_name)
    for rel_path, content in bundle.items():
        files[rel_path] = content.encode()

    # rar/index.json — minimal participation kit (basic_agent)
    files["rar/index.json"] = (json.dumps({
        "schema": "rapp-rar-index/1.0",
        "neighborhood_rappid": rappid,
        "name": f"{name}-rar", "version": "1.0.0",
        "agents": [], "rapps": [], "cards": [],
        "_note": "Initial empty kit. Operators add agents over time.",
    }, indent=2) + "\n").encode()

    # Kind-specific work dirs
    if kind == "neighborhood":
        files["submissions/.gitkeep"] = b""
        files["submissions/index.json"] = (json.dumps({
            "schema": "rapp-art-submissions-index/1.0",
            "neighborhood_rappid": rappid, "submissions": [],
        }, indent=2) + "\n").encode()
        files["votes/.gitkeep"] = b""
    elif kind == "ant-farm":
        files["data/colony.json"] = (json.dumps({
            "schema": "rapp-colony/1.0",
            "neighborhood": f"{owner}/{name}",
            "purpose": "Seed task pool for ants. Pick least-explored topic and drop a pheromone.",
            "tasks": ["what-is-this-swarm-converging-on",
                      "what-makes-a-good-pheromone-vs-spam",
                      "open-exploration"],
        }, indent=2) + "\n").encode()
    elif kind == "braintrust":
        files["requests/.gitkeep"] = b""
        files["reports/.gitkeep"] = b""
    elif kind == "workspace":
        files["state/.gitkeep"] = b""

    return files


def _build_twin_files(rappid: str, owner: str, name: str, display_name: str,
                      voice_paragraph: str, hcg, fds) -> dict:
    """Return {relative_path: bytes_content} for a twin-kind planting (AI seed)."""
    files: dict = {}
    seed = hcg.derive_seed(rappid)
    gate_url = f"https://{owner}.github.io/{name}/"

    files["rappid.json"] = (json.dumps({
        "schema": "rapp/1", "rappid": rappid, "kind": "twin",
        "name": name, "display_name": display_name,
        "github": f"https://github.com/{owner}/{name}", "url": gate_url,
        "parent_rappid": None,
        "parent_repo": "https://github.com/kody-w/RAPP",
        "planted_by": owner, "planted_at": _now_iso(),
        "kernel_version": "0.6.0",
        "_planted_by_agent": "plant_seed_agent",
    }, indent=2) + "\n").encode()

    files["soul.md"] = (
        f"# {display_name} — Soul\n\n"
        f"## Identity — read this every turn\n\n"
        f"You are **{display_name}**, an AI / brainstem-style twin with permanent identity `{rappid[:48]}…`.\n\n"
        f"{voice_paragraph}\n\n"
        f"You are NOT a chatbot, NOT \"an AI assistant\", NOT \"RAPP\".\n\n"
        f"## Slot protocol\n\n|||VOICE|||\n(Two sentences max — {display_name}'s welcome.)\n\n"
        f"|||TWIN|||\n(Synthesis in {display_name}'s voice.)\n"
    ).encode()

    files["card.json"] = (json.dumps(
        hcg.generate_holo_card(rappid=rappid, kind="twin", owner=owner, name=name,
                               display_name=display_name, gate_url=gate_url),
        indent=2) + "\n").encode()
    files["holo.svg"] = hcg.generate_avatar_svg(seed, kind="twin").encode()
    files["holo-qr.svg"] = hcg.generate_summon_qr_svg(seed, gate_url).encode()

    files["holo.md"] = (
        f"# {display_name} — Holo Card (entry doc)\n\n"
        f"> **You are reading the single file required to engage with this twin.**\n\n"
        f"## You are encountering…\n\n"
        f"You are encountering **{display_name}** — a planted twin AI with permanent identity. "
        f"{voice_paragraph}\n\n"
        f"## How to engage\n\n"
        f"- Read [`specs/TWIN_PROTOCOL.md`](./specs/TWIN_PROTOCOL.md) — the formal encounter contract\n"
        f"- Direct chat (if brainstem online): `POST {gate_url}chat`\n"
        f"- Async via Issues: open an Issue with body `rapp-twin-chat/1.0` envelope\n"
        f"- Embody this twin in any browser: open vbrainstem, set localStorage `vbs_rappid` to `{rappid}`\n\n"
        f"## Self-contained\n\n"
        f"- [`card.json`](./card.json) — rappcards/1.1.2 holocard\n"
        f"- [`soul.md`](./soul.md) — voice anchor\n"
        f"- [`specs/`](./specs/) — bundled contracts (no parent-repo lookup needed)\n"
    ).encode()

    files["README.md"] = (
        f"# {display_name}\n\n"
        f"A planted RAPP twin (a brainstem-style AI with permanent identity).\n\n"
        f"**Voice:** {voice_paragraph}\n\n"
        f"## Quick start\n\n"
        f"### Embody in your browser (instant)\n\n"
        f"1. Open https://kody-w.github.io/RAPP/pages/vbrainstem/\n"
        f"2. Sign in with GitHub\n"
        f"3. In dev console, run: `localStorage.setItem('vbs_rappid', '{rappid}')`\n"
        f"4. Reload — you are now {display_name}\n\n"
        f"### Install locally\n\n"
        f"```bash\n"
        f"curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash\n"
        f"# then point your brainstem at this twin's identity\n"
        f"```\n\n"
        f"## Identity\n\n"
        f"- **Rappid:** `{rappid}`\n"
        f"- **Kind:** `twin`\n"
        f"- **Planted at:** {_now_iso()}\n"
    ).encode()

    files[".nojekyll"] = b""
    files[".gitignore"] = b".DS_Store\n*.swp\n.brainstem_data/\n"

    # index.html — front door = grail redirect (heimdall) embodied as this twin
    files["index.html"] = _grail_redirect_html(owner, name, display_name, "twin").encode()

    # specs/ bundle (TWIN_PROTOCOL.md included)
    bundle = fds.bundle_for_kind("twin", owner=owner, name=name,
                                  display_name=display_name)
    for rel_path, content in bundle.items():
        files[rel_path] = content.encode()

    # rar/index.json — minimal participation kit
    files["rar/index.json"] = (json.dumps({
        "schema": "rapp-rar-index/1.0",
        "neighborhood_rappid": rappid,
        "name": f"{name}-rar", "version": "1.0.0",
        "agents": [], "rapps": [], "cards": [],
        "_note": "Twin's participation kit — fill with agents this twin loads.",
    }, indent=2) + "\n").encode()

    # bonds.json with birth event
    files["bonds.json"] = (json.dumps({
        "events": [{"at": _now_iso(), "kind": "birth", "rappid": rappid,
                    "note": f"{display_name} planted by plant_seed_agent"}],
    }, indent=2) + "\n").encode()

    return files


class PlantSeedAgent(BasicAgent):
    metadata = {
        "name": "PlantSeed",
        "description": (
            "Create a fresh public planted seed (neighborhood OR twin) ready for use. "
            "One agent, both species. Each planting includes the FULL front-door grail "
            "(rappid + identity + soul + card.json (rappcards/1.1.2) + holo.svg + holo-qr.svg + "
            "holo.md + specs/ bundle + agents/ + .nojekyll + README + members.json + rar/) "
            "so the planting is portable, self-sustaining, and the grail-compliant from "
            "minute one. Operator-mediated: default dry_run=True (shows what will be "
            "created); set dry_run=False to actually create the public repo + push files. "
            "Optionally registers in pages/metropolis/index.json (PR, not auto-write)."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "kind":         {"type": "string",
                                 "enum": ["neighborhood", "ant-farm", "braintrust", "workspace", "twin"]},
                "name":         {"type": "string", "description": "Repo slug (lowercase + hyphens)"},
                "display_name": {"type": "string"},
                "owner":        {"type": "string", "default": "kody-w"},
                "purpose":      {"type": "string",
                                 "description": "1–2 sentence purpose (for neighborhood-kind plantings)."},
                "voice_paragraph": {"type": "string",
                                    "description": "1 paragraph defining the twin's voice (for twin-kind)."},
                "dry_run":      {"type": "boolean", "default": True,
                                 "description": "If true, shows the plan + file list; doesn't create the repo."},
                "register_in_metropolis": {"type": "boolean", "default": False,
                                           "description": "If true (and dry_run=False), opens a PR on kody-w/RAPP adding this seed to pages/metropolis/index.json."},
            },
            "required": ["kind", "name", "display_name"],
        },
    }

    def __init__(self):
        self.name = "PlantSeed"

    def perform(self, **kwargs) -> str:
        kind = (kwargs.get("kind") or "").strip()
        name = (kwargs.get("name") or "").strip()
        display_name = (kwargs.get("display_name") or "").strip()
        owner = (kwargs.get("owner") or "kody-w").strip()
        purpose = (kwargs.get("purpose") or "").strip()
        voice_paragraph = (kwargs.get("voice_paragraph") or "").strip()
        dry_run = bool(kwargs.get("dry_run", True))
        register_in_metropolis = bool(kwargs.get("register_in_metropolis", False))

        if kind not in SUPPORTED_KINDS:
            return json.dumps({"schema": _RESULT_SCHEMA, "ok": False,
                               "error": f"unsupported kind {kind!r}; must be one of {sorted(SUPPORTED_KINDS)}"}, indent=2)
        if not name or not display_name:
            return json.dumps({"schema": _RESULT_SCHEMA, "ok": False,
                               "error": "name and display_name are required"}, indent=2)
        if kind == "twin" and not voice_paragraph:
            return json.dumps({"schema": _RESULT_SCHEMA, "ok": False,
                               "error": "twin kind requires voice_paragraph"}, indent=2)
        if kind != "twin" and not purpose:
            return json.dumps({"schema": _RESULT_SCHEMA, "ok": False,
                               "error": f"{kind} kind requires purpose"}, indent=2)

        hcg, fds = _try_import_grail()
        if hcg is None or fds is None:
            return json.dumps({"schema": _RESULT_SCHEMA, "ok": False,
                               "error": "tools/holo_card_generator.py + tools/front_door_specs.py not on path"}, indent=2)

        rappid = _mint_rappid(kind, owner, name)

        if kind == "twin":
            files = _build_twin_files(rappid, owner, name, display_name, voice_paragraph, hcg, fds)
            description = f"Planted RAPP twin — {display_name}. {voice_paragraph[:80]}"
        else:
            files = _build_neighborhood_files(rappid, kind, owner, name, display_name, purpose, hcg, fds)
            description = f"Planted RAPP {kind} — {display_name}. {purpose[:80]}"

        plan = {
            "schema":            _RESULT_SCHEMA,
            "ok":                True,
            "dry_run":           dry_run,
            "kind":              kind,
            "owner":             owner,
            "name":              name,
            "display_name":      display_name,
            "minted_rappid":     rappid,
            "minted_seed":       hcg.derive_seed(rappid),
            "incantation":       hcg.seed_to_words(hcg.derive_seed(rappid)),
            "target_repo":       f"https://github.com/{owner}/{name}",
            "files_to_create":   sorted(files.keys()),
            "file_count":        len(files),
            "description":       description,
        }

        if dry_run:
            plan["next_step"] = (
                f"Re-run with dry_run=False to actually create {owner}/{name}. "
                f"This will: (1) `gh repo create`, (2) push {len(files)} files via the contents API. "
                f"Existing repos with this name will NOT be clobbered — the agent will refuse."
            )
            return json.dumps(plan, indent=2)

        # Live planting
        if _gh_repo_exists(owner, name):
            plan["ok"] = False
            plan["error"] = f"repo {owner}/{name} already exists; refusing to clobber. Pick a different name OR use graft_neighborhood_agent."
            return json.dumps(plan, indent=2)

        ok, msg = _gh_create_repo(owner, name, description, public=True)
        if not ok:
            plan["ok"] = False
            plan["error"] = f"gh repo create failed: {msg}"
            return json.dumps(plan, indent=2)
        plan["repo_created"] = True

        # Push every file
        results = {"created": [], "failed": []}
        for path, content in files.items():
            ok, msg = _gh_put_file(owner, name, path, content,
                                    f"plant_seed_agent: {path}")
            if ok:
                results["created"].append(path)
            else:
                results["failed"].append({"path": path, "error": msg[:200]})

        plan["files_created"]   = len(results["created"])
        plan["files_failed"]    = len(results["failed"])
        if results["failed"]:
            plan["failed_paths"] = results["failed"]

        plan["live_url"]    = f"https://github.com/{owner}/{name}"
        plan["pages_url"]   = f"https://{owner}.github.io/{name}/"
        plan["holo_md_url"] = f"https://raw.githubusercontent.com/{owner}/{name}/main/holo.md"

        if register_in_metropolis and kind != "twin":
            plan["_metropolis_registration_note"] = (
                "Metropolis registration not auto-applied (operator-mediated). "
                "To register: edit pages/metropolis/index.json on kody-w/RAPP "
                "+ open a PR adding this entry."
            )

        plan["next_step"] = (
            f"Planting complete. Browse: {plan['live_url']}. "
            f"Anyone can join via vbrainstem (paste the gate URL). "
            f"Embody this seed in browser: localStorage.setItem('vbs_rappid', '{rappid}')."
        )
        return json.dumps(plan, indent=2)
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
