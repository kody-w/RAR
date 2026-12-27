---
name: "rar-cat-agent-skills-wcag-power-platform"
description: "Makes everything the agent builds or reviews conform to WCAG 2.1 AA \u2014 HTML pages, SPAs, theming, PCF controls, model-driven and canvas apps, and Power Pages."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/wcag_power_platform", "rar_sha256": "c6c2c92475beaef178b06e340275f83b608adf86da9ea48812e8d98bd9773d2d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Mark Christie", "tags": ["accessibility", "wcag", "a11y", "power_platform", "power_apps", "pcf", "power_pages", "web"]}
---

WCAG 2.1 for Web Apps & Power Platform — Makes everything the agent builds or reviews conform to WCAG 2.1 AA — HTML pages, SPAs, theming, PCF controls, model-driven and canvas apps, and Power Pages.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wcag-power-platform/
  Upstream author: Mark Christie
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `wcag_power_platform_agent.py` and embedded as the fenced Python below (sha256 c6c2c92475beaef1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `wcag_power_platform_agent.py` first:

```bash
python3 wcag_power_platform_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 wcag_power_platform_agent.py   # or on stdin
python3 wcag_power_platform_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/wcag_power_platform_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/wcag_power_platform_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/wcag_power_platform/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
WCAG 2.1 for Web Apps & Power Platform — Makes everything the agent builds or reviews conform to WCAG 2.1 AA — HTML pages, SPAs, theming, PCF controls, model-driven and canvas apps, and Power Pages.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/wcag-power-platform/
  Upstream author: Mark Christie
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/wcag_power_platform',
    "version": '3.0.3',
    "display_name": 'WCAG 2.1 for Web Apps & Power Platform',
    "description": 'Makes everything the agent builds or reviews conform to WCAG 2.1 AA — HTML pages, SPAs, theming, PCF controls, model-driven and canvas apps, and Power Pages.',
    "author": 'Mark Christie',
    "tags": ['accessibility', 'wcag', 'a11y', 'power_platform', 'power_apps', 'pcf', 'power_pages', 'web'],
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
        "upstream_slug": 'wcag-power-platform',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/wcag-power-platform/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '958e1274b7c575d3',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:accessibility'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class WcagPowerPlatform(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WcagPowerPlatform'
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
    print(WcagPowerPlatform().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
