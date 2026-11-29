---
name: "rar-aibast-library-loan-origination-assistant"
description: "Streamline mortgage origination with intelligent automation, enabling faster, more accurate loan decisions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/loan_origination_assistant", "rar_sha256": "d3bed3e15a3d5c838b29f98ffa19ad141720006ef871501a4dc245509a306468", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["loan", "origination", "credit", "underwriting", "mortgage", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/loan_origination_assistant`. The original RAPP
agent is preserved byte-for-byte in `loan_origination_assistant_agent.py` and in the RCI capsule.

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

Loan Origination Assistant — Streamline mortgage origination with intelligent automation, enabling faster, more accurate loan decisions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/loan_origination_assistant_stack/loan_origination_assistant_agent.py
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `loan_origination_assistant_agent.py` and embedded as the fenced Python below (sha256 d3bed3e15a3d5c83…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `loan_origination_assistant_agent.py` first:

```bash
python3 loan_origination_assistant_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 loan_origination_assistant_agent.py   # or on stdin
python3 loan_origination_assistant_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/loan_origination_assistant_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/loan_origination_assistant_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/loan_origination_assistant/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Loan Origination Assistant — Streamline mortgage origination with intelligent automation, enabling faster, more accurate loan decisions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/loan_origination_assistant_stack/loan_origination_assistant_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/loan_origination_assistant',
    "version": '3.1.0',
    "display_name": 'Loan Origination Assistant',
    "description": 'Streamline mortgage origination with intelligent automation, enabling faster, more accurate loan decisions.',
    "author": 'AIBAST',
    "tags": ['loan', 'origination', 'credit', 'underwriting', 'mortgage', 'financial_services'],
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
        "upstream_slug": 'loan-origination-assistant',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/loan_origination_assistant_stack/loan_origination_assistant_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '55e9bc9e737f434d',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/loan_origination_assistant_stack/loan_origination_assistant_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class LoanOriginationAssistant(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LoanOriginationAssistant'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(LoanOriginationAssistant().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
