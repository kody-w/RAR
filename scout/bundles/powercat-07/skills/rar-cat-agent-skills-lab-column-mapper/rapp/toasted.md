---
name: "rar-cat-agent-skills-lab-column-mapper"
description: "When a health system's lab results ingestion pipeline hits an unknown column header, this skill semantically matches the source column against the canonical clinical schema (LOINC-anchored), scoped by lab and clinical domain, and writes a suggested mapping to a Dataverse review queue for a clinical informatics steward to approve."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/lab_column_mapper", "rar_sha256": "c6fa47c74b40bd1f18d535db7a37dc0567a722b718b5aad03c7afdc3ed319ae3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Rafsan Huseynov", "tags": ["healthcare", "clinical_data", "lab_results", "schema_drift", "column_mapping", "data_ingestion", "loinc", "azure_ai_search"]}
---

Lab Column Mapper — When a health system's lab results ingestion pipeline hits an unknown column header, this skill semantically matches the source column against the canonical clinical schema (LOINC-anchored), scoped by lab and clinical domain, and writes a suggested mapping to a Dataverse review queue for a clinical informatics steward to approve.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `lab_column_mapper_agent.py` and embedded as the fenced Python below (sha256 c6fa47c74b40bd1f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `lab_column_mapper_agent.py` first:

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
Lab Column Mapper — When a health system's lab results ingestion pipeline hits an unknown column header, this skill semantically matches the source column against the canonical clinical schema (LOINC-anchored), scoped by lab and clinical domain, and writes a suggested mapping to a Dataverse review queue for a clinical informatics steward to approve.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Lab Column Mapper',
    "description": "When a health system's lab results ingestion pipeline hits an unknown column header, this skill semantically matches the source column against the canonical clinical schema (LOINC-anchored), scoped by lab and clinical domain, and writes a suggested mapping to a Dataverse review queue for a clinical informatics steward to approve.",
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(LabColumnMapper().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
