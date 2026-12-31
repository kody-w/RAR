---
name: "rar-cat-agent-skills-copilot-studio-agent-inventory-audit"
description: "Points to \"Copilot Studio Agent Inventory Audit\" in \"CAT Agent Skills\" and doesn't do it itself: Audit every Copilot Studio agent in a tenant from one inventory export: who needs attention and who owns it, identity coverage, exposure, maker-connection credentials, lifecycle, and ownership, with a remediation plan mapped to the control that fixes each finding."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_agent_inventory_audit", "rar_sha256": "f5fba6468b64b6694190755da0e649da87c1134220a4b1d2f72ce5ff10786196", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Arindam Choudhury", "tags": ["copilot_studio", "governance", "security", "agent", "power_platform", "admin", "audit", "python"]}
---

Copilot Studio Agent Inventory Audit — Points to "Copilot Studio Agent Inventory Audit" in "CAT Agent Skills" and doesn't do it itself: Audit every Copilot Studio agent in a tenant from one inventory export: who needs attention and who owns it, identity coverage, exposure, maker-connection credentials, lifecycle, and ownership, with a remediation plan mapped to the control that fixes each finding.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-agent-inventory-audit/
  Upstream author: Arindam Choudhury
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_agent_inventory_audit_agent.py` and embedded as the fenced Python below (sha256 f5fba6468b64b669…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_agent_inventory_audit_agent.py` first:

```bash
python3 copilot_studio_agent_inventory_audit_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_agent_inventory_audit_agent.py   # or on stdin
python3 copilot_studio_agent_inventory_audit_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_studio_agent_inventory_audit_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_agent_inventory_audit_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_studio_agent_inventory_audit/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio Agent Inventory Audit — Points to "Copilot Studio Agent Inventory Audit" in "CAT Agent Skills" and doesn't do it itself: Audit every Copilot Studio agent in a tenant from one inventory export: who needs attention and who owns it, identity coverage, exposure, maker-connection credentials, lifecycle, and ownership, with a remediation plan mapped to the control that fixes each finding.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-agent-inventory-audit/
  Upstream author: Arindam Choudhury
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_agent_inventory_audit',
    "version": '3.0.2',
    "display_name": 'Copilot Studio Agent Inventory Audit',
    "description": 'Points to "Copilot Studio Agent Inventory Audit" in "CAT Agent Skills" and doesn\'t do it itself: Audit every Copilot Studio agent in a tenant from one inventory export: who needs attention and who owns it, identity coverage, exposure, maker-connection credentials, lifecycle, and ownership, with a remediation plan mapped to the control that fixes each finding.',
    "author": 'Arindam Choudhury',
    "tags": ['copilot_studio', 'governance', 'security', 'agent', 'power_platform', 'admin', 'audit', 'python'],
    "category": 'devtools',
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
        "upstream_slug": 'copilot-studio-agent-inventory-audit',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-agent-inventory-audit/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c37a2be297bd1492',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork', 'Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.636, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:audit', 'tag:governance', 'tag:security', 'word:audit'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CopilotStudioAgentInventoryAudit(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioAgentInventoryAudit'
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
    print(CopilotStudioAgentInventoryAudit().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
