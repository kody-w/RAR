---
name: "rar-cat-agent-skills-competitive-battlecard-builder"
description: "Build an interactive comparison app, either a sales battlecard advocating for your product against named competitors, or a neutral, unbiased comparison across two or more peer items with no side taken. Filterable by item and category, with live search, a compact scorecard, and copy-to-clipboard talking points. Every claim is tagged verified or unverified so nothing invented ends up in front of a\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/competitive_battlecard_builder", "rar_sha256": "80dd6bf4f9226e1a2bac8a30a1377e8d2d76b3bb913ac92132f7bb9ff458c5b9", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Michael Heath", "tags": ["sales_enablement", "productivity", "comparison"]}
---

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
