---
name: "rar-cat-agent-skills-sap-power-platform-integration-architect"
description: "Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform \u2014 connector, gateway, API layer, single sign-on \u2014 with a shareable HTML architecture report."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sap_power_platform_integration_architect", "rar_sha256": "d860fa39b60431a65a605ae7bd7c8f3fd5906e6585fb4a8bacc9f913aa3ebb48", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.3.2", "author": "C\u00e9sar Calvo Cobo", "tags": ["sap", "power_platform", "copilot_studio", "joule", "integration", "architecture", "advisor", "extensibility"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sap-power-platform-integration-architect/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sap_power_platform_integration_architect_agent.py` and embedded as the fenced Python below (sha256 d860fa39b60431a6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sap_power_platform_integration_architect_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sap-power-platform-integration-architect/
  Upstream author: César Calvo Cobo
  Upstream version: 0.3.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sap_power_platform_integration_architect',
    "version": '2.3.2',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/sap-power-platform-integration-architect/',
        "upstream_version": '0.3.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fb8e4045fa36ac05',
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
