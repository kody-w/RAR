---
name: "rar-aibast-library-wealth-insights-generator"
description: "Deliver AI-powered portfolio intelligence to uncover hidden asset opportunities, strengthen client relationships, and drive advisory growth at scale."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/wealth_insights_generator", "rar_sha256": "f9254d3006e3e57542d79e353dedb7820041e04f5a4d8323ea97b24836f1dac8", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["wealth", "insights", "market", "performance", "analytics", "financial_services"]}
---

Wealth Insights Generator Agent — Deliver AI-powered portfolio intelligence to uncover hidden asset opportunities, strengthen client relationships, and drive advisory growth at scale.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/wealth_insights_generator_stack/wealth_insights_generator_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wealth_insights_generator_agent.py` and embedded as the fenced Python below (sha256 f9254d3006e3e575…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wealth_insights_generator_agent.py` first:

```bash
python3 wealth_insights_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wealth_insights_generator_agent.py   # or on stdin
python3 wealth_insights_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/wealth_insights_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/wealth_insights_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/wealth_insights_generator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Wealth Insights Generator Agent — Deliver AI-powered portfolio intelligence to uncover hidden asset opportunities, strengthen client relationships, and drive advisory growth at scale.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/wealth_insights_generator_stack/wealth_insights_generator_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/wealth_insights_generator',
    "version": '3.0.0',
    "display_name": 'Wealth Insights Generator Agent',
    "description": 'Deliver AI-powered portfolio intelligence to uncover hidden asset opportunities, strengthen client relationships, and drive advisory growth at scale.',
    "author": 'AIBAST',
    "tags": ['wealth', 'insights', 'market', 'performance', 'analytics', 'financial_services'],
    "category": 'analysis',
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
        "upstream_slug": 'wealth-insights-generator',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/wealth_insights_generator_stack/wealth_insights_generator_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '5ff09800cd437937',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/wealth_insights_generator_stack/wealth_insights_generator_agent.py'},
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 1.0, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:insights'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class WealthInsightsGenerator(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WealthInsightsGenerator'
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
    print(WealthInsightsGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
