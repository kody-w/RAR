---
name: "rar-cat-agent-skills-financial-statement-spreading"
description: "Points to \"Financial Statement Spreading & Analysis\" in \"CAT Agent Skills\" and doesn't do it itself: Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/financial_statement_spreading", "rar_sha256": "31f6b97e36dd27c528aaf48e7b4e448ce634a54cf9534040c4ef7ecf8f6a0586", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "sgshaji", "tags": ["finance", "financial_statements", "spreading", "credit_analysis", "annual_report", "ratios", "excel", "xlsx"]}
---

Financial Statement Spreading & Analysis — Points to "Financial Statement Spreading & Analysis" in "CAT Agent Skills" and doesn't do it itself: Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/financial-statement-spreading/
  Upstream author: sgshaji
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `financial_statement_spreading_agent.py` and embedded as the fenced Python below (sha256 31f6b97e36dd27c5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `financial_statement_spreading_agent.py` first:

```bash
python3 financial_statement_spreading_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 financial_statement_spreading_agent.py   # or on stdin
python3 financial_statement_spreading_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/financial_statement_spreading_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/financial_statement_spreading_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/financial_statement_spreading/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Financial Statement Spreading & Analysis — Points to "Financial Statement Spreading & Analysis" in "CAT Agent Skills" and doesn't do it itself: Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/financial-statement-spreading/
  Upstream author: sgshaji
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/financial_statement_spreading',
    "version": '3.0.2',
    "display_name": 'Financial Statement Spreading & Analysis',
    "description": 'Points to "Financial Statement Spreading & Analysis" in "CAT Agent Skills" and doesn\'t do it itself: Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations.',
    "author": 'sgshaji',
    "tags": ['finance', 'financial_statements', 'spreading', 'credit_analysis', 'annual_report', 'ratios', 'excel', 'xlsx'],
    "category": 'devtools',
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
        "upstream_slug": 'financial-statement-spreading',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/financial-statement-spreading/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2e6535af72105813',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.667, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:analysis'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class FinancialStatementSpreading(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FinancialStatementSpreading'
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
    print(FinancialStatementSpreading().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
