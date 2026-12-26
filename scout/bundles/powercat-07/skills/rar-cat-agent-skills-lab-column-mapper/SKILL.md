---
name: "rar-cat-agent-skills-lab-column-mapper"
description: "When a health system's lab results ingestion pipeline hits an unknown column header, this skill semantically matches the source column against the canonical clinical schema (LOINC-anchored), scoped by lab and clinical domain, and writes a suggested mapping to a Dataverse review queue for a clinical informatics steward to approve."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/lab_column_mapper", "rar_sha256": "c6fa47c74b40bd1f18d535db7a37dc0567a722b718b5aad03c7afdc3ed319ae3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Rafsan Huseynov", "tags": ["healthcare", "clinical_data", "lab_results", "schema_drift", "column_mapping", "data_ingestion", "loinc", "azure_ai_search"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/lab_column_mapper`. The original RAPP
agent is preserved byte-for-byte in `lab_column_mapper_agent.py` and in the RCI capsule.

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
