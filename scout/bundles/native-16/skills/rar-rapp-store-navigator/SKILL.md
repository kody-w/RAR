---
name: "rar-rapp-store-navigator"
description: "Help the user navigate the kody-w/RAPP_Store catalog. Call this whenever the user asks what's in the store, what they should install, what categories exist, how to install a rapplication, or how two rapplications compare. Actions: list (browse all, optional category/tag filter), search (keyword match), describe (full details by id), recommend (natural-language goal \u2192 top 3 with rationale), install (curl one-liner), compare (side-by-side two ids), categories (facet counts), spec (explain the spec)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/store_navigator_agent", "rar_sha256": "909f0778d6d9066e668adffc72f75be4d55de9552ab781df337afe6fd54e0d03", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "0.1.4", "author": "RAPP", "tags": ["meta", "navigator", "store", "discovery", "rapplication"]}
---

# StoreNavigator

Finds and compares ready-made apps for your Brainstem, and shows how to add one.

- **Needs:** the internet, to read the list of apps, and a Brainstem on this computer to use the app you pick

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "search", "query": "meeting notes"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `store_navigator_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "Which navigator action to run.",
      "enum": [
        "list",
        "search",
        "describe",
        "recommend",
        "install",
        "compare",
        "categories",
        "spec"
      ],
      "type": "string"
    },
    "category": {
      "description": "Filter 'list' results to this category. One of: productivity, creative, analysis, data, integration, platform, workspace.",
      "type": "string"
    },
    "id": {
      "description": "Rapp id (e.g. 'bookfactoryagent') for describe / install.",
      "type": "string"
    },
    "ids": {
      "description": "Exactly two ids for 'compare'.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "limit": {
      "description": "Cap on results (default 10).",
      "type": "integer"
    },
    "query": {
      "description": "Keywords for 'search' OR a natural-language goal for 'recommend'.",
      "type": "string"
    },
    "tag": {
      "description": "Filter 'list' results to rapps carrying this tag.",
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

store_navigator_agent.py — help users navigate the RAPP store catalog.

Drop into any RAPP brainstem's agents/ dir, or load into the rapp_store
vBrainstem. The navigator is the entry point a new user should reach for
when they ask "what should I install?" or "what can this store do?".

Stdlib only. Uses utils.llm.call_llm (host-provided) when available for the
'recommend' action; falls back to keyword scoring offline.

## In this folder

`store_navigator_agent.py` is `@rapp/store_navigator_agent` 0.1.4 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
