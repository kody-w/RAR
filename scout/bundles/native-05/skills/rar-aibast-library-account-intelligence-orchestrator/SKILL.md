---
name: "rar-aibast-library-account-intelligence-orchestrator"
description: "Coordinates multi-agent pipelines for 360-degree account intelligence briefings."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/account_intelligence_orchestrator", "rar_sha256": "6ecdbb2adb65206e83059ed1e21b6cf1a815d40d0d5cb0c736d2cc18b67e4370", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "orchestration", "pipeline", "account_intelligence"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/account_intelligence_orchestrator`. The original RAPP
agent is preserved byte-for-byte in `account_intelligence_orchestrator_agent.py` and in the RCI capsule.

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
