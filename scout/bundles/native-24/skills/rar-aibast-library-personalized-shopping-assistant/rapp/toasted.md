---
name: "rar-aibast-library-personalized-shopping-assistant"
description: "Draft opt-in product, style, availability, and outfit recommendations using synthetic non-sensitive preferences for human review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/personalized_shopping_assistant", "rar_sha256": "506bddac2afdcea0d4f179e33323351b60f6803f94501e92f97515c8411a2e6e", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["shopping", "personalization", "recommendations", "style", "inventory", "b2c"]}
---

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
