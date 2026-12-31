---
name: "rar-cat-agent-skills-accounting-for-cowork"
description: "Points to \"Accounting\" in \"CAT Agent Skills\" and doesn't do it itself: Reconcile accounts, prepare journal entries, analyze variances, and report."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/accounting_for_cowork", "rar_sha256": "a8d258dad31441947242b7bfb87df13d2913e45b123ab64366ea584eda393d29", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Microsoft", "tags": ["accounting", "reconciliation", "financial_reporting"]}
---

Accounting — Points to "Accounting" in "CAT Agent Skills" and doesn't do it itself: Reconcile accounts, prepare journal entries, analyze variances, and report.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `accounting_for_cowork_agent.py` and embedded as the fenced Python below (sha256 a8d258dad3144194…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `accounting_for_cowork_agent.py` first:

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
Accounting — Points to "Accounting" in "CAT Agent Skills" and doesn't do it itself: Reconcile accounts, prepare journal entries, analyze variances, and report.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Accounting',
    "description": 'Points to "Accounting" in "CAT Agent Skills" and doesn\'t do it itself: Reconcile accounts, prepare journal entries, analyze variances, and report.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AccountingForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
