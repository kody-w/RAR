---
name: "rar-aibast-library-win-probability"
description: "Calculates win probabilities, analyzes contributing factors, tracks trends, and compares deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/win_probability", "rar_sha256": "bbef26689263e085164193917bb0c6c193392716b22a43e7f7c8531cde0087ab", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "win_probability", "deal_progression", "forecasting"]}
---

Win Probability — Calculates win probabilities, analyzes contributing factors, tracks trends, and compares deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `win_probability_agent.py` and embedded as the fenced Python below (sha256 bbef26689263e085…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `win_probability_agent.py` first:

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
Win Probability — Calculates win probabilities, analyzes contributing factors, tracks trends, and compares deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'Win Probability',
    "description": 'Calculates win probabilities, analyzes contributing factors, tracks trends, and compares deals.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(WinProbability().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
