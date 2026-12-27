---
name: "rar-cat-agent-skills-discharge-care-transition"
description: "The packet for a patient going home from hospital: reconcile admission, inpatient and discharge medications, draft the discharge summary and plain language patient instructions, and build a dated follow-up checklist with owners, each cited to the record."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/discharge_care_transition", "rar_sha256": "8a3f112be168d5f6dd39d06d8e0563b56dd6b9d5dcacb4b95c2316c6ea194e6a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["healthcare", "discharge", "care_transition", "medication_reconciliation", "patient_instructions", "follow_up"]}
---

Discharge Transition Packet — The packet for a patient going home from hospital: reconcile admission, inpatient and discharge medications, draft the discharge summary and plain language patient instructions, and build a dated follow-up checklist with owners, each cited to the record.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/discharge-care-transition/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `discharge_care_transition_agent.py` and embedded as the fenced Python below (sha256 8a3f112be168d5f6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `discharge_care_transition_agent.py` first:

```bash
python3 discharge_care_transition_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 discharge_care_transition_agent.py   # or on stdin
python3 discharge_care_transition_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/discharge_care_transition_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/discharge_care_transition_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/discharge_care_transition/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Discharge Transition Packet — The packet for a patient going home from hospital: reconcile admission, inpatient and discharge medications, draft the discharge summary and plain language patient instructions, and build a dated follow-up checklist with owners, each cited to the record.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/discharge-care-transition/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/discharge_care_transition',
    "version": '3.0.4',
    "display_name": 'Discharge Transition Packet',
    "description": 'The packet for a patient going home from hospital: reconcile admission, inpatient and discharge medications, draft the discharge summary and plain language patient instructions, and build a dated follow-up checklist with owners, each cited to the record.',
    "author": 'Microsoft',
    "tags": ['healthcare', 'discharge', 'care_transition', 'medication_reconciliation', 'patient_instructions', 'follow_up'],
    "category": 'general',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'discharge-care-transition',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/discharge-care-transition/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fab2aaac25b0a2cd',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class DischargeCareTransition(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DischargeCareTransition'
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
    print(DischargeCareTransition().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
