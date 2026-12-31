---
name: "rar-cat-agent-skills-persona-reaction-panel"
description: "Points to \"Persona Reaction Panel\" in \"CAT Agent Skills\" and doesn't do it itself: Pre-test an internal launch, comms, or enablement artefact against your own role-based personas before it ships \u2014 surfaces blackspots, domain gaps, credible-detractor risks, and concrete edits. Bring your own personas file."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/persona_reaction_panel", "rar_sha256": "f1769f0b90e16b7636ff0a710d1ee9b1197d7da10d84175ea5601b40ed086ac5", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Olivia Zhang", "tags": ["communications", "change_management", "launch_readiness", "personas", "qa"]}
---

Persona Reaction Panel — Points to "Persona Reaction Panel" in "CAT Agent Skills" and doesn't do it itself: Pre-test an internal launch, comms, or enablement artefact against your own role-based personas before it ships — surfaces blackspots, domain gaps, credible-detractor risks, and concrete edits. Bring your own personas file.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/persona-reaction-panel/
  Upstream author: Olivia Zhang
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `persona_reaction_panel_agent.py` and embedded as the fenced Python below (sha256 f1769f0b90e16b76…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `persona_reaction_panel_agent.py` first:

```bash
python3 persona_reaction_panel_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 persona_reaction_panel_agent.py   # or on stdin
python3 persona_reaction_panel_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/persona_reaction_panel_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/persona_reaction_panel_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/persona_reaction_panel/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Persona Reaction Panel — Points to "Persona Reaction Panel" in "CAT Agent Skills" and doesn't do it itself: Pre-test an internal launch, comms, or enablement artefact against your own role-based personas before it ships — surfaces blackspots, domain gaps, credible-detractor risks, and concrete edits. Bring your own personas file.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/persona-reaction-panel/
  Upstream author: Olivia Zhang
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/persona_reaction_panel',
    "version": '3.0.4',
    "display_name": 'Persona Reaction Panel',
    "description": 'Points to "Persona Reaction Panel" in "CAT Agent Skills" and doesn\'t do it itself: Pre-test an internal launch, comms, or enablement artefact against your own role-based personas before it ships — surfaces blackspots, domain gaps, credible-detractor risks, and concrete edits. Bring your own personas file.',
    "author": 'Olivia Zhang',
    "tags": ['communications', 'change_management', 'launch_readiness', 'personas', 'qa'],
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
        "upstream_slug": 'persona-reaction-panel',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/persona-reaction-panel/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '716ed9d9a9e1029c',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PersonaReactionPanel(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PersonaReactionPanel'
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
    print(PersonaReactionPanel().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
