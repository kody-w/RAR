---
name: "rar-aibast-library-benefits-enrollment-assistant"
description: "Guide employees through open enrollment and life-event benefit changes by explaining the enrollment window and change rules, comparing plan costs for their coverage tier, checking whether their providers are in network, tracking required documents, and preparing a draft election, while eligibility decisions and submissions stay with the employee and benefits staff."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/benefits_enrollment_assistant", "rar_sha256": "445d87ca6be59cdfd91fd901b53638a08ea7dd50046331cf4b438b9f769d85e8", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["hr", "benefits", "open_enrollment", "life_events", "human_resources"]}
---

Benefits Enrollment Agent — Guide employees through open enrollment and life-event benefit changes by explaining the enrollment window and change rules, comparing plan costs for their coverage tier, checking whether their providers are in network, tracking required documents, and preparing a draft election, while eligibility decisions and submissions stay with the employee and benefits staff.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/human_resources_stacks/benefits_enrollment_assistant_stack/benefits_enrollment_assistant_agent.py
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `benefits_enrollment_assistant_agent.py` and embedded as the fenced Python below (sha256 445d87ca6be59cdf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `benefits_enrollment_assistant_agent.py` first:

```bash
python3 benefits_enrollment_assistant_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 benefits_enrollment_assistant_agent.py   # or on stdin
python3 benefits_enrollment_assistant_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/benefits_enrollment_assistant_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/benefits_enrollment_assistant_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/benefits_enrollment_assistant/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Benefits Enrollment Agent — Guide employees through open enrollment and life-event benefit changes by explaining the enrollment window and change rules, comparing plan costs for their coverage tier, checking whether their providers are in network, tracking required documents, and preparing a draft election, while eligibility decisions and submissions stay with the employee and benefits staff.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/human_resources_stacks/benefits_enrollment_assistant_stack/benefits_enrollment_assistant_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/benefits_enrollment_assistant',
    "version": '3.0.0',
    "display_name": 'Benefits Enrollment Agent',
    "description": 'Guide employees through open enrollment and life-event benefit changes by explaining the enrollment window and change rules, comparing plan costs for their coverage tier, checking whether their providers are in network, tracking required documents, and preparing a draft election, while eligibility decisions and submissions stay with the employee and benefits staff.',
    "author": 'AIBAST',
    "tags": ['hr', 'benefits', 'open_enrollment', 'life_events', 'human_resources'],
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
        "upstream_slug": 'benefits-enrollment-assistant',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/human_resources_stacks/benefits_enrollment_assistant_stack/benefits_enrollment_assistant_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'e57e80e7f62bd83c',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/human_resources_stacks/benefits_enrollment_assistant_stack/benefits_enrollment_assistant_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class BenefitsEnrollmentAssistant(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BenefitsEnrollmentAssistant'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(BenefitsEnrollmentAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
