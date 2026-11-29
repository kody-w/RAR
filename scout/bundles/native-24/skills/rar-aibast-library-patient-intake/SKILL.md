---
name: "rar-aibast-library-patient-intake"
description: "Prepares synthetic new-patient intake, coverage evidence, provider availability, appointment request drafts, specialty intake packets, and reminder plans for patient-access staff; it never determines eligibility, books appointments, sends messages, or changes records."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/patient_intake", "rar_sha256": "3d70154a36cf9bbf7fa3dca0faf7828baff66dce778bd29b258f7a22939d9cd8", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["intake", "scheduling", "coverage_evidence", "reminders", "healthcare", "human_review"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/patient_intake`. The original RAPP
agent is preserved byte-for-byte in `patient_intake_agent.py` and in the RCI capsule.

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
