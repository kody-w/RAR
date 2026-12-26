---
name: "rar-cat-agent-skills-dataverse-schema-reviewer"
description: "Audit Microsoft Dataverse table schemas, relationships, choice sets, and security boundaries against Power Platform best practices."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/dataverse_schema_reviewer", "rar_sha256": "8b0fca3cb829acd67a56c4cbeb37a021b83954709ead23dbe64adf4b6dec281d", "source_kind": "rar-agent", "source_commit": "ee40fb51f0347d0d813ad3d4deb80eaacb3a7509", "version": "3.0.0", "author": "sapanpatel1230", "tags": ["dataverse", "power_platform", "schema", "data_modeling", "architecture"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/dataverse_schema_reviewer`. The original RAPP
agent is preserved byte-for-byte in `dataverse_schema_reviewer_agent.py` and in the RCI capsule.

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#dataverse-schema-reviewer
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `dataverse_schema_reviewer_agent.py` and embedded as the fenced Python below (sha256 8b0fca3cb829acd6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `dataverse_schema_reviewer_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#dataverse-schema-reviewer
  Upstream author: sapanpatel1230
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/dataverse_schema_reviewer',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#dataverse-schema-reviewer',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '6a6b833b774448fe',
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
