---
name: "rar-aibast-library-patient-intake"
description: "Prepares synthetic new-patient intake, coverage evidence, provider availability, appointment request drafts, specialty intake packets, and reminder plans for patient-access staff; it never determines eligibility, books appointments, sends messages, or changes records."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/patient_intake", "rar_sha256": "3d70154a36cf9bbf7fa3dca0faf7828baff66dce778bd29b258f7a22939d9cd8", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["intake", "scheduling", "coverage_evidence", "reminders", "healthcare", "human_review"]}
---

Patient Intake and Scheduling Agent — Prepares synthetic new-patient intake, coverage evidence, provider availability, appointment request drafts, specialty intake packets, and reminder plans for patient-access staff; it never determines eligibility, books appointments, sends messages, or changes records.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/patient_intake_stack/patient_intake_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `patient_intake_agent.py` and embedded as the fenced Python below (sha256 3d70154a36cf9bbf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `patient_intake_agent.py` first:

```bash
python3 patient_intake_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 patient_intake_agent.py   # or on stdin
python3 patient_intake_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/patient_intake_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/patient_intake_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/patient_intake/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Patient Intake and Scheduling Agent — Prepares synthetic new-patient intake, coverage evidence, provider availability, appointment request drafts, specialty intake packets, and reminder plans for patient-access staff; it never determines eligibility, books appointments, sends messages, or changes records.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/patient_intake_stack/patient_intake_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/patient_intake',
    "version": '3.2.0',
    "display_name": 'Patient Intake and Scheduling Agent',
    "description": 'Prepares synthetic new-patient intake, coverage evidence, provider availability, appointment request drafts, specialty intake packets, and reminder plans for patient-access staff; it never determines eligibility, books appointments, sends messages, or changes records.',
    "author": 'AIBAST',
    "tags": ['intake', 'scheduling', 'coverage_evidence', 'reminders', 'healthcare', 'human_review'],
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
        "upstream_slug": 'patient-intake',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/patient_intake_stack/patient_intake_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'a5f83633be799f6e',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/healthcare_stacks/patient_intake_stack/patient_intake_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class PatientIntake(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PatientIntake'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(PatientIntake().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
