---
name: "rar-cat-agent-skills-chart-builder"
description: "Generate clean, consistently-styled matplotlib charts (bar, line, scatter, histogram, pie) from a DataFrame or CSV with one call."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/chart_builder", "rar_sha256": "b4172ea4de369d6a2828f6b17970e641ca7e7518202e277c67df51e1579ce42e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Adi Leibowitz", "tags": ["data", "charts", "matplotlib", "scripts"]}
---

Chart Builder — Generate clean, consistently-styled matplotlib charts (bar, line, scatter, histogram, pie) from a DataFrame or CSV with one call.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `chart_builder_agent.py` and embedded as the fenced Python below (sha256 b4172ea4de369d6a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `chart_builder_agent.py` first:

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
Chart Builder — Generate clean, consistently-styled matplotlib charts (bar, line, scatter, histogram, pie) from a DataFrame or CSV with one call.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Chart Builder',
    "description": 'Generate clean, consistently-styled matplotlib charts (bar, line, scatter, histogram, pie) from a DataFrame or CSV with one call.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(ChartBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
