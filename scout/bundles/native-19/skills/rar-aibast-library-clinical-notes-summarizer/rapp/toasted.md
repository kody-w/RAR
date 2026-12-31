---
name: "rar-aibast-library-clinical-notes-summarizer"
description: "Points to \"Clinical Notes Summarizer Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/clinical_notes_summarizer", "rar_sha256": "163d81ec46f549a09f6987562135d9c346894dc2e73862d2f883954339778a2d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.1", "author": "AIBAST", "tags": ["clinical_notes", "source_summary", "medication_inventory", "healthcare", "clinician_review"]}
---

Clinical Notes Summarizer Agent — Points to "Clinical Notes Summarizer Agent" in "AIBAST Agents Library" and doesn't do it itself: Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/clinical_notes_summarizer_stack/clinical_notes_summarizer_agent.py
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
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clinical_notes_summarizer_agent.py` and embedded as the fenced Python below (sha256 163d81ec46f549a0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clinical_notes_summarizer_agent.py` first:

```bash
python3 clinical_notes_summarizer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 clinical_notes_summarizer_agent.py   # or on stdin
python3 clinical_notes_summarizer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/clinical_notes_summarizer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/clinical_notes_summarizer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/clinical_notes_summarizer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Clinical Notes Summarizer Agent — Points to "Clinical Notes Summarizer Agent" in "AIBAST Agents Library" and doesn't do it itself: Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/clinical_notes_summarizer_stack/clinical_notes_summarizer_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/clinical_notes_summarizer',
    "version": '3.2.1',
    "display_name": 'Clinical Notes Summarizer Agent',
    "description": 'Points to "Clinical Notes Summarizer Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a…',
    "author": 'AIBAST',
    "tags": ['clinical_notes', 'source_summary', 'medication_inventory', 'healthcare', 'clinician_review'],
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
        "upstream_slug": 'clinical-notes-summarizer',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/clinical_notes_summarizer_stack/clinical_notes_summarizer_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '2ce0a9814de7d946',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/healthcare_stacks/clinical_notes_summarizer_stack/clinical_notes_summarizer_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ClinicalNotesSummarizer(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ClinicalNotesSummarizer'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(ClinicalNotesSummarizer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
