---
name: "rar-cat-agent-skills-dataverse-schema-reviewer"
description: "Audit Microsoft Dataverse table schemas, relationships, choice sets, and security boundaries against Power Platform best practices."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/dataverse_schema_reviewer", "rar_sha256": "8107a6bcfac8ca11220d207f0df5aed8c8715b2efa9eb9df0dec6f662285ff71", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "sapanpatel1230", "tags": ["dataverse", "power_platform", "schema", "data_modeling", "architecture"]}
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
