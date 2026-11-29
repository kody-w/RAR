---
name: "rar-cat-agent-skills-copilot-studio-agent-inventory-audit"
description: "Audit every Copilot Studio agent in a tenant from one inventory export: who needs attention and who owns it, identity coverage, exposure, maker-connection credentials, lifecycle, and ownership, with a remediation plan mapped to the control that fixes each finding."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_agent_inventory_audit", "rar_sha256": "2722f70e506a8be9cc660b5333b1ff513093c94417a9c42b2e32ea2fb1c415ff", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Arindam Choudhury", "tags": ["copilot_studio", "governance", "security", "agent", "power_platform", "admin", "audit", "python"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#copilot-studio-agent-inventory-audit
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_agent_inventory_audit_agent.py` and embedded as the fenced Python below (sha256 2722f70e506a8be9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_agent_inventory_audit_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#copilot-studio-agent-inventory-audit
  Upstream author: Arindam Choudhury
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_agent_inventory_audit',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#copilot-studio-agent-inventory-audit',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fa498264ee61defa',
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
