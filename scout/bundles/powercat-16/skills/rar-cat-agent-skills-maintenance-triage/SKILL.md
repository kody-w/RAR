---
name: "rar-cat-agent-skills-maintenance-triage"
description: "Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/maintenance_triage", "rar_sha256": "4b6313c5d9be6efce6fbd9b06aa83049c651ab48141bab8a464b45c767831bf6", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.3.2", "author": "Microsoft", "tags": ["maintenance", "triage", "cmms", "reliability", "failure_mode", "work_order"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/maintenance_triage`. The original RAPP
agent is preserved byte-for-byte in `maintenance_triage_agent.py` and in the RCI capsule.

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

Maintenance Triage — Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `maintenance_triage_agent.py` and embedded as the fenced Python below (sha256 4b6313c5d9be6efc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `maintenance_triage_agent.py` first:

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
Maintenance Triage — Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.3.2',
    "display_name": 'Maintenance Triage',
    "description": 'Move a fault forward: read the fault note, alarm codes and asset history, rank the likely failure modes against OEM manuals and past work orders, prioritise by asset criticality and downtime cost, and draft the work-order update with a recommended action.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(MaintenanceTriage().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
