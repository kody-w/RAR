---
name: "rar-aibast-library-win-probability"
description: "Points to \"Win Probability\" in \"AIBAST Agents Library\" and doesn't do it itself: Calculates win probabilities, analyzes contributing factors, tracks trends, and compares deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/win_probability", "rar_sha256": "2e620d6a4c60e3de0b1193aa563ee1b47a95898c482b728a5379ac167199ed72", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "win_probability", "deal_progression", "forecasting"]}
---

Win Probability — Points to "Win Probability" in "AIBAST Agents Library" and doesn't do it itself: Calculates win probabilities, analyzes contributing factors, tracks trends, and compares deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/win_probability_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `win_probability_agent.py` and embedded as the fenced Python below (sha256 2e620d6a4c60e3de…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `win_probability_agent.py` first:

```bash
python3 win_probability_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 win_probability_agent.py   # or on stdin
python3 win_probability_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/win_probability_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/win_probability_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/win_probability/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Win Probability — Points to "Win Probability" in "AIBAST Agents Library" and doesn't do it itself: Calculates win probabilities, analyzes contributing factors, tracks trends, and compares deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/win_probability_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/win_probability',
    "version": '3.0.1',
    "display_name": 'Win Probability',
    "description": 'Points to "Win Probability" in "AIBAST Agents Library" and doesn\'t do it itself: Calculates win probabilities, analyzes contributing factors, tracks trends, and compares deals.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'win_probability', 'deal_progression', 'forecasting'],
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
        "upstream_slug": 'win-probability',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/win_probability_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'a07046e937d658df',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/win_probability_agent.py'},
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


class WinProbability(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WinProbability'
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
    print(WinProbability().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
