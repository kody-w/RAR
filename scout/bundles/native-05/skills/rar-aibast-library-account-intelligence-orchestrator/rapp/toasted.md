---
name: "rar-aibast-library-account-intelligence-orchestrator"
description: "Points to \"Account Intelligence Orchestrator\" in \"AIBAST Agents Library\" and doesn't do it itself: Coordinates multi-agent pipelines for 360-degree account intelligence briefings."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_intelligence_orchestrator", "rar_sha256": "ec4dbe52493593e91a3060d283c36f2a0c5c4a163d610a55acb76a35233ac00c", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "orchestration", "pipeline", "account_intelligence"]}
---

Account Intelligence Orchestrator — Points to "Account Intelligence Orchestrator" in "AIBAST Agents Library" and doesn't do it itself: Coordinates multi-agent pipelines for 360-degree account intelligence briefings.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/account_intelligence_orchestrator.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `account_intelligence_orchestrator_agent.py` and embedded as the fenced Python below (sha256 ec4dbe52493593e9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `account_intelligence_orchestrator_agent.py` first:

```bash
python3 account_intelligence_orchestrator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 account_intelligence_orchestrator_agent.py   # or on stdin
python3 account_intelligence_orchestrator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/account_intelligence_orchestrator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/account_intelligence_orchestrator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/account_intelligence_orchestrator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Account Intelligence Orchestrator — Points to "Account Intelligence Orchestrator" in "AIBAST Agents Library" and doesn't do it itself: Coordinates multi-agent pipelines for 360-degree account intelligence briefings.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/account_intelligence_orchestrator.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/account_intelligence_orchestrator',
    "version": '3.0.1',
    "display_name": 'Account Intelligence Orchestrator',
    "description": 'Points to "Account Intelligence Orchestrator" in "AIBAST Agents Library" and doesn\'t do it itself: Coordinates multi-agent pipelines for 360-degree account intelligence briefings.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'orchestration', 'pipeline', 'account_intelligence'],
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
        "upstream_slug": 'account-intelligence-orchestrator',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/account_intelligence_orchestrator.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '0fadd0eebccee05a',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/account_intelligence_orchestrator.py'},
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:orchestration', 'tag:pipeline'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class AccountIntelligenceOrchestrator(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AccountIntelligenceOrchestrator'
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
    print(AccountIntelligenceOrchestrator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
