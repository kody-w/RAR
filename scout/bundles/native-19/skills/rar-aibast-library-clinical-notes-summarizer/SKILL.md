---
name: "rar-aibast-library-clinical-notes-summarizer"
description: "Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/clinical_notes_summarizer", "rar_sha256": "105732c05ae67e258e8c3550543c471cbb729f3345ebbb0fa2686fb0d0b8a03f", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["clinical_notes", "source_summary", "medication_inventory", "healthcare", "clinician_review"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/clinical_notes_summarizer`. The original RAPP
agent is preserved byte-for-byte in `clinical_notes_summarizer_agent.py` and in the RCI capsule.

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

Clinical Notes Summarizer Agent — Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clinical_notes_summarizer_agent.py` and embedded as the fenced Python below (sha256 105732c05ae67e25…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clinical_notes_summarizer_agent.py` first:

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
Clinical Notes Summarizer Agent — Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.2.0',
    "display_name": 'Clinical Notes Summarizer Agent',
    "description": 'Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a…',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(ClinicalNotesSummarizer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
