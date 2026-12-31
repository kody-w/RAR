---
name: "rar-aibast-library-next-best-action"
description: "Points to \"Next Best Action\" in \"AIBAST Agents Library\" and doesn't do it itself: Recommends prioritized actions, sequences tasks, forecasts impact, and optimizes rep assignments."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/next_best_action", "rar_sha256": "6beaba7776c9047d47d76f559c7785b785125d21a6476610a425666418dd8333", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "next_best_action", "deal_progression", "recommendations"]}
---

Next Best Action — Points to "Next Best Action" in "AIBAST Agents Library" and doesn't do it itself: Recommends prioritized actions, sequences tasks, forecasts impact, and optimizes rep assignments.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/next_best_action_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `next_best_action_agent.py` and embedded as the fenced Python below (sha256 6beaba7776c9047d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `next_best_action_agent.py` first:

```bash
python3 next_best_action_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 next_best_action_agent.py   # or on stdin
python3 next_best_action_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/next_best_action_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/next_best_action_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/next_best_action/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Next Best Action — Points to "Next Best Action" in "AIBAST Agents Library" and doesn't do it itself: Recommends prioritized actions, sequences tasks, forecasts impact, and optimizes rep assignments.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/next_best_action_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/next_best_action',
    "version": '3.0.1',
    "display_name": 'Next Best Action',
    "description": 'Points to "Next Best Action" in "AIBAST Agents Library" and doesn\'t do it itself: Recommends prioritized actions, sequences tasks, forecasts impact, and optimizes rep assignments.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'next_best_action', 'deal_progression', 'recommendations'],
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
        "upstream_slug": 'next-best-action',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/next_best_action_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '385e665601e977f8',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/next_best_action_agent.py'},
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


class NextBestAction(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'NextBestAction'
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
    print(NextBestAction().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
