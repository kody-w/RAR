---
name: "rar-kody-w-arena-compete"
description: "Run a COMPETITION of player-agents in the RAPP Commons and make them dynamically LEARN: each round the competitors play (each driving a strategy/tab), they're judged, and the BOTTOM performer is pulled up by adjusting its strategy toward whatever made the TOP performer better that round \u2014 so the field climbs round over round and the laggard is never left behind. Use when the user wants competing self-improving agents, a learning tournament, agents that adapt by copying the leader, or to drop in and compete in the world themselves. ACTION 'compete' runs the loop for 'players' competitors over 'rounds' rounds; set live=true to drive REAL headless commons tabs via the Matrix Arena harness and score from the real signed stream (default false = a fast, deterministic simulation so the learning is reproducible and testable). ACTION 'demo' self-tests that the bottom performer's score climbs toward the leader's across rounds. Returns the per-round scoreboard, the strategy each competitor converged to, the winner, and the proof that the bottom improved (its first-round vs last-round score). 'learning_rate' controls how fast the laggard adopts the leader's strategy."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/arena_compete_agent", "rar_sha256": "3e5333752068fae52cdd93dafa259c357d697dc8af1ec7707f2d2f25eb556b10", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["competition", "learning", "self-improvement", "agents", "tournament"]}
---

# Arena Compete

Runs a pretend contest where the last-placed player copies the leader's way after each round.

- **Needs:** nothing for the pretend contest; its live one wants matrix_tabs.py, a file that nobody has published

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "demo", "players": 4, "rounds": 10}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `arena_compete_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "compete = run the dynamic-learning tournament; demo = self-test that the bottom climbs toward the leader. Default demo.",
      "enum": [
        "compete",
        "demo"
      ],
      "type": "string"
    },
    "learning_rate": {
      "description": "How fast the bottom performer adopts the leader's strategy (0-1). Default 0.5.",
      "type": "number"
    },
    "live": {
      "description": "If true, drive REAL headless commons tabs via the Matrix Arena harness and score from the real signed stream; default false (fast deterministic simulation).",
      "type": "boolean"
    },
    "players": {
      "description": "How many competitors. Default 4.",
      "type": "integer"
    },
    "rounds": {
      "description": "How many judge-and-adjust rounds. Default 6.",
      "type": "integer"
    },
    "seconds": {
      "description": "For live: seconds each competitor plays per round. Default 12.",
      "type": "integer"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

ArenaCompete — run a COMPETITION of player-agents in the commons, judge each round, and pull the
BOTTOM performer up by adjusting its strategy toward what made the TOP performer better last round
(dynamic learning). It's the EZsharpen self-improvement pattern applied to players: many drivers
each control a tab/strategy, they're scored each round, and the laggard learns from the leader —
so the whole field climbs round over round, and you (or the brainstem) can drop in and compete too.

THE LOOP (per round):
  1. Each competitor plays a round with its current strategy (live: drive a real commons tab via the
     Matrix Arena harness and score from the real signed stream / exploration; sim: a deterministic
     score so the learning is testable without a live browser).
  2. JUDGE: rank competitors by score.
  3. PULL UP THE BOTTOM: nudge the lowest scorer's strategy toward the leader's — `bottom += lr *
     (top - bottom)` — i.e., adopt *what made the better competitor better*. A little exploration
     noise keeps it from collapsing. (The strongest may also be perturbed slightly to keep searching.)
  4. Repeat — the field's average score rises and the gap shrinks; the bottom is never left behind.

Strategy vector (each in [0,1]): explore (move/cover ground), act (land signed actions), social
(say/relate). The score rewards a balance the round happens to favor; learning discovers it.

Drop-in (BasicAgent), pure stdlib core (live mode shells to ~/.brainstem/matrix_tabs.py). No PII.

Actions:
  compete  run the dynamic-learning competition (players, rounds[, live]) -> scoreboard evolution
  demo     self-test: prove the bottom performer climbs toward the leader over rounds

## In this folder

`arena_compete_agent.py` is `@kody-w/arena_compete_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
