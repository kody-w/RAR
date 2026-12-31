---
name: "rar-aibast-library-win-loss-analysis"
description: "Points to \"Win Loss Analysis Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automates competitive deal analysis to uncover root causes, improve win rates, and guide strategic sales enablement."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/win_loss_analysis", "rar_sha256": "fa5465535438b110e4038d3c1af6f0bf3497923e80945602cd38467c0b7f016c", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "win_loss", "competitive_intel", "revenue_recovery"]}
---

Win Loss Analysis Agent — Points to "Win Loss Analysis Agent" in "AIBAST Agents Library" and doesn't do it itself: Automates competitive deal analysis to uncover root causes, improve win rates, and guide strategic sales enablement.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `win_loss_analysis_agent.py` and embedded as the fenced Python below (sha256 fa5465535438b110…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `win_loss_analysis_agent.py` first:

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
Win Loss Analysis Agent — Points to "Win Loss Analysis Agent" in "AIBAST Agents Library" and doesn't do it itself: Automates competitive deal analysis to uncover root causes, improve win rates, and guide strategic sales enablement.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Win Loss Analysis Agent',
    "description": 'Points to "Win Loss Analysis Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automates competitive deal analysis to uncover root causes, improve win rates, and guide strategic sales enablement.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(WinLossAnalysis().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
