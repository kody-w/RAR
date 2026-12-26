---
name: "rar-cat-agent-skills-chart-builder"
description: "Generate clean, consistently-styled matplotlib charts (bar, line, scatter, histogram, pie) from a DataFrame or CSV with one call."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/chart_builder", "rar_sha256": "b4172ea4de369d6a2828f6b17970e641ca7e7518202e277c67df51e1579ce42e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Adi Leibowitz", "tags": ["data", "charts", "matplotlib", "scripts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/chart_builder`. The original RAPP
agent is preserved byte-for-byte in `chart_builder_agent.py` and in the RCI capsule.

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
