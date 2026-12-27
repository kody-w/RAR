---
name: "rar-aibast-library-win-loss-analysis"
description: "Automates competitive deal analysis to uncover root causes, improve win rates, and guide strategic sales enablement."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/win_loss_analysis", "rar_sha256": "f17a235923544aeac87587da854652e9a3cbdc3004079e12f2b3809db530e65a", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "win_loss", "competitive_intel", "revenue_recovery"]}
---

Win Loss Analysis Agent — Automates competitive deal analysis to uncover root causes, improve win rates, and guide strategic sales enablement.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/win_loss_analysis_stack/win_loss_analysis_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `win_loss_analysis_agent.py` and embedded as the fenced Python below (sha256 f17a235923544aea…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `win_loss_analysis_agent.py` first:

```bash
python3 win_loss_analysis_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 win_loss_analysis_agent.py   # or on stdin
python3 win_loss_analysis_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/win_loss_analysis_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/win_loss_analysis_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/win_loss_analysis/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Win Loss Analysis Agent — Automates competitive deal analysis to uncover root causes, improve win rates, and guide strategic sales enablement.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/win_loss_analysis_stack/win_loss_analysis_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/win_loss_analysis',
    "version": '3.0.0',
    "display_name": 'Win Loss Analysis Agent',
    "description": 'Automates competitive deal analysis to uncover root causes, improve win rates, and guide strategic sales enablement.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'win_loss', 'competitive_intel', 'revenue_recovery'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'win-loss-analysis',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/win_loss_analysis_stack/win_loss_analysis_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'e59dd8c6141b145b',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/win_loss_analysis_stack/win_loss_analysis_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class WinLossAnalysis(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WinLossAnalysis'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(WinLossAnalysis().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
