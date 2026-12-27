---
name: "rar-cat-agent-skills-monte-carlo-analysis"
description: "Run Monte Carlo simulations from natural-language risk inputs \u2014 triangular, normal, uniform, or log-normal \u2014 and return percentiles, a histogram PNG, optional interactive HTML, and a downloadable results spreadsheet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/monte_carlo_analysis", "rar_sha256": "47920a483e731d52add0a22303d86a98c3f717d31791edc54e99beb1375a80f9", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Nazish Qasim", "tags": ["monte_carlo", "risk_assessment", "python", "simulation", "matplotlib", "charts", "csv", "analysis"]}
---

Monte Carlo Analysis — Run Monte Carlo simulations from natural-language risk inputs — triangular, normal, uniform, or log-normal — and return percentiles, a histogram PNG, optional interactive HTML, and a downloadable results spreadsheet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `monte_carlo_analysis_agent.py` and embedded as the fenced Python below (sha256 47920a483e731d52…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `monte_carlo_analysis_agent.py` first:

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
Monte Carlo Analysis — Run Monte Carlo simulations from natural-language risk inputs — triangular, normal, uniform, or log-normal — and return percentiles, a histogram PNG, optional interactive HTML, and a downloadable results spreadsheet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Monte Carlo Analysis',
    "description": 'Run Monte Carlo simulations from natural-language risk inputs — triangular, normal, uniform, or log-normal — and return percentiles, a histogram PNG, optional interactive HTML, and a downloadable results spreadsheet.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(MonteCarloAnalysis().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
