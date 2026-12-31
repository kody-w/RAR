---
name: "rar-cat-agent-skills-sap-power-platform-integration-architect"
description: "Points to \"SAP\u2013Power Platform Integration Architect\" in \"CAT Agent Skills\" and doesn't do it itself: Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform \u2014 connector, gateway, API layer, single sign-on \u2014 with a shareable HTML architecture report."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sap_power_platform_integration_architect", "rar_sha256": "78ab1cbebc9007428ecc1eab0f764b95a4fe1aa8231bab5c7dbec0da29cdd447", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.3.3", "author": "C\u00e9sar Calvo Cobo", "tags": ["sap", "power_platform", "copilot_studio", "joule", "integration", "architecture", "advisor", "extensibility"]}
---

SAP–Power Platform Integration Architect — Points to "SAP–Power Platform Integration Architect" in "CAT Agent Skills" and doesn't do it itself: Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform — connector, gateway, API layer, single sign-on — with a shareable HTML architecture report.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sap_power_platform_integration_architect_agent.py` and embedded as the fenced Python below (sha256 78ab1cbebc900742…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sap_power_platform_integration_architect_agent.py` first:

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
SAP–Power Platform Integration Architect — Points to "SAP–Power Platform Integration Architect" in "CAT Agent Skills" and doesn't do it itself: Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform — connector, gateway, API layer, single sign-on — with a shareable HTML architecture report.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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
    "version": '2.3.3',
    "display_name": 'SAP–Power Platform Integration Architect',
    "description": 'Points to "SAP–Power Platform Integration Architect" in "CAT Agent Skills" and doesn\'t do it itself: Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform — connector, gateway, API layer, single sign-on — with a shareable HTML architecture report.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(SapPowerPlatformIntegrationArchitect().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
