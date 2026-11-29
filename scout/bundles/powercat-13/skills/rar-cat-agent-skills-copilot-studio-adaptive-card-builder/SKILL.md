---
name: "rar-cat-agent-skills-copilot-studio-adaptive-card-builder"
description: "Build a validated, paste-ready Adaptive Card package for Copilot Studio standard-harness agents, with wiring, mappings, accessibility guidance, sample data, and a text fallback."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_adaptive_card_builder", "rar_sha256": "7868f22c2ff2095fb2db22005a501e6fae66cbe4a38fafd1e3091c4a245555e3", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Marc Pascal Solling", "tags": ["copilot_studio", "adaptive_cards", "maker", "accessibility", "validation", "power_fx"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#copilot-studio-adaptive-card-builder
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_adaptive_card_builder_agent.py` and embedded as the fenced Python below (sha256 7868f22c2ff2095f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_adaptive_card_builder_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#copilot-studio-adaptive-card-builder
  Upstream author: Marc Pascal Solling
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_adaptive_card_builder',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#copilot-studio-adaptive-card-builder',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a3dc471ecba47d58',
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
