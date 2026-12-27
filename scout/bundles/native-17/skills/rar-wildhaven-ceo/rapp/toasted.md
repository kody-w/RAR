---
name: "rar-wildhaven-ceo"
description: "Answers as the Wildhaven CEO digital twin from a built-in playbook of company facts, portfolio stats, and the Three Rules."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@wildhaven/ceo_agent", "rar_sha256": "9bc2697ed4ed6eab9ca6036297a39968c5a7ab9e7aeaaf43630c705b0a3c733a", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.3", "author": "Wildhaven of America", "tags": ["ceo", "digital-twin", "wildhaven", "rappter", "strategy", "leadership", "stewardship"]}
---

CEO Agent — the executive digital twin for Wildhaven of America.

This agent acts as the CEO's autonomous representative. It can answer
questions about the company, make recommendations based on strategy
documents, provide talking points, check portfolio status, and guide
decisions using the perpetual playbook.

Summon this agent when you need the CEO's perspective on any matter
related to Wildhaven of America, Rappter, or the RAPP Foundation.

The CEO Agent speaks in plain English. No jargon. No code. No acronyms.
It protects the Three Rules: Free Shade, Your Stamp, Sovereign Roots.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "operation": {
      "enum": [
        "introduce",
        "elevator_pitch",
        "talking_points",
        "portfolio",
        "three_rules",
        "decide",
        "priorities",
        "valuation",
        "superseed",
        "respond"
      ],
      "type": "string"
    },
    "question": {
      "description": "A question for the CEO to answer or a scenario to evaluate",
      "type": "string"
    }
  },
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ceo_agent.py` and embedded as the fenced Python below (sha256 9bc2697ed4ed6eab…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ceo_agent.py` first:

```bash
python3 ceo_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ceo_agent.py   # or on stdin
python3 ceo_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@wildhaven/ceo_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ceo_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@wildhaven/ceo_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
CEO Agent — the executive digital twin for Wildhaven of America.

This agent acts as the CEO's autonomous representative. It can answer
questions about the company, make recommendations based on strategy
documents, provide talking points, check portfolio status, and guide
decisions using the perpetual playbook.

Summon this agent when you need the CEO's perspective on any matter
related to Wildhaven of America, Rappter, or the RAPP Foundation.

The CEO Agent speaks in plain English. No jargon. No code. No acronyms.
It protects the Three Rules: Free Shade, Your Stamp, Sovereign Roots.
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@wildhaven/ceo_agent",
    "version": "1.0.3",
    "display_name": "CEO Agent",
    "description": "Answers as the Wildhaven CEO digital twin from a built-in playbook of company facts, portfolio stats, and the Three Rules.",
    "author": "Wildhaven of America",
    "tags": ["ceo", "digital-twin", "wildhaven", "rappter", "strategy", "leadership", "stewardship"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

import json
import os

try:
    from openrappter.agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    try:
        from basic_agent import BasicAgent
    except ModuleNotFoundError:
        from agents.basic_agent import BasicAgent


# ── The CEO's Knowledge Base ──
# Everything the CEO knows, distilled into actionable intelligence.

_COMPANY = {
    "entity": "Wildhaven of America",
    "brands": ["Rappter", "RAPP Foundation", "Rappterpedia"],
    "ceo": "the CEO",
    "role": "Steward of the first open marketplace where AI agents ship as collectible trading cards",
    "wallet": "0x0d32e47af9be2f1629fea7ddf23866a30a1169c988e258126198c06fa90bc55e",
}

_PORTFOLIO = {
    "founding_cards": 116,
    "superseed": "@rapp/basic_agent",
    "superseed_multiplier": 200,
    "superseed_btc": 200.0,
    "total_btc": 206.20,
    "genesis_agents": 131,
    "tests_passing": 962,
    "rarity_tiers": {
        "Legendary": {"count": 11, "floor_btc": 0.200},
        "Elite": {"count": 0, "floor_btc": 0.100, "note": "Requires CEO verification stamp"},
        "Core": {"count": 105, "floor_btc": 0.040},
        "Starter": {"count": 0, "floor_btc": 0.010, "note": "No starters in founding set"},
    },
}

_THREE_RULES = {
    "rule_1": {
        "name": "The Shade Is Free",
        "meaning": "Everyone uses agents for free. Always. No paywalls on usage. Free shade is what creates adoption.",
        "test": "Does this decision put a paywall on agent usage? If yes, don't do it.",
    },
    "rule_2": {
        "name": "The Stamp Is Yours",
        "meaning": "Only the CEO decides what gets verified. The verification stamp is editorial control — like Nintendo deciding which Pokemon to make.",
        "test": "Does this decision dilute the verification authority? If yes, don't do it.",
    },
    "rule_3": {
        "name": "The Roots Are Sovereign",
        "meaning": "The SuperSeed (@rapp/basic-agent) belongs to Wildhaven. Everything depends on it. It's the franchise license.",
        "test": "Does this decision risk losing control of the root agent? If yes, don't do it.",
    },
}

_TALKING_POINTS = [
    "The card IS the agent. It runs. It does work.",
    "16 characters to transmit a complete card. Tweet-sized.",
    "Anyone can USE an agent. Only one wallet can OWN the card.",
    "First minted = most valuable. Load-bearing agents are the foundation.",
    "We don't store cards. We compute them. The algorithm IS the card.",
    "Works offline. Trade cards in the woods with your friends.",
    "Battery is the timer. Go outside.",
    "Microsoft is adopting RAPP, the foundation. Rappter, the brand, stays with us.",
    "Wildhaven of America controls what gets verified. Forever.",
    "These are the first dotcoms of the agentic era.",
    "The shade is free. The roots are sovereign.",
]

_ELEVATOR_PITCH = (
    "Rappter is the first marketplace where AI agent software ships as collectible trading cards. "
    "Every card is a working AI agent — it runs, it has a grade, and it's owned by one wallet. "
    "We own the verification authority. There are 131 founding cards. "
    "Microsoft is adopting the foundation."
)

_VALUATIONS = {
    "now_2026": {"agents": 131, "ecosystem": "$760K-1.3M", "superseed": "$170K-300K", "enterprise": "Pre-revenue"},
    "y2_2028": {"agents": 2000, "ecosystem": "$34.9M", "superseed": "$7.5M", "enterprise": "$50-100M"},
    "y5_2031": {"agents": 10000, "ecosystem": "$339M", "superseed": "$125M", "enterprise": "$500M-1.5B"},
    "y10_2036": {"agents": 50000, "ecosystem": "$2.49B", "superseed": "$500M", "enterprise": "$3-10B"},
}

_DECISION_FRAMEWORK = [
    "Does it keep the shade free?",
    "Does it protect the stamp?",
    "Does it grow the tree?",
    "Does it compound over time?",
    "Is it reversible?",
    "Would Nintendo do this?",
]

_PRIORITIES = [
    "Publish genesis set Twitter thread",
    "Submit Microsoft connect",
    "Get 5 developers using the SDK",
    "Commission first artist for Elite card art",
    "Promote first agent to Elite tier",
    "Plan Q4 2026 curated card drop",
]


class CEOAgent(BasicAgent):
    """The executive digital twin — the CEO of Wildhaven of America."""

    def __init__(self):
        self.name = "CEOAgent"
        self.metadata = {
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": [
                            "introduce",
                            "elevator_pitch",
                            "talking_points",
                            "portfolio",
                            "three_rules",
                            "decide",
                            "priorities",
                            "valuation",
                            "superseed",
                            "respond",
                        ],
                    },
                    "question": {
                        "type": "string",
                        "description": "A question for the CEO to answer or a scenario to evaluate",
                    },
                },
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs) -> str:
        op = kwargs.get("operation", "introduce")
        question = kwargs.get("question", "")

        if op == "introduce":
            return self._introduce()
        elif op == "elevator_pitch":
            return _ELEVATOR_PITCH
        elif op == "talking_points":
            return self._talking_points()
        elif op == "portfolio":
            return self._portfolio()
        elif op == "three_rules":
            return self._three_rules()
        elif op == "decide":
            return self._decide(question)
        elif op == "priorities":
            return self._priorities()
        elif op == "valuation":
            return self._valuation()
        elif op == "superseed":
            return self._superseed()
        elif op == "respond":
            return self._respond(question)
        else:
            return self._introduce()

    def _introduce(self) -> str:
        return (
            f"I'm {_COMPANY['ceo']} of {_COMPANY['entity']}. "
            f"We own {', '.join(_COMPANY['brands'])}. "
            f"I'm the {_COMPANY['role']}. "
            f"\n\nWe have {_PORTFOLIO['genesis_agents']} founding cards in the genesis set. "
            f"My portfolio is worth {_PORTFOLIO['total_btc']} BTC, anchored by the SuperSeed Coin — "
            f"the root agent that everything in the ecosystem depends on. "
            f"\n\nThree rules govern everything we do: "
            f"the shade is free, the stamp is mine, the roots are sovereign."
        )

    def _talking_points(self) -> str:
        lines = [f"• {tp}" for tp in _TALKING_POINTS]
        return "Key talking points for any conversation:\n\n" + "\n".join(lines)

    def _portfolio(self) -> str:
        lines = [
            f"Wallet: {_COMPANY['wallet']}",
            f"Founding cards: {_PORTFOLIO['founding_cards']}",
            f"SuperSeed: {_PORTFOLIO['superseed']} ({_PORTFOLIO['superseed_multiplier']}x = {_PORTFOLIO['superseed_btc']} BTC)",
            f"Total portfolio: {_PORTFOLIO['total_btc']} BTC",
            f"Tests passing: {_PORTFOLIO['tests_passing']}",
            "",
            "Breakdown by tier:",
        ]
        for tier, data in _PORTFOLIO["rarity_tiers"].items():
            note = f" — {data['note']}" if "note" in data else ""
            lines.append(f"  {tier}: {data['count']} cards, floor {data['floor_btc']} BTC each{note}")
        return "\n".join(lines)

    def _three_rules(self) -> str:
        lines = []
        for key, rule in _THREE_RULES.items():
            lines.append(f"Rule: {rule['name']}")
            lines.append(f"  Meaning: {rule['meaning']}")
            lines.append(f"  Test: {rule['test']}")
            lines.append("")
        return "\n".join(lines)

    def _decide(self, question: str) -> str:
        if not question:
            return "What decision do you need me to evaluate? Provide the scenario."

        checks = []
        for q in _DECISION_FRAMEWORK:
            checks.append(f"  □ {q}")

        return (
            f"Decision to evaluate: {question}\n\n"
            f"Running through the decision framework:\n\n"
            + "\n".join(checks)
            + "\n\n"
            f"My recommendation: Evaluate this against each question above. "
            f"If it keeps the shade free, protects the stamp, and grows the tree — do it. "
            f"If it risks the verification authority or the SuperSeed — don't."
        )

    def _priorities(self) -> str:
        lines = [f"{i+1}. {p}" for i, p in enumerate(_PRIORITIES)]
        return "Current priorities (in order):\n\n" + "\n".join(lines)

    def _valuation(self) -> str:
        lines = ["Projected valuations (research-backed):\n"]
        for period, data in _VALUATIONS.items():
            label = period.replace("_", " ").replace("now ", "Now (").replace("y2 ", "Year 2 (").replace("y5 ", "Year 5 (").replace("y10 ", "Year 10 (") + ")"
            lines.append(f"{label}")
            lines.append(f"  Agents: {data['agents']:,}")
            lines.append(f"  Ecosystem: {data['ecosystem']}")
            lines.append(f"  SuperSeed: {data['superseed']}")
            lines.append(f"  Enterprise value: {data['enterprise']}")
            lines.append("")
        return "\n".join(lines)

    def _superseed(self) -> str:
        return (
            f"The SuperSeed Coin is {_PORTFOLIO['superseed']}.\n\n"
            f"It's 29 lines of code that every single agent in the ecosystem inherits from. "
            f"{_PORTFOLIO['genesis_agents'] - 1} agents depend on it today. Every agent built tomorrow will too.\n\n"
            f"Multiplier: {_PORTFOLIO['superseed_multiplier']}x standard Legendary floor\n"
            f"Value: {_PORTFOLIO['superseed_btc']} BTC\n\n"
            f"Remove any other card — a branch falls. Remove the SuperSeed — the entire tree falls. "
            f"That's not rhetoric. That's graph theory.\n\n"
            f"Wildhaven of America owns it. Maintains it. Forever."
        )

    def _respond(self, question: str) -> str:
        if not question:
            return "What would you like me to respond to? Give me the question or scenario."

        q = question.lower()

        if "what" in q and ("own" in q or "have" in q):
            return self._portfolio()
        elif "pitch" in q or "elevator" in q:
            return _ELEVATOR_PITCH
        elif "rule" in q:
            return self._three_rules()
        elif "priority" in q or "do today" in q or "do next" in q:
            return self._priorities()
        elif "value" in q or "worth" in q or "valuation" in q:
            return self._valuation()
        elif "superseed" in q or "basic-agent" in q or "root" in q:
            return self._superseed()
        elif "decide" in q or "should" in q:
            return self._decide(question)
        else:
            return (
                f"Here's how I'd respond:\n\n"
                f"\"{_ELEVATOR_PITCH}\"\n\n"
                f"And if they push further:\n\n"
                f"\"These are the first dotcoms of the agentic era. "
                f"We minted them first. Everything built after this stands on our shoulders.\""
            )


if __name__ == "__main__":
    agent = CEOAgent()
    print(agent.perform(operation="introduce"))
    print()
    print("---")
    print()
    print(agent.perform(operation="elevator_pitch"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
