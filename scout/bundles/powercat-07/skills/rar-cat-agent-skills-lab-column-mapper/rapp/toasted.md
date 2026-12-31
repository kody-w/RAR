---
name: "rar-cat-agent-skills-lab-column-mapper"
description: "Points to \"Lab Column Mapper\" in \"CAT Agent Skills\" and doesn't do it itself: When a health system's lab results ingestion pipeline hits an unknown column header, this skill semantically matches the source column against the canonical clinical schema (LOINC-anchored), scoped by lab and clinical domain, and writes a suggested mapping to a Dataverse review queue for a clinical informatics steward to approve."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/lab_column_mapper", "rar_sha256": "406b3d125aeca39e8a8dc663d8046307ed957fc15ab6502515e673ddc85326b9", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Rafsan Huseynov", "tags": ["healthcare", "clinical_data", "lab_results", "schema_drift", "column_mapping", "data_ingestion", "loinc", "azure_ai_search"]}
---

Lab Column Mapper — Points to "Lab Column Mapper" in "CAT Agent Skills" and doesn't do it itself: When a health system's lab results ingestion pipeline hits an unknown column header, this skill semantically matches the source column against the canonical clinical schema (LOINC-anchored), scoped by lab and clinical domain, and writes a suggested mapping to a Dataverse review queue for a clinical informatics steward to approve.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/lab-column-mapper/
  Upstream author: Rafsan Huseynov
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `lab_column_mapper_agent.py` and embedded as the fenced Python below (sha256 406b3d125aeca39e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `lab_column_mapper_agent.py` first:

```bash
python3 lab_column_mapper_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 lab_column_mapper_agent.py   # or on stdin
python3 lab_column_mapper_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/lab_column_mapper_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/lab_column_mapper_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/lab_column_mapper/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Lab Column Mapper — Points to "Lab Column Mapper" in "CAT Agent Skills" and doesn't do it itself: When a health system's lab results ingestion pipeline hits an unknown column header, this skill semantically matches the source column against the canonical clinical schema (LOINC-anchored), scoped by lab and clinical domain, and writes a suggested mapping to a Dataverse review queue for a clinical informatics steward to approve.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/lab-column-mapper/
  Upstream author: Rafsan Huseynov
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/lab_column_mapper',
    "version": '3.0.4',
    "display_name": 'Lab Column Mapper',
    "description": 'Points to "Lab Column Mapper" in "CAT Agent Skills" and doesn\'t do it itself: When a health system\'s lab results ingestion pipeline hits an unknown column header, this skill semantically matches the source column against the canonical clinical schema (LOINC-anchored), scoped by lab and clinical domain, and writes a suggested mapping to a Dataverse review queue for a clinical informatics steward to approve.',
    "author": 'Rafsan Huseynov',
    "tags": ['healthcare', 'clinical_data', 'lab_results', 'schema_drift', 'column_mapping', 'data_ingestion', 'loinc', 'azure_ai_search'],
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
        "upstream_slug": 'lab-column-mapper',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/lab-column-mapper/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '9c66d6fff5b6529f',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.667, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class LabColumnMapper(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LabColumnMapper'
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
    print(LabColumnMapper().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
