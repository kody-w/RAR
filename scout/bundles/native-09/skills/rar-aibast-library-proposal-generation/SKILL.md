---
name: "rar-aibast-library-proposal-generation"
description: "Automate proposal creation to accelerate deal cycles, improve win rates, and deliver consistent, high-quality responses."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/proposal_generation", "rar_sha256": "952a38ca2ea68dacfe92927f633976d90d752012c9837814099b3b40e64a3bbe", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "proposal", "rfp", "pricing", "competitive_positioning"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/proposal_generation`. The original RAPP
agent is preserved byte-for-byte in `proposal_generation_agent.py` and in the RCI capsule.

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
