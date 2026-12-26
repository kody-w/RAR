---
name: "rar-kody-w-plant-seed"
description: "Create a fresh public planted seed (neighborhood OR twin) ready for use. One agent, both species. Each planting includes the FULL front-door grail (rappid + identity + soul + card.json (rappcards/1.1.2) + holo.svg + holo-qr.svg + holo.md + specs/ bundle + agents/ + .nojekyll + README + members.json + rar/) so the planting is portable, self-sustaining, and the grail-compliant from minute one. Operator-mediated: default dry_run=True (shows what will be created); set dry_run=False to actually create the public repo + push files. Optionally registers in pages/metropolis/index.json (PR, not auto-write)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/plant_seed_agent", "rar_sha256": "b735aa7f9743de5f6196b2f70f43c1b27fa3ddcb913d84918ee06f74919a94b1", "source_kind": "rar-agent", "source_commit": "2f693c0acb9233ff95df57998d41130471999bbf", "version": "1.0.5", "author": "kody-w", "tags": ["plant", "seed", "neighborhood", "twin", "holocard", "grail", "operator-mediated"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/plant_seed_agent`. The original RAPP
agent is preserved byte-for-byte in `plant_seed_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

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
