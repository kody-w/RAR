---
name: "rar-aibast-library-store-associate-copilot"
description: "Points to \"Retail Store Associate Copilot\" in \"AIBAST Agents Library\" and doesn't do it itself: Provide synthetic product intelligence, customer-assistance drafts, task planning, and aggregate coaching insights for associate review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/store_associate_copilot", "rar_sha256": "2945185f8631630b546328ec06514e361f552bea243c965bfc493b476e19b370", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["store_operations", "associate", "copilot", "product_lookup", "retail"]}
---

Retail Store Associate Copilot — Points to "Retail Store Associate Copilot" in "AIBAST Agents Library" and doesn't do it itself: Provide synthetic product intelligence, customer-assistance drafts, task planning, and aggregate coaching insights for associate review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `store_associate_copilot_agent.py` and embedded as the fenced Python below (sha256 2945185f8631630b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `store_associate_copilot_agent.py` first:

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
Retail Store Associate Copilot — Points to "Retail Store Associate Copilot" in "AIBAST Agents Library" and doesn't do it itself: Provide synthetic product intelligence, customer-assistance drafts, task planning, and aggregate coaching insights for associate review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Retail Store Associate Copilot',
    "description": 'Points to "Retail Store Associate Copilot" in "AIBAST Agents Library" and doesn\'t do it itself: Provide synthetic product intelligence, customer-assistance drafts, task planning, and aggregate coaching insights for associate review.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(StoreAssociateCopilot().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
