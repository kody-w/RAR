---
name: "rar-cat-agent-skills-copilot-studio-agent-inventory-audit"
description: "Audit every Copilot Studio agent in a tenant from one inventory export: who needs attention and who owns it, identity coverage, exposure, maker-connection credentials, lifecycle, and ownership, with a remediation plan mapped to the control that fixes each finding."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_agent_inventory_audit", "rar_sha256": "74e9db358140d162fa4ba61128b3505582d1c478c97c2683cae1dce1b61be0e3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Arindam Choudhury", "tags": ["copilot_studio", "governance", "security", "agent", "power_platform", "admin", "audit", "python"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_studio_agent_inventory_audit`. The original RAPP
agent is preserved byte-for-byte in `copilot_studio_agent_inventory_audit_agent.py` and in the RCI capsule.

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
