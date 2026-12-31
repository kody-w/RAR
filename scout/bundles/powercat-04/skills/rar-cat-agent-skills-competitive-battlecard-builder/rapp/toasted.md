---
name: "rar-cat-agent-skills-competitive-battlecard-builder"
description: "Points to \"Competitive Battlecard Builder\" in \"CAT Agent Skills\" and doesn't do it itself: Build an interactive comparison app, either a sales battlecard advocating for your product against named competitors, or a neutral, unbiased comparison across two or more peer items with no side taken. Filterable by item and category, with live search, a compact scorecard, and copy-to-clipboard talking points. Every claim is tagged verified or unverified so nothing invented ends up in front of a\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/competitive_battlecard_builder", "rar_sha256": "2624fe2d0fcccea1ef50409e45b1665ee2e2a13d7a61c71ec8ca48ee1e429c08", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Michael Heath", "tags": ["sales_enablement", "productivity", "comparison"]}
---

Competitive Battlecard Builder — Points to "Competitive Battlecard Builder" in "CAT Agent Skills" and doesn't do it itself: Build an interactive comparison app, either a sales battlecard advocating for your product against named competitors, or a neutral, unbiased comparison across two or more peer items with no side taken. Filterable by item and category, with live search, a compact scorecard, and copy-to-clipboard talking points. Every claim is tagged verified or unverified so nothing invented ends up in front of a…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `competitive_battlecard_builder_agent.py` and embedded as the fenced Python below (sha256 2624fe2d0fcccea1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `competitive_battlecard_builder_agent.py` first:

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
Competitive Battlecard Builder — Points to "Competitive Battlecard Builder" in "CAT Agent Skills" and doesn't do it itself: Build an interactive comparison app, either a sales battlecard advocating for your product against named competitors, or a neutral, unbiased comparison across two or more peer items with no side taken. Filterable by item and category, with live search, a compact scorecard, and copy-to-clipboard talking points. Every claim is tagged verified or unverified so nothing invented ends up in front of a…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Competitive Battlecard Builder',
    "description": 'Points to "Competitive Battlecard Builder" in "CAT Agent Skills" and doesn\'t do it itself: Build an interactive comparison app, either a sales battlecard advocating for your product against named competitors, or a neutral, unbiased comparison across two or more peer items with no side taken. Filterable by item and category, with live search, a compact scorecard, and copy-to-clipboard talking points. Every claim is tagged verified or unverified so nothing invented ends up in front of a…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CompetitiveBattlecardBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
