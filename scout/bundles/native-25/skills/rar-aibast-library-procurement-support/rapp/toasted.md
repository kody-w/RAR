---
name: "rar-aibast-library-procurement-support"
description: "Points to \"Discount Finder Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Identify and optimize savings opportunities across vendors, contracts, and purchasing cycles to reduce costs and increase procurement efficiency."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/procurement_support", "rar_sha256": "470a520725aec516d7e97bfdf18e1740f775c6e846d1fbe6808d0cfd308cbc63", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.1", "author": "AIBAST", "tags": ["procurement", "discounts", "contracts", "licenses", "purchase_orders"]}
---

Discount Finder Agent — Points to "Discount Finder Agent" in "AIBAST Agents Library" and doesn't do it itself: Identify and optimize savings opportunities across vendors, contracts, and purchasing cycles to reduce costs and increase procurement efficiency.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/procurement_support_stack/procurement_support_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `procurement_support_agent.py` and embedded as the fenced Python below (sha256 470a520725aec516…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `procurement_support_agent.py` first:

```bash
python3 procurement_support_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 procurement_support_agent.py   # or on stdin
python3 procurement_support_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/procurement_support_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/procurement_support_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/procurement_support/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Discount Finder Agent — Points to "Discount Finder Agent" in "AIBAST Agents Library" and doesn't do it itself: Identify and optimize savings opportunities across vendors, contracts, and purchasing cycles to reduce costs and increase procurement efficiency.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/procurement_support_stack/procurement_support_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/procurement_support',
    "version": '3.2.1',
    "display_name": 'Discount Finder Agent',
    "description": 'Points to "Discount Finder Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Identify and optimize savings opportunities across vendors, contracts, and purchasing cycles to reduce costs and increase procurement efficiency.',
    "author": 'AIBAST',
    "tags": ['procurement', 'discounts', 'contracts', 'licenses', 'purchase_orders'],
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
        "upstream_slug": 'procurement-support',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/procurement_support_stack/procurement_support_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'eba4a9b8cf72f806',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/general_stacks/procurement_support_stack/procurement_support_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class ProcurementSupport(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProcurementSupport'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(ProcurementSupport().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
