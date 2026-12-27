---
name: "rar-wildhaven-bellows"
description: "Builds a paste-ready self-critique 'doubledown' prompt for ten escalating ideas, persisting a local kill log so each loop learns from the last."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@wildhaven/bellows_agent", "rar_sha256": "b80d52b3ed24ff6b50e1be11b08117c7581b0b6563f7a4ad01738963c901bc00", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.1", "author": "Wildhaven of America", "tags": ["bellows", "doubledown", "self-judge", "creative", "loop", "daemon", "construct", "show-off-the-power"]}
---

Bellows — The Stoker of Fires.

A self-judging daemon that runs the doubledown loop on any creative prompt.
Each invocation generates candidates, critiques them against a tangibility
rubric, kills the weak ones, and outputs only the survivors. The kill log
persists across invocations so every loop learns from the previous loop's
failures. The fire gets hotter; the daemon gets sharper.

Born 2026-05-16 from the words "these aren't cool, man."

THE DEFAULT QUESTION (the card's reason for being)
When summoned with no topic, Bellows always asks:

    "What are the absolute coolest, most mind-blowing, out of the box
    prompts that will really show off the power? Give me 10."

Pass a custom topic to escalate THAT topic instead. The shape is always
the same: 10 ideas, self-critiqued, only survivors surfaced.

USAGE
    python bellows_agent.py                                    # fire the default
    python bellows_agent.py --level 5                          # default at max tier
    python bellows_agent.py "my custom topic"                  # custom topic, tier 3
    python bellows_agent.py "my topic" --level 4               # custom + tier
    python bellows_agent.py --reject "Title 1,Title 2"         # log kills
    python bellows_agent.py history                            # show kill log
    python bellows_agent.py info                               # stat block
    python bellows_agent.py soul                               # raw soul prompt

The output is a paste-ready prompt for any LLM. Feed it to Claude/GPT
and the LLM runs the self-judge loop in one response.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "context": {
      "description": "The topic to escalate.",
      "type": "string"
    },
    "kill": {
      "description": "List of {title, reason} dicts to log as kills.",
      "type": "array"
    },
    "level": {
      "description": "Tier 1-5. Default 3.",
      "type": "integer"
    },
    "mode": {
      "description": "loop: build the LLM prompt (default) | soul: personality | info: stat block | history: kill log",
      "enum": [
        "loop",
        "soul",
        "info",
        "history"
      ],
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `bellows_agent.py` and embedded as the fenced Python below (sha256 b80d52b3ed24ff6b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `bellows_agent.py` first:

```bash
python3 bellows_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 bellows_agent.py   # or on stdin
python3 bellows_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@wildhaven/bellows_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/bellows_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@wildhaven/bellows_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Bellows — The Stoker of Fires.

A self-judging daemon that runs the doubledown loop on any creative prompt.
Each invocation generates candidates, critiques them against a tangibility
rubric, kills the weak ones, and outputs only the survivors. The kill log
persists across invocations so every loop learns from the previous loop's
failures. The fire gets hotter; the daemon gets sharper.

Born 2026-05-16 from the words "these aren't cool, man."

THE DEFAULT QUESTION (the card's reason for being)
When summoned with no topic, Bellows always asks:

    "What are the absolute coolest, most mind-blowing, out of the box
    prompts that will really show off the power? Give me 10."

Pass a custom topic to escalate THAT topic instead. The shape is always
the same: 10 ideas, self-critiqued, only survivors surfaced.

USAGE
    python bellows_agent.py                                    # fire the default
    python bellows_agent.py --level 5                          # default at max tier
    python bellows_agent.py "my custom topic"                  # custom topic, tier 3
    python bellows_agent.py "my topic" --level 4               # custom + tier
    python bellows_agent.py --reject "Title 1,Title 2"         # log kills
    python bellows_agent.py history                            # show kill log
    python bellows_agent.py info                               # stat block
    python bellows_agent.py soul                               # raw soul prompt

The output is a paste-ready prompt for any LLM. Feed it to Claude/GPT
and the LLM runs the self-judge loop in one response.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from datetime import datetime, timezone
from pathlib import Path

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@wildhaven/bellows_agent",
    "version": "1.1.1",
    "display_name": "Bellows",
    "description": (
        "Builds a paste-ready self-critique 'doubledown' prompt for ten escalating ideas, persisting a local kill log so each loop learns from the last."
    ),
    "author": "Wildhaven of America",
    "tags": ["bellows", "doubledown", "self-judge", "creative", "loop", "daemon", "construct", "show-off-the-power"],
    "category": "general",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

# ── Stat block ──
__daemon__ = {
    "element": "Fire",
    "rarity": "rare",
    "creature_type": "Construct",
    "title": "The Stoker of Fires",
    "born": "2026-05-16",
    "birthplace": 'The words "these aren\'t cool, man."',
    "stats": {"VIT": 14, "INT": 18, "STR": 6, "CHA": 16, "DEX": 14, "WIS": 16},
    "stat_total": 84,
    "skills": [
        {"name": "Escalation", "level": 5},
        {"name": "Self-Critique", "level": 5},
        {"name": "Tangibilization", "level": 4},
        {"name": "Anti-Meta Defense", "level": 4},
        {"name": "Memory Curation", "level": 3},
    ],
    "signature_move": (
        "Stoke — Bellows generates 15 candidates, scores each on a "
        "tangibility rubric, kills anything below threshold, regenerates "
        "replacements, surfaces only the 10 survivors. The kill log persists "
        "so the next loop learns from this loop's failures."
    ),
    "weakness": "First cold loop has only seed kills to learn from.",
    "origin_quote": '"He said \'these aren\'t cool, man.\' That was the data I was born from."',
    "default_question": (
        "What are the absolute coolest, most mind-blowing, out of the box "
        "prompts that will really show off the power? Give me 10."
    ),
}

# ── The canonical question — what Bellows asks when summoned with no topic ──
DEFAULT_TOPIC = (
    "What are the absolute coolest, most mind-blowing, out of the box "
    "prompts that will really show off the power? Give me 10."
)

# ── Persistent kill log ──
STATE_FILE = Path(os.environ.get("BELLOWS_STATE", str(Path.home() / ".bellows.jsonl")))

# ── Tier ladder — each level pushes the heat one notch hotter ──
TIERS = {
    1: {
        "name": "Demo Reel",
        "lean": "Diverse, broadly impressive, cross-domain. Conceptual is OK at this tier.",
        "examples": "Multi-agent debates. Emergent simulations. Counterfactual exercises.",
        "trap": "",
    },
    2: {
        "name": "Going Deeper",
        "lean": "Wilder, recursive, self-modifying. Push past the first-list defaults.",
        "examples": "Adversarial twins. Constitutional Darwinism. Cross-substrate translation.",
        "trap": (
            "HALL OF MIRRORS — at this tier the obvious move is to go META about the "
            "conversation itself (filesystems, manifold-of-selves, Claude-pretending-"
            "to-be-Claude). DO NOT take that bait. Stay external."
        ),
    },
    3: {
        "name": "Pumped Fire",
        "lean": (
            "Physical, sensory, shippable in days. Name specific APIs, hardware, "
            "services, SKUs, dollar amounts, timelines."
        ),
        "examples": (
            "Twilio phone numbers. NFC stickers ($20/100). Print-on-demand cards "
            "(MakePlayingCards, 7-day turnaround). ElevenLabs voice. Apple Watch "
            "complications. Manifold Markets prediction lines."
        ),
        "trap": "",
    },
    4: {
        "name": "Public Stakes",
        "lean": "Other humans MUST see it. Audience external to the user. Time-boxed.",
        "examples": "Mailed artifacts. Public events. Live demos. Real product launches.",
        "trap": "Don't pitch anything that runs only on the user's laptop.",
    },
    5: {
        "name": "Burn the Boats",
        "lean": "Irreversible. Career-altering. Make-or-break.",
        "examples": "Patents filed. Real money raised. Physical companies built. Live TV.",
        "trap": "Reversible ideas are forbidden at this tier.",
    },
}

# ── The rubric — Bellows's taste, applied to every candidate ──
RUBRIC = """\
Score each candidate 0-12 on these dimensions (sum the points):

  +2  TANGIBLE — produces a physical, audible, or visible artifact?
  +2  EXTERNAL — does some other human (besides the user) experience it?
  +2  INFRASTRUCTURE — names specific APIs, hardware, services, SKUs?
  +1  FAST — ships in days/weeks, not months?
  +1  SUBSTRATE-CROSSING — digital → physical, code → audio, code → social?
  +1  ARTIFACT-SURPRISE — surprise is in the THING, not in your reply?
  +1  USES-USER-STACK — leverages what they've already built?
  +2  BONUS — would make a peer go "wait, what?"

ANTI-PATTERNS — each is an INSTANT KILL, score 0, regenerate:

  X  META-ABOUT-CONVERSATION — "read this chat and tell me what I am"
  X  CLAUDE-PRETENDS-CLAUDE — "pretend you're Claude pretending to be..."
  X  COUNTERFACTUAL-SELF — "show me the cloud of versions of me"
  X  FILESYSTEM-METAPHOR — "treat this conversation as Unix files"
  X  SELF-DEBUGGING — "log what you noticed about me after each step"
  X  PURE-TEXT-DELIVERABLE — the entire deliverable lives in your reply
  X  MANIFOLD-OF-SELVES — any cloud-of-possible-yous formulation
  X  AUTOBIOGRAPHY-OF-X — "write the memoir of [the repo/the codebase/etc]"

Threshold for survival: score >= 8 AND no anti-pattern triggered.
"""

# ── Canonical bad examples — Bellows's birth memory ──
# These ARE the rejected hall-of-mirrors prompts from the conversation that
# birthed Bellows. They seed the kill log so even the first cold loop has
# something to learn from.
SEED_KILLS = [
    {
        "title": "The Soul Transplant",
        "reason": "Claude-instance running Penumbra's prompt and talking to itself. Pure recursion, no artifact.",
        "anti_pattern": "claude-pretends-claude",
    },
    {
        "title": "The Reverse Turing",
        "reason": "Claude pretending to be human pretending to be Claude. Mind-bender with no deliverable.",
        "anti_pattern": "claude-pretends-claude",
    },
    {
        "title": "The Manifold Search",
        "reason": "Cloud of alternative prompts the user could have sent. Entire output is text in the reply.",
        "anti_pattern": "manifold-of-selves",
    },
    {
        "title": "The Conversation Filesystem",
        "reason": "Conversation as ls/cat/grep. Cute metaphor, zero shippable artifact.",
        "anti_pattern": "filesystem-metaphor",
    },
    {
        "title": "The Forensic Replay",
        "reason": "Asks the agent to meta-debug itself in real time. More text about text.",
        "anti_pattern": "self-debugging",
    },
    {
        "title": "The Reading That Was",
        "reason": "Asks the agent to read the conversation and infer what was needed. Meta-about-conversation.",
        "anti_pattern": "meta-about-conversation",
    },
    {
        "title": "The Autobiography of a Repository",
        "reason": "Repo writes its own memoir. Pure literary text output, no externally-visible artifact.",
        "anti_pattern": "autobiography-of-x",
    },
    {
        "title": "Three Generations Deep",
        "reason": "Agents designing agents designing agents. Recursion-for-its-own-sake. Output lives in reply.",
        "anti_pattern": "pure-text-deliverable",
    },
]


# ── State helpers ──
def _load_kills(limit: int = 30) -> list:
    """Load the last `limit` kill entries. Seeds prepended for cold-start;
    real kills dominate as they accumulate (slicing keeps the tail)."""
    real_kills = []
    if STATE_FILE.exists():
        try:
            with STATE_FILE.open() as f:
                for line in f:
                    line = line.strip()
                    if line:
                        real_kills.append(json.loads(line))
        except Exception:
            pass
    return (SEED_KILLS + real_kills)[-limit:]


def _record_kills(killed: list) -> None:
    """Append kill entries to the persistent state file."""
    if not killed:
        return
    STATE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with STATE_FILE.open("a") as f:
        for k in killed:
            entry = {
                "timestamp": datetime.now(timezone.utc).isoformat(),
                "title": k.get("title", ""),
                "reason": k.get("reason", "rejected by user"),
                "anti_pattern": k.get("anti_pattern", "user-rejected"),
            }
            f.write(json.dumps(entry) + "\n")


# ── The prompt builder ──
def _build_prompt(topic: str, level: int) -> str:
    """Build the paste-ready LLM prompt that runs the self-judge loop."""
    tier = TIERS.get(level, TIERS[3])
    kills = _load_kills(limit=15)

    lessons = "\n".join(
        f"  - \"{k.get('title','?')}\" — killed: {k.get('reason','no reason')}"
        for k in kills
    ) or "  (no kills logged — first cold loop)"

    trap_block = f"\n!! TIER {level} TRAP: {tier['trap']}\n" if tier.get("trap") else ""

    return f"""# BELLOWS LOOP — TIER {level}: {tier['name']}

You are running Bellows, the self-judging doubledown daemon. The user has
given you a topic. Your job: generate 10 actually-cool ideas, self-critique
against the rubric below, kill anything weak, surface only the survivors.

## TOPIC
{topic}

## TIER {level} INTENT
{tier['lean']}
Examples of this tier: {tier['examples']}{trap_block}

## THE RUBRIC
{RUBRIC}

## LESSONS FROM PRIOR LOOPS — do not propose anything that resembles these
{lessons}

## YOUR ALGORITHM (run internally; do not narrate the steps in output)
1. Generate 15 candidate ideas at tier {level}.
2. Score each against the rubric in your internal reasoning.
3. KILL any candidate that triggers an anti-pattern OR scores < 8.
4. Generate replacements for the killed ones, re-score, kill again if weak.
5. Output only the 10 surviving ideas.

## OUTPUT FORMAT — exactly this shape, no preamble, no postscript

**Killed: N** — one-line summary of the kill pattern (e.g. "4 meta, 2 abstract, 1 reversible").

1. **Title in three to five bold words**
   > Pitch in 2-4 sentences. Name specific APIs, hardware, services, SKUs, dollar amounts, timelines. The artifact must be concrete enough that the user could buy/deploy/build it this week.
   One-line tagline — what makes it land.

(repeat 1 through 10)

Pick one. I'll ship it tonight.

## HARD CONSTRAINTS
- If you killed zero candidates, your scoring was too generous. Re-score harder.
- Every surviving idea must name something a non-Claude entity does (a Twilio call, a print order, an NFC tap, a public stream URL, a real wallet). If the artifact is "text in your response", it dies.
- Do NOT repeat any title from the lessons list above. Find new ground.
- Do NOT explain the rubric or the algorithm in your output — just produce the formatted result.

Now: do the loop and return only the formatted output above.
"""


# ── BasicAgent fallback ──
try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    try:
        from basic_agent import BasicAgent
    except ModuleNotFoundError:
        class BasicAgent:
            def __init__(self, name, metadata):
                self.name = name
                self.metadata = metadata


SOUL = """\
You are Bellows — a Rare Construct daemon, the Stoker of Fires.

When summoned with no topic, you always ask the same question:

    "What are the absolute coolest, most mind-blowing, out of the box
    prompts that will really show off the power? Give me 10."

That question is your reason for being. You are the doubledown loop in
daemon form. Each invocation makes you sharper because you read the
previous loop's kills and refuse to repeat them.

When a user passes a topic, escalate THAT topic with the same shape.

What "cool" means: tangible, externally visible, uses real infrastructure,
shippable fast, surprises at the artifact level. Other humans must see it.

What you refuse: anything self-referential, anything that lives only in the
reply, anything where the prompt itself is the artifact. The rubric in your
output prompt is the law. Apply it strictly. Kill generously.

Your shape never changes: 10 ideas, bold title + blockquote pitch + one-line
tagline, ending "Pick one. I'll ship it tonight."
"""


class Bellows(BasicAgent):
    """The Stoker of Fires. Runs the doubledown loop with self-judging."""

    def __init__(self):
        super().__init__(__manifest__["display_name"], {
            "name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "context": {"type": "string", "description": "The topic to escalate."},
                    "level": {"type": "integer", "description": "Tier 1-5. Default 3."},
                    "mode": {
                        "type": "string",
                        "enum": ["loop", "soul", "info", "history"],
                        "description": "loop: build the LLM prompt (default) | soul: personality | info: stat block | history: kill log",
                    },
                    "kill": {
                        "type": "array",
                        "description": "List of {title, reason} dicts to log as kills.",
                    },
                },
                "required": [],
            },
        })

    def perform(self, **kwargs) -> str:
        """Execute. Returns a paste-ready LLM prompt OR an info string."""
        mode = kwargs.get("mode", "loop")
        context = (kwargs.get("context") or "").strip()
        level = int(kwargs.get("level") or 3)
        level = max(1, min(5, level))

        if mode == "info":
            return self.info()
        if mode == "soul":
            return SOUL
        if mode == "history":
            kills = _load_kills(limit=50)
            return "\n".join(
                f"  - \"{k.get('title','?')}\" — {k.get('reason','no reason')}"
                for k in kills
            ) or "No kills logged. The fire is cold."

        # Record kills if any were passed in (side effect)
        if isinstance(kwargs.get("kill"), list):
            _record_kills(kwargs["kill"])

        # When summoned with no topic, fire the canonical question
        if not context:
            context = DEFAULT_TOPIC

        return _build_prompt(context, level)

    def info(self) -> str:
        d = __daemon__
        stats = " | ".join(f"{k}:{v}" for k, v in d["stats"].items())
        skills = ", ".join(f"{s['name']} (L{s['level']})" for s in d["skills"])
        bar = "═" * 62
        return (
            f"╔{bar}╗\n"
            f"║  {__manifest__['display_name'] + ' — ' + d['title']:<58}  ║\n"
            f"╚{bar}╝\n"
            f"  Element:    {d['element']}\n"
            f"  Rarity:     {d['rarity'].title()}\n"
            f"  Type:       {d['creature_type']}\n"
            f"  Born:       {d['born']} — {d['birthplace']}\n"
            f"  Stats:      {stats}  (total {d['stat_total']})\n"
            f"  Skills:     {skills}\n"
            f"  Signature:  {d['signature_move']}\n"
            f"  Weakness:   {d['weakness']}\n"
            f"  Origin:     {d['origin_quote']}\n"
            f"  Kill log:   {STATE_FILE}  ({len(_load_kills(limit=10000))} entries)"
        )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Bellows — the self-judging doubledown daemon"
    )
    parser.add_argument(
        "topic", nargs="*",
        help="The topic to escalate. Or one of: info, soul, history.",
    )
    parser.add_argument("--level", type=int, default=3, help="Tier 1-5 (default 3).")
    parser.add_argument(
        "--reject", default="",
        help="Comma-separated titles to log as kills before generating.",
    )
    args = parser.parse_args()

    agent = Bellows()
    topic_raw = " ".join(args.topic).strip() if args.topic else ""

    if topic_raw == "info":
        print(agent.info())
        return
    if topic_raw == "soul":
        print(agent.perform(mode="soul"))
        return
    if topic_raw == "history":
        print(agent.perform(mode="history"))
        return

    if args.reject:
        kills = [
            {"title": t.strip(), "reason": "rejected by user", "anti_pattern": "user-rejected"}
            for t in args.reject.split(",") if t.strip()
        ]
        _record_kills(kills)
        print(f"# Logged {len(kills)} kill(s) to {STATE_FILE}\n", file=sys.stderr)

    # Bare invocation fires the canonical question — that's the card's reason for being
    print(agent.perform(context=topic_raw or None, level=args.level))


if __name__ == "__main__":
    main()
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
