---
name: "rar-aibast-library-win-loss-analysis"
description: "Automates competitive deal analysis to uncover root causes, improve win rates, and guide strategic sales enablement."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/win_loss_analysis", "rar_sha256": "f17a235923544aeac87587da854652e9a3cbdc3004079e12f2b3809db530e65a", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "win_loss", "competitive_intel", "revenue_recovery"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/win_loss_analysis`. The original RAPP
agent is preserved byte-for-byte in `win_loss_analysis_agent.py` and in the RCI capsule.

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
