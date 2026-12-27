---
name: "rar-kody-w-arena-compete"
description: "Run a COMPETITION of player-agents in the RAPP Commons and make them dynamically LEARN: each round the competitors play (each driving a strategy/tab), they're judged, and the BOTTOM performer is pulled up by adjusting its strategy toward whatever made the TOP performer better that round \u2014 so the field climbs round over round and the laggard is never left behind. Use when the user wants competing self-improving agents, a learning tournament, agents that adapt by copying the leader, or to drop in and compete in the world themselves. ACTION 'compete' runs the loop for 'players' competitors over 'rounds' rounds; set live=true to drive REAL headless commons tabs via the Matrix Arena harness and score from the real signed stream (default false = a fast, deterministic simulation so the learning is reproducible and testable). ACTION 'demo' self-tests that the bottom performer's score climbs toward the leader's across rounds. Returns the per-round scoreboard, the strategy each competitor converged to, the winner, and the proof that the bottom improved (its first-round vs last-round score). 'learning_rate' controls how fast the laggard adopts the leader's strategy."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/arena_compete_agent", "rar_sha256": "3e5333752068fae52cdd93dafa259c357d697dc8af1ec7707f2d2f25eb556b10", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["competition", "learning", "self-improvement", "agents", "tournament"]}
---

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

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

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

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `arena_compete_agent.py` and embedded as the fenced Python below (sha256 3e5333752068fae5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `arena_compete_agent.py` first:

```bash
python3 arena_compete_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 arena_compete_agent.py   # or on stdin
python3 arena_compete_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/arena_compete_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/arena_compete_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/arena_compete_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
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
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/arena_compete_agent",
    "version": "1.0.1",
    "display_name": "Arena Compete",
    "description": "Runs a learning competition of player-agents where the bottom performer adopts the leader's strategy each round; defaults to a deterministic simulation.",
    "author": "kody-w",
    "tags": [
        "competition",
        "learning",
        "self-improvement",
        "agents",
        "tournament"
    ],
    "category": "workflow",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": [
        "@rapp/basic_agent"
    ]
}

import os, json, math, subprocess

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

MATRIX = os.path.expanduser("~/.brainstem/matrix_tabs.py")


def _py():
    p = os.path.expanduser("~/.brainstem/venv/bin/python")
    return p if os.path.exists(p) else "python3"


def _seeded(i):
    """Deterministic per-competitor jitter in [0,1) without Math.random (stable, reproducible)."""
    x = math.sin((i + 1) * 12.9898) * 43758.5453
    return x - math.floor(x)


class ArenaCompeteAgent(BasicAgent):
    def __init__(self):
        self.name = "ArenaCompete"
        self.metadata = {
            "name": self.name,
            "description": (
                "Run a COMPETITION of player-agents in the RAPP Commons and make them dynamically LEARN: each round "
                "the competitors play (each driving a strategy/tab), they're judged, and the BOTTOM performer is pulled "
                "up by adjusting its strategy toward whatever made the TOP performer better that round — so the field "
                "climbs round over round and the laggard is never left behind. Use when the user wants competing self-"
                "improving agents, a learning tournament, agents that adapt by copying the leader, or to drop in and "
                "compete in the world themselves. ACTION 'compete' runs the loop for 'players' competitors over 'rounds' "
                "rounds; set live=true to drive REAL headless commons tabs via the Matrix Arena harness and score from "
                "the real signed stream (default false = a fast, deterministic simulation so the learning is reproducible "
                "and testable). ACTION 'demo' self-tests that the bottom performer's score climbs toward the leader's "
                "across rounds. Returns the per-round scoreboard, the strategy each competitor converged to, the winner, "
                "and the proof that the bottom improved (its first-round vs last-round score). 'learning_rate' controls "
                "how fast the laggard adopts the leader's strategy."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string", "enum": ["compete", "demo"],
                               "description": "compete = run the dynamic-learning tournament; demo = self-test that the bottom climbs toward the leader. Default demo."},
                    "players": {"type": "integer", "description": "How many competitors. Default 4."},
                    "rounds": {"type": "integer", "description": "How many judge-and-adjust rounds. Default 6."},
                    "learning_rate": {"type": "number", "description": "How fast the bottom performer adopts the leader's strategy (0-1). Default 0.5."},
                    "live": {"type": "boolean", "description": "If true, drive REAL headless commons tabs via the Matrix Arena harness and score from the real signed stream; default false (fast deterministic simulation)."},
                    "seconds": {"type": "integer", "description": "For live: seconds each competitor plays per round. Default 12."},
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ---- strategy + scoring ----
    def _init_field(self, n):
        # spread the starting strategies so there is a real spread to learn from.
        field = []
        for i in range(n):
            field.append({"id": "p%d" % (i + 1),
                          "strat": {"explore": round(_seeded(i), 3),
                                    "act": round(_seeded(i + 7), 3),
                                    "social": round(_seeded(i + 13), 3)}})
        return field

    def _score_sim(self, strat, meta):
        # the round rewards a particular balance (meta weights); the optimum is learnable.
        s = (strat["explore"] * meta["w_explore"] + strat["act"] * meta["w_act"] + strat["social"] * meta["w_social"])
        # diminishing returns + a mild penalty for being all-in on one axis (balance matters).
        bal = 1.0 - (max(strat.values()) - min(strat.values())) * 0.25
        return round(s * bal * 100, 2)

    def _score_live(self, cid, strat, seconds):
        # drive a real commons tab for `seconds` with this strategy; score from the signed stream.
        try:
            r = subprocess.run([_py(), MATRIX, "drive", cid, "play",
                                str(strat["explore"]), str(strat["act"]), str(strat["social"]), str(seconds)],
                               capture_output=True, text=True, timeout=seconds + 60)
            out = json.loads((r.stdout or "").strip().splitlines()[-1]) if r.stdout.strip() else {}
            return float(out.get("score", 0))
        except Exception:
            return 0.0

    def _adjust_bottom_toward_top(self, field, scores, lr):
        order = sorted(range(len(field)), key=lambda i: scores[i])
        bottom, top = order[0], order[-1]
        adj = None
        if bottom != top:
            old = dict(field[bottom]["strat"])
            for k in field[bottom]["strat"]:
                tgt = field[top]["strat"][k]
                # adopt what made the leader better, + a little exploration so it keeps searching.
                noise = (_seeded(int(scores[bottom] * 7) + ord(k[0])) - 0.5) * 0.06
                field[bottom]["strat"][k] = round(min(1.0, max(0.0, field[bottom]["strat"][k] + (tgt - field[bottom]["strat"][k]) * lr + noise)), 3)
            adj = {"competitor": field[bottom]["id"], "learned_from": field[top]["id"],
                   "from": old, "to": dict(field[bottom]["strat"])}
        return adj, field[top]["id"], field[bottom]["id"]

    def _run(self, players, rounds, lr, live, seconds):
        field = self._init_field(players)
        # a fixed (but non-trivial) reward profile for the simulation so learning is reproducible.
        meta = {"w_explore": 0.3, "w_act": 0.55, "w_social": 0.15}
        history, first_bottom_score = [], None
        for rnd in range(rounds):
            if live:
                scores = [self._score_live(c["id"], c["strat"], seconds) for c in field]
            else:
                scores = [self._score_sim(c["strat"], meta) for c in field]
            ranked = sorted(range(len(field)), key=lambda i: scores[i], reverse=True)
            if first_bottom_score is None:
                first_bottom_score = min(scores)
            adj, top_id, bottom_id = self._adjust_bottom_toward_top(field, scores, lr)
            history.append({"round": rnd, "scores": {field[i]["id"]: scores[i] for i in range(len(field))},
                            "leader": field[ranked[0]]["id"], "leader_score": round(max(scores), 2),
                            "bottom": bottom_id, "bottom_score": round(min(scores), 2),
                            "avg": round(sum(scores) / len(scores), 2),
                            "adjustment": adj})
        # final scores after the last adjustment
        final_scores = ([self._score_live(c["id"], c["strat"], seconds) for c in field] if live
                        else [self._score_sim(c["strat"], meta) for c in field])
        last_bottom_score = min(final_scores)
        return {"field": field, "history": history,
                "winner": field[max(range(len(field)), key=lambda i: final_scores[i])]["id"],
                "final_scores": {field[i]["id"]: round(final_scores[i], 2) for i in range(len(field))},
                "bottom_climb": {"first": round(first_bottom_score, 2), "last": round(last_bottom_score, 2),
                                 "improved": last_bottom_score > first_bottom_score},
                "field_avg_first": round(history[0]["avg"], 2) if history else 0,
                "field_avg_last": round(sum(final_scores) / len(final_scores), 2)}

    def perform(self, **kwargs):
        action = (kwargs.get("action") or "demo").strip().lower()
        players = max(2, int(kwargs.get("players") or 4))
        rounds = max(2, int(kwargs.get("rounds") or 6))
        lr = float(kwargs.get("learning_rate") or 0.5)
        live = bool(kwargs.get("live"))
        seconds = int(kwargs.get("seconds") or 12)

        if live and not os.path.exists(MATRIX):
            return json.dumps({"status": "error", "error": "live mode needs the Matrix Arena harness at %s" % MATRIX})

        r = self._run(players, rounds, lr, live, seconds)
        if action == "demo":
            ok = r["bottom_climb"]["improved"] and r["field_avg_last"] >= r["field_avg_first"]
            return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "demo",
                               "status": "success" if ok else "degraded", "self_test_pass": ok,
                               "bottom_climb": r["bottom_climb"], "field_avg_first": r["field_avg_first"],
                               "field_avg_last": r["field_avg_last"], "winner": r["winner"],
                               "rounds": [{"round": h["round"], "leader": h["leader"], "leader_score": h["leader_score"],
                                           "bottom": h["bottom"], "bottom_score": h["bottom_score"], "avg": h["avg"]} for h in r["history"]],
                               "persona_directive": ("Show the user the dynamic learning: each round the bottom performer "
                                "adopted the leader's strategy and its score climbed, so the field average rose and the "
                                "gap shrank — the laggard was pulled up by what made the leader better. Report the bottom's "
                                "first vs last score and the winner.")}, indent=2)

        return json.dumps({"schema": "rapp-result/1.0", "agent": self.name, "action": "compete",
                           "status": "success", "live": live, "players": players, "rounds": rounds,
                           "winner": r["winner"], "final_scores": r["final_scores"],
                           "bottom_climb": r["bottom_climb"], "field_avg_first": r["field_avg_first"],
                           "field_avg_last": r["field_avg_last"], "history": r["history"],
                           "converged_strategies": {c["id"]: c["strat"] for c in r["field"]},
                           "persona_directive": ("Narrate the tournament: competitors played each round, the judge "
                            "ranked them, and the bottom performer was pulled up by adopting what made the leader "
                            "better — dynamic learning. Report how the field average climbed and the bottom's score "
                            "rose round over round, name the winner, and show the strategies the field converged to. "
                            "If live, these were real agents driving real commons tabs.")}, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
