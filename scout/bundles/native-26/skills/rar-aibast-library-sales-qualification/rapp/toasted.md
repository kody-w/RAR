---
name: "rar-aibast-library-sales-qualification"
description: "Points to \"Sales Qualification Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/sales_qualification", "rar_sha256": "69a70b4dd47773a6b155d410b9a5aed0909824d14689e2200b86c98f0d8f404a", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "lead_qualification", "bant", "icp_scoring", "lead_routing"]}
---

Sales Qualification Agent — Points to "Sales Qualification Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/sales_qualification_stack/sales_qualification_agent.py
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
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it \u2014 schedule, event or manual.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sales_qualification_agent.py` and embedded as the fenced Python below (sha256 69a70b4dd47773a6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sales_qualification_agent.py` first:

```bash
python3 sales_qualification_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sales_qualification_agent.py   # or on stdin
python3 sales_qualification_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/sales_qualification_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sales_qualification_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/sales_qualification/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Sales Qualification Agent — Points to "Sales Qualification Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/sales_qualification_stack/sales_qualification_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/sales_qualification',
    "version": '3.0.1',
    "display_name": 'Sales Qualification Agent',
    "description": 'Points to "Sales Qualification Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'lead_qualification', 'bant', 'icp_scoring', 'lead_routing'],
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
        "upstream_slug": 'sales-qualification',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/sales_qualification_stack/sales_qualification_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'f6457349bd0737da',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/sales_qualification_stack/sales_qualification_agent.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['word:automate', 'word:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class SalesQualification(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SalesQualification'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The process to automate.', 'type': 'string'}, 'trigger': {'description': 'Optional. What starts it — schedule, event or manual.', 'type': 'string'}},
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
    print(SalesQualification().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
