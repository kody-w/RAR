---
name: "rar-aibast-library-action-prioritization"
description: "Points to \"Action Prioritization\" in \"AIBAST Agents Library\" and doesn't do it itself: Prioritizes sales actions, generates daily plans, and optimizes resource allocation across deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/action_prioritization", "rar_sha256": "260a9f59fbac0bef56f706616764a5e07c3d1e7a2465e7c7346a71e03119fea8", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "action_prioritization", "planning", "resource_allocation"]}
---

Action Prioritization — Points to "Action Prioritization" in "AIBAST Agents Library" and doesn't do it itself: Prioritizes sales actions, generates daily plans, and optimizes resource allocation across deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/action_prioritization_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `action_prioritization_agent.py` and embedded as the fenced Python below (sha256 260a9f59fbac0bef…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `action_prioritization_agent.py` first:

```bash
python3 action_prioritization_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 action_prioritization_agent.py   # or on stdin
python3 action_prioritization_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/action_prioritization_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/action_prioritization_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/action_prioritization/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Action Prioritization — Points to "Action Prioritization" in "AIBAST Agents Library" and doesn't do it itself: Prioritizes sales actions, generates daily plans, and optimizes resource allocation across deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/action_prioritization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/action_prioritization',
    "version": '3.0.1',
    "display_name": 'Action Prioritization',
    "description": 'Points to "Action Prioritization" in "AIBAST Agents Library" and doesn\'t do it itself: Prioritizes sales actions, generates daily plans, and optimizes resource allocation across deals.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'action_prioritization', 'planning', 'resource_allocation'],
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
        "upstream_slug": 'action-prioritization',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/action_prioritization_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '4dee64838a36f83d',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/action_prioritization_agent.py'},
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:planning'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class ActionPrioritization(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ActionPrioritization'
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
    print(ActionPrioritization().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
