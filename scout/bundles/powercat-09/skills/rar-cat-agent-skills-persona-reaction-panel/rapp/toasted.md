---
name: "rar-cat-agent-skills-persona-reaction-panel"
description: "Pre-test an internal launch, comms, or enablement artefact against your own role-based personas before it ships \u2014 surfaces blackspots, domain gaps, credible-detractor risks, and concrete edits. Bring your own personas file."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/persona_reaction_panel", "rar_sha256": "6b0c994c3fa9f4d9fcefae50e86d80f0ebdd94cbe987eca8262991f0148dab34", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Olivia Zhang", "tags": ["communications", "change_management", "launch_readiness", "personas", "qa"]}
---

Persona Reaction Panel — Pre-test an internal launch, comms, or enablement artefact against your own role-based personas before it ships — surfaces blackspots, domain gaps, credible-detractor risks, and concrete edits. Bring your own personas file.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `persona_reaction_panel_agent.py` and embedded as the fenced Python below (sha256 6b0c994c3fa9f4d9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `persona_reaction_panel_agent.py` first:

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
Persona Reaction Panel — Pre-test an internal launch, comms, or enablement artefact against your own role-based personas before it ships — surfaces blackspots, domain gaps, credible-detractor risks, and concrete edits. Bring your own personas file.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Persona Reaction Panel',
    "description": 'Pre-test an internal launch, comms, or enablement artefact against your own role-based personas before it ships — surfaces blackspots, domain gaps, credible-detractor risks, and concrete edits. Bring your own personas file.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(PersonaReactionPanel().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
