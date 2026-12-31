---
name: "rar-aibast-library-inventory-visibility"
description: "Points to \"Inventory Visibility Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Provide synthetic cross-channel inventory visibility and draft replenishment, transfer, and allocation recommendations for authorized review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/inventory_visibility", "rar_sha256": "7a0c573da4205e615415ff7c6e94a41610454e15302cc414f612e33494009977", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["inventory", "stock_management", "replenishment", "omni_channel", "retail"]}
---

Inventory Visibility Agent — Points to "Inventory Visibility Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide synthetic cross-channel inventory visibility and draft replenishment, transfer, and allocation recommendations for authorized review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/inventory_visibility_stack/inventory_visibility_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `inventory_visibility_agent.py` and embedded as the fenced Python below (sha256 7a0c573da4205e61…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `inventory_visibility_agent.py` first:

```bash
python3 inventory_visibility_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 inventory_visibility_agent.py   # or on stdin
python3 inventory_visibility_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/inventory_visibility_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/inventory_visibility_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/inventory_visibility/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Inventory Visibility Agent — Points to "Inventory Visibility Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide synthetic cross-channel inventory visibility and draft replenishment, transfer, and allocation recommendations for authorized review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/inventory_visibility_stack/inventory_visibility_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/inventory_visibility',
    "version": '3.1.1',
    "display_name": 'Inventory Visibility Agent',
    "description": 'Points to "Inventory Visibility Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Provide synthetic cross-channel inventory visibility and draft replenishment, transfer, and allocation recommendations for authorized review.',
    "author": 'AIBAST',
    "tags": ['inventory', 'stock_management', 'replenishment', 'omni_channel', 'retail'],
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
        "upstream_slug": 'inventory-visibility',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/inventory_visibility_stack/inventory_visibility_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '616a76607854d248',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/retail_cpg_stacks/inventory_visibility_stack/inventory_visibility_agent.py'},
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


class InventoryVisibility(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'InventoryVisibility'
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
    print(InventoryVisibility().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
