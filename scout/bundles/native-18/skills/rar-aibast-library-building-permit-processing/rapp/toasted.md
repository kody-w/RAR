---
name: "rar-aibast-library-building-permit-processing"
description: "Points to \"Building Permit Processing Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate building permit review processes to enable faster service, lower operational costs, and higher citizen satisfaction."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/building_permit_processing", "rar_sha256": "8b0d7ec8a37c66d956443621ef0216817fd09c0493542eb2cff99c77a2edb397", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["permits", "building", "zoning", "inspection", "local_government", "fees"]}
---

Building Permit Processing Agent — Points to "Building Permit Processing Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate building permit review processes to enable faster service, lower operational costs, and higher citizen satisfaction.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/building_permit_processing_stack/building_permit_processing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `building_permit_processing_agent.py` and embedded as the fenced Python below (sha256 8b0d7ec8a37c66d9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `building_permit_processing_agent.py` first:

```bash
python3 building_permit_processing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 building_permit_processing_agent.py   # or on stdin
python3 building_permit_processing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/building_permit_processing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/building_permit_processing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/building_permit_processing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Building Permit Processing Agent — Points to "Building Permit Processing Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate building permit review processes to enable faster service, lower operational costs, and higher citizen satisfaction.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/building_permit_processing_stack/building_permit_processing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/building_permit_processing',
    "version": '3.1.1',
    "display_name": 'Building Permit Processing Agent',
    "description": 'Points to "Building Permit Processing Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate building permit review processes to enable faster service, lower operational costs, and higher citizen satisfaction.',
    "author": 'AIBAST',
    "tags": ['permits', 'building', 'zoning', 'inspection', 'local_government', 'fees'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'building-permit-processing',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/building_permit_processing_stack/building_permit_processing_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'b235903bfff0bfd4',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/slg_government_stacks/building_permit_processing_stack/building_permit_processing_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class BuildingPermitProcessing(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BuildingPermitProcessing'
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
    print(BuildingPermitProcessing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
