---
name: "rar-cat-agent-skills-competitive-battlecard-builder"
description: "Build an interactive comparison app, either a sales battlecard advocating for your product against named competitors, or a neutral, unbiased comparison across two or more peer items with no side taken. Filterable by item and category, with live search, a compact scorecard, and copy-to-clipboard talking points. Every claim is tagged verified or unverified so nothing invented ends up in front of a\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/competitive_battlecard_builder", "rar_sha256": "80dd6bf4f9226e1a2bac8a30a1377e8d2d76b3bb913ac92132f7bb9ff458c5b9", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Michael Heath", "tags": ["sales_enablement", "productivity", "comparison"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/competitive_battlecard_builder`. The original RAPP
agent is preserved byte-for-byte in `competitive_battlecard_builder_agent.py` and in the RCI capsule.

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

Competitive Battlecard Builder — Build an interactive comparison app, either a sales battlecard advocating for your product against named competitors, or a neutral, unbiased comparison across two or more peer items with no side taken. Filterable by item and category, with live search, a compact scorecard, and copy-to-clipboard talking points. Every claim is tagged verified or unverified so nothing invented ends up in front of a…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/competitive-battlecard-builder/
  Upstream author: Michael Heath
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
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `competitive_battlecard_builder_agent.py` and embedded as the fenced Python below (sha256 80dd6bf4f9226e1a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `competitive_battlecard_builder_agent.py` first:

```bash
python3 competitive_battlecard_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 competitive_battlecard_builder_agent.py   # or on stdin
python3 competitive_battlecard_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/competitive_battlecard_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/competitive_battlecard_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/competitive_battlecard_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Competitive Battlecard Builder — Build an interactive comparison app, either a sales battlecard advocating for your product against named competitors, or a neutral, unbiased comparison across two or more peer items with no side taken. Filterable by item and category, with live search, a compact scorecard, and copy-to-clipboard talking points. Every claim is tagged verified or unverified so nothing invented ends up in front of a…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/competitive-battlecard-builder/
  Upstream author: Michael Heath
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/competitive_battlecard_builder',
    "version": '3.0.3',
    "display_name": 'Competitive Battlecard Builder',
    "description": 'Build an interactive comparison app, either a sales battlecard advocating for your product against named competitors, or a neutral, unbiased comparison across two or more peer items with no side taken. Filterable by item and category, with live search, a compact scorecard, and copy-to-clipboard talking points. Every claim is tagged verified or unverified so nothing invented ends up in front of a…',
    "author": 'Michael Heath',
    "tags": ['sales_enablement', 'productivity', 'comparison'],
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
        "upstream_slug": 'competitive-battlecard-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/competitive-battlecard-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '341b726bd6b3bda5',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.667, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:comparison'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class CompetitiveBattlecardBuilder(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CompetitiveBattlecardBuilder'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(CompetitiveBattlecardBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
