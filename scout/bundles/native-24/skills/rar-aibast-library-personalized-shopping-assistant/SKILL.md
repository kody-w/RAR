---
name: "rar-aibast-library-personalized-shopping-assistant"
description: "Draft opt-in product, style, availability, and outfit recommendations using synthetic non-sensitive preferences for human review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/personalized_shopping_assistant", "rar_sha256": "506bddac2afdcea0d4f179e33323351b60f6803f94501e92f97515c8411a2e6e", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["shopping", "personalization", "recommendations", "style", "inventory", "b2c"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/personalized_shopping_assistant`. The original RAPP
agent is preserved byte-for-byte in `personalized_shopping_assistant_agent.py` and in the RCI capsule.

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

Personalized Shopping Agent — Draft opt-in product, style, availability, and outfit recommendations using synthetic non-sensitive preferences for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/personalized_shopping_assistant_stack/personalized_shopping_assistant_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `personalized_shopping_assistant_agent.py` and embedded as the fenced Python below (sha256 506bddac2afdcea0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `personalized_shopping_assistant_agent.py` first:

```bash
python3 personalized_shopping_assistant_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 personalized_shopping_assistant_agent.py   # or on stdin
python3 personalized_shopping_assistant_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/personalized_shopping_assistant_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/personalized_shopping_assistant_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/personalized_shopping_assistant/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Personalized Shopping Agent — Draft opt-in product, style, availability, and outfit recommendations using synthetic non-sensitive preferences for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/personalized_shopping_assistant_stack/personalized_shopping_assistant_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/personalized_shopping_assistant',
    "version": '3.1.0',
    "display_name": 'Personalized Shopping Agent',
    "description": 'Draft opt-in product, style, availability, and outfit recommendations using synthetic non-sensitive preferences for human review.',
    "author": 'AIBAST',
    "tags": ['shopping', 'personalization', 'recommendations', 'style', 'inventory', 'b2c'],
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
        "upstream_slug": 'personalized-shopping-assistant',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2c_sales_stacks/personalized_shopping_assistant_stack/personalized_shopping_assistant_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'e5e0fbf20b3c1a66',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2c_sales_stacks/personalized_shopping_assistant_stack/personalized_shopping_assistant_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PersonalizedShoppingAssistant(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PersonalizedShoppingAssistant'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(PersonalizedShoppingAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
