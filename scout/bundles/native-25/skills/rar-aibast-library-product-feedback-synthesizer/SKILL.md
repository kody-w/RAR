---
name: "rar-aibast-library-product-feedback-synthesizer"
description: "Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/product_feedback_synthesizer", "rar_sha256": "f7740184c76b16ec79b61cd4b031eceaa708418449a2a1db06a0aea83bda04ef", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["feedback", "product", "feature_requests", "sentiment", "roadmap", "nps"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/product_feedback_synthesizer`. The original RAPP
agent is preserved byte-for-byte in `product_feedback_synthesizer_agent.py` and in the RCI capsule.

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
