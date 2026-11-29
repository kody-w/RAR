---
name: "rar-aibast-library-wealth-insights-generator"
description: "Deliver AI-powered portfolio intelligence to uncover hidden asset opportunities, strengthen client relationships, and drive advisory growth at scale."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/wealth_insights_generator", "rar_sha256": "f9254d3006e3e57542d79e353dedb7820041e04f5a4d8323ea97b24836f1dac8", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["wealth", "insights", "market", "performance", "analytics", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/wealth_insights_generator`. The original RAPP
agent is preserved byte-for-byte in `wealth_insights_generator_agent.py` and in the RCI capsule.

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
