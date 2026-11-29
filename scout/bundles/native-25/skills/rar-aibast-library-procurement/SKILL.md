---
name: "rar-aibast-library-procurement"
description: "Automate purchase order management and vendor selection to enable faster and more cost-effective purchasing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/procurement_agent", "rar_sha256": "89cd1e5730af4ae44e94d4d37983954b6c70ce8375eeafe201a811fa88fc6206", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["procurement", "purchasing", "vendor", "approval", "spend_analysis"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/procurement_agent`. The original RAPP
agent is preserved byte-for-byte in `procurement_agent_agent.py` and in the RCI capsule.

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

Procurement Agent — Automate purchase order management and vendor selection to enable faster and more cost-effective purchasing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `procurement_agent_agent.py` and embedded as the fenced Python below (sha256 89cd1e5730af4ae4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `procurement_agent_agent.py` first:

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
Procurement Agent — Automate purchase order management and vendor selection to enable faster and more cost-effective purchasing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.1.0',
    "display_name": 'Procurement Agent',
    "description": 'Automate purchase order management and vendor selection to enable faster and more cost-effective purchasing.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(ProcurementAgent().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
