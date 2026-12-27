---
name: "rar-cat-agent-skills-copilot-studio-agent-inventory-audit"
description: "Audit every Copilot Studio agent in a tenant from one inventory export: who needs attention and who owns it, identity coverage, exposure, maker-connection credentials, lifecycle, and ownership, with a remediation plan mapped to the control that fixes each finding."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_agent_inventory_audit", "rar_sha256": "74e9db358140d162fa4ba61128b3505582d1c478c97c2683cae1dce1b61be0e3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Arindam Choudhury", "tags": ["copilot_studio", "governance", "security", "agent", "power_platform", "admin", "audit", "python"]}
---

Copilot Studio Agent Inventory Audit — Audit every Copilot Studio agent in a tenant from one inventory export: who needs attention and who owns it, identity coverage, exposure, maker-connection credentials, lifecycle, and ownership, with a remediation plan mapped to the control that fixes each finding.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_agent_inventory_audit_agent.py` and embedded as the fenced Python below (sha256 74e9db358140d162…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_agent_inventory_audit_agent.py` first:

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
Copilot Studio Agent Inventory Audit — Audit every Copilot Studio agent in a tenant from one inventory export: who needs attention and who owns it, identity coverage, exposure, maker-connection credentials, lifecycle, and ownership, with a remediation plan mapped to the control that fixes each finding.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.1',
    "display_name": 'Copilot Studio Agent Inventory Audit',
    "description": 'Audit every Copilot Studio agent in a tenant from one inventory export: who needs attention and who owns it, identity coverage, exposure, maker-connection credentials, lifecycle, and ownership, with a remediation plan mapped to the control that fixes each finding.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(CopilotStudioAgentInventoryAudit().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
