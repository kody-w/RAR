---
name: "rappstore-wildhaven-wildhaven-ceo-singleton"
description: "Talk to your CEO workspace. Pass `workspace_context` (strategy, legal, budget, pitch, playbook documents) plus an `action` (ask / decide / respond_to / daily_brief / quarterly_review) and a question. The agent answers in operator voice, vault-grounded, with one specific next action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@wildhaven/wildhaven-ceo-singleton", "rar_sha256": "63ba8bea6a3fa294de04fcc385a257e24c6a14e768ed6e9546fe32a22a594d22", "source_kind": "federated-rapplication", "source_commit": null, "version": "0.1.0", "author": "@wildhaven", "tags": ["ceo", "persona", "workspace", "vault", "operator", "rapplication"]}
---

# WildhavenCEO

Was made to answer like the boss of your company, from notes you paste in, but it can't reach an AI model

- **Needs:** a part called utils.llm that calls an AI model, which neither this skill nor today's Brainstem has, so it can't work now

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "decide", "question": "Should Corner Bakery open on Sundays?", "workspace_context": "Corner Bakery sells 60 cakes a week. Two bakers work Monday to Saturday. Eight people a week ask for Sunday pickup. The rent is paid for seven days."}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `wildhaven_ceo_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "Which workflow to run.",
      "enum": [
        "ask",
        "decide",
        "respond_to",
        "daily_brief",
        "quarterly_review"
      ],
      "type": "string"
    },
    "asker": {
      "description": "Who asked (for respond_to).",
      "type": "string"
    },
    "question": {
      "description": "What you're asking. Used for ask, decide, respond_to.",
      "type": "string"
    },
    "voice_style": {
      "description": "How to sound. Default: 'confident operator with skin in the game'.",
      "type": "string"
    },
    "workspace_context": {
      "description": "A text dump of relevant vault documents. Optional but recommended; without it, the agent flags it's inferring from generic CEO posture.",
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

wildhaven_ceo_agent.py — talk to your workspace in operator voice.

A converged single-file agent based on the pattern in `kody-w/wildhaven-ceo`:
the user pastes (or links) a vault of strategy / legal / budget / pitch /
playbook documents and asks questions; the agent answers in their voice,
referencing the documents as authority, never paraphrasing or hedging.

Designed to drop into any RAPP brainstem's `agents/` directory and run
headless via the standard chat path, AND mount its UI in the
vBrainstem / local brainstem via the cartridge protocol.

Five workflow actions, each tuned to the patterns documented in
`kody-w/wildhaven-ceo/prompts-for-molly.md`:

  * ask              — direct Q&A grounded in workspace_context
  * decide           — frame a yes/no business decision with reasoning
  * respond_to       — "<asker> asked me <question>" → draft a response
  * daily_brief      — produce today's actionable brief from context
  * quarterly_review — summarize against targets in workspace_context

LLM dispatch goes through `from utils.llm import call_llm` (host-provided
shim — works in Tier 1 brainstem, the cloud vBrainstem's Pyodide mount,
and Tier 2/3 swarm runners). No vendor lock-in in this file.

Inspired by kody-w/wildhaven-ceo. Published under @wildhaven.

## In this folder

`wildhaven_ceo_agent.py` is `@wildhaven/wildhaven-ceo-singleton` 0.1.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
