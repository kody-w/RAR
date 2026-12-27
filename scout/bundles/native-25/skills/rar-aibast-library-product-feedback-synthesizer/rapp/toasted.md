---
name: "rar-aibast-library-product-feedback-synthesizer"
description: "Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/product_feedback_synthesizer", "rar_sha256": "f7740184c76b16ec79b61cd4b031eceaa708418449a2a1db06a0aea83bda04ef", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["feedback", "product", "feature_requests", "sentiment", "roadmap", "nps"]}
---

Product Feedback Synthesizer Agent — Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/software_dp_stacks/product_feedback_synthesizer_stack/product_feedback_synthesizer_agent.py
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `product_feedback_synthesizer_agent.py` and embedded as the fenced Python below (sha256 f7740184c76b16ec…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `product_feedback_synthesizer_agent.py` first:

```bash
python3 product_feedback_synthesizer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 product_feedback_synthesizer_agent.py   # or on stdin
python3 product_feedback_synthesizer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/product_feedback_synthesizer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/product_feedback_synthesizer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/product_feedback_synthesizer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Product Feedback Synthesizer Agent — Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/software_dp_stacks/product_feedback_synthesizer_stack/product_feedback_synthesizer_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/product_feedback_synthesizer',
    "version": '3.0.0',
    "display_name": 'Product Feedback Synthesizer Agent',
    "description": 'Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities.',
    "author": 'AIBAST',
    "tags": ['feedback', 'product', 'feature_requests', 'sentiment', 'roadmap', 'nps'],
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
        "upstream_slug": 'product-feedback-synthesizer',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/software_dp_stacks/product_feedback_synthesizer_stack/product_feedback_synthesizer_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '615b890aa204a6a0',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/software_dp_stacks/product_feedback_synthesizer_stack/product_feedback_synthesizer_agent.py'},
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.667, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:roadmap'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class ProductFeedbackSynthesizer(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProductFeedbackSynthesizer'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(ProductFeedbackSynthesizer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
