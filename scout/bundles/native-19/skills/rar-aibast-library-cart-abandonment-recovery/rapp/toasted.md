---
name: "rar-aibast-library-cart-abandonment-recovery"
description: "Points to \"Cart Abandonment Recovery Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/cart_abandonment_recovery", "rar_sha256": "c3bbc1adcd3b8a45de2ff85abcf221e924607e8d32da96a21d8a4c0cba7e375b", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["cart_abandonment", "recovery", "ecommerce", "conversion", "email", "b2c"]}
---

Cart Abandonment Recovery Agent — Points to "Cart Abandonment Recovery Agent" in "AIBAST Agents Library" and doesn't do it itself: Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `cart_abandonment_recovery_agent.py` and embedded as the fenced Python below (sha256 c3bbc1adcd3b8a45…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `cart_abandonment_recovery_agent.py` first:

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
Cart Abandonment Recovery Agent — Points to "Cart Abandonment Recovery Agent" in "AIBAST Agents Library" and doesn't do it itself: Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Cart Abandonment Recovery Agent',
    "description": 'Points to "Cart Abandonment Recovery Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Draft privacy-safe abandoned-cart analysis, recovery concepts, incentive scenarios, and aggregate conversion reporting for human review.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CartAbandonmentRecovery().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
