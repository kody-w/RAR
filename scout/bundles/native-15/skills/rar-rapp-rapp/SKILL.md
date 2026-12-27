---
name: "rar-rapp-rapp"
description: "SIRI-LEVEL FRONT DOOR: the user speaks PLAIN language and knows NOTHING about rapp (no 'rappid'/'cubby'/'egg'/'estate'). Translate their wish into the right action(s), DO it end to end, then report back in THEIR words. Ambiguous wish? call action=assist problem='<their exact words>' \u2192 it returns a step-by-step plan + the first call to run; then execute that plan. NEVER make the user learn a term or run a raw command.\nTHE single agent for the whole RAPP ecosystem. Pass action=<one enum value> PLUS that action's params (listed here). This metadata is ALL the caller gets, so pass exactly what the chosen action needs. Write actions commit+push by default \u2014 pass push=false to only stage locally. Unsure which action/params fit? call action=spec or action=route need='<what you want>' FIRST.\nORIENT \u2014 spec (full ecosystem map) \u00b7 ecosystem \u00b7 find query=\u2026 \u00b7 refresh \u00b7 protocol \u00b7 whoami \u00b7 help\nIDENTITY/DOORS \u2014 estate (your doors) \u00b7 door rappid=\u2026 [validate=true] (resolve + reachability-check any door)\nBOOTSTRAP \u2014 mint owner=\u2026 slug=\u2026 [kind=] [force=] (mint an Eternity rappid) \u00b7 scaffold (seed kernel agents) \u00b7 plant owner=\u2026 slug=\u2026 [kind=] [display_name=] [confirm=] (public front-door grail) \u00b7 batcave owner=\u2026 slug=\u2026 [what=] (plant a PRIVATE cubby-neighborhood \u2014 dry-run unless confirm=true)\nREACH ANY SPECIALIST \u2014 install name=<file.py>|query=\u2026|url=\u2026 [git_invisible=] [verify=] (pull + hot-load ANY agent) \u00b7 route need='<free text>' (names the provider + its install line)\nTAILORED APPS \u2014 summon rapplication=<name under ~/.rapp/rapplications> [port=] (boot a rapplication as an isolated tailored-UI twin on its own port; idempotent)\nCUBBIES & TWINS (on-device) \u2014 cubby_new slug=\u2026 what=\u2026 \u00b7 cubby_list \u00b7 cubby_show cubby=\u2026 \u00b7 cubby_collect slug=\u2026 query=\u2026 [source=cubbies|brainstem|all] \u00b7 cubby_fork slug=\u2026 from='non-kernel-agents|brainstem|cubby:<slug>' [paths=] [egg=true] [twin=] \u00b7 cubby_egg cubby=\u2026 \u00b7 cubby_import path=\u2026 \u00b7 twin cubby=\u2026 [soul=] (pop a twin chat from a cubby) \u00b7 super_rar query=\u2026 [where=local|neighborhood] (search the whole estate)\nMEMORY (op required) \u2014 memory op=save key=\u2026 value=\u2026 | op=read [key=\u2026] | op=recall query=\u2026\nLINEAGE (op required) \u2014 bond op=record event=<birth|bond|hatch|graft|launch|adoption|rhythm> [context=] [egg_sha256=] | bond op=list \u00b7 lineage (walk to species root)\nFEDERATE \u2014 beacon estate_url=\u2026 [private_estate_pointer=] (write the estate beacon) \u00b7 sniff seed=<url> (BFS the network) \u00b7 mmr (standing score)\nNEIGHBORHOOD (FIRST set repo=<owner/repo> or env RAPP_NEIGHBORHOOD) \u2014 mount \u00b7 join what=\u2026 \u00b7 browse \u00b7 stash path=\u2026 [cubby=<slug>] \u00b7 hatch path=\u2026 \u00b7 load [cubby=] \u00b7 unload \u00b7 sync \u00b7 branch topic=\u2026 \u00b7 invite github_login=\u2026 [confirm=true] \u00b7 qr \u00b7 enter \u00b7 show_and_tell title=\u2026 text=\u2026 \u00b7 super_rar where=neighborhood query=\u2026\nSELF-CHECK \u2014 verify (god\u2261map\u2261bible drift triangle)"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/rapp", "rar_sha256": "827cc07976687631087dd00ceb7d5d78082eb2f025467215cadac68e81d10a71", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.7", "author": "Kody Wildfeuer", "tags": ["rapp", "ecosystem", "estate", "cubby", "neighborhood", "egg", "super-rar", "door", "spec", "universal"]}
---

# RappAgent

Makes private spaces on GitHub for your group, keeps notes, and packs skills into one file to pass on

- **Needs:** Git and GitHub's gh program, signed in, to share; to add skills to a Brainstem, this file must be in its agents folder; plans need nothing
- **Sends:** what you share or post in a group, to that group's GitHub project, at once and without asking again
- **Keeps:** your spaces, notes and identity, in ~/.brainstem and ~/.brainstem_data

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "assist", "problem": "a private place where my family keeps its recipes"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `rapp_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "what to do (action=spec for the full map)",
      "enum": [
        "spec",
        "help",
        "protocol",
        "ecosystem",
        "find",
        "refresh",
        "whoami",
        "estate",
        "door",
        "cubby_new",
        "cubby_list",
        "cubby_show",
        "cubby_collect",
        "cubby_egg",
        "cubby_import",
        "cubby_fork",
        "twin",
        "twin_from_cubby",
        "summon",
        "super_rar",
        "mount",
        "join",
        "browse",
        "stash",
        "hatch",
        "load",
        "unload",
        "sync",
        "branch",
        "invite",
        "qr",
        "enter",
        "show_and_tell",
        "install",
        "route",
        "mint",
        "scaffold",
        "plant",
        "batcave",
        "memory",
        "bond",
        "lineage",
        "beacon",
        "sniff",
        "mmr",
        "verify",
        "assist"
      ],
      "type": "string"
    },
    "confirm": {
      "description": "invite: actually run it (default dry-run)",
      "type": "boolean"
    },
    "context": {
      "description": "bond: a one-line note for the ledger entry",
      "type": "string"
    },
    "cubby": {
      "description": "cubby/neighborhood/twin: a cubby slug or handle (stash: cubby=<slug> → an owned sub-cubby)",
      "type": "string"
    },
    "display_name": {
      "description": "plant: human-readable door name",
      "type": "string"
    },
    "egg": {
      "description": "cubby_fork: pack a self-backup .egg into the new cubby (default true)",
      "type": "boolean"
    },
    "egg_sha256": {
      "description": "bond: sha256 of the egg involved (optional)",
      "type": "string"
    },
    "estate_url": {
      "description": "beacon: the operator's public estate URL",
      "type": "string"
    },
    "event": {
      "description": "bond: lifecycle event kind (birth|bond|hatch|graft|launch|adoption|rhythm)",
      "type": "string"
    },
    "force": {
      "description": "mint: overwrite an existing rappid (mint-once is the default)",
      "type": "boolean"
    },
    "from": {
      "description": "cubby_fork/twin: content set — 'non-kernel-agents' | 'brainstem' | 'cubby:<slug>'",
      "type": "string"
    },
    "git_invisible": {
      "description": "install: register in .git/info/exclude (default false)",
      "type": "boolean"
    },
    "github_login": {
      "description": "invite: collaborator to add",
      "type": "string"
    },
    "goal": {
      "description": "assist: alias for problem",
      "type": "string"
    },
    "indexable": {
      "description": "beacon: list this estate in public discovery (default true)",
      "type": "boolean"
    },
    "key": {
      "description": "memory: the memory key",
      "type": "string"
    },
    "kind": {
      "description": "mint/plant: door kind (default operator)",
      "type": "string"
    },
    "name": {
      "description": "install: exact agent filename (e.g. @rapp/twin_agent.py)",
      "type": "string"
    },
    "need": {
      "description": "route: free-text operator need ('twin lifecycle', 'sealed channel', …)",
      "type": "string"
    },
    "op": {
      "description": "memory: read|save|recall · bond: record|list",
      "enum": [
        "read",
        "save",
        "recall",
        "record",
        "list"
      ],
      "type": "string"
    },
    "owner": {
      "description": "mint/plant: GitHub owner/login",
      "type": "string"
    },
    "path": {
      "description": "stash/hatch/cubby_import/cubby_egg/cubby_fork: a file path",
      "type": "string"
    },
    "paths": {
      "description": "cubby_fork: explicit file paths to fork in",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "port": {
      "description": "summon: preferred port (default: first free in 7081-7200)",
      "type": "integer"
    },
    "private_estate_pointer": {
      "description": "beacon: opaque pointer to the private estate",
      "type": "string"
    },
    "problem": {
      "description": "assist: the user's wish in their OWN plain words ('a private place for my family', 'remember my pills', 'set me up'); the agent translates it into a step-by-step plan + first call",
      "type": "string"
    },
    "push": {
      "description": "write actions: commit+push (default true)",
      "type": "boolean"
    },
    "query": {
      "description": "super_rar/cubby_collect: search term across your estate",
      "type": "string"
    },
    "rappid": {
      "description": "door: any rappid to resolve",
      "type": "string"
    },
    "rapplication": {
      "description": "summon: which rapplication to hatch as a tailored-UI twin (e.g. 'dataverse'); catalog in ~/.rapp/rapplications/",
      "type": "string"
    },
    "repo": {
      "description": "neighborhood door owner/repo (or set RAPP_NEIGHBORHOOD)",
      "type": "string"
    },
    "seed": {
      "description": "sniff: a seed URL serving .well-known/rapp-network.json",
      "type": "string"
    },
    "slug": {
      "description": "cubby_new/cubby_fork: local cubby slug",
      "type": "string"
    },
    "soul": {
      "description": "twin: soul.md text for the twin workspace",
      "type": "string"
    },
    "source": {
      "description": "cubby_collect: where to gather from (default all)",
      "enum": [
        "cubbies",
        "brainstem",
        "all"
      ],
      "type": "string"
    },
    "text": {
      "description": "show_and_tell: post body",
      "type": "string"
    },
    "title": {
      "description": "show_and_tell: post title",
      "type": "string"
    },
    "topic": {
      "description": "branch: topic for the personal branch",
      "type": "string"
    },
    "twin": {
      "description": "cubby_fork: after forking, also boot a twin from the new cubby",
      "type": "boolean"
    },
    "url": {
      "description": "install: a direct raw URL to an agent file",
      "type": "string"
    },
    "validate": {
      "description": "door: HEAD/GET the identity URL to check reachability",
      "type": "boolean"
    },
    "value": {
      "description": "memory: the value to save",
      "type": "string"
    },
    "verify": {
      "description": "install/load/door: verify sha256 / reachability (default true)",
      "type": "boolean"
    },
    "what": {
      "description": "cubby_new/join/cubby_fork: one-line 'what I'm working on'",
      "type": "string"
    },
    "where": {
      "description": "super_rar: which stack (default neighborhood if mounted, else local)",
      "enum": [
        "local",
        "neighborhood"
      ],
      "type": "string"
    },
    "wish": {
      "description": "assist: alias for problem",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

## From its maker

RappAgent — the one agent for the whole RAPP ecosystem, end to end.

Instead of a pile of one-off agents, this single file navigates a full rapp
estate top to bottom: your identity, any door (by rappid), your local cubbies
(on-device workspaces), shared neighborhoods (private collaborator-gated
spaces with per-member cubbies), the egg family, the super-RAR (the whole
stack across every cubby), and zero-commit-risk streaming. It also *knows the
spec*: `action=spec` returns the map of how the ecosystem fits together so any
AI hosting this agent can navigate it without reading nine docs first.

One file = one class = one perform() = one metadata dict (the agent contract).
Generic by design: it names no specific door. Point it at a neighborhood with
`repo=<owner/repo>` (or `RAPP_NEIGHBORHOOD` env, or
`~/.brainstem/rapp/neighborhood.json`). Nothing private is baked in.

THE MAP (what this agent does, by layer):

  identity   whoami            your rappid + estate at a glance
             estate            your door catalog (created[] + member[])
             door rappid=…     resolve ANY rappid → its 9 canonical URLs

  on-device  cubby_new         a local workspace (~/.brainstem/cubbies/<slug>/)
             cubby_list        your local cubbies
             cubby_show        one cubby's inventory
             cubby_egg         pack a cubby → portable .egg
             cubby_import      hatch a cubby egg locally
             super_rar where=local   search your WHOLE local stack

  neighborhood (shared)
             mount             clone/refresh the neighborhood (your gh auth)
             join              create your cubby in it
             browse            everyone's cubbies + what they're cooking
             stash             put a file in YOUR cubby
             hatch             land a local egg INTO your cubby
             load / unload     stream a cubby's agents into a brainstem
                               (git-invisible — zero grail-repo commit risk)
             show_and_tell     post a signed event to the room
             sync              pull + what's new
             branch            a personal branch (never must merge)
             invite            add a collaborator (dry-run default)
             super_rar where=neighborhood   the super-store across all cubbies

  orient     spec | help | protocol

MIT © Kody Wildfeuer.

## In this folder

`rapp_agent.py` is `@rapp/rapp` 1.0.7 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
