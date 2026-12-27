---
name: "rar-aibast-library-cart-abandonment-recovery"
description: "Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/cart_abandonment_recovery", "rar_sha256": "b6b8ae620918b76b579ba7163f501c3f1eacefaa6c1cca925953623674f31b0d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["cart_abandonment", "recovery", "ecommerce", "conversion", "email", "b2c"]}
---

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
