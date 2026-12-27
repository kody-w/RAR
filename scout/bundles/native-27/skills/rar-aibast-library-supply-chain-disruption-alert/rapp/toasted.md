---
name: "rar-aibast-library-supply-chain-disruption-alert"
description: "Analyze a synthetic supply-chain snapshot for disruptions, route risk, mitigation scenarios, and alternative-supplier due diligence. Use for planning and continuity questions. The agent never changes a purchase order, activates a supplier, reroutes a shipment, or moves inventory; procurement and operations owners must approve actions through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/supply_chain_disruption_alert", "rar_sha256": "f54c6dce05ecb7158ca4d8d4eeeadd248a1969ea01f948169253923ce3ad2bea", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["supply_chain", "disruption", "risk_management", "logistics", "retail"]}
---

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
