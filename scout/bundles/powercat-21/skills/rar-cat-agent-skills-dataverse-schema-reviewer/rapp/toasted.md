---
name: "rar-cat-agent-skills-dataverse-schema-reviewer"
description: "Points to \"Dataverse Schema Reviewer\" in \"CAT Agent Skills\" and doesn't do it itself: Audit Microsoft Dataverse table schemas, relationships, choice sets, and security boundaries against Power Platform best practices."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/dataverse_schema_reviewer", "rar_sha256": "4acaebeeca31cd0c5e0aac78a46e151c2f8cadc79871abee44dd7687320068b5", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "sapanpatel1230", "tags": ["dataverse", "power_platform", "schema", "data_modeling", "architecture"]}
---

Dataverse Schema Reviewer — Points to "Dataverse Schema Reviewer" in "CAT Agent Skills" and doesn't do it itself: Audit Microsoft Dataverse table schemas, relationships, choice sets, and security boundaries against Power Platform best practices.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `dataverse_schema_reviewer_agent.py` and embedded as the fenced Python below (sha256 4acaebeeca31cd0c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `dataverse_schema_reviewer_agent.py` first:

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
Dataverse Schema Reviewer — Points to "Dataverse Schema Reviewer" in "CAT Agent Skills" and doesn't do it itself: Audit Microsoft Dataverse table schemas, relationships, choice sets, and security boundaries against Power Platform best practices.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Dataverse Schema Reviewer',
    "description": 'Points to "Dataverse Schema Reviewer" in "CAT Agent Skills" and doesn\'t do it itself: Audit Microsoft Dataverse table schemas, relationships, choice sets, and security boundaries against Power Platform best practices.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(DataverseSchemaReviewer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
