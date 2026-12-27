---
name: "rar-kody-w-perpetual-loop-factory"
description: "Spawns a self-running loop of local twin brainstems that take turns appending frames to a git-tracked artifact, with audit and dashboard daemons."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/perpetual_loop_factory", "rar_sha256": "593afffb3b6c0cfc50fca0fbf489a5fcc9f0b2dde654e4c5444feab4c780a9ff", "source_kind": "rar-agent", "source_commit": "c9422b7825f68d17e3e906ae88b72e1a880522bb", "version": "1.0.4", "author": "claude-opus-4.7-1m-internal (Copilot CLI)", "tags": ["meta", "factory", "perpetual", "chain", "twins", "self-correcting", "kaizen"]}
---

# PerpetualLoopFactory

Starts several Brainstems on your computer that take turns adding to one file until you stop them.

- **Needs:** git, and a Brainstem on this computer with RAR's Twin skill
- **Sends:** the growing file, to GitHub Copilot, on your account, again and again until you stop it
- **Keeps:** the file, in ~/.rapp/loops; Brainstems with your Copilot sign-in, in ~/.rapp/twins

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "help"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `perpetual_loop_factory_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "spawn|list|stop|status|help.",
      "enum": [
        "spawn",
        "list",
        "stop",
        "status",
        "help"
      ],
      "type": "string"
    },
    "artifact_path": {
      "description": "File the chain mutates (relative to the loop's git worktree). Default 'artifact.md'.",
      "type": "string"
    },
    "branch_name": {
      "description": "Git branch (default <loop_name>-loop).",
      "type": "string"
    },
    "description": {
      "description": "One-paragraph statement of what the loop is producing. Required for spawn.",
      "type": "string"
    },
    "loop_name": {
      "description": "kebab-case (e.g. 'infinite-poem'). Required for spawn/stop/status.",
      "type": "string"
    },
    "num_rotators": {
      "description": "Number of rotating twin seats (2-5; default 3).",
      "type": "integer"
    },
    "open_dashboard": {
      "description": "Try to open the dashboard URL after spawn (macOS only).",
      "type": "boolean"
    },
    "poll_interval_s": {
      "description": "Diversity pulse / pump idle threshold in seconds (default 60).",
      "type": "integer"
    },
    "use_diversity_monk": {
      "description": "Add a sidecar diversity referee twin (default true).",
      "type": "boolean"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

## From its maker

perpetual_loop_factory_agent.py — drop-in cartridge that locks the
4-brainstem self-correcting perpetual chain pattern into a single agent.

Mental model
============

You drop this file into any standard rapp-installer'd brainstem's
`agents/` folder. Restart-free auto-discovery picks it up. The model
gets a tool called `PerpetualLoopFactory` with one main action:

    PerpetualLoopFactory(action="spawn",
                         loop_name="infinite-poem",
                         description="Each frame appends one stanza of an
                                      ongoing poem; later stanzas must
                                      reference earlier ones.",
                         artifact_path="poem.md",
                         num_rotators=3,
                         use_diversity_monk=True,
                         poll_interval_s=45)

Spawn does ALL of:

  1. Creates `~/.rapp/loops/<loop_name>/repo/` — a fresh git repo
     containing the artifact file (text by default).
  2. Summons N rotator twins (via the local Twin agent), each given
     a role-flavored soul.md derived from the goal description.
  3. Optionally summons a Diversity Monk sidecar twin and (optionally)
     a Copilot Bridge twin so a human-attended Copilot CLI can join
     the rotation as a 4th seat.
  4. Generates per-loop versions of the worker agent (writes one frame
     to the artifact + commits + pushes), the diversity audit agent
     (catches monotony in actor/voice/topic), and the file-drop bridge
     agent if the bridge was requested.
  5. Boots every twin's brainstem on a dedicated port.
  6. Lays down three small daemons in ~/.rapp/loops/<loop_name>/:
        - pump.py            (watchdog round-robin pump)
        - pulse.py           (every-N-seconds diversity audit pulse)
        - dashboard_server.py + dashboard.html (live observability)
  7. Returns one tidy block of text with rappids, ports, PIDs, the
     dashboard URL, and the kill switch.

After spawn the loop is autonomous. The pump fires the chain. The
twins call each other via Twin.chat. The diversity monk calls out
monotony. The dashboard shows it all.

Other actions
=============

  list    — every active loop on the machine (workspaces + PIDs).
  stop    — gracefully halt one loop (touch its STOP file + kill
            its daemons + stop its twins). State is preserved on
            disk so the loop can be resumed later.
  status  — health snapshot of one loop (frame count, last actor,
            twin uptimes, daemon liveness).

Portability
===========

This file is a self-contained Python module with NO third-party
dependencies beyond `agents.basic_agent` and `Twin` (a sibling
agent). All required scripts and docs are embedded as templates
below — when you ship this single .py to another user, they can
drop it into their own brainstem and spin up identical perpetual
chains for whatever target THEY need.

## In this folder

`perpetual_loop_factory_agent.py` is `@kody-w/perpetual_loop_factory` 1.0.4 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
