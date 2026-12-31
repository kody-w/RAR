---
name: "rar-aibast-library-procurement"
description: "Points to \"Procurement Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Automate purchase order management and vendor selection to enable faster and more cost-effective purchasing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/procurement_agent", "rar_sha256": "df148f18d6c0522577a2ab20c2d9ad85258260f06cf72bd3c4fcea1386f58c83", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["procurement", "purchasing", "vendor", "approval", "spend_analysis"]}
---

Procurement Agent — Points to "Procurement Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate purchase order management and vendor selection to enable faster and more cost-effective purchasing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/procurement_agent_stack/procurement_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `procurement_agent_agent.py` and embedded as the fenced Python below (sha256 df148f18d6c05225…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `procurement_agent_agent.py` first:

```bash
python3 procurement_agent_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 procurement_agent_agent.py   # or on stdin
python3 procurement_agent_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/procurement_agent_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/procurement_agent_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/procurement_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Procurement Agent — Points to "Procurement Agent" in "AIBAST Agents Library" and doesn't do it itself: Automate purchase order management and vendor selection to enable faster and more cost-effective purchasing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/procurement_agent_stack/procurement_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/procurement_agent',
    "version": '3.1.1',
    "display_name": 'Procurement Agent',
    "description": 'Points to "Procurement Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Automate purchase order management and vendor selection to enable faster and more cost-effective purchasing.',
    "author": 'AIBAST',
    "tags": ['procurement', 'purchasing', 'vendor', 'approval', 'spend_analysis'],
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
        "upstream_slug": 'procurement-agent',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/procurement_agent_stack/procurement_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'ee0606c349a14c24',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/general_stacks/procurement_agent_stack/procurement_agent.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['word:automate'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class ProcurementAgent(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProcurementAgent'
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
    print(ProcurementAgent().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
