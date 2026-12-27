---
name: "rar-cat-agent-skills-accounting-for-cowork"
description: "Reconcile accounts, prepare journal entries, analyze variances, and report."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/accounting_for_cowork", "rar_sha256": "27adcb4be82ba5847ceddb8060910a1eb8f97b1fe5e42e351bab6f158321ed8d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Microsoft", "tags": ["accounting", "reconciliation", "financial_reporting"]}
---

Accounting — Reconcile accounts, prepare journal entries, analyze variances, and report.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/accounting-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.2
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
      "type": "string"
    },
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `accounting_for_cowork_agent.py` and embedded as the fenced Python below (sha256 27adcb4be82ba584…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `accounting_for_cowork_agent.py` first:

```bash
python3 accounting_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 accounting_for_cowork_agent.py   # or on stdin
python3 accounting_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/accounting_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/accounting_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/accounting_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Accounting — Reconcile accounts, prepare journal entries, analyze variances, and report.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/accounting-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.2
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/accounting_for_cowork',
    "version": '3.0.3',
    "display_name": 'Accounting',
    "description": 'Reconcile accounts, prepare journal entries, analyze variances, and report.',
    "author": 'Microsoft',
    "tags": ['accounting', 'reconciliation', 'financial_reporting'],
    "category": 'general',
    "quality_tier": "frontier",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'cat-agent-skills',
        "source_name": 'CAT Agent Skills',
        "source_url": 'https://microsoft.github.io/cat-agent-skills/',
        "upstream_slug": 'accounting-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/accounting-for-cowork/',
        "upstream_version": '1.0.2',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd03be6bde66f9e42',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 1.0, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['word:analyze'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class AccountingForCowork(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AccountingForCowork'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(AccountingForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
