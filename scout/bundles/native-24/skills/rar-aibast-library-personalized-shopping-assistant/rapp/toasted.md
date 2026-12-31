---
name: "rar-aibast-library-personalized-shopping-assistant"
description: "Points to \"Personalized Shopping Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Draft opt-in product, style, availability, and outfit recommendations using synthetic non-sensitive preferences for human review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/personalized_shopping_assistant", "rar_sha256": "688e9f08bb2f9c9a9b43cadad303c9f365591e1f9d6aca75ab081613e56a8bb8", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["shopping", "personalization", "recommendations", "style", "inventory", "b2c"]}
---

Personalized Shopping Agent — Points to "Personalized Shopping Agent" in "AIBAST Agents Library" and doesn't do it itself: Draft opt-in product, style, availability, and outfit recommendations using synthetic non-sensitive preferences for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `personalized_shopping_assistant_agent.py` and embedded as the fenced Python below (sha256 688e9f08bb2f9c9a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `personalized_shopping_assistant_agent.py` first:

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
Personalized Shopping Agent — Points to "Personalized Shopping Agent" in "AIBAST Agents Library" and doesn't do it itself: Draft opt-in product, style, availability, and outfit recommendations using synthetic non-sensitive preferences for human review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Personalized Shopping Agent',
    "description": 'Points to "Personalized Shopping Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Draft opt-in product, style, availability, and outfit recommendations using synthetic non-sensitive preferences for human review.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(PersonalizedShoppingAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
