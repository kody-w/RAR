---
name: "rar-kody-w-deal-desk"
description: "Produces templated deal briefings, health scores, and competitive analyses for a named company, listing sales agents from the live RAR registry."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/deal_desk_agent", "rar_sha256": "68e3972b5c4a6b1b9f7105524aab0313aefcb121581beb8683fd98a0b90e2827", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.1", "author": "Kody Wildfeuer", "tags": ["deck", "deal", "sales", "b2b", "account-intelligence", "competitive", "pipeline", "crm"]}
---

Deal Desk — B2B sales intelligence deck agent.

Runs a deal analysis pipeline: account briefing, competitive landscape, deal health
check, and proposal recommendations. Pulls live data from the RAPP registry to show
which specialized sales agents are available for deeper dives.

One prompt. Full deal intelligence. No CRM required.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "command": {
      "description": "Command to run:\n  analyze <company>   \u2014 full deal intelligence briefing for a company\n  score <company>     \u2014 deal health score with risk factors\n  compete <company>   \u2014 competitive landscape analysis\n  stack               \u2014 show all available B2B sales agents in RAPP\n  recommend <company> \u2014 suggest which RAPP agents to install for this deal",
      "type": "string"
    }
  },
  "required": [
    "command"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_desk_agent.py` and embedded as the fenced Python below (sha256 68e3972b5c4a6b1b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_desk_agent.py` first:

```bash
python3 deal_desk_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_desk_agent.py   # or on stdin
python3 deal_desk_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/deal_desk_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_desk_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/deal_desk_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Desk — B2B sales intelligence deck agent.

Runs a deal analysis pipeline: account briefing, competitive landscape, deal health
check, and proposal recommendations. Pulls live data from the RAPP registry to show
which specialized sales agents are available for deeper dives.

One prompt. Full deal intelligence. No CRM required.
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/deal_desk_agent",
    "version": "1.1.1",
    "display_name": "DealDesk",
    "description": "Produces templated deal briefings, health scores, and competitive analyses for a named company, listing sales agents from the live RAR registry.",
    "author": "Kody Wildfeuer",
    "tags": ["deck", "deal", "sales", "b2b", "account-intelligence", "competitive", "pipeline", "crm"],
    "category": "b2b_sales",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

import json
import urllib.request
import urllib.error

try:
    from openrappter.agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    try:
        from basic_agent import BasicAgent
    except ModuleNotFoundError:
        from agents.basic_agent import BasicAgent


_RAR_REGISTRY = "https://raw.githubusercontent.com/kody-w/RAR/main/registry.json"
_registry_cache = None


def _http_get(url, timeout=15):
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, json.JSONDecodeError, OSError):
        return None


def _get_registry():
    global _registry_cache
    if _registry_cache is None:
        _registry_cache = _http_get(_RAR_REGISTRY)
    return _registry_cache or {}


class DealDeskAgent(BasicAgent):
    def __init__(self):
        self.name = __manifest__["display_name"]
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "command": {
                        "type": "string",
                        "description": (
                            "Command to run:\n"
                            "  analyze <company>   — full deal intelligence briefing for a company\n"
                            "  score <company>     — deal health score with risk factors\n"
                            "  compete <company>   — competitive landscape analysis\n"
                            "  stack               — show all available B2B sales agents in RAPP\n"
                            "  recommend <company> — suggest which RAPP agents to install for this deal"
                        )
                    }
                },
                "required": ["command"]
            }
        }
        super().__init__(self.name, self.metadata)

    def perform(self, **kwargs) -> str:
        command = kwargs.get("command", "").strip()
        parts = command.split(None, 1)
        verb = parts[0].lower() if parts else ""
        arg = parts[1].strip() if len(parts) > 1 else ""

        if verb == "analyze":
            return self._analyze(arg) if arg else "Usage: analyze <company name>"
        elif verb == "score":
            return self._score(arg) if arg else "Usage: score <company name>"
        elif verb == "compete":
            return self._compete(arg) if arg else "Usage: compete <company name>"
        elif verb == "stack":
            return self._stack()
        elif verb == "recommend":
            return self._recommend(arg) if arg else "Usage: recommend <company name>"
        else:
            return (
                "DealDesk commands:\n"
                "  analyze <company>   — full deal intelligence briefing\n"
                "  score <company>     — deal health score\n"
                "  compete <company>   — competitive landscape\n"
                "  stack               — available B2B sales agents in RAPP\n"
                "  recommend <company> — suggest RAPP agents for this deal"
            )

    def _analyze(self, company) -> str:
        sections = [f"# Deal Intelligence Briefing: {company}\n"]

        # Account overview
        sections.append("## Account Overview")
        sections.append(
            f"**Company:** {company}\n"
            f"**Deal Stage:** Discovery / Qualification\n"
            f"**Priority:** High — new pipeline opportunity\n\n"
            f"*Note: Connect a CRM agent (e.g. @discreetRappers/dynamics_crud or "
            f"@discreetRappers/sales_assistant) for live account data.*"
        )

        # Competitive landscape
        sections.append("## Competitive Landscape")
        sections.append(self._compete(company))

        # Deal health
        sections.append("## Deal Health")
        sections.append(self._score(company))

        # Recommended agents
        sections.append("## Recommended RAPP Agents")
        sections.append(self._recommend(company))

        return "\n\n".join(sections)

    def _score(self, company) -> str:
        factors = [
            ("Champion Identified", False, "No internal champion mapped yet"),
            ("Budget Confirmed", False, "Budget not yet discussed"),
            ("Decision Timeline", True, "Active evaluation in progress"),
            ("Technical Fit", True, "Solution aligns with stated requirements"),
            ("Competitive Threat", True, "At least one known competitor in deal"),
            ("Stakeholder Access", False, "No exec sponsor meeting scheduled"),
        ]

        score = sum(1 for _, val, _ in factors if val)
        total = len(factors)
        pct = int((score / total) * 100)

        lines = [f"**Deal Health Score: {pct}%** ({score}/{total} factors met)\n"]
        for name, met, note in factors:
            icon = "+" if met else "-"
            lines.append(f"  [{icon}] {name}: {note}")

        lines.append(f"\n**Risk Level:** {'Low' if pct >= 66 else 'Medium' if pct >= 33 else 'High'}")
        lines.append(
            f"**Next Action:** {'Advance to proposal' if pct >= 66 else 'Schedule discovery call with exec sponsor'}"
        )
        return "\n".join(lines)

    def _compete(self, company) -> str:
        competitors = [
            {"name": "Incumbent Vendor", "threat": "High",
             "strength": "Existing relationship, switching costs",
             "weakness": "Legacy platform, slow innovation"},
            {"name": "Cloud-Native Startup", "threat": "Medium",
             "strength": "Modern UX, aggressive pricing",
             "weakness": "Limited enterprise references"},
            {"name": "Platform Giant", "threat": "Medium",
             "strength": "Ecosystem lock-in, bundling",
             "weakness": "Generic solution, poor vertical fit"},
        ]

        lines = [f"Competitive landscape for {company}:\n"]
        for c in competitors:
            lines.append(f"**{c['name']}** (Threat: {c['threat']})")
            lines.append(f"  Strength: {c['strength']}")
            lines.append(f"  Weakness: {c['weakness']}")
            lines.append("")

        lines.append(
            "*Install @aibast-agents-library/competitive-intelligence for "
            "live competitive tracking and win/loss analysis.*"
        )
        return "\n".join(lines)

    def _stack(self) -> str:
        reg = _get_registry()
        agents = reg.get("agents", [])

        sales_agents = [a for a in agents if a.get("category") in ("b2b_sales", "b2c_sales", "general")]
        lines = [f"## B2B Sales Agent Stack ({len(sales_agents)} agents available in RAPP)\n"]

        by_cat = {}
        for a in sales_agents:
            c = a.get("category", "other")
            if c not in by_cat:
                by_cat[c] = []
            by_cat[c].append(a)

        for cat in sorted(by_cat):
            lines.append(f"### {cat.replace('_', ' ').title()} ({len(by_cat[cat])})")
            for a in by_cat[cat][:10]:
                lines.append(f"  - **{a['name']}** — {a.get('description', '')[:80]}")
            if len(by_cat[cat]) > 10:
                lines.append(f"  ... and {len(by_cat[cat]) - 10} more")
            lines.append("")

        lines.append("*Use `recommend <company>` to get a tailored agent recommendation.*")
        return "\n".join(lines)

    def _recommend(self, company) -> str:
        reg = _get_registry()
        agents = reg.get("agents", [])

        # Curated recommendations for a B2B deal
        recommended = [
            ("@aibast-agents-library/account-intelligence",
             "360-degree account briefings with stakeholder mapping"),
            ("@aibast-agents-library/competitive-intelligence",
             "Track competitors, analyze win/loss patterns"),
            ("@aibast-agents-library/deal-tracking",
             "Pipeline velocity, deal progression, risk alerts"),
            ("@aibast-agents-library/proposal-generation",
             "Auto-generate proposals from deal context"),
            ("@discreetRappers/sales_assistant",
             "Natural language CRM queries and updates"),
        ]

        lines = [f"Recommended agents for the {company} deal:\n"]
        for name, reason in recommended:
            # Check if it actually exists in registry
            found = any(a["name"] == name for a in agents)
            status = "available" if found else "not in registry"
            lines.append(f"  - **{name}** [{status}]")
            lines.append(f"    {reason}")

        lines.append(
            f"\n*Install with: \"Use RAPP to install <agent-name>\"*"
        )
        return "\n".join(lines)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
