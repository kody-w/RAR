---
name: "rar-aibast-library-proposal-generation"
description: "Automate proposal creation to accelerate deal cycles, improve win rates, and deliver consistent, high-quality responses."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/proposal_generation", "rar_sha256": "952a38ca2ea68dacfe92927f633976d90d752012c9837814099b3b40e64a3bbe", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "proposal", "rfp", "pricing", "competitive_positioning"]}
---

Proposal Generation Agent — Automate proposal creation to accelerate deal cycles, improve win rates, and deliver consistent, high-quality responses.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/proposal_generation_stack/proposal_generation_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `proposal_generation_agent.py` and embedded as the fenced Python below (sha256 952a38ca2ea68dac…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `proposal_generation_agent.py` first:

```bash
python3 proposal_generation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 proposal_generation_agent.py   # or on stdin
python3 proposal_generation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/proposal_generation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/proposal_generation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/proposal_generation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Proposal Generation Agent — Automate proposal creation to accelerate deal cycles, improve win rates, and deliver consistent, high-quality responses.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/proposal_generation_stack/proposal_generation_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/proposal_generation',
    "version": '3.0.0',
    "display_name": 'Proposal Generation Agent',
    "description": 'Automate proposal creation to accelerate deal cycles, improve win rates, and deliver consistent, high-quality responses.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'proposal', 'rfp', 'pricing', 'competitive_positioning'],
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
        "upstream_slug": 'proposal-generation',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/proposal_generation_stack/proposal_generation_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '57b7e5f12f22d707',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/proposal_generation_stack/proposal_generation_agent.py'},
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


class ProposalGeneration(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProposalGeneration'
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
    print(ProposalGeneration().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
