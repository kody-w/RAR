---
name: "rar-cat-agent-skills-dataverse-schema-reviewer"
description: "Audit Microsoft Dataverse table schemas, relationships, choice sets, and security boundaries against Power Platform best practices."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/dataverse_schema_reviewer", "rar_sha256": "8107a6bcfac8ca11220d207f0df5aed8c8715b2efa9eb9df0dec6f662285ff71", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "sapanpatel1230", "tags": ["dataverse", "power_platform", "schema", "data_modeling", "architecture"]}
---

Dataverse Schema Reviewer — Audit Microsoft Dataverse table schemas, relationships, choice sets, and security boundaries against Power Platform best practices.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/dataverse-schema-reviewer/
  Upstream author: sapanpatel1230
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `dataverse_schema_reviewer_agent.py` and embedded as the fenced Python below (sha256 8107a6bcfac8ca11…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `dataverse_schema_reviewer_agent.py` first:

```bash
python3 dataverse_schema_reviewer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 dataverse_schema_reviewer_agent.py   # or on stdin
python3 dataverse_schema_reviewer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/dataverse_schema_reviewer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/dataverse_schema_reviewer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/dataverse_schema_reviewer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Dataverse Schema Reviewer — Audit Microsoft Dataverse table schemas, relationships, choice sets, and security boundaries against Power Platform best practices.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/dataverse-schema-reviewer/
  Upstream author: sapanpatel1230
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/dataverse_schema_reviewer',
    "version": '3.0.1',
    "display_name": 'Dataverse Schema Reviewer',
    "description": 'Audit Microsoft Dataverse table schemas, relationships, choice sets, and security boundaries against Power Platform best practices.',
    "author": 'sapanpatel1230',
    "tags": ['dataverse', 'power_platform', 'schema', 'data_modeling', 'architecture'],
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
        "upstream_slug": 'dataverse-schema-reviewer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/dataverse-schema-reviewer/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '95195984959b9cbc',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:audit'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class DataverseSchemaReviewer(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DataverseSchemaReviewer'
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
    print(DataverseSchemaReviewer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
