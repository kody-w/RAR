---
name: "rar-aibast-library-patient-intake"
description: "Points to \"Patient Intake and Scheduling Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Prepares synthetic new-patient intake, coverage evidence, provider availability, appointment request drafts, specialty intake packets, and reminder plans for patient-access staff; it never determines eligibility, books appointments, sends messages, or changes records."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/patient_intake", "rar_sha256": "405b625c6bfd424787f70618117a0a39d77f6954cfa8038cf474ff56098739df", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.1", "author": "AIBAST", "tags": ["intake", "scheduling", "coverage_evidence", "reminders", "healthcare", "human_review"]}
---

Patient Intake and Scheduling Agent — Points to "Patient Intake and Scheduling Agent" in "AIBAST Agents Library" and doesn't do it itself: Prepares synthetic new-patient intake, coverage evidence, provider availability, appointment request drafts, specialty intake packets, and reminder plans for patient-access staff; it never determines eligibility, books appointments, sends messages, or changes records.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `patient_intake_agent.py` and embedded as the fenced Python below (sha256 405b625c6bfd4247…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `patient_intake_agent.py` first:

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
Patient Intake and Scheduling Agent — Points to "Patient Intake and Scheduling Agent" in "AIBAST Agents Library" and doesn't do it itself: Prepares synthetic new-patient intake, coverage evidence, provider availability, appointment request drafts, specialty intake packets, and reminder plans for patient-access staff; it never determines eligibility, books appointments, sends messages, or changes records.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.2.1',
    "display_name": 'Patient Intake and Scheduling Agent',
    "description": 'Points to "Patient Intake and Scheduling Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Prepares synthetic new-patient intake, coverage evidence, provider availability, appointment request drafts, specialty intake packets, and reminder plans for patient-access staff; it never determines eligibility, books appointments, sends messages, or changes records.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(PatientIntake().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
