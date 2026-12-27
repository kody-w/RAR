---
name: "rar-cat-agent-skills-copilot-studio-adaptive-card-builder"
description: "Build a validated, paste-ready Adaptive Card package for Copilot Studio standard-harness agents, with wiring, mappings, accessibility guidance, sample data, and a text fallback."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_adaptive_card_builder", "rar_sha256": "bf8f45898b4c6b653ec95943b068c96b318fa8f5d40658c41392e1bbb51330e1", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Marc Pascal Solling", "tags": ["copilot_studio", "adaptive_cards", "maker", "accessibility", "validation", "power_fx"]}
---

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
