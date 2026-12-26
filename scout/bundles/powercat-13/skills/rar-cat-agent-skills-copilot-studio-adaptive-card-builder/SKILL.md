---
name: "rar-cat-agent-skills-copilot-studio-adaptive-card-builder"
description: "Build a validated, paste-ready Adaptive Card package for Copilot Studio standard-harness agents, with wiring, mappings, accessibility guidance, sample data, and a text fallback."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_adaptive_card_builder", "rar_sha256": "bf8f45898b4c6b653ec95943b068c96b318fa8f5d40658c41392e1bbb51330e1", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Marc Pascal Solling", "tags": ["copilot_studio", "adaptive_cards", "maker", "accessibility", "validation", "power_fx"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_studio_adaptive_card_builder`. The original RAPP
agent is preserved byte-for-byte in `copilot_studio_adaptive_card_builder_agent.py` and in the RCI capsule.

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

Copilot Studio Adaptive Card Builder — Build a validated, paste-ready Adaptive Card package for Copilot Studio standard-harness agents, with wiring, mappings, accessibility guidance, sample data, and a text fallback.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-adaptive-card-builder/
  Upstream author: Marc Pascal Solling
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_adaptive_card_builder_agent.py` and embedded as the fenced Python below (sha256 bf8f45898b4c6b65…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_adaptive_card_builder_agent.py` first:

```bash
python3 copilot_studio_adaptive_card_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_adaptive_card_builder_agent.py   # or on stdin
python3 copilot_studio_adaptive_card_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_studio_adaptive_card_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_adaptive_card_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_studio_adaptive_card_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio Adaptive Card Builder — Build a validated, paste-ready Adaptive Card package for Copilot Studio standard-harness agents, with wiring, mappings, accessibility guidance, sample data, and a text fallback.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-adaptive-card-builder/
  Upstream author: Marc Pascal Solling
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_adaptive_card_builder',
    "version": '3.0.1',
    "display_name": 'Copilot Studio Adaptive Card Builder',
    "description": 'Build a validated, paste-ready Adaptive Card package for Copilot Studio standard-harness agents, with wiring, mappings, accessibility guidance, sample data, and a text fallback.',
    "author": 'Marc Pascal Solling',
    "tags": ['copilot_studio', 'adaptive_cards', 'maker', 'accessibility', 'validation', 'power_fx'],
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
        "upstream_slug": 'copilot-studio-adaptive-card-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-adaptive-card-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '915ad8f8c0430f34',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:accessibility', 'tag:validation'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CopilotStudioAdaptiveCardBuilder(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioAdaptiveCardBuilder'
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
    print(CopilotStudioAdaptiveCardBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
