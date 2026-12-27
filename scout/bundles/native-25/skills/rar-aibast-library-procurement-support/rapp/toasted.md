---
name: "rar-aibast-library-procurement-support"
description: "Identify and optimize savings opportunities across vendors, contracts, and purchasing cycles to reduce costs and increase procurement efficiency."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/procurement_support", "rar_sha256": "c0a15062752261a5e6f6e3ed148ff841c7c4b11e1cf0c384e251836c6c183ca6", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["procurement", "discounts", "contracts", "licenses", "purchase_orders"]}
---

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
