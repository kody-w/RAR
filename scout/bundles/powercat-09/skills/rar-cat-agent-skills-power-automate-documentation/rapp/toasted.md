---
name: "rar-cat-agent-skills-power-automate-documentation"
description: "Points to \"Power Automate Documentation\" in \"CAT Agent Skills\" and doesn't do it itself: Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_automate_documentation", "rar_sha256": "bc26367692d4348deda356a303f567c0a4e3c1bbf1787e264f89e05dea19908c", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Mathias Salomonsen", "tags": ["power_automate", "documentation", "audit", "governance"]}
---

Power Automate Documentation — Points to "Power Automate Documentation" in "CAT Agent Skills" and doesn't do it itself: Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-automate-documentation/
  Upstream author: Mathias Salomonsen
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_automate_documentation_agent.py` and embedded as the fenced Python below (sha256 bc26367692d4348d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_automate_documentation_agent.py` first:

```bash
python3 power_automate_documentation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 power_automate_documentation_agent.py   # or on stdin
python3 power_automate_documentation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/power_automate_documentation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/power_automate_documentation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/power_automate_documentation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Power Automate Documentation — Points to "Power Automate Documentation" in "CAT Agent Skills" and doesn't do it itself: Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-automate-documentation/
  Upstream author: Mathias Salomonsen
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/power_automate_documentation',
    "version": '3.0.4',
    "display_name": 'Power Automate Documentation',
    "description": 'Points to "Power Automate Documentation" in "CAT Agent Skills" and doesn\'t do it itself: Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically.',
    "author": 'Mathias Salomonsen',
    "tags": ['power_automate', 'documentation', 'audit', 'governance'],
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
        "upstream_slug": 'power-automate-documentation',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/power-automate-documentation/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '409d6c26962f4e0f',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:audit', 'tag:governance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PowerAutomateDocumentation(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PowerAutomateDocumentation'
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
    print(PowerAutomateDocumentation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
