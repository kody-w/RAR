---
name: "rar-cat-agent-skills-maintenance-triage"
description: "Points to \"Maintenance Triage\" in \"CAT Agent Skills\" and doesn't do it itself: Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/maintenance_triage", "rar_sha256": "f94752239405fd6324d238285c19dc1336133d6685774bcce7478ca70438f53f", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.3.3", "author": "Microsoft", "tags": ["maintenance", "triage", "cmms", "reliability", "failure_mode", "work_order"]}
---

Maintenance Triage — Points to "Maintenance Triage" in "CAT Agent Skills" and doesn't do it itself: Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/maintenance-triage/
  Upstream author: Microsoft
  Upstream version: 1.3.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `maintenance_triage_agent.py` and embedded as the fenced Python below (sha256 f94752239405fd63…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `maintenance_triage_agent.py` first:

```bash
python3 maintenance_triage_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 maintenance_triage_agent.py   # or on stdin
python3 maintenance_triage_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/maintenance_triage_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/maintenance_triage_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/maintenance_triage/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Maintenance Triage — Points to "Maintenance Triage" in "CAT Agent Skills" and doesn't do it itself: Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/maintenance-triage/
  Upstream author: Microsoft
  Upstream version: 1.3.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/maintenance_triage',
    "version": '3.3.3',
    "display_name": 'Maintenance Triage',
    "description": 'Points to "Maintenance Triage" in "CAT Agent Skills" and doesn\'t do it itself: Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.',
    "author": 'Microsoft',
    "tags": ['maintenance', 'triage', 'cmms', 'reliability', 'failure_mode', 'work_order'],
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
        "upstream_slug": 'maintenance-triage',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/maintenance-triage/',
        "upstream_version": '1.3.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4eac5757a9521973',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class MaintenanceTriage(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MaintenanceTriage'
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
    print(MaintenanceTriage().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
