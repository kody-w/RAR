---
name: "rar-cat-agent-skills-monte-carlo-analysis"
description: "Run Monte Carlo simulations from natural-language risk inputs \u2014 triangular, normal, uniform, or log-normal \u2014 and return percentiles, a histogram PNG, optional interactive HTML, and a downloadable results spreadsheet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/monte_carlo_analysis", "rar_sha256": "47920a483e731d52add0a22303d86a98c3f717d31791edc54e99beb1375a80f9", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Nazish Qasim", "tags": ["monte_carlo", "risk_assessment", "python", "simulation", "matplotlib", "charts", "csv", "analysis"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/monte_carlo_analysis`. The original RAPP
agent is preserved byte-for-byte in `monte_carlo_analysis_agent.py` and in the RCI capsule.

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
