---
name: "rar-cat-agent-skills-clinical-documentation-companion"
description: "Points to \"Clinical Docs Companion\" in \"CAT Agent Skills\" and doesn't do it itself: The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/clinical_documentation_companion", "rar_sha256": "c5d13f7fb3749415f1024a63f306905db5db4d3d1a9d4b69c0f509605bd21cf9", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.5", "author": "Microsoft", "tags": ["healthcare", "clinical_documentation", "referral", "after_visit_summary", "quality_measures", "coding"]}
---

Clinical Docs Companion — Points to "Clinical Docs Companion" in "CAT Agent Skills" and doesn't do it itself: The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clinical_documentation_companion_agent.py` and embedded as the fenced Python below (sha256 c5d13f7fb3749415…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clinical_documentation_companion_agent.py` first:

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
Clinical Docs Companion — Points to "Clinical Docs Companion" in "CAT Agent Skills" and doesn't do it itself: The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.5',
    "display_name": 'Clinical Docs Companion',
    "description": 'Points to "Clinical Docs Companion" in "CAT Agent Skills" and doesn\'t do it itself: The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ClinicalDocumentationCompanion().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
