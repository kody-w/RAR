---
name: "rar-cat-agent-skills-power-automate-desktop-assessment"
description: "Points to \"Power Automate Desktop Assessment\" in \"CAT Agent Skills\" and doesn't do it itself: Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_automate_desktop_assessment", "rar_sha256": "ef47f31a238315b380c5fdbbd380ff157e6be96fde9bda80b212d390d6ccc350", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.4", "author": "Ricardo Calejo", "tags": ["power_automate", "desktop_flows", "automation", "assessment", "governance"]}
---

Power Automate Desktop Assessment — Points to "Power Automate Desktop Assessment" in "CAT Agent Skills" and doesn't do it itself: Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_automate_desktop_assessment_agent.py` and embedded as the fenced Python below (sha256 ef47f31a238315b3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_automate_desktop_assessment_agent.py` first:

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
Power Automate Desktop Assessment — Points to "Power Automate Desktop Assessment" in "CAT Agent Skills" and doesn't do it itself: Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.1.4',
    "display_name": 'Power Automate Desktop Assessment',
    "description": 'Points to "Power Automate Desktop Assessment" in "CAT Agent Skills" and doesn\'t do it itself: Assess Power Automate Desktop and hybrid automation projects with evidence-based findings and prioritized remediation guidance.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(PowerAutomateDesktopAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
