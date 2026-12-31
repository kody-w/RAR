---
name: "rar-cat-agent-skills-discharge-care-transition"
description: "Points to \"Discharge Transition Packet\" in \"CAT Agent Skills\" and doesn't do it itself: The packet for a patient going home from hospital: reconcile admission, inpatient and discharge medications, draft the discharge summary and plain language patient instructions, and build a dated follow-up checklist with owners, each cited to the record."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/discharge_care_transition", "rar_sha256": "0ffc8f9311c56adc0a6b9d4901dc0f51ba0fc084096c20e4276f864870de65ee", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.5", "author": "Microsoft", "tags": ["healthcare", "discharge", "care_transition", "medication_reconciliation", "patient_instructions", "follow_up"]}
---

Discharge Transition Packet — Points to "Discharge Transition Packet" in "CAT Agent Skills" and doesn't do it itself: The packet for a patient going home from hospital: reconcile admission, inpatient and discharge medications, draft the discharge summary and plain language patient instructions, and build a dated follow-up checklist with owners, each cited to the record.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `discharge_care_transition_agent.py` and embedded as the fenced Python below (sha256 0ffc8f9311c56adc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `discharge_care_transition_agent.py` first:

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
Discharge Transition Packet — Points to "Discharge Transition Packet" in "CAT Agent Skills" and doesn't do it itself: The packet for a patient going home from hospital: reconcile admission, inpatient and discharge medications, draft the discharge summary and plain language patient instructions, and build a dated follow-up checklist with owners, each cited to the record.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.5',
    "display_name": 'Discharge Transition Packet',
    "description": 'Points to "Discharge Transition Packet" in "CAT Agent Skills" and doesn\'t do it itself: The packet for a patient going home from hospital: reconcile admission, inpatient and discharge medications, draft the discharge summary and plain language patient instructions, and build a dated follow-up checklist with owners, each cited to the record.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(DischargeCareTransition().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
