---
name: "rar-cat-agent-skills-quality-inspection"
description: "Points to \"Quality Inspection & Nonconformance\" in \"CAT Agent Skills\" and doesn't do it itself: Clear an inspection lot end to end: read the part spec, drawing, inspection plan, CoC and measurement export, compare every actual against tolerance, grade each defect by severity and disposition, and draft the nonconformance report with every call cited back to the spec."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/quality_inspection", "rar_sha256": "b830259cab071037ea872605736e740adcd40d0bfdeb82d0be79b764531e8205", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "5.1.3", "author": "Microsoft", "tags": ["quality", "inspection", "ncr", "nonconformance", "tolerance", "mrb"]}
---

Quality Inspection & Nonconformance — Points to "Quality Inspection & Nonconformance" in "CAT Agent Skills" and doesn't do it itself: Clear an inspection lot end to end: read the part spec, drawing, inspection plan, CoC and measurement export, compare every actual against tolerance, grade each defect by severity and disposition, and draft the nonconformance report with every call cited back to the spec.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/quality-inspection/
  Upstream author: Microsoft
  Upstream version: 3.1.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `quality_inspection_agent.py` and embedded as the fenced Python below (sha256 b830259cab071037…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `quality_inspection_agent.py` first:

```bash
python3 quality_inspection_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 quality_inspection_agent.py   # or on stdin
python3 quality_inspection_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/quality_inspection_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/quality_inspection_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/quality_inspection/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Quality Inspection & Nonconformance — Points to "Quality Inspection & Nonconformance" in "CAT Agent Skills" and doesn't do it itself: Clear an inspection lot end to end: read the part spec, drawing, inspection plan, CoC and measurement export, compare every actual against tolerance, grade each defect by severity and disposition, and draft the nonconformance report with every call cited back to the spec.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/quality-inspection/
  Upstream author: Microsoft
  Upstream version: 3.1.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/quality_inspection',
    "version": '5.1.3',
    "display_name": 'Quality Inspection & Nonconformance',
    "description": 'Points to "Quality Inspection & Nonconformance" in "CAT Agent Skills" and doesn\'t do it itself: Clear an inspection lot end to end: read the part spec, drawing, inspection plan, CoC and measurement export, compare every actual against tolerance, grade each defect by severity and disposition, and draft the nonconformance report with every call cited back to the spec.',
    "author": 'Microsoft',
    "tags": ['quality', 'inspection', 'ncr', 'nonconformance', 'tolerance', 'mrb'],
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
        "upstream_slug": 'quality-inspection',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/quality-inspection/',
        "upstream_version": '3.1.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '97cf5b41972462ce',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.429, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:quality', 'word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class QualityInspection(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'QualityInspection'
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
    print(QualityInspection().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
