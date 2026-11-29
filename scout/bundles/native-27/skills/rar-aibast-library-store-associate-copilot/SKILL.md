---
name: "rar-aibast-library-store-associate-copilot"
description: "Provide synthetic product intelligence, customer-assistance drafts, task planning, and aggregate coaching insights for associate review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/store_associate_copilot", "rar_sha256": "4958cc6efeeb9516031422f44fc269c58ab6003386c697c7aac4600037249cfa", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["store_operations", "associate", "copilot", "product_lookup", "retail"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/store_associate_copilot`. The original RAPP
agent is preserved byte-for-byte in `store_associate_copilot_agent.py` and in the RCI capsule.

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
