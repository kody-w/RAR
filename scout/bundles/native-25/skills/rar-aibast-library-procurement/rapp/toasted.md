---
name: "rar-aibast-library-procurement"
description: "Automate purchase order management and vendor selection to enable faster and more cost-effective purchasing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/procurement_agent", "rar_sha256": "89cd1e5730af4ae44e94d4d37983954b6c70ce8375eeafe201a811fa88fc6206", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["procurement", "purchasing", "vendor", "approval", "spend_analysis"]}
---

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
