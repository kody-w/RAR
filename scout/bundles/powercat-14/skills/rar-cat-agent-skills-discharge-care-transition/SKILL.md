---
name: "rar-cat-agent-skills-discharge-care-transition"
description: "The packet for a patient going home from hospital: reconcile admission, inpatient and discharge medications, draft the discharge summary and plain language patient instructions, and build a dated follow-up checklist with owners, each cited to the record."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/discharge_care_transition", "rar_sha256": "8a3f112be168d5f6dd39d06d8e0563b56dd6b9d5dcacb4b95c2316c6ea194e6a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["healthcare", "discharge", "care_transition", "medication_reconciliation", "patient_instructions", "follow_up"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/discharge_care_transition`. The original RAPP
agent is preserved byte-for-byte in `discharge_care_transition_agent.py` and in the RCI capsule.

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
