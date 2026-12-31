---
name: "rar-cat-agent-skills-monte-carlo-analysis"
description: "Points to \"Monte Carlo Analysis\" in \"CAT Agent Skills\" and doesn't do it itself: Run Monte Carlo simulations from natural-language risk inputs \u2014 triangular, normal, uniform, or log-normal \u2014 and return percentiles, a histogram PNG, optional interactive HTML, and a downloadable results spreadsheet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/monte_carlo_analysis", "rar_sha256": "64ae60d1ffd479c08a1e4601b8b5c7c7016500650abb8b10a59fdca6ceffac99", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Nazish Qasim", "tags": ["monte_carlo", "risk_assessment", "python", "simulation", "matplotlib", "charts", "csv", "analysis"]}
---

Monte Carlo Analysis — Points to "Monte Carlo Analysis" in "CAT Agent Skills" and doesn't do it itself: Run Monte Carlo simulations from natural-language risk inputs — triangular, normal, uniform, or log-normal — and return percentiles, a histogram PNG, optional interactive HTML, and a downloadable results spreadsheet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/monte-carlo-analysis/
  Upstream author: Nazish Qasim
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `monte_carlo_analysis_agent.py` and embedded as the fenced Python below (sha256 64ae60d1ffd479c0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `monte_carlo_analysis_agent.py` first:

```bash
python3 monte_carlo_analysis_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 monte_carlo_analysis_agent.py   # or on stdin
python3 monte_carlo_analysis_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/monte_carlo_analysis_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/monte_carlo_analysis_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/monte_carlo_analysis/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Monte Carlo Analysis — Points to "Monte Carlo Analysis" in "CAT Agent Skills" and doesn't do it itself: Run Monte Carlo simulations from natural-language risk inputs — triangular, normal, uniform, or log-normal — and return percentiles, a histogram PNG, optional interactive HTML, and a downloadable results spreadsheet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/monte-carlo-analysis/
  Upstream author: Nazish Qasim
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/monte_carlo_analysis',
    "version": '3.0.4',
    "display_name": 'Monte Carlo Analysis',
    "description": 'Points to "Monte Carlo Analysis" in "CAT Agent Skills" and doesn\'t do it itself: Run Monte Carlo simulations from natural-language risk inputs — triangular, normal, uniform, or log-normal — and return percentiles, a histogram PNG, optional interactive HTML, and a downloadable results spreadsheet.',
    "author": 'Nazish Qasim',
    "tags": ['monte_carlo', 'risk_assessment', 'python', 'simulation', 'matplotlib', 'charts', 'csv', 'analysis'],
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
        "upstream_slug": 'monte-carlo-analysis',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/monte-carlo-analysis/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '341ac1162f604a17',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 1.0, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:analysis'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class MonteCarloAnalysis(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MonteCarloAnalysis'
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
    print(MonteCarloAnalysis().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
