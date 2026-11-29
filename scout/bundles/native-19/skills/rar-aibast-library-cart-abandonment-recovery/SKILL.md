---
name: "rar-aibast-library-cart-abandonment-recovery"
description: "Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/cart_abandonment_recovery", "rar_sha256": "b6b8ae620918b76b579ba7163f501c3f1eacefaa6c1cca925953623674f31b0d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["cart_abandonment", "recovery", "ecommerce", "conversion", "email", "b2c"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/cart_abandonment_recovery`. The original RAPP
agent is preserved byte-for-byte in `cart_abandonment_recovery_agent.py` and in the RCI capsule.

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

Cart Abandonment Recovery Agent — Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/cart_abandonment_recovery_stack/cart_abandonment_recovery_agent.py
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
      "type": "string"
    },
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cart_abandonment_recovery_agent.py` and embedded as the fenced Python below (sha256 b6b8ae620918b76b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cart_abandonment_recovery_agent.py` first:

```bash
python3 cart_abandonment_recovery_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 cart_abandonment_recovery_agent.py   # or on stdin
python3 cart_abandonment_recovery_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/cart_abandonment_recovery_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/cart_abandonment_recovery_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/cart_abandonment_recovery/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Cart Abandonment Recovery Agent — Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/cart_abandonment_recovery_stack/cart_abandonment_recovery_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/cart_abandonment_recovery',
    "version": '3.0.0',
    "display_name": 'Cart Abandonment Recovery Agent',
    "description": 'Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review.',
    "author": 'AIBAST',
    "tags": ['cart_abandonment', 'recovery', 'ecommerce', 'conversion', 'email', 'b2c'],
    "category": 'productivity',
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
        "upstream_slug": 'cart-abandonment-recovery',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/cart_abandonment_recovery_stack/cart_abandonment_recovery_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'c4662330114492ed',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2c_sales_stacks/cart_abandonment_recovery_stack/cart_abandonment_recovery_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:email', 'word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class CartAbandonmentRecovery(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CartAbandonmentRecovery'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(CartAbandonmentRecovery().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
