---
name: "rar-aibast-library-win-probability"
description: "Calculates win probabilities, analyzes contributing factors, tracks trends, and compares deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/win_probability", "rar_sha256": "bbef26689263e085164193917bb0c6c193392716b22a43e7f7c8531cde0087ab", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "win_probability", "deal_progression", "forecasting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/win_probability`. The original RAPP
agent is preserved byte-for-byte in `win_probability_agent.py` and in the RCI capsule.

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
