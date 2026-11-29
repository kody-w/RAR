---
name: "rar-aibast-library-competitive-intelligence"
description: "Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/competitive_intelligence", "rar_sha256": "a6848a4151ab3d83233cc0141189729dff2c2f0822386c17ce70d18e0dacb0ab", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "competitive_intelligence", "battlecards", "win_loss"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/competitive_intelligence`. The original RAPP
agent is preserved byte-for-byte in `competitive_intelligence_agent.py` and in the RCI capsule.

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

Competitive Intelligence — Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `competitive_intelligence_agent.py` and embedded as the fenced Python below (sha256 a6848a4151ab3d83…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `competitive_intelligence_agent.py` first:

```bash
python3 competitive_intelligence_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 competitive_intelligence_agent.py   # or on stdin
python3 competitive_intelligence_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/competitive_intelligence_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/competitive_intelligence_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/competitive_intelligence/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Competitive Intelligence — Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/competitive_intelligence',
    "version": '3.0.0',
    "display_name": 'Competitive Intelligence',
    "description": 'Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'competitive_intelligence', 'battlecards', 'win_loss'],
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
        "upstream_slug": 'competitive-intelligence',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'c025b5a91d3496f6',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py'},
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


class CompetitiveIntelligence(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CompetitiveIntelligence'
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
    print(CompetitiveIntelligence().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
