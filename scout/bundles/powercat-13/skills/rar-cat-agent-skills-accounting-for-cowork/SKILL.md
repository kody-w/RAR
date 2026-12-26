---
name: "rar-cat-agent-skills-accounting-for-cowork"
description: "Reconcile accounts, prepare journal entries, analyze variances, and report."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/accounting_for_cowork", "rar_sha256": "27adcb4be82ba5847ceddb8060910a1eb8f97b1fe5e42e351bab6f158321ed8d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Microsoft", "tags": ["accounting", "reconciliation", "financial_reporting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/accounting_for_cowork`. The original RAPP
agent is preserved byte-for-byte in `accounting_for_cowork_agent.py` and in the RCI capsule.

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
