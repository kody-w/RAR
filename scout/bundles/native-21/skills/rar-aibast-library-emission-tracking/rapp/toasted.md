---
name: "rar-aibast-library-emission-tracking"
description: "Points to \"Emissions Tracking Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Analyze a synthetic facility emissions inventory for scope dashboards, threshold screening, reduction scenarios, and carbon-offset due diligence. Use for sustainability and emissions-planning questions. The agent never verifies an emissions claim, declares legal compliance, purchases credits, or files disclosures; qualified reviewers must approve source-backed conclusions through future authentic\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/emission_tracking", "rar_sha256": "ae76fd738e6d654824c203d8bc114c36f542605ce9e7b422723d8860c0779f92", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["emissions", "carbon", "compliance", "ghg", "sustainability", "energy"]}
---

Emissions Tracking Agent — Points to "Emissions Tracking Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a synthetic facility emissions inventory for scope dashboards, threshold screening, reduction scenarios, and carbon-offset due diligence. Use for sustainability and emissions-planning questions. The agent never verifies an emissions claim, declares legal compliance, purchases credits, or files disclosures; qualified reviewers must approve source-backed conclusions through future authentic…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/emission_tracking_stack/emission_tracking_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `emission_tracking_agent.py` and embedded as the fenced Python below (sha256 ae76fd738e6d6548…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `emission_tracking_agent.py` first:

```bash
python3 emission_tracking_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 emission_tracking_agent.py   # or on stdin
python3 emission_tracking_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/emission_tracking_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/emission_tracking_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/emission_tracking/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Emissions Tracking Agent — Points to "Emissions Tracking Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a synthetic facility emissions inventory for scope dashboards, threshold screening, reduction scenarios, and carbon-offset due diligence. Use for sustainability and emissions-planning questions. The agent never verifies an emissions claim, declares legal compliance, purchases credits, or files disclosures; qualified reviewers must approve source-backed conclusions through future authentic…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/emission_tracking_stack/emission_tracking_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/emission_tracking',
    "version": '3.1.1',
    "display_name": 'Emissions Tracking Agent',
    "description": 'Points to "Emissions Tracking Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Analyze a synthetic facility emissions inventory for scope dashboards, threshold screening, reduction scenarios, and carbon-offset due diligence. Use for sustainability and emissions-planning questions. The agent never verifies an emissions claim, declares legal compliance, purchases credits, or files disclosures; qualified reviewers must approve source-backed conclusions through future authentic…',
    "author": 'AIBAST',
    "tags": ['emissions', 'carbon', 'compliance', 'ghg', 'sustainability', 'energy'],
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
        "upstream_slug": 'emission-tracking',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/emission_tracking_stack/emission_tracking_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '468ff89a9fe7f410',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/emission_tracking_stack/emission_tracking_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.75, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:compliance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EmissionTracking(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EmissionTracking'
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
    print(EmissionTracking().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
