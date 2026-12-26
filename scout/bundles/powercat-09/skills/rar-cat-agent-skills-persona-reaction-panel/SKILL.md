---
name: "rar-cat-agent-skills-persona-reaction-panel"
description: "Pre-test an internal launch, comms, or enablement artefact against your own role-based personas before it ships \u2014 surfaces blackspots, domain gaps, credible-detractor risks, and concrete edits. Bring your own personas file."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/persona_reaction_panel", "rar_sha256": "6b0c994c3fa9f4d9fcefae50e86d80f0ebdd94cbe987eca8262991f0148dab34", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Olivia Zhang", "tags": ["communications", "change_management", "launch_readiness", "personas", "qa"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/persona_reaction_panel`. The original RAPP
agent is preserved byte-for-byte in `persona_reaction_panel_agent.py` and in the RCI capsule.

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
