---
name: "rar-aibast-library-procurement-support"
description: "Identify and optimize savings opportunities across vendors, contracts, and purchasing cycles to reduce costs and increase procurement efficiency."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/procurement_support", "rar_sha256": "c0a15062752261a5e6f6e3ed148ff841c7c4b11e1cf0c384e251836c6c183ca6", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["procurement", "discounts", "contracts", "licenses", "purchase_orders"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/procurement_support`. The original RAPP
agent is preserved byte-for-byte in `procurement_support_agent.py` and in the RCI capsule.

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

Discount Finder Agent — Identify and optimize savings opportunities across vendors, contracts, and purchasing cycles to reduce costs and increase procurement efficiency.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/procurement_support_stack/procurement_support_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `procurement_support_agent.py` and embedded as the fenced Python below (sha256 c0a15062752261a5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `procurement_support_agent.py` first:

```bash
python3 procurement_support_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 procurement_support_agent.py   # or on stdin
python3 procurement_support_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/procurement_support_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/procurement_support_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/procurement_support/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Discount Finder Agent — Identify and optimize savings opportunities across vendors, contracts, and purchasing cycles to reduce costs and increase procurement efficiency.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/procurement_support_stack/procurement_support_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/procurement_support',
    "version": '3.2.0',
    "display_name": 'Discount Finder Agent',
    "description": 'Identify and optimize savings opportunities across vendors, contracts, and purchasing cycles to reduce costs and increase procurement efficiency.',
    "author": 'AIBAST',
    "tags": ['procurement', 'discounts', 'contracts', 'licenses', 'purchase_orders'],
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
        "upstream_slug": 'procurement-support',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/procurement_support_stack/procurement_support_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'eba4a9b8cf72f806',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/general_stacks/procurement_support_stack/procurement_support_agent.py'},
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


class ProcurementSupport(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProcurementSupport'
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
    print(ProcurementSupport().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
