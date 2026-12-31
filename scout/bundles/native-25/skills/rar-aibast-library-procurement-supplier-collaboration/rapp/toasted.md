---
name: "rar-aibast-library-procurement-supplier-collaboration"
description: "Points to \"Procurement and Supplier Collaboration Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/procurement_supplier_collaboration", "rar_sha256": "b7964435d74f2f9b6950a9b421c733ee9cb414a58928a67f35365625a8c81a60", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["procurement", "sourcing", "supplier_collaboration", "bid_evaluation", "three_way_match", "energy", "utilities"]}
---

Procurement and Supplier Collaboration Agent — Points to "Procurement and Supplier Collaboration Agent" in "AIBAST Agents Library" and doesn't do it itself: Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `procurement_supplier_collaboration_agent.py` and embedded as the fenced Python below (sha256 b7964435d74f2f9b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `procurement_supplier_collaboration_agent.py` first:

```bash
python3 procurement_supplier_collaboration_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 procurement_supplier_collaboration_agent.py   # or on stdin
python3 procurement_supplier_collaboration_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/procurement_supplier_collaboration_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/procurement_supplier_collaboration_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/procurement_supplier_collaboration/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Procurement and Supplier Collaboration Agent — Points to "Procurement and Supplier Collaboration Agent" in "AIBAST Agents Library" and doesn't do it itself: Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/procurement_supplier_collaboration',
    "version": '3.0.1',
    "display_name": 'Procurement and Supplier Collaboration Agent',
    "description": 'Points to "Procurement and Supplier Collaboration Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Run a utility\'s source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch…',
    "author": 'AIBAST',
    "tags": ['procurement', 'sourcing', 'supplier_collaboration', 'bid_evaluation', 'three_way_match', 'energy', 'utilities'],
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
        "upstream_slug": 'procurement-supplier-collaboration',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'a20f20c288c88cfc',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py'},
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class ProcurementSupplierCollaboration(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProcurementSupplierCollaboration'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(ProcurementSupplierCollaboration().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
