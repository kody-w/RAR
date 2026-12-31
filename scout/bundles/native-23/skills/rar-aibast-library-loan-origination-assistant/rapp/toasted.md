---
name: "rar-aibast-library-loan-origination-assistant"
description: "Points to \"Loan Origination Assistant\" in \"AIBAST Agents Library\" and doesn't do it itself: Streamline mortgage origination with intelligent automation, enabling faster, more accurate loan decisions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/loan_origination_assistant", "rar_sha256": "c999bd09908381ab88a4cea3a1cb931325e7e0f5049f9d90f54bbdc6d93bb519", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["loan", "origination", "credit", "underwriting", "mortgage", "financial_services"]}
---

Loan Origination Assistant — Points to "Loan Origination Assistant" in "AIBAST Agents Library" and doesn't do it itself: Streamline mortgage origination with intelligent automation, enabling faster, more accurate loan decisions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `loan_origination_assistant_agent.py` and embedded as the fenced Python below (sha256 c999bd09908381ab…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `loan_origination_assistant_agent.py` first:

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
Loan Origination Assistant — Points to "Loan Origination Assistant" in "AIBAST Agents Library" and doesn't do it itself: Streamline mortgage origination with intelligent automation, enabling faster, more accurate loan decisions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Loan Origination Assistant',
    "description": 'Points to "Loan Origination Assistant" in "AIBAST Agents Library" and doesn\'t do it itself: Streamline mortgage origination with intelligent automation, enabling faster, more accurate loan decisions.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
