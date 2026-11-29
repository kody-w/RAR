---
name: "rar-cat-agent-skills-discharge-care-transition"
description: "The packet for a patient going home from hospital: reconcile admission, inpatient and discharge medications, draft the discharge summary and plain language patient instructions, and build a dated follow-up checklist with owners, each cited to the record."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/discharge_care_transition", "rar_sha256": "6a26a600eacb21db7f41928f06d61925762f1b0facd6b606aded2bd1e01093e9", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.3", "author": "Microsoft", "tags": ["healthcare", "discharge", "care_transition", "medication_reconciliation", "patient_instructions", "follow_up"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#discharge-care-transition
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `discharge_care_transition_agent.py` and embedded as the fenced Python below (sha256 6a26a600eacb21db…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `discharge_care_transition_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#discharge-care-transition
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/discharge_care_transition',
    "version": '3.0.3',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#discharge-care-transition',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '0e0f32c25d7f6237',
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
