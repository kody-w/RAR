---
name: "rar-aibast-library-product-feedback-synthesizer"
description: "Points to \"Product Feedback Synthesizer Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/product_feedback_synthesizer", "rar_sha256": "4650686dcf9c097dbb747c3f37a0b86d8485746ec9a02be3fad65ec890aa3e02", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["feedback", "product", "feature_requests", "sentiment", "roadmap", "nps"]}
---

Product Feedback Synthesizer Agent — Points to "Product Feedback Synthesizer Agent" in "AIBAST Agents Library" and doesn't do it itself: Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `product_feedback_synthesizer_agent.py` and embedded as the fenced Python below (sha256 4650686dcf9c097d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `product_feedback_synthesizer_agent.py` first:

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
Product Feedback Synthesizer Agent — Points to "Product Feedback Synthesizer Agent" in "AIBAST Agents Library" and doesn't do it itself: Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Product Feedback Synthesizer Agent',
    "description": 'Points to "Product Feedback Synthesizer Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
