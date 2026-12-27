---
name: "rar-aibast-library-loan-origination-assistant"
description: "Streamline mortgage origination with intelligent automation, enabling faster, more accurate loan decisions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/loan_origination_assistant", "rar_sha256": "d3bed3e15a3d5c838b29f98ffa19ad141720006ef871501a4dc245509a306468", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["loan", "origination", "credit", "underwriting", "mortgage", "financial_services"]}
---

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
