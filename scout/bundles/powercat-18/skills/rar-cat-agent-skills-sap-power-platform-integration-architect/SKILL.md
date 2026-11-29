---
name: "rar-cat-agent-skills-sap-power-platform-integration-architect"
description: "Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform \u2014 connector, gateway, API layer, single sign-on \u2014 with a shareable HTML architecture report."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sap_power_platform_integration_architect", "rar_sha256": "337d93f902647476a5cfd3c27cac2d1db528d0f4529c158cd0bb3e206ac7f56d", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "2.3.1", "author": "C\u00e9sar Calvo Cobo", "tags": ["sap", "power_platform", "copilot_studio", "joule", "integration", "architecture", "advisor", "extensibility"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/sap_power_platform_integration_architect`. The original RAPP
agent is preserved byte-for-byte in `sap_power_platform_integration_architect_agent.py` and in the RCI capsule.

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

SAP–Power Platform Integration Architect — Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform — connector, gateway, API layer, single sign-on — with a shareable HTML architecture report.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#sap-power-platform-integration-architect
  Upstream author: César Calvo Cobo
  Upstream version: 0.3.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sap_power_platform_integration_architect_agent.py` and embedded as the fenced Python below (sha256 337d93f902647476…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sap_power_platform_integration_architect_agent.py` first:

```bash
python3 sap_power_platform_integration_architect_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sap_power_platform_integration_architect_agent.py   # or on stdin
python3 sap_power_platform_integration_architect_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/sap_power_platform_integration_architect_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sap_power_platform_integration_architect_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sap_power_platform_integration_architect/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
SAP–Power Platform Integration Architect — Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform — connector, gateway, API layer, single sign-on — with a shareable HTML architecture report.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#sap-power-platform-integration-architect
  Upstream author: César Calvo Cobo
  Upstream version: 0.3.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sap_power_platform_integration_architect',
    "version": '2.3.1',
    "display_name": 'SAP–Power Platform Integration Architect',
    "description": 'Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform — connector, gateway, API layer, single sign-on — with a shareable HTML architecture report.',
    "author": 'César Calvo Cobo',
    "tags": ['sap', 'power_platform', 'copilot_studio', 'joule', 'integration', 'architecture', 'advisor', 'extensibility'],
    "category": 'integrations',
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
        "upstream_slug": 'sap-power-platform-integration-architect',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#sap-power-platform-integration-architect',
        "upstream_version": '0.3.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c38a8fbd0012599b',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.5, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:architecture', 'word:architect'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class SapPowerPlatformIntegrationArchitect(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SapPowerPlatformIntegrationArchitect'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(SapPowerPlatformIntegrationArchitect().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
