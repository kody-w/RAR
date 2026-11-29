---
name: "rar-aibast-library-sales-qualification"
description: "Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/sales_qualification", "rar_sha256": "fdcf810419a92390362b7b78faa890c89266864c03cc01ec0b984f77cbeab8ed", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "lead_qualification", "bant", "icp_scoring", "lead_routing"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/sales_qualification`. The original RAPP
agent is preserved byte-for-byte in `sales_qualification_agent.py` and in the RCI capsule.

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

Sales Qualification Agent — Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sales_qualification_agent.py` and embedded as the fenced Python below (sha256 fdcf810419a92390…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sales_qualification_agent.py` first:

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
Sales Qualification Agent — Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'Sales Qualification Agent',
    "description": 'Automate lead scoring and qualification to accelerate pipeline generation, improve conversion rates, and drive proactive sales.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(SalesQualification().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
