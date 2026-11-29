---
name: "rar-aibast-library-benefits-enrollment-assistant"
description: "Guide employees through open enrollment and life-event benefit changes by explaining the enrollment window and change rules, comparing plan costs for their coverage tier, checking whether their providers are in network, tracking required documents, and preparing a draft election, while eligibility decisions and submissions stay with the employee and benefits staff."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/benefits_enrollment_assistant", "rar_sha256": "445d87ca6be59cdfd91fd901b53638a08ea7dd50046331cf4b438b9f769d85e8", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["hr", "benefits", "open_enrollment", "life_events", "human_resources"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/benefits_enrollment_assistant`. The original RAPP
agent is preserved byte-for-byte in `benefits_enrollment_assistant_agent.py` and in the RCI capsule.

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
