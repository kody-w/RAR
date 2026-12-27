---
name: "rar-cat-agent-skills-sap-power-platform-integration-architect"
description: "Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform \u2014 connector, gateway, API layer, single sign-on \u2014 with a shareable HTML architecture report."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sap_power_platform_integration_architect", "rar_sha256": "d860fa39b60431a65a605ae7bd7c8f3fd5906e6585fb4a8bacc9f913aa3ebb48", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.3.2", "author": "C\u00e9sar Calvo Cobo", "tags": ["sap", "power_platform", "copilot_studio", "joule", "integration", "architecture", "advisor", "extensibility"]}
---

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
