---
name: "rar-cat-agent-skills-wcag-power-platform"
description: "Makes everything the agent builds or reviews conform to WCAG 2.1 AA \u2014 HTML pages, SPAs, theming, PCF controls, model-driven and canvas apps, and Power Pages."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/wcag_power_platform", "rar_sha256": "c6c2c92475beaef178b06e340275f83b608adf86da9ea48812e8d98bd9773d2d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Mark Christie", "tags": ["accessibility", "wcag", "a11y", "power_platform", "power_apps", "pcf", "power_pages", "web"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/wcag_power_platform`. The original RAPP
agent is preserved byte-for-byte in `wcag_power_platform_agent.py` and in the RCI capsule.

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
