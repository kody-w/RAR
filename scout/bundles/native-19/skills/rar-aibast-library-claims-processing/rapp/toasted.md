---
name: "rar-aibast-library-claims-processing"
description: "Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/claims_processing", "rar_sha256": "5dc490df07719ed502f8772bb8b48b4baabacf7b3935747fd673dae48da19efe", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["claims", "insurance", "adjudication", "fraud", "settlement", "financial_services"]}
---

Claims Processing Agent — Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `claims_processing_agent.py` and embedded as the fenced Python below (sha256 5dc490df07719ed5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `claims_processing_agent.py` first:

```bash
python3 claims_processing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 claims_processing_agent.py   # or on stdin
python3 claims_processing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/claims_processing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/claims_processing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/claims_processing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Claims Processing Agent — Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/claims_processing',
    "version": '3.0.0',
    "display_name": 'Claims Processing Agent',
    "description": 'Automate claims processing workflows to deliver faster, consistent, and more compliant claim outcomes.',
    "author": 'AIBAST',
    "tags": ['claims', 'insurance', 'adjudication', 'fraud', 'settlement', 'financial_services'],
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
        "upstream_slug": 'claims-processing',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '8720e1bfdde5578b',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/claims_processing_stack/claims_processing_agent.py'},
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


class ClaimsProcessing(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ClaimsProcessing'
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
    print(ClaimsProcessing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
