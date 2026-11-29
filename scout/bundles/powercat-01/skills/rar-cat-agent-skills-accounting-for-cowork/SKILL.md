---
name: "rar-cat-agent-skills-accounting-for-cowork"
description: "Reconcile accounts, prepare journal entries, analyze variances, and report."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/accounting_for_cowork", "rar_sha256": "535b8450c43da5aa0b26204ef6d579a9708131582fad6479f4742eeadaaeaa52", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.2", "author": "Microsoft", "tags": ["accounting", "reconciliation", "financial_reporting"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#accounting-for-cowork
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `accounting_for_cowork_agent.py` and embedded as the fenced Python below (sha256 535b8450c43da5aa…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `accounting_for_cowork_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#accounting-for-cowork
  Upstream author: Microsoft
  Upstream version: 1.0.2
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/accounting_for_cowork',
    "version": '3.0.2',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#accounting-for-cowork',
        "upstream_version": '1.0.2',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f942a83713a9a366',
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
