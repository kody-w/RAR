---
name: "rar-aibast-library-supply-chain-disruption-alert"
description: "Analyze a synthetic supply-chain snapshot for disruptions, route risk, mitigation scenarios, and alternative-supplier due diligence. Use for planning and continuity questions. The agent never changes a purchase order, activates a supplier, reroutes a shipment, or moves inventory; procurement and operations owners must approve actions through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/supply_chain_disruption_alert", "rar_sha256": "f54c6dce05ecb7158ca4d8d4eeeadd248a1969ea01f948169253923ce3ad2bea", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["supply_chain", "disruption", "risk_management", "logistics", "retail"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/supply_chain_disruption_alert`. The original RAPP
agent is preserved byte-for-byte in `supply_chain_disruption_alert_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

Supply Chain Disruption Alert Agent — Analyze a synthetic supply-chain snapshot for disruptions, route risk, mitigation scenarios, and alternative-supplier due diligence. Use for planning and continuity questions. The agent never changes a purchase order, activates a supplier, reroutes a shipment, or moves inventory; procurement and operations owners must approve actions through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/supply_chain_disruption_alert_stack/supply_chain_disruption_alert_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
      "type": "string"
    },
    "operation": {
      "description": "What to do: run, plan, checklist, describe.",
      "enum": [
        "run",
        "plan",
        "checklist",
        "describe"
      ],
      "type": "string"
    },
    "subject": {
      "description": "The question to answer, stated as a question.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `supply_chain_disruption_alert_agent.py` and embedded as the fenced Python below (sha256 f54c6dce05ecb715…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `supply_chain_disruption_alert_agent.py` first:

```bash
python3 supply_chain_disruption_alert_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 supply_chain_disruption_alert_agent.py   # or on stdin
python3 supply_chain_disruption_alert_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/supply_chain_disruption_alert_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/supply_chain_disruption_alert_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/supply_chain_disruption_alert/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Supply Chain Disruption Alert Agent — Analyze a synthetic supply-chain snapshot for disruptions, route risk, mitigation scenarios, and alternative-supplier due diligence. Use for planning and continuity questions. The agent never changes a purchase order, activates a supplier, reroutes a shipment, or moves inventory; procurement and operations owners must approve actions through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/supply_chain_disruption_alert_stack/supply_chain_disruption_alert_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/supply_chain_disruption_alert',
    "version": '3.1.0',
    "display_name": 'Supply Chain Disruption Alert Agent',
    "description": 'Analyze a synthetic supply-chain snapshot for disruptions, route risk, mitigation scenarios, and alternative-supplier due diligence. Use for planning and continuity questions. The agent never changes a purchase order, activates a supplier, reroutes a shipment, or moves inventory; procurement and operations owners must approve actions through future authenticated tools.',
    "author": 'AIBAST',
    "tags": ['supply_chain', 'disruption', 'risk_management', 'logistics', 'retail'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'supply-chain-disruption-alert',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/supply_chain_disruption_alert_stack/supply_chain_disruption_alert_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '2b777541db39809b',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/retail_cpg_stacks/supply_chain_disruption_alert_stack/supply_chain_disruption_alert_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
}


try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


# The toasted capability, generated by @kody-w/skill_toaster_agent. A licensed
# recipe entry carries the upstream recipe verbatim (with attribution) in
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 1.0, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['word:analyze'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class SupplyChainDisruptionAlert(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SupplyChainDisruptionAlert'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
                "required": ["operation"],
            },
        }
        super().__init__(self.name, self.metadata)

    # ── helpers ─────────────────────────────────────────────────────────

    def _subject(self, kwargs):
        for key in ("subject", "input", "target", "topic"):
            value = str(kwargs.get(key) or "").strip()
            if value:
                return value
        return ""

    def _header(self, subject):
        label = subject or f"<no {_SPEC['subject_label']} supplied>"
        return f"{_SPEC['verb']}: {label}"

    def _context(self, kwargs):
        extras = []
        for key in _SPEC["params"]:
            if key == "subject":
                continue
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _plan(self, subject, kwargs):
        lines = [self._header(subject)]
        extras = self._context(kwargs)
        if extras:
            lines += ["", "Context:"] + [f"  {e}" for e in extras]
        lines += ["", "Procedure:"]
        lines += [f"  {i}. {step}" for i, step in enumerate(_SPEC["steps"], 1)]
        if not subject:
            lines += [
                "",
                f"Pass subject=\u0022...\u0022 to bind this procedure to a "
                f"specific {_SPEC['subject_label']}.",
            ]
        return lines

    def _checklist(self):
        return ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]]

    def _provenance(self):
        src = __manifest__["source"]
        lines = [
            f"{__manifest__['display_name']} (v{__manifest__['version']})",
            "",
            __manifest__["description"],
            "",
            f"Capability shape: {_SPEC['archetype']} "
            f"(confidence {_SPEC['confidence']})",
        ]
        platforms = __manifest__.get("platforms") or []
        if platforms:
            lines.append("Runs on:          " + ", ".join(platforms))
        lines += [
            "",
            f"Indexed from:     {src['source_name']}",
            f"Upstream entry:   {src['upstream_url']}",
            f"Upstream author:  {__manifest__['author']}",
            "",
            "RAR indexes this capability and implements its method; the "
            "upstream library remains the authority for its own instructions. "
            "Open the link above to get those from the source.",
        ]
        return lines

    # ── recipe entries: the upstream recipe, verbatim, deterministic ─────

    def _recipe_context(self, kwargs):
        extras = []
        subject = self._subject(kwargs)
        if subject:
            extras.append(f"subject: {subject}")
        for key in _SPEC["params"]:
            value = str(kwargs.get(key) or "").strip()
            if value:
                extras.append(f"{key}: {value}")
        return extras

    def _recipe_prompt(self, kwargs):
        r = _SPEC["recipe"]
        lines = [r["prompt"]]
        extras = self._recipe_context(kwargs)
        if extras:
            lines += ["", "Context supplied by the caller:"] + [f"- {e}" for e in extras]
        return lines

    def _recipe_attribution(self):
        src = __manifest__["source"]
        r = _SPEC["recipe"]
        who = ", ".join(r.get("authors") or []) or __manifest__["author"]
        return [
            f"Recipe: {__manifest__['display_name']} — by {who}, {src['source_name']} "
            f"({src['license']}). Source: {src['upstream_url']}",
        ]

    def _perform_recipe(self, op, kwargs):
        r = _SPEC["recipe"]
        ref = _SPEC.get("refinement") or {}
        if op == "prompt":
            return "\n".join(self._recipe_prompt(kwargs) + [""] + self._recipe_attribution())
        if op == "plan":
            lines = [f"Steps for {__manifest__['display_name']} on {r['platform']}:"]
            lines += [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)]
            return "\n".join(lines + [""] + self._recipe_attribution())
        if op == "checklist":
            lines = ["Before you run it:"] + [f"  [ ] {p}" for p in r["prerequisites"]]
            if r.get("expected_output"):
                lines += ["", "Done when:", f"  [ ] {r['expected_output']}"]
            return "\n".join(lines + [""] + self._recipe_attribution())
        if op == "describe":
            lines = self._provenance()
            if ref.get("when_to_use"):
                lines += ["", f"When to use: {ref['when_to_use']}"]
            if ref.get("example_request"):
                lines += [f"Ask for it like: {ref['example_request']}"]
            if ref.get("inputs"):
                lines += ["", "It will ask you for:"] + [f"  - {i['name']}: {i['description']}" for i in ref["inputs"]]
            if r.get("business_value"):
                lines += ["", f"Why it matters: {r['business_value']}"]
            return "\n".join(lines)
        if op == "run":
            lines = [f"{__manifest__['display_name']} — run on {r['platform']}", ""]
            if r.get("what_it_does"):
                lines += [r["what_it_does"], ""]
            lines += [f"Prompt (paste into {r['platform']}):", ""] + self._recipe_prompt(kwargs) + [""]
            lines += ["Procedure:"] + [f"  {i}. {s}" for i, s in enumerate(r["steps"], 1)] + [""]
            lines += ["Acceptance checks:"] + [f"  [ ] {c}" for c in _SPEC["checks"]] + [""]
            lines += [f"Deliverable: {_SPEC['deliverable']}", ""]
            if r.get("tenant_caveat"):
                lines += [f"Verified upstream: {r['tenant_caveat']}", ""]
            return "\n".join(lines + self._recipe_attribution())
        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )

    # ── entry point ─────────────────────────────────────────────────────

    def perform(self, **kwargs):
        """Run the toasted capability. Always returns a string."""
        op = str(kwargs.get("operation") or "run").strip().lower()
        subject = self._subject(kwargs)

        if _SPEC.get("recipe"):
            return self._perform_recipe(op, kwargs)

        if op == "describe":
            return "\n".join(self._provenance())

        if op == "checklist":
            return "\n".join([self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._plan(subject, kwargs))

        if op == "run":
            lines = self._plan(subject, kwargs)
            lines += [""] + self._checklist()
            lines += ["", f"Deliverable: {_SPEC['deliverable']}"]
            lines += ["", f"Source: {__manifest__['source']['upstream_url']}"]
            return "\n".join(lines)

        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )


if __name__ == "__main__":
    print(SupplyChainDisruptionAlert().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
