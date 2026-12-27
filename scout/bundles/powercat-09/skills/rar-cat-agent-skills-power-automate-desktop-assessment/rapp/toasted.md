---
name: "rar-cat-agent-skills-power-automate-desktop-assessment"
description: "Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_automate_desktop_assessment", "rar_sha256": "631123141f87a01b36c47f3018934f3615a8c26d465e5417e82d6aeaaa115d38", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.3", "author": "Ricardo Calejo", "tags": ["power_automate", "desktop_flows", "automation", "assessment", "governance"]}
---

Power Automate Desktop Assessment — Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-automate-desktop-assessment/
  Upstream author: Ricardo Calejo
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_automate_desktop_assessment_agent.py` and embedded as the fenced Python below (sha256 631123141f87a01b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_automate_desktop_assessment_agent.py` first:

```bash
python3 power_automate_desktop_assessment_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 power_automate_desktop_assessment_agent.py   # or on stdin
python3 power_automate_desktop_assessment_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/power_automate_desktop_assessment_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/power_automate_desktop_assessment_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/power_automate_desktop_assessment/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Power Automate Desktop Assessment — Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-automate-desktop-assessment/
  Upstream author: Ricardo Calejo
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/power_automate_desktop_assessment',
    "version": '3.1.3',
    "display_name": 'Power Automate Desktop Assessment',
    "description": 'Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance.',
    "author": 'Ricardo Calejo',
    "tags": ['power_automate', 'desktop_flows', 'automation', 'assessment', 'governance'],
    "category": 'analysis',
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
        "upstream_slug": 'power-automate-desktop-assessment',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/power-automate-desktop-assessment/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2d647f38e23113d0',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance', 'word:assess'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PowerAutomateDesktopAssessment(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PowerAutomateDesktopAssessment'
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
    print(PowerAutomateDesktopAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
