---
name: "rar-cat-agent-skills-clinical-documentation-companion"
description: "The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/clinical_documentation_companion", "rar_sha256": "0dd7b10c4d479dcc5350c0804a8c67b10753791f372d94f2ee3e6fc7eb509016", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["healthcare", "clinical_documentation", "referral", "after_visit_summary", "quality_measures", "coding"]}
---

Clinical Docs Companion — The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/clinical-documentation-companion/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clinical_documentation_companion_agent.py` and embedded as the fenced Python below (sha256 0dd7b10c4d479dcc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clinical_documentation_companion_agent.py` first:

```bash
python3 clinical_documentation_companion_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 clinical_documentation_companion_agent.py   # or on stdin
python3 clinical_documentation_companion_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/clinical_documentation_companion_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/clinical_documentation_companion_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/clinical_documentation_companion/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Clinical Docs Companion — The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/clinical-documentation-companion/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/clinical_documentation_companion',
    "version": '3.0.4',
    "display_name": 'Clinical Docs Companion',
    "description": 'The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note.',
    "author": 'Microsoft',
    "tags": ['healthcare', 'clinical_documentation', 'referral', 'after_visit_summary', 'quality_measures', 'coding'],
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
        "upstream_slug": 'clinical-documentation-companion',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/clinical-documentation-companion/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '672f5d102ea9a2f8',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ClinicalDocumentationCompanion(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ClinicalDocumentationCompanion'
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
    print(ClinicalDocumentationCompanion().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
