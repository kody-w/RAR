---
name: "rar-aibast-library-benefits-enrollment-assistant"
description: "Points to \"Benefits Enrollment Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Guide employees through open enrollment and life-event benefit changes by explaining the enrollment window and change rules, comparing plan costs for their coverage tier, checking whether their providers are in network, tracking required documents, and preparing a draft election, while eligibility decisions and submissions stay with the employee and benefits staff."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/benefits_enrollment_assistant", "rar_sha256": "cccf6e7b23b4a79ffa8e1246473857d42f54ee980acb04d76654c0b977085885", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["hr", "benefits", "open_enrollment", "life_events", "human_resources"]}
---

Benefits Enrollment Agent — Points to "Benefits Enrollment Agent" in "AIBAST Agents Library" and doesn't do it itself: Guide employees through open enrollment and life-event benefit changes by explaining the enrollment window and change rules, comparing plan costs for their coverage tier, checking whether their providers are in network, tracking required documents, and preparing a draft election, while eligibility decisions and submissions stay with the employee and benefits staff.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `benefits_enrollment_assistant_agent.py` and embedded as the fenced Python below (sha256 cccf6e7b23b4a79f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `benefits_enrollment_assistant_agent.py` first:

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
Benefits Enrollment Agent — Points to "Benefits Enrollment Agent" in "AIBAST Agents Library" and doesn't do it itself: Guide employees through open enrollment and life-event benefit changes by explaining the enrollment window and change rules, comparing plan costs for their coverage tier, checking whether their providers are in network, tracking required documents, and preparing a draft election, while eligibility decisions and submissions stay with the employee and benefits staff.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Benefits Enrollment Agent',
    "description": 'Points to "Benefits Enrollment Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Guide employees through open enrollment and life-event benefit changes by explaining the enrollment window and change rules, comparing plan costs for their coverage tier, checking whether their providers are in network, tracking required documents, and preparing a draft election, while eligibility decisions and submissions stay with the employee and benefits staff.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(BenefitsEnrollmentAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
