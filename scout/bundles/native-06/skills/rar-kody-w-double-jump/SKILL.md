---
name: "rar-kody-w-double-jump"
description: "A general improvement engine: make two loops compete on the SAME task and ratchet it upward, round over round. Jump 1 is the CALLER's loop (the main agent's current draft/attempt); Jump 2 is the BRAINSTEM \u2014 this agent POSTs the task to /chat, opus produces a competing attempt, and it reports back. Each round it judges the two, keeps the winner, and feeds what made the winner better into the next attempt \u2014 pulling the trailing loop up toward the leader (dynamic learning) without losing ground already won. Use to IMPROVE anything: sharpen an agent.py, refine a rapp-commons feature, strengthen a plan/strategy/draft, or solve a hard task better than one pass. ACTION 'improve' takes a 'task' (what to do/improve) and optionally a 'draft' (Jump 1, the caller's current best) and 'rounds'; it returns the ratcheted-up result + the round trace (which jump led, what improved). ACTION 'compete' runs two brainstem jumps against each other when there is no caller draft. ACTION 'demo' self-tests the convergence with no network. It round-trips http://localhost:7071/chat (override with env BRAINSTEM_CHAT); if a jump times out it degrades gracefully and keeps the best so far."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/double_jump_agent", "rar_sha256": "eb3e678ca3ca0a1ddb347dbf65218b716a6a78044d03d02f74b9a31a8336948b", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["improvement", "competition", "brainstem", "double-jump", "self-improvement"]}
---

# Double Jump

Improves a draft by having your AI try to beat it, keeping the better version each round.

- **Needs:** a Brainstem running on this computer, because it writes the rival version; without it only the demo works and your draft stays as it is
- **Sends:** your task and draft, to the Brainstem on this computer, which asks its AI model

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "demo"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `double_jump_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "improve = caller-draft (Jump 1) vs brainstem (Jump 2), ratchet up; compete = two brainstem jumps cross-improve; demo = deterministic self-test. Default demo.",
      "enum": [
        "improve",
        "compete",
        "demo"
      ],
      "type": "string"
    },
    "criteria": {
      "description": "Optional explicit judging criteria (what 'better' means). If omitted the judge infers it from the task.",
      "type": "string"
    },
    "draft": {
      "description": "For improve: the caller's CURRENT best attempt (Jump 1). The brainstem (Jump 2) tries to beat it; the winner is kept and fed forward.",
      "type": "string"
    },
    "rounds": {
      "description": "How many compete-and-improve rounds. Default 2 (each round is one or two /chat round-trips).",
      "type": "integer"
    },
    "task": {
      "description": "What to do / improve — the goal both jumps work on (e.g., 'improve this agent.py to ...', 'make this commons feature better', 'strengthen this plan'). Include the material to improve.",
      "type": "string"
    },
    "timeout": {
      "description": "Per /chat round-trip timeout in seconds. Default 70.",
      "type": "integer"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

DoubleJump — a general improvement engine that makes two loops compete on the SAME task and ratchet
it upward. The two competitors aren't anonymous strategies — they're two loops running the same
work:

  • Jump 1 — the caller's loop (the main agent loop / whoever invokes this): its current best draft.
  • Jump 2 — the brainstem: this agent POSTs the task to /chat, opus reads it, produces a competing
    attempt, and reports back.

Each round it judges the two, keeps the winner, and feeds *what made the winner better* forward so
the next attempt builds on it — pulling the laggard up toward the leader (dynamic learning) without
ever losing ground already won (dream-catcher: keep what's good, only add non-contradicting gains).
Point it at ANYTHING in the universe — an agent.py to sharpen, a rapp-commons feature, a plan, a
draft, a strategy — and it double-jumps it better, round over round.

Live mode round-trips the brainstem at http://localhost:7071/chat (the same /chat the user drives).
A deterministic 'demo' proves the two-jump convergence with no network. Drop-in (BasicAgent), no PII.

Actions:
  improve  given a task (+ optional draft = Jump 1, rounds), compete the caller's loop vs the
           brainstem and return the ratcheted-up best + the round-by-round trace
  compete  no draft: run two brainstem jumps (different framings) against each other + cross-improve
  demo     self-test: prove the trailing jump climbs toward the leader and the result improves

## In this folder

`double_jump_agent.py` is `@kody-w/double_jump_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
