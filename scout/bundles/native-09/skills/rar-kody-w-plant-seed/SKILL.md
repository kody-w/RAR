---
name: "rar-kody-w-plant-seed"
description: "Create a fresh public planted seed (neighborhood OR twin) ready for use. One agent, both species. Each planting includes the FULL front-door grail (rappid + identity + soul + card.json (rappcards/1.1.2) + holo.svg + holo-qr.svg + holo.md + specs/ bundle + agents/ + .nojekyll + README + members.json + rar/) so the planting is portable, self-sustaining, and the grail-compliant from minute one. Operator-mediated: default dry_run=True (shows what will be created); set dry_run=False to actually create the public repo + push files. Optionally registers in pages/metropolis/index.json (PR, not auto-write)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/plant_seed_agent", "rar_sha256": "b735aa7f9743de5f6196b2f70f43c1b27fa3ddcb913d84918ee06f74919a94b1", "source_kind": "rar-agent", "source_commit": "2f693c0acb9233ff95df57998d41130471999bbf", "version": "1.0.5", "author": "kody-w", "tags": ["plant", "seed", "neighborhood", "twin", "holocard", "grail", "operator-mediated"]}
---

# Plant Seed

Sets up a public GitHub project for a shared AI space or a digital twin, after showing the plan.

- **Needs:** even for the plan: RAPP's holo_card_generator.py and front_door_specs.py in a folder tools beside your skills folder; to plant, gh signed in
- **Sends:** only with dry_run false: the names and purpose you give, to a new public GitHub project

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"kind": "neighborhood", "name": "corner-bakery-cake-line", "display_name": "Corner Bakery Cake Line", "purpose": "A place where bakeries share a phone line that says when a cake is ready", "owner": "<their GitHub user name>", "dry_run": true}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants. Put the real thing in place of the words in `< >`.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `plant_seed_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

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
      "description": "1–2 sentence purpose (for neighborhood-kind plantings).",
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

## From its maker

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

## In this folder

`plant_seed_agent.py` is `@kody-w/plant_seed_agent` 1.0.5 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
