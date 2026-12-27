---
name: "rar-aibast-library-account-intelligence-orchestrator"
description: "Coordinates multi-agent pipelines for 360-degree account intelligence briefings."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_intelligence_orchestrator", "rar_sha256": "6ecdbb2adb65206e83059ed1e21b6cf1a815d40d0d5cb0c736d2cc18b67e4370", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "orchestration", "pipeline", "account_intelligence"]}
---

Account Intelligence Orchestrator — Coordinates multi-agent pipelines for 360-degree account intelligence briefings.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `account_intelligence_orchestrator_agent.py` and embedded as the fenced Python below (sha256 6ecdbb2adb65206e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `account_intelligence_orchestrator_agent.py` first:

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
Account Intelligence Orchestrator — Coordinates multi-agent pipelines for 360-degree account intelligence briefings.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'Account Intelligence Orchestrator',
    "description": 'Coordinates multi-agent pipelines for 360-degree account intelligence briefings.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(AccountIntelligenceOrchestrator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
