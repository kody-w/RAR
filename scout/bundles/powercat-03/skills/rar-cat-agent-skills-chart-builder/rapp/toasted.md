---
name: "rar-cat-agent-skills-chart-builder"
description: "Points to \"Chart Builder\" in \"CAT Agent Skills\" and doesn't do it itself: Generate clean, consistently-styled matplotlib charts (bar, line, scatter, histogram, pie) from a DataFrame or CSV with one call."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/chart_builder", "rar_sha256": "36ab3f50a23535d795f94a98e03e5ec69b8942cb572bad3b5bc91b7e1dca4c98", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Adi Leibowitz", "tags": ["data", "charts", "matplotlib", "scripts"]}
---

Chart Builder — Points to "Chart Builder" in "CAT Agent Skills" and doesn't do it itself: Generate clean, consistently-styled matplotlib charts (bar, line, scatter, histogram, pie) from a DataFrame or CSV with one call.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/chart-builder/
  Upstream author: Adi Leibowitz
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `chart_builder_agent.py` and embedded as the fenced Python below (sha256 36ab3f50a23535d7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `chart_builder_agent.py` first:

```bash
python3 chart_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 chart_builder_agent.py   # or on stdin
python3 chart_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/chart_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/chart_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/chart_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Chart Builder — Points to "Chart Builder" in "CAT Agent Skills" and doesn't do it itself: Generate clean, consistently-styled matplotlib charts (bar, line, scatter, histogram, pie) from a DataFrame or CSV with one call.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/chart-builder/
  Upstream author: Adi Leibowitz
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/chart_builder',
    "version": '3.0.4',
    "display_name": 'Chart Builder',
    "description": 'Points to "Chart Builder" in "CAT Agent Skills" and doesn\'t do it itself: Generate clean, consistently-styled matplotlib charts (bar, line, scatter, histogram, pie) from a DataFrame or CSV with one call.',
    "author": 'Adi Leibowitz',
    "tags": ['data', 'charts', 'matplotlib', 'scripts'],
    "category": 'devtools',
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
        "upstream_slug": 'chart-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/chart-builder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd4d5c554821cd152',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.4, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:data'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class ChartBuilder(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ChartBuilder'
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
    print(ChartBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
