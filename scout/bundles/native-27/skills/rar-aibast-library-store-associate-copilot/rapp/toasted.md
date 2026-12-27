---
name: "rar-aibast-library-store-associate-copilot"
description: "Provide synthetic product intelligence, customer-assistance drafts, task planning, and aggregate coaching insights for associate review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/store_associate_copilot", "rar_sha256": "4958cc6efeeb9516031422f44fc269c58ab6003386c697c7aac4600037249cfa", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["store_operations", "associate", "copilot", "product_lookup", "retail"]}
---

Retail Store Associate Copilot — Provide synthetic product intelligence, customer-assistance drafts, task planning, and aggregate coaching insights for associate review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/store_associate_copilot_stack/store_associate_copilot_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `store_associate_copilot_agent.py` and embedded as the fenced Python below (sha256 4958cc6efeeb9516…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `store_associate_copilot_agent.py` first:

```bash
python3 store_associate_copilot_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 store_associate_copilot_agent.py   # or on stdin
python3 store_associate_copilot_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/store_associate_copilot_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/store_associate_copilot_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/store_associate_copilot/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Retail Store Associate Copilot — Provide synthetic product intelligence, customer-assistance drafts, task planning, and aggregate coaching insights for associate review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/store_associate_copilot_stack/store_associate_copilot_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/store_associate_copilot',
    "version": '3.0.0',
    "display_name": 'Retail Store Associate Copilot',
    "description": 'Provide synthetic product intelligence, customer-assistance drafts, task planning, and aggregate coaching insights for associate review.',
    "author": 'AIBAST',
    "tags": ['store_operations', 'associate', 'copilot', 'product_lookup', 'retail'],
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
        "upstream_slug": 'store-associate-copilot',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/store_associate_copilot_stack/store_associate_copilot_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '959f34c827bfeda7',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/retail_cpg_stacks/store_associate_copilot_stack/store_associate_copilot_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class StoreAssociateCopilot(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'StoreAssociateCopilot'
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
    print(StoreAssociateCopilot().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
