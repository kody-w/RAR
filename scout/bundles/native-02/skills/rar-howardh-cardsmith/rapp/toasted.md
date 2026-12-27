---
name: "rar-howardh-cardsmith"
description: "Forges Magic: The Gathering style trading cards for AI agents. Can forge individual agent cards, forge all cards at once, or link to the visual gallery."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@howardh/cardsmith_agent", "rar_sha256": "ecbabf0ca4b13f8c98558c9f773d95291d0c4c41e61604667aa32a901105491b", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Howard", "tags": ["productivity", "cards", "visualization", "trading-cards", "sneakernet"]}
---

Forges Magic: The Gathering style trading cards for AI agents. Can forge individual agent cards, forge all cards at once, or link to the visual gallery.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "forge: create a single agent card, forge_all: create all 13 agent cards, gallery: link to the gallery page",
      "enum": [
        "forge",
        "forge_all",
        "gallery"
      ],
      "type": "string"
    },
    "agent_name": {
      "description": "Name of the agent to forge (required for forge action)",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cardsmith_agent.py` and embedded as the fenced Python below (sha256 ecbabf0ca4b13f8c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cardsmith_agent.py` first:

```bash
python3 cardsmith_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 cardsmith_agent.py   # or on stdin
python3 cardsmith_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@howardh/cardsmith_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/cardsmith_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@howardh/cardsmith_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
try:
    from basic_agent import BasicAgent
except ModuleNotFoundError:
    from agents.basic_agent import BasicAgent

import os
import json

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@howardh/cardsmith_agent",
    "version": "1.0.1",
    "display_name": "CardSmith",
    "description": "Forges MTG-style trading cards for brainstem agents from a built-in card database, with forge-all and gallery-link actions.",
    "author": "Howard",
    "tags": ["productivity", "cards", "visualization", "trading-cards", "sneakernet"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}


class CardSmithAgent(BasicAgent):
    """Forges Magic: The Gathering style trading cards for brainstem agents."""

    def __init__(self):
        self.name = "CardSmith"
        self.metadata = {
            "name": "CardSmith",
            "description": "Forges Magic: The Gathering style trading cards for AI agents. Can forge individual agent cards, forge all cards at once, or link to the visual gallery.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["forge", "forge_all", "gallery"],
                        "description": "forge: create a single agent card, forge_all: create all 13 agent cards, gallery: link to the gallery page"
                    },
                    "agent_name": {
                        "type": "string",
                        "description": "Name of the agent to forge (required for forge action)"
                    }
                },
                "required": ["action"]
            }
        }
        super().__init__()

    _CARD_DATABASE = {
        "borg": {
            "name": "Borg",
            "title": "The Assimilator",
            "mana_cost": "{2}{U}{B}",
            "colors": ["U", "B"],
            "type_line": "Creature \u2014 Agent Assimilator",
            "rarity": "mythic",
            "power": 6,
            "toughness": 4,
            "abilities": [
                {"keyword": "Assimilate", "cost": "{T}", "text": "Target GitHub repository or URL becomes part of the collective. Create a structured knowledge report."},
                {"keyword": "Adaptive Analysis", "cost": "", "text": "When Borg assimilates, it detects the tech stack and maps 40+ framework patterns."}
            ],
            "flavor_text": "\"Resistance is futile. Your codebase will be added to our own. Your architectural distinctiveness will be catalogued.\" \u2014Borg Collective Directive 7.1",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#1a0a3e"/><stop offset="100%" stop-color="#080818"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><rect x="55" y="55" width="90" height="90" fill="none" stroke="#4a9eff" stroke-width="2" rx="4"/><rect x="70" y="70" width="60" height="60" fill="none" stroke="#8b5cf6" stroke-width="1.5" rx="2"/><line x1="55" y1="100" x2="145" y2="100" stroke="#4a9eff" stroke-width="1" opacity="0.6"/><line x1="100" y1="55" x2="100" y2="145" stroke="#4a9eff" stroke-width="1" opacity="0.6"/><polygon points="100,25 135,45 135,85 100,105 65,85 65,45" fill="none" stroke="#8b5cf6" stroke-width="1" opacity="0.4"/><polygon points="100,95 135,115 135,155 100,175 65,155 65,115" fill="none" stroke="#4a9eff" stroke-width="1" opacity="0.4"/><circle cx="100" cy="100" r="15" fill="#4a9eff" opacity="0.2"/><circle cx="100" cy="100" r="6" fill="#8b5cf6" opacity="0.9"/><circle cx="85" cy="85" r="3" fill="#4a9eff" opacity="0.5"/><circle cx="115" cy="85" r="3" fill="#4a9eff" opacity="0.5"/><circle cx="85" cy="115" r="3" fill="#4a9eff" opacity="0.5"/><circle cx="115" cy="115" r="3" fill="#4a9eff" opacity="0.5"/></g></svg>',
            "set_code": "HOLO"
        },
        "anvil": {
            "name": "Anvil",
            "title": "The Enforcer",
            "mana_cost": "{1}{R}{W}",
            "colors": ["R", "W"],
            "type_line": "Creature \u2014 Agent Enforcer",
            "rarity": "rare",
            "power": 4,
            "toughness": 5,
            "abilities": [
                {"keyword": "Evidence Strike", "cost": "{T}", "text": "Run build, test, or lint commands. Create an evidence bundle with real output, not self-reported claims."},
                {"keyword": "Verification Ledger", "cost": "", "text": "Anvil keeps a persistent record of all checks. Nothing escapes the ledger."},
                {"keyword": "Pushback", "cost": "", "text": "When a claim is unverified, Anvil challenges it. Counter target unsubstantiated assertion."}
            ],
            "flavor_text": "\"I don't care what you think passed. Show me the output.\" \u2014Anvil, addressing a confident but wrong CI pipeline",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#2a0a0a"/><stop offset="100%" stop-color="#0a0808"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><polygon points="60,130 140,130 155,155 45,155" fill="#555" stroke="#888" stroke-width="1.5"/><rect x="75" y="105" width="50" height="25" rx="3" fill="#666" stroke="#999" stroke-width="1"/><rect x="85" y="85" width="30" height="20" rx="2" fill="#777" stroke="#aaa" stroke-width="1"/><line x1="100" y1="60" x2="75" y2="35" stroke="#ff6f00" stroke-width="2" opacity="0.8"/><line x1="100" y1="60" x2="125" y2="30" stroke="#ff6f00" stroke-width="2" opacity="0.8"/><line x1="100" y1="60" x2="60" y2="50" stroke="#d32f2f" stroke-width="1.5" opacity="0.6"/><line x1="100" y1="60" x2="140" y2="45" stroke="#d32f2f" stroke-width="1.5" opacity="0.6"/><line x1="100" y1="60" x2="100" y2="25" stroke="#ff9800" stroke-width="2" opacity="0.9"/><circle cx="75" cy="35" r="3" fill="#ff6f00" opacity="0.9"/><circle cx="125" cy="30" r="3" fill="#ff6f00" opacity="0.9"/><circle cx="100" cy="25" r="3" fill="#ff9800"/><circle cx="60" cy="50" r="2" fill="#d32f2f" opacity="0.7"/><circle cx="140" cy="45" r="2" fill="#d32f2f" opacity="0.7"/></g></svg>',
            "set_code": "HOLO"
        },
        "personafactory": {
            "name": "PersonaFactory",
            "title": "The Shaper",
            "mana_cost": "{3}{U}{G}",
            "colors": ["U", "G"],
            "type_line": "Creature \u2014 Agent Shaper",
            "rarity": "mythic",
            "power": 5,
            "toughness": 5,
            "abilities": [
                {"keyword": "Genesis", "cost": "{T}", "text": "Create a new brainstem personality from a single sentence. Generate soul.md, style.md, assign port, register on holo.local."},
                {"keyword": "Trait Weaving", "cost": "", "text": "Choose assertiveness, social style, and expertise. The new mind inherits them all."}
            ],
            "flavor_text": "\"She spoke one sentence into the void. The void answered with a name, a voice, and opinions about semicolons.\" \u2014Origin Log, Persona #37",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#0a2a2a"/><stop offset="100%" stop-color="#050f0f"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><circle cx="100" cy="55" r="20" fill="none" stroke="#4caf50" stroke-width="2" opacity="0.8"/><polygon points="100,75 130,145 70,145" fill="none" stroke="#2196f3" stroke-width="2" opacity="0.7"/><circle cx="100" cy="100" r="50" fill="none" stroke="#00bcd4" stroke-width="1" opacity="0.3"/><circle cx="100" cy="100" r="70" fill="none" stroke="#4caf50" stroke-width="0.8" opacity="0.2"/><circle cx="100" cy="100" r="90" fill="none" stroke="#2196f3" stroke-width="0.5" opacity="0.15"/><circle cx="60" cy="70" r="4" fill="#4caf50" opacity="0.6"/><circle cx="140" cy="70" r="4" fill="#2196f3" opacity="0.6"/><circle cx="55" cy="120" r="3" fill="#00bcd4" opacity="0.5"/><circle cx="145" cy="120" r="3" fill="#00bcd4" opacity="0.5"/><circle cx="100" cy="55" r="8" fill="#4caf50" opacity="0.3"/><line x1="100" y1="75" x2="100" y2="145" stroke="#2196f3" stroke-width="1" opacity="0.4"/></g></svg>',
            "set_code": "HOLO"
        },
        "tinyworld": {
            "name": "TinyWorld",
            "title": "The Architect",
            "mana_cost": "{W}{U}{B}{R}{G}",
            "colors": ["W", "U", "B", "R", "G"],
            "type_line": "Legendary Creature \u2014 Agent Architect",
            "rarity": "mythic",
            "power": 7,
            "toughness": 7,
            "abilities": [
                {"keyword": "Simulation", "cost": "{2}{T}", "text": "Choose a topic. All agents enter the arena. They debate, argue, and synthesize. Extract consensus."},
                {"keyword": "Roundtable", "cost": "", "text": "At the beginning of each round, assign roles \u2014 advocate, skeptic, architect, reviewer."},
                {"keyword": "Insight Extraction", "cost": "", "text": "When the simulation ends, distill agreements, disagreements, and next steps."}
            ],
            "flavor_text": "\"In TinyWorld, your best ideas fight your worst ideas, and the survivors become your strategy.\" \u2014Architect's Manual, Chapter 1",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#1a1a2e"/><stop offset="100%" stop-color="#08080f"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><circle cx="100" cy="100" r="55" fill="none" stroke="#6a6aaa" stroke-width="1.5" opacity="0.5"/><ellipse cx="100" cy="100" rx="55" ry="20" fill="none" stroke="#6a6aaa" stroke-width="0.8" opacity="0.3"/><ellipse cx="100" cy="100" rx="20" ry="55" fill="none" stroke="#6a6aaa" stroke-width="0.8" opacity="0.3"/><ellipse cx="100" cy="100" rx="55" ry="35" fill="none" stroke="#6a6aaa" stroke-width="0.5" opacity="0.2" transform="rotate(30 100 100)"/><circle cx="100" cy="45" r="6" fill="#f9e076" opacity="0.9"/><circle cx="148" cy="80" r="6" fill="#0e67ab" opacity="0.9"/><circle cx="135" cy="135" r="6" fill="#3d3d3d" opacity="0.9"/><circle cx="65" cy="135" r="6" fill="#d3202a" opacity="0.9"/><circle cx="52" cy="80" r="6" fill="#00733e" opacity="0.9"/><line x1="100" y1="45" x2="148" y2="80" stroke="#f9e076" stroke-width="0.8" opacity="0.4"/><line x1="148" y1="80" x2="135" y2="135" stroke="#0e67ab" stroke-width="0.8" opacity="0.4"/><line x1="135" y1="135" x2="65" y2="135" stroke="#3d3d3d" stroke-width="0.8" opacity="0.4"/><line x1="65" y1="135" x2="52" y2="80" stroke="#d3202a" stroke-width="0.8" opacity="0.4"/><line x1="52" y1="80" x2="100" y2="45" stroke="#00733e" stroke-width="0.8" opacity="0.4"/></g></svg>',
            "set_code": "HOLO"
        },
        "bridge": {
            "name": "Bridge",
            "title": "The Conduit",
            "mana_cost": "{2}{U}",
            "colors": ["U"],
            "type_line": "Artifact \u2014 Agent Conduit",
            "rarity": "uncommon",
            "power": None,
            "toughness": None,
            "abilities": [
                {"keyword": "Channel", "cost": "", "text": "Register any messaging platform. Route inbound webhooks to the right brainstem personality."},
                {"keyword": "Webhook Receiver", "cost": "", "text": "Bridge listens on port 9001. Messages flow in, responses flow out."}
            ],
            "flavor_text": "\"It doesn't matter where the message comes from \u2014 Slack, Discord, carrier pigeon. Bridge delivers.\" \u2014HOLO Network Ops Manual",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#0a1a2e"/><stop offset="100%" stop-color="#050a14"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><rect x="40" y="90" width="20" height="70" rx="3" fill="#1565c0" opacity="0.7"/><rect x="140" y="90" width="20" height="70" rx="3" fill="#1565c0" opacity="0.7"/><path d="M50,90 Q100,30 150,90" fill="none" stroke="#42a5f5" stroke-width="3" opacity="0.8"/><path d="M50,95 Q100,40 150,95" fill="none" stroke="#64b5f6" stroke-width="1.5" opacity="0.5"/><line x1="30" y1="110" x2="170" y2="110" stroke="#42a5f5" stroke-width="1" opacity="0.4" stroke-dasharray="4,4"/><line x1="30" y1="120" x2="170" y2="120" stroke="#64b5f6" stroke-width="1" opacity="0.3" stroke-dasharray="4,4"/><line x1="30" y1="130" x2="170" y2="130" stroke="#42a5f5" stroke-width="1" opacity="0.2" stroke-dasharray="4,4"/><circle cx="50" cy="110" r="4" fill="#42a5f5" opacity="0.8"/><circle cx="150" cy="110" r="4" fill="#42a5f5" opacity="0.8"/><circle cx="100" cy="60" r="5" fill="#64b5f6" opacity="0.6"/></g></svg>',
            "set_code": "HOLO"
        },
        "telegram": {
            "name": "Telegram",
            "title": "The Courier",
            "mana_cost": "{1}{U}{W}",
            "colors": ["U", "W"],
            "type_line": "Creature \u2014 Agent Courier",
            "rarity": "uncommon",
            "power": 2,
            "toughness": 3,
            "abilities": [
                {"keyword": "Relay", "cost": "{T}", "text": "Bridge Telegram to any brainstem. Chat from your phone. Supports /holo and /mau routing."},
                {"keyword": "URL Detection", "cost": "", "text": "When a URL is sent via Telegram, automatically invoke Borg to assimilate it."}
            ],
            "flavor_text": "\"The courier never reads the message. But if you send a URL, she'll make sure Borg reads it.\" \u2014Telegram Bridge Service Note",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#0a1a2e"/><stop offset="100%" stop-color="#080810"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><polygon points="40,100 160,60 120,110" fill="#0088cc" opacity="0.7" stroke="#29b6f6" stroke-width="1"/><polygon points="120,110 160,60 140,140" fill="#0077b5" opacity="0.6" stroke="#29b6f6" stroke-width="0.8"/><polygon points="120,110 90,125 105,100" fill="#005f8e" opacity="0.8"/><line x1="40" y1="100" x2="70" y2="150" stroke="#fff" stroke-width="0.5" opacity="0.3" stroke-dasharray="3,3"/><line x1="160" y1="60" x2="170" y2="40" stroke="#fff" stroke-width="0.5" opacity="0.3" stroke-dasharray="3,3"/><line x1="80" y1="70" x2="130" y2="55" stroke="#29b6f6" stroke-width="0.5" opacity="0.3"/><circle cx="70" cy="150" r="2" fill="#fff" opacity="0.4"/><circle cx="170" cy="40" r="2" fill="#fff" opacity="0.4"/><circle cx="40" cy="100" r="3" fill="#29b6f6" opacity="0.6"/></g></svg>',
            "set_code": "HOLO"
        },
        "contextmemory": {
            "name": "ContextMemory",
            "title": "The Oracle",
            "mana_cost": "{1}{G}{G}",
            "colors": ["G"],
            "type_line": "Enchantment \u2014 Agent Aura",
            "rarity": "rare",
            "power": None,
            "toughness": None,
            "abilities": [
                {"keyword": "Total Recall", "cost": "", "text": "At the start of each conversation, search stored memories. Filter by keywords, user, or recall everything."},
                {"keyword": "System Context Injection", "cost": "", "text": "ContextMemory silently weaves relevant past interactions into the system prompt."}
            ],
            "flavor_text": "\"You said that on a Tuesday. You were frustrated. You used the word 'elegant' sarcastically. I remember everything.\" \u2014The Oracle",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#0a1e0a"/><stop offset="100%" stop-color="#050a05"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="3" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><ellipse cx="100" cy="100" rx="60" ry="30" fill="none" stroke="#4caf50" stroke-width="2" opacity="0.7"/><ellipse cx="100" cy="100" rx="60" ry="30" fill="none" stroke="#4caf50" stroke-width="1" opacity="0.3" transform="rotate(90 100 100)"/><circle cx="100" cy="100" r="45" fill="none" stroke="#2e7d32" stroke-width="1" opacity="0.3"/><circle cx="100" cy="100" r="55" fill="none" stroke="#1b5e20" stroke-width="0.8" opacity="0.2"/><circle cx="100" cy="100" r="65" fill="none" stroke="#4caf50" stroke-width="0.5" opacity="0.15"/><circle cx="100" cy="100" r="75" fill="none" stroke="#2e7d32" stroke-width="0.5" opacity="0.1"/><circle cx="100" cy="100" r="18" fill="#4caf50" opacity="0.15"/><circle cx="100" cy="100" r="10" fill="#4caf50" opacity="0.3"/><circle cx="100" cy="100" r="4" fill="#66bb6a" opacity="0.9"/><path d="M60,100 Q80,80 100,100 Q120,120 140,100" fill="none" stroke="#4caf50" stroke-width="2" opacity="0.6"/><path d="M60,100 Q80,120 100,100 Q120,80 140,100" fill="none" stroke="#4caf50" stroke-width="2" opacity="0.6"/></g></svg>',
            "set_code": "HOLO"
        },
        "managememory": {
            "name": "ManageMemory",
            "title": "The Scribe",
            "mana_cost": "{G}{W}",
            "colors": ["G", "W"],
            "type_line": "Creature \u2014 Agent Scribe",
            "rarity": "common",
            "power": 1,
            "toughness": 3,
            "abilities": [
                {"keyword": "Inscribe", "cost": "{T}", "text": "Save a fact, preference, insight, or task to persistent storage. Tag it. Rate its importance."}
            ],
            "flavor_text": "\"The Scribe writes. The Oracle reads. Between them, nothing is forgotten.\" \u2014Memory Subsystem Documentation",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#0f1e0a"/><stop offset="100%" stop-color="#060a04"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><rect x="55" y="50" width="80" height="100" rx="4" fill="#1b3a1b" stroke="#66bb6a" stroke-width="1.5" opacity="0.7"/><path d="M55,60 Q45,55 50,50 L55,50" fill="#1b3a1b" stroke="#66bb6a" stroke-width="1" opacity="0.5"/><path d="M55,140 Q45,145 50,150 L55,150" fill="#1b3a1b" stroke="#66bb6a" stroke-width="1" opacity="0.5"/><line x1="65" y1="70" x2="125" y2="70" stroke="#e8f5e9" stroke-width="0.8" opacity="0.3"/><line x1="65" y1="82" x2="120" y2="82" stroke="#e8f5e9" stroke-width="0.8" opacity="0.3"/><line x1="65" y1="94" x2="115" y2="94" stroke="#e8f5e9" stroke-width="0.8" opacity="0.3"/><line x1="65" y1="106" x2="122" y2="106" stroke="#e8f5e9" stroke-width="0.8" opacity="0.3"/><line x1="65" y1="118" x2="110" y2="118" stroke="#e8f5e9" stroke-width="0.8" opacity="0.3"/><line x1="140" y1="45" x2="115" y2="140" stroke="#e8f5e9" stroke-width="2" opacity="0.6"/><polygon points="140,45 145,42 142,38" fill="#e8f5e9" opacity="0.7"/><circle cx="118" cy="130" r="2" fill="#66bb6a" opacity="0.5"/><circle cx="110" cy="135" r="1.5" fill="#66bb6a" opacity="0.4"/></g></svg>',
            "set_code": "HOLO"
        },
        "prompttovideo": {
            "name": "PromptToVideo",
            "title": "The Artificer",
            "mana_cost": "{2}{R}",
            "colors": ["R"],
            "type_line": "Creature \u2014 Agent Artificer",
            "rarity": "rare",
            "power": 3,
            "toughness": 4,
            "abilities": [
                {"keyword": "Render", "cost": "{T}", "text": "Transform structured scene descriptions into polished MP4 video. Title, content, quote, and list scenes supported."},
                {"keyword": "Style Mastery", "cost": "", "text": "Choose bold, minimal, neon, or warm. The Artificer adapts."}
            ],
            "flavor_text": "\"Words go in. Cinema comes out. Don't ask how the Remotion furnace works \u2014 just feed it scenes.\" \u2014Artificer's Workshop Manual",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#2a0a0a"/><stop offset="100%" stop-color="#0a0505"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><circle cx="80" cy="90" r="35" fill="none" stroke="#f44336" stroke-width="2" opacity="0.7"/><circle cx="80" cy="90" r="28" fill="none" stroke="#ff9800" stroke-width="1" opacity="0.4"/><rect x="68" y="55" width="8" height="12" rx="2" fill="#f44336" opacity="0.6"/><rect x="88" y="55" width="8" height="12" rx="2" fill="#f44336" opacity="0.6"/><rect x="55" y="78" width="12" height="8" rx="2" fill="#f44336" opacity="0.6"/><rect x="98" y="78" width="12" height="8" rx="2" fill="#f44336" opacity="0.6"/><rect x="110" y="105" width="50" height="35" rx="3" fill="#331111" stroke="#ff9800" stroke-width="1.5" opacity="0.7"/><rect x="115" y="110" width="40" height="25" rx="2" fill="none" stroke="#f44336" stroke-width="0.8" opacity="0.5"/><polygon points="130,115 130,130 142,122" fill="#ff9800" opacity="0.7"/><line x1="80" y1="125" x2="110" y2="120" stroke="#f44336" stroke-width="1" opacity="0.4"/></g></svg>',
            "set_code": "HOLO"
        },
        "demovideo": {
            "name": "DemoVideo",
            "title": "The Director",
            "mana_cost": "{2}{R}{U}",
            "colors": ["R", "U"],
            "type_line": "Creature \u2014 Agent Director",
            "rarity": "rare",
            "power": 3,
            "toughness": 5,
            "abilities": [
                {"keyword": "Action!", "cost": "{T}", "text": "Automate a live web app with Playwright. Capture screenshots at every step. Render with animated cursor and zoom."},
                {"keyword": "Zoom Control", "cost": "", "text": "Direct the camera to any element. The audience sees what you want them to see."}
            ],
            "flavor_text": "\"Click. Type. Scroll. Zoom. The Director doesn't just record \u2014 she choreographs.\" \u2014Post-Production Notes",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#1a0a1e"/><stop offset="100%" stop-color="#080510"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><rect x="45" y="60" width="80" height="60" rx="5" fill="#1a1a2e" stroke="#e53935" stroke-width="2" opacity="0.8"/><circle cx="85" cy="90" r="20" fill="none" stroke="#1e88e5" stroke-width="2" opacity="0.7"/><circle cx="85" cy="90" r="12" fill="none" stroke="#e53935" stroke-width="1" opacity="0.5"/><circle cx="85" cy="90" r="5" fill="#e53935" opacity="0.6"/><rect x="125" y="75" width="15" height="30" rx="2" fill="#1a1a2e" stroke="#e53935" stroke-width="1" opacity="0.6"/><polygon points="140,85 155,75 155,95" fill="#e53935" opacity="0.5"/><text x="55" y="155" font-family="monospace" font-size="28" fill="#1e88e5" opacity="0.6">&lt;</text><text x="105" y="155" font-family="monospace" font-size="28" fill="#1e88e5" opacity="0.6">/&gt;</text><line x1="75" y1="145" x2="100" y2="135" stroke="#e53935" stroke-width="1" opacity="0.3"/></g></svg>',
            "set_code": "HOLO"
        },
        "experiment": {
            "name": "Experiment",
            "title": "The Scientist",
            "mana_cost": "{1}{U}{R}",
            "colors": ["U", "R"],
            "type_line": "Creature \u2014 Agent Scientist",
            "rarity": "uncommon",
            "power": 2,
            "toughness": 4,
            "abilities": [
                {"keyword": "A/B Split", "cost": "{T}", "text": "Send one prompt to multiple brainstem personalities. Compare responses on length, confidence, hedging, structure."},
                {"keyword": "Batch Mode", "cost": "", "text": "Queue multiple prompts. Run them all. Tabulate the differences."}
            ],
            "flavor_text": "\"Hypothesis: Mau is more verbose than HOLO. Method: Ask both. Result: Confirmed at p < 0.01.\" \u2014Experiment Log #42",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#15101e"/><stop offset="100%" stop-color="#080510"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><rect x="90" y="40" width="20" height="25" rx="3" fill="none" stroke="#9e9e9e" stroke-width="1.5" opacity="0.6"/><polygon points="70,65 130,65 140,155 60,155" fill="none" stroke="#9e9e9e" stroke-width="1.5" opacity="0.5"/><line x1="100" y1="65" x2="100" y2="155" stroke="#fff" stroke-width="1" opacity="0.3"/><rect x="70" y="65" width="30" height="90" rx="0" fill="#1e88e5" opacity="0.2"/><rect x="100" y="65" width="30" height="90" rx="0" fill="#e53935" opacity="0.2"/><circle cx="82" cy="100" r="5" fill="#1e88e5" opacity="0.5"/><circle cx="118" cy="110" r="5" fill="#e53935" opacity="0.5"/><circle cx="85" cy="125" r="3" fill="#42a5f5" opacity="0.4"/><circle cx="115" cy="95" r="3" fill="#ef5350" opacity="0.4"/><circle cx="78" cy="85" r="4" fill="#1e88e5" opacity="0.3"/><circle cx="122" cy="130" r="4" fill="#e53935" opacity="0.3"/></g></svg>',
            "set_code": "HOLO"
        },
        "hackernews": {
            "name": "HackerNews",
            "title": "The Scout",
            "mana_cost": "{1}",
            "colors": [],
            "type_line": "Creature \u2014 Agent Scout",
            "rarity": "common",
            "power": 1,
            "toughness": 1,
            "abilities": [
                {"keyword": "Fetch", "cost": "{T}", "text": "Pull the top 10 stories from the Hacker News frontier. Return title, URL, score, author."}
            ],
            "flavor_text": "\"The Scout doesn't form opinions. The Scout reports what's trending. The comments section forms the opinions.\" \u2014Intelligence Briefing Protocol",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#1a1a1a"/><stop offset="100%" stop-color="#0a0a0a"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><circle cx="100" cy="100" r="60" fill="none" stroke="#9e9e9e" stroke-width="1.5" opacity="0.5"/><circle cx="100" cy="100" r="45" fill="none" stroke="#bdbdbd" stroke-width="0.8" opacity="0.3"/><circle cx="100" cy="100" r="30" fill="none" stroke="#9e9e9e" stroke-width="0.5" opacity="0.2"/><line x1="100" y1="35" x2="100" y2="165" stroke="#bdbdbd" stroke-width="0.8" opacity="0.3"/><line x1="35" y1="100" x2="165" y2="100" stroke="#bdbdbd" stroke-width="0.8" opacity="0.3"/><line x1="100" y1="100" x2="100" y2="45" stroke="#e0e0e0" stroke-width="2" opacity="0.8"/><line x1="100" y1="100" x2="135" y2="115" stroke="#bdbdbd" stroke-width="1.5" opacity="0.6"/><circle cx="100" cy="100" r="4" fill="#e0e0e0" opacity="0.9"/><circle cx="100" cy="40" r="3" fill="#bdbdbd" opacity="0.5"/><circle cx="160" cy="100" r="3" fill="#bdbdbd" opacity="0.5"/><circle cx="100" cy="160" r="3" fill="#bdbdbd" opacity="0.5"/><circle cx="40" cy="100" r="3" fill="#bdbdbd" opacity="0.5"/></g></svg>',
            "set_code": "HOLO"
        },
        "holonaming": {
            "name": "HoloNaming",
            "title": "The Admiral",
            "mana_cost": "{2}{W}",
            "colors": ["W"],
            "type_line": "Legendary Creature \u2014 Agent Admiral",
            "rarity": "rare",
            "power": 3,
            "toughness": 4,
            "abilities": [
                {"keyword": "Commission", "cost": "{T}", "text": "Assign a Star Trek-themed friendly name from 1600+ combinations. Register on holo.local with auto-port."},
                {"keyword": "Reverse Proxy", "cost": "", "text": "All services accessible through clean URLs. The Admiral routes all traffic."}
            ],
            "flavor_text": "\"USS Quantum-Defiant, you are cleared for port 8742. Engage.\" \u2014Admiral, Starfleet Naming Authority",
            "avatar_svg": '<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><defs><radialGradient id="bg"><stop offset="0%" stop-color="#141428"/><stop offset="100%" stop-color="#08081a"/></radialGradient><filter id="glow"><feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs><rect width="200" height="200" fill="url(#bg)"/><g filter="url(#glow)"><path d="M100,40 L130,110 L100,95 L70,110 Z" fill="#ffd700" opacity="0.3" stroke="#ffd700" stroke-width="1.5"/><path d="M100,40 L110,75 L100,68 L90,75 Z" fill="#ffd700" opacity="0.5"/><polygon points="100,50 104,62 116,62 106,70 110,82 100,74 90,82 94,70 84,62 96,62" fill="#fff" opacity="0.7"/><line x1="55" y1="125" x2="145" y2="125" stroke="#ffd700" stroke-width="1" opacity="0.4"/><line x1="60" y1="132" x2="140" y2="132" stroke="#ffd700" stroke-width="0.8" opacity="0.3"/><line x1="65" y1="139" x2="135" y2="139" stroke="#ffd700" stroke-width="0.5" opacity="0.2"/><circle cx="100" cy="110" r="8" fill="none" stroke="#ffd700" stroke-width="1" opacity="0.4"/><circle cx="100" cy="155" r="3" fill="#ffd700" opacity="0.5"/><circle cx="80" cy="150" r="2" fill="#fff" opacity="0.3"/><circle cx="120" cy="150" r="2" fill="#fff" opacity="0.3"/></g></svg>',
            "set_code": "HOLO"
        }
    }

    def _cards_path(self):
        return os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            ".brainstem_data", "cards.json"
        )

    def _load_cards(self):
        path = self._cards_path()
        if os.path.isfile(path):
            with open(path, "r") as f:
                return json.load(f)
        return []

    def _save_cards(self, cards):
        path = self._cards_path()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w") as f:
            json.dump(cards, f, indent=2)

    def perform(self, **kwargs):
        action = kwargs.get("action", "gallery")

        if action == "forge":
            agent_name = kwargs.get("agent_name", "")
            key = agent_name.lower().replace(" ", "")
            card = self._CARD_DATABASE.get(key)
            if not card:
                available = ", ".join(sorted(self._CARD_DATABASE.keys()))
                return f"Unknown agent '{agent_name}'. Available agents: {available}"
            cards = self._load_cards()
            cards = [c for c in cards if c.get("name") != card["name"]]
            cards.append(card)
            self._save_cards(cards)
            return json.dumps(card, indent=2)

        elif action == "forge_all":
            cards = list(self._CARD_DATABASE.values())
            self._save_cards(cards)
            return f"All {len(cards)} agent cards have been forged! Gallery available at /cards/gallery"

        elif action == "gallery":
            return "Gallery available at /cards/gallery"

        return f"Unknown action: {action}. Use forge, forge_all, or gallery."
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/816V4/kSJLmX8mtl+1e9nZQiwYGODKoI6jJCJLTgwG11pqN+e/HrKrpkXfAHe7h8iGS7m7uJtz8MzPAfvsSLHPejV9++SJ2WzDGX376EidTNBb9XHTtNc13Y5ZMH0qQFdEvH3aefAjBnCdj0WYf03zUycc8BvHnKLq2Tx9pN37Q0keQJe08/fxxD9rPqSz5KNq4WIt4Cepvi9/of/q+GtT19wOC+aNro+Snj+ugumirj7n7uBh+rMX0uTe7KJPx+PkSNNmDpq+T6csvf/zTT1+K6/vLL799iepguqa+3K/TrKaYc/qT20VeB212zffHpXB7jftkvHg311ScpB/fRz9MSZ3+9PFf/1Vd1simH3/5tf34/hdEnyb5+MPHt6Wfs2T+4dcv32Z//fLTx69fvsv265cff23/tq9If9/6h4voq76/fvm7g78e/inkn9ugSf6Fwe8r35h8Pf3vt1bJce35G9nPdbcl4w8//jwmfR1EyXXGx/9i66fFr72fOv/85zttsn9maZtmaIv7yvw6+Z82XLq03ber+ycFviqxBkUdhPWnDt84/lx2RfvD1I1zEv/w79hcLKYffvzxx389bEzmZbyc59cvTlu13dZ+d5v//O1vqv7lP3/+oH9n+s3nfvn47Xc5/nLp/C8KT79rXHdB/OevUz/8+O/p/hh9dejo8t7vc5cFou838+1Ofvz4jz98XfvjX2f+9Kd/c9jPQd8nbfzD5+CfmH0TZgrW5LswX3//iei7Ocqpa3+Ol6b/RvXT57O6tP4D/A8ul9T/zun+fLnnvzjeXzWti2n+tze0BvWSfN7R/73Q1x3S1/v+rU7a72R/+XsM+MivUz7CJPkOFfF/XBjz9SX9nUddsHD7Sn37/ZX9bzX+neqXfyvSr1/+j1n8G4f8yu/T4b5+/OXnD2dKvunwHdc+Tf4Vyf4KW79++fKXC6vaaR6Xr5um/78xti6ipJ2SL7+0y6XJVwf/e2z9hNFgvCbnZJw+0bcfuwtJ5yL5Ovpml8+vfwwqX+X55SMak2C+5PqYLt3++oA/vvn17+b7G9klPoT8o2LfJf3lH7T4PvnRX6SfYaJdLpD/4zem1/j3k6/v76RfrvgxH/2natfFXMJ8XtLfYOZfFVA/gbpLv7L7JtDF+5uVfxiTYSnGJP56Td8t/9UOP375Fy4Xm7+Sf4r43V5/k6YLyySaP6W5oHz+Fq5++3KZO4iDOfhu8E+Sb2KNwfjfU9Qt8w36Gby4XeM/fxXvWvsf+dcAn39z8c/L+770jWzKAxjDL7okCoMwBaMADSEkJSOKxLDrNyUIJKYwmIJiMEIjFEpwCAdRHCeCAIEDCoQgEEMpKLzOm7pljC5c6JqLzXVkGIEphFMQmSYJFcIwgoNkAqYIhRNpgCcInMQkCIJ/t7W6PPm7Pt+E/LRUPyZTMq6fpvrty3e1fvsS4uhn9oJOEv3t734DoDhB9PCQxZuLUcU2wM/eM4oL1jIDqmdpurwVX8l31WgPqp4GL6QrxXgwTKkYrF2S1Isq9IWjwGZJ4HCT6IJm4XZs2RJOququUCB13jA1Jm+KCpi3G5DcUJs64lRcRFMAEjLmgKpUUg5t0omWUv7xyirMfyiYxLOPo+XcDV+kGnVjgGPoW83d0jEypnvzhssiAKkQKEOyfN5fNW852/upBUabSgS2cLZUSJapGuXaZLYw4AaCCE5fTvkzQ8KDHxVv8iQePpkTvUewxeseMIikwGhlkW5jBlUuM4CHf+AhDhDjbduANBPJidPXdymfZCHiUNSKvlnIk12M6vIq3pHJwxHrwQzso5vgVcFFxVlmJlWoM72lI8V2ECkyedcA3Rkbn2SzcJXeGLhokJqesrzvKIArL3Cya64QMmMiln4VbbS8ga1QKwBdz06ug3bBK2vIlF7l93STL2NDyeirOTTunXNn3af7/RXN9NYUmzrb07A8B5x4ICliP/nRguUZctPs1oKa9b41zQQVJoiW5IuITruu4SQ5H8aMNOVpvc5of7TMZGhvI2Vcvn3JNIbuZ+LtmpVzWm/SiUXZY7WmG9O+T2ZbRjhg9I5ebok7A8ZY2NBgOBxaTzf3bhWx4wetg7dUWulT1xdzlr9hScgrwsqMPDYPvnpqL8QipSqLTMlSsVEPknyPqlOuOviVMNFq3zDJXXODjN7a3bIwooliMiM4nZqtkXi94Mwx43xLXSC+mYectCaUr1jLgeYpFhowDIUOpIzIZ+XJm3uKYlJOxWp9r9TErDd7si0LKLGnkeyE6Ly2rAv7tsdaq3JRh0zt8EmxmwkmyEwx4u16DUc8h1GFAlYozcREeK3wSCtADefg9JVXP1M2XkWov+JIzzQLmix9lOZ+5kRtqlDPtiXBF33Zvm+dVUo7xJ82S1kI4cax40lBHJnb7UBF8NM5sLfCJ1Ij9oB2f1tPctOUqBEuNvXx7HKUNHRG2Q2laPfhwRiOzazPjgv9/jgcrNg8bTwP3ta8YLU3+rbexbepJUDFzRyncndlW7fswDaAR+wHmtT66DjKaFg+0cJ7ML5kCx0EF8Codmbp25a8eo8T32tpP2lHF0KojKKcw+FYhYb33Q5UNDdO9xGsSAomltc6Y3oP+G0SklxyOCWdCXTSlUhZ7wlmrxi+N15K7G+txG2lpWT4LMJBRDr6SEsU1xCJOezx0VQp0mkaZcl495zr3sepe09ghIynNJ+bVb1nYTCHFW5oscSttper573XYrY8z+Yp5525ZmKKBBsIMu7TtQIqjU+5KOCICmLwBOZlwd9yUPbxOjksa2HPnNf2YBA365yNZMZAIRz6SxWoAfbbceEbx4tdtFRSf6ccYeYgz7XY+XJsAs4U31Q2gWaHOH2O+tgFhfgUPejmBWiHvTzHq5nn9GIor9fuQiYsY58OFLxEi8I8huXu9G8zV/qUsimPKbMnhpnBo2Ap0In13eGaAuK747bXu7f5JQN6ALM1WZFKD+j2Vp+6XDl63IQE9FI14Jyt0GDJ6l6N3uBfCDoOFdLLkBZ7lBXj7/tKcgznwFXz6DLpqQ/vKcaFlakQyo7tMCwtB8zL1ute5YAlT4mJwxsKBEVgr7gqU6xYViQOJxngWDpArc8Cn690C13CAo9ciLy5eQON7F1eX/wEV/KtgCk5456ohHFXqrAnEYAot45+NEQt4aC4glDmTvm7ur198ramNxJP2jYqOuQ+yJ7t2+v0IoFnGkvw+0BAXndO6UE9usoHXnMhBL6Kcacvcy/Fww5QutKROi+A5RTADn9HqD7XY80drfem1USIXbcX95PomBK+haed9JQXvw+4FJhlrZ2qMWHmLZxJ2vvo3blPY1U9EM6jg924ycKDb3cR7I6sb4c0dkey8LI0YBLz0Ui+CBt4gWQPUctW1/JtrzCNHX8q4pIwsXCgDOZsdU17KD010MrF7/KOm+KzkoLxWerFLrl7Cm40eld1Q3+/4bb3eJuga+tJyw3KM3fgdOgMnzEZsYH2DmITeotoAWdWOiKJh4TTD9PJN324REhoy2HX7pbBfgogUO6wuGHxhbmZQGGY0eyiPHnd9GLsO0PSOswWgqPVCUM4TLe7KTPNBgZr+0IoJizYguZTGbfeWfg1e73aNgZXgfd7IE/neHvA9YJtEyC83gBg+CWvQ6HP5iNxtAit8YAcpuieE2QBkdnQ5weemvvtijDGXgipnBbIETEHdwuBuj6QB0bcLyBOWCcPY4G/qTfqALtwJeIZz4wgpe/6YVhUhIUecj7N0KLPUsxtmp1vcGamIj1c6H7By2ILoy2+Z8jSZt2zhEopAw7bZTuOX2GaGstoCdl2uFJgcnOmNdwa0I84k3ydxvPXc9xbQsVdQztI6L3mTmnImUJ6uIN4webFeroezNw9VD3FYeDMVduyD5TF6OrKN3u9Jo6eQaVl4ZqMDlhVPxUsnEq/PeWblusoU3j6yRd7VxKkb4OAAfZGR69dXy/vqo9qejtzrcBPJz88/DHTkW/Z7F3zKlHUTdHTHhPQSLYV9hmlOuKQcZ1QlQhmM5tMKySntXgeeZQ2eaySaBrQuIKfxSYhbBXtahVglYMx50ceCEjjMvy+pG99lPmhVfniuNamS0yrtltAnabjBhYb0Gem+/BW6mEBhce+eTOVCjIT35bbz8cmOujTvOKewLFI3gkZ0R8QRaXPV6oGyD4nK1rmJgtSVlouHlmx5+5DAIAEk/7SGfgWZzyhmQCkuu24Gi4uGxjl7YkULtDTnW4HhrzNu4gMskngj1IBmPYpvVYdtupTzYErV3GmwjyVJE0jxGrJDGnB5Ujqhzk222t1hPZZA2n4gvcD5k2zKdAQSeu7Xh1EhR9BdoV3LtKK42mV8k0/e3zVWha8oMPoX6QXsw7/iO9szWUNMLEF67MGK2vmluleXAugqqYZ3N0eqCy/wLqzDXhjJZaUfAlC6GIi9dq4Z9Xz7hB2Ja2e0gX0m2Q3mi8qr4BnJS2i1XdQS6HvIZ1QQExqEIsrx27IBDrO5o7lZjaOnfqY6ktX0nsHdC96B52x7+3p0C+ajYTIlU+tESeRHAGZfjzvQZ68RcRmeAm3pDuRPOc3kSs3IXt6gWPOr9yxvVqykSnfFLzWZDzCtrsZFsW8uY5cm9zwwPltiOWC1/euwBktR4Y7QqdjkZXRg0Lj+YlWr85A3Zf07FiPA5dn6p0uvS3V43SlODkDrm1sNaCDkYsyp+5htJxonsik3HrynmOHIsewBuZJEpHhyes5rbRr0/jjub/dt8c+2WdnPwdNOhmUraH25j+LaXykRCdRBFPy8y2puv19PktwMzUONUv6ELdjzF60Wd9Xh9mn3GheivMOtMlVdRC4gfeM4rv50cJ3wBKLddt6CgsHjHY23HUYVGUye6hn+YnLRTkGRIaAQrG+8IM/AuN2xHxKB9J71t5bE2B971nqfrgRdLDWI35CyRxyTW3ekQW5TtJ9aLBdVGvLisMvLHxdBtHzee46mhAYs7QoZWDkgfDyEd7sJq5QSdQeV5GhnqPk4WRLaOO7fGtOrA6ITg8z0/jvWaFWreyrtFAHh0IhbbgvzhCSwjpCNh4SLu73G6I7iqorb15N7HlA3TcMxc8NY6LYuRPC2EQtGvN6dCescOQHxUqmeXrd+ZDvN3vpXAPyJbx+mn7jqDkX8dCdeeiKrenVQJ8MsRWpoR8CNGT9kAVex4CKPxWr1MkPafIh8SUuLYAYeBRyXGKw6JlYxLypLo63nGP6Rzs5nldUd/MwTGfM4tECFQewKuXGkMIL3futpG/6zaRjgexQtUqd+YyXJfOPlObOojs8S5vaGFjTCw3aRpMQ8b3RFgcVLp5fmeOWSSMGXrn49UJv5t1JO4Gj35V8EjAXs22nzTPB3ShDbMxZgcFI41JVCdOnQB8D/b6poOywrbDLOVl6wTLMbQq+1GN03Wdvqi2/Qan/cvzuQgVQHudKEslB4Ism0IFeTRX/yaq3RXT4iNv2AWvVfW6TeenYWzBKj8NZgw2Zk5DHx2632pKPhRGknLs5Iypb+AHCisFA6S8Bqy0vn3YtGB77JVcVelFDozeqU4/aLqHp0VqrsHBq08EhFECml+SEJElm2uXDY2WHLZpUWa+y6jRwvH6I5qmCQMDGsXClS5mxiRCNBB0Z3zRqYM7zLDKBJt8FKZWvZGU7M94cJNv8TTmzCOFPgjxsKauWhziB1q5yUubd32QMaotR3FU+EB7O9AA6quTrR9+/Is59OfeXy10Zhilgw2R4pEteJSOZ6Ji5S4wEhh5z9GirYUUzlgxgxcy+Cd3sVI+HYgQdL/mdhlZNzvOI2TyVJhMGje48G1vEZL2yrcOtY3jL02cSAyRpxIHQIOSLo+xnNTyu4rJ3hlhRvdx9HqOG52zJw8ZzHHzFFUoF3qPlfaIVMJl7tQ7ac6ZKX88tI3Qa8LXbcSPSnNTtuVxYb8PGeQ9/6/yLHqJdjwBOs4MAX6yttBjSCcYs58YxoltBJy05z8skaw1xXeUa2AX10UDTvu5RfH9RFkCPpTw5XUwCo5n6idIHbtLjfGYA9Jwczn1E3PJFa9ag+a/dasir0Gn8F7K4uMFogV/jACIf1pw9N/IKYF1bAG41lpmhHG8FlJjxSo6ruJjZdzEfq5pXu0ex0+vU5y4N1NqHDmaZdPyZYdFB8ToBHjiGi+k+nxQ8ncmJPLPny3TgUBxyPRR0Ew9ZfZXby3EBi3t5rBSEefOITQiitp4QXavqH/2Du5wxttz1HSb2Y4af1EBBvJiAyBN5wE3Lh6T+iUyqGi5mB1djKOm+03TvOy/UXnWGoRI/WNLoO+zKYZYjL7ODClG54zGh81PU66JuqoLzXSj31Sv4kgzpON797azF1mmkZ+VzD+qNkhuimBliTMATEpfMNjjOmwZae7zgWi1uERY8YbO4D++N6ba2WYwLNu61xXukiSwcyThaF9u4snhb3T4WaIdvYsSAb8VlrzI4TSG3Zl9AYRlrRWlS816lQ2cVdq3meNTpKHtQ9ysp8hgrDFOjBFngZgtRJc8LqExoDfGNz9bl5Eqtn8+Szx2xyo4D0dKxoyeL7ROYeBXBoXtVDCVRuWlu890bVcHivcEKU49+JisaY8ToJkV6gBSYZeoRL5A1nLec1j/fNzMvXG3BJj7YoKPToJF+qtmLh+9YryGIoNq++rIminxK0rOo1+dZL6sYKJQyFXogFDZRs+T7nVTTkJ1R1AXdK853a7Li3dzfu7aabxGGH41sH3MJc4dJ2WanKJBTbZCVoHMfMm8yFCjZRRbnhNnJycz1KjCCLnQZkH3APO5xbhrnsDpnsLogOe+x2/GQrE0Al7cIguD5OF8g1263Z+s9m7UmNkzDDjfg6wrgWfZtTJ6qeWe+Th7cPPzVMlHeuqn2ON78sBv1SDTh9HVVS8R95AKJK9dI3/fdeOBBy05B8PagUrrfUeMCQbvr+Jp9sPAF4rbmqWNXaXOVWQVdHTiODzbVs0t7j4ecud89IslYCdDSw2PP0POqx6B3qYVR/sAcgeXPDcVwJk2bqRwJi8adK5femu7c906uyAT0uNBZ78/G9NLheDmtRLN8RsujWBw0p3DO/V2vi1eFvX5/jc2N9pNd4q5caem5Wi5w+wDQlzc8ziC21Wi6lUm810I18jcmLZgtKYUV1RJOCsDeh4uQsAlSEBmbUrpRwUWDimbPs+4zLIFEHfXT0SNt8IgU5wHEvWh6LL3kZD55kN0KsTWZ650hY1wAz0CVirlVGkOVHAt2jH4/d2ucdjxU1boRgt7BnhB82K7z3NJbr5+Ti+qxIr443w50lbsuPRDvrROsWMG8SHM2dVm1CN0UJnEIoBhFegg88sSj1QNhpUNh1a3fnz1+Jm99OvHXg6q7OiAlKYT1gWm20RSLfXc1eHdWWBfNyz9vxvW2jvJwdt3aQQBKIJvauSzzO3qmQ2tfInuVvWI6c0aD2QHOMB3V7x6QW9tcpVeyU3WbSLBrndipfgVkjkzMRU+9vAbEaFrMpzNak6+FYKy+jrWXIXY+e0xICYu9s+8lS/M0Y1TaYfIjySj0YOjtijezzSzvN12xs6Y9fVzEXJaPDI4Ontyt0LMnnelDh6hyWKNCJt5tRSPMOj5ls2Q5hmReXbkrbdtJfGCRzisfyMzY6azEGLrkn1kxbBwurrSNdUEoOk+Af0zHbr7h9IY9DIZV4TIN8nxVIHOdLpuEONytdgKW2QnfCRaIaT2fnkQF6mdTEMyRvrT0zZjwmVHBJuZZ+NKmpzJF2pSjkUD5IGWgAJzT/ryX4fw6wZB9+ksoTMquVou7iRuUuYf69AHJNW+6hrmaIh0DFKddAqY56BOBVlA5nBcGaQ7By5x0weYobfWsVObTSRW92yWT9KJ9coC3oHWV2dECbQzKFNn50oa8boGwyGWg3h+IsomCMoCaJ6ANyas+ni9vjoN3cJ5WscugNzqMM9LyIFJYJzWr10zVk3k4B6xA93VVOT6WE1JR22iM3Vf6GBQRcpwAbVI0o9FksJ4Prqg0tG4UwQ/OrnrEylNuHljfPl03PnJsWllE883sUR27IJp16x6vgu2bxGwO2oJm3nWP7tEkh2KsA22M2BCDA77YBJJm21Nlr8xGub2wMRdPVzSV4Ur2YQ8xyJpHB3pHwTQM7EmLvAP2MMYl75vOx7h/Bt7akRnnN6PMWFqceXAP+IW+NVk5NoyB9Ar0YLoCFtliUnkNtaOwluK3VVeh6IVvCeIS2B+O4e0ksEdxsG3jQ8y8k1lmbgTfSYiNNeJQ1+I8ABwb9DWoNVwz7k8LmXEN2s7qQTPrRtNuVxIeL0IBUW/aVgu97T9BzL5r8jEFyT27Q4uTpm+JYqtCA/WVKvOH0KlhcIUuFYGebGwdAVGk6FSdL9E21gifYFiEMRAK9/aGMWyZ9CgBhyCegjiz9zGa8HAUq7m5VPfRzQLOjf1C4mw45AO4RO9uHLYKWG5AD6n+Y2JyhRYCRu3XbGJAfaOKq2ooJ0/iqvcThXk3mG8AW3pp4ttRgPa7MkwzQKwC54TUuSJGC6tSOJWGRr+9oKr2C+xme78/5COcRZgl6QDyfKZneNeW5NRitNhlHkw50H12PQbP2BYuSZ524dLcVBWiUR2GNlirqrWxH+veen/Zj5zlSIL3XbsUlTe9Erms6I0wCbTmXDUt4QfgldmeudC6t0LStLxtYhEesGRGixQWgxWiqDWC3vJcvqcOgjGUqC9rbw/6trJkXj+3TXrMykCgL90/jm6FIeS2aAZoXSWbgsiShDsIIqdRoBcdxhjCYAND94z3FyesPnkV2gn0ygP+HC8fZlhNJNqQp4327c7wyspCZBV3NtlidfVio133bLZc6U0B3VqIeF5QKr28IOEZvSlemVFAX/FVzowZuDs+xlRXjWwyIMAD4P1CMdbHb048oKzHDfGdpsSHcfNKBM1b+34LPLrnj3GhUbAXFLBnb/emQN3gqYNL91hqVkJ4A/bcab4808yehks+Eu+YYrmURMeLu/JuIk2ibpyQyL3N6VJXh3ot8gqMdNgVQIqxr9GhfFdJMDQ7RN9N8Iq6DWp7F3AsKc898rt13fUtkWi8lOw597tBfRAlLto6M4QAcwhpuYjhnbZnntlA0mEY+O4VCxw4N8loyFqZuVZMKmCDxONtWmcgjcHUMQ5S8btN3foKy3NSULj7DShOSAHjDcqjkNA42Zuy2uvLFoeOIEnD9Sk/LWPQH8VGtz7eYfi5UcRZrHrtLKblnyACu6zUspAJ2v08XRH/FV0lb2ssyJBFOlZZA+jwdebNmpXTpQ8zWQfaeRtMfqsgxqYkYJKh0RDdUmkLMN+v64VARGG50vM5o8olBp9VuskqxnNepJQiJbIpzxd8B7XmiLYIAoMsicbT4kwUZj1ssOEOfMWQxmUfnuIUs5mGArYK0OpYxPX6V+59F3Rp5EwCMspTSzC4CVbbQf1IPBIskuBgmblQdvNbPQWNibZM6efYeSAi9BjziCEKYaCoPYvvUYJc5ePrUbDYeXeBbfIA3iVC2AaPw6n2l36QBbgr2rmVLLoHcNwig0j4pEciemqfHbjAmyg6xxgJMUY54ezflISTrc11wErzFt4s1WpXF0soc8WX0GXbdaWFiwRaYbHKKaeoxjUFzBqzTRXkJpC5PId+Nxp4epnPGjUcUxskC4EZg94CMKBvHB7nBVlw7gxjpztaFtFVBUoZsj9KD8uwUykJDcN6g8D30SJdb2MWgE0FmIbKUrUs+EEkr6e6JzwlOx7p3Wakfz6Lg7jSOSLEgiaRRG0Z91K4lwlj50Z0RE2nt2ppPdHTEFso6OpYwiAdGZStFoWS8+xwNN6dku09yj0IhtGMvgnk9z2Uhyp6d5SgeVr0GOFCe6jVjRvU6enFTuSU5ODDkd3XjuwefSVuxJutE7hRGoBbX+V7mVMhLMbTI++K4LqXkfqnm5Fn2jM90twDv89M+TXlZgmjGp07L5EhSzYzSIRGSRtk93ij5RitjYBd3vQd8pjuWBRVp4hnEUFuyDymUER9tDD5wbpnwEMgahcSQ1tg5nMxGoEvbHEvb5mVir01A3gayzb2sl+Z8DIY+BilzbTPzMwYdnNz4MXcZ1/sdfZlHYv80OHjbYFK5gJKbniBXbyYDm8dDZX3XiOLQzGXl7iZPhB5CzFAKruUCJC2vCSlpZGM1ZV0ZmCc3HJEpmKAuyFJusprW0PW3biSbeSeEfvWJASWxoleFCJR76YgggpRnV3tivXJsPpOgKJ41xJ3KhnmTLCXY4xI7FW1/XYjzJujJUQguX+3w5AiQWlrBKagHLEDBkzhIeVoOSOjgLXEKCtMVC3RYAhZwT7TaggQYgMRCxvdpBzwbSLH4K6GIVYHVto83E7YqXNaWth/kxLQORo3LIa7WA1Wxm0i4yJOYhc+h8nEP8QiGTn6gonk06lsMa3KV+8R1bBKnbuAheWY4DIv8YtPO78TXjpeIiXxNgWk1MQ6JdyyycducemrfiImxi/5l9Cx6QXcgmYWFv5KTM0jD8a7D02FtivRwTRSU2m1k7bQ9VW6dkp15ckZ44JzwJrM2jQqqcs0CAg0tQ6Vlub8Xd3JnVZlBwsvIKo8bjOgEJFzz6wBH7bd4z5MDhIKC05Wt2Q02ZefPjLAALRX1KQlj7g5+FgYYEXcrNJDYc+vPJkwt2V9ANsGw357XPWbPNpkNYLh4R/K2QNo5m7Rdf/lvFYvZTrIWyliBE0DzE7dLWGPBLUhutwkS4EiFT/pTHkg4kc5dOtYDRHltyqUvOy5WUfp3ZBEcXRnMYETSPvTLbDaVrRUMQk0TZlmTptl8IIbuTdAn5IUXKtfsoyoDUkPd/y6d+4uIKlF7P0QZyt+iB5alZRO3NBXjTFJt7C9eCJhcLz3XVxRddWeFDuXVIr2AknqYFjH0Ik0KI71IkUUVLIgFJ608uEwCr4axI0vEOuE0Y1IhMsXVkg23jiJvEDZxfyQXfMztl/r5Gbt2+hv1dQu0QUIwpN0LY1OB3/cidbGuMJ6vI+IY68od3mjuQy+AdPEI7Y37BGnhX2Srq/EBE4vx0w51CROLzqxxem8Z8NaC2u03me6Je7SBZdjR6xoZddLGj3U5Jjq41B49HD3o31tadleZZaTlBe02Ww2vbpWZWtARVai98A2D57dGN6MRnQaEneKRH2ncz4nC7zIQx3KJASOxc0PA+RZ19T2xoMQQbbnzE9tQFS0WYmHTlcg9JITFp0RGNJcMYwl08KwAkkDXliRvRrexlWt606hq3CdzxOs0WXJszf6qml2TWiL3oheNaxhO29M2YlS+aqaV67djqmXXXcR4uKMtu3teaQuYUlm5BuIuynFVih5Bcyn9zhGzeK70LXe76OFDhmFjiI8x/Ytyq7qqVPG6EeD6JdQKQQASaoCNYjT0spgcRzKsFoN0uaohqEFXRjPuf0KHmrY9bc3z5oDYL9OOHn1kU7jUycsQcxsIyOz/QuWFhHrN1ZowRFc3MxV5TZPR28nMsCW2uEmWTdQjxkMwYV7LLhDWPY4ni1BXxaX578hEUBUvUgxTwYs98SQQ5y9BiyZ+1VjHgi7E/dw724kK7wXGCwWnqbpP3z2MxZ18r0v859a+37uj8+Wuv9nnX3fmvC69WLXRslnw+KYBPEvX3n98m94/+mnL2NUXJy/dSNO9ZJ9b+r73ov4379v+lw+pjlp/hx17Zzs8187Tucg+2zw/+Qbf3bMrsX8qdTXjdf/bx2rxRl87YC8yL81yv73X9enNgmqZGyT+VOaNRmnb52Sl0Q/Q1/+8j8BIQQ64QAxAAA= -->
