---
name: "rar-cat-agent-skills-financial-statement-spreading"
description: "Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/financial_statement_spreading", "rar_sha256": "018b375b2e685ac01736ac1bcf030a789a8f4486337e518e0430b70d89a3e56e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "sgshaji", "tags": ["finance", "financial_statements", "spreading", "credit_analysis", "annual_report", "ratios", "excel", "xlsx"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/financial_statement_spreading`. The original RAPP
agent is preserved byte-for-byte in `financial_statement_spreading_agent.py` and in the RCI capsule.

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

Financial Statement Spreading & Analysis — Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `financial_statement_spreading_agent.py` and embedded as the fenced Python below (sha256 018b375b2e685ac0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `financial_statement_spreading_agent.py` first:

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
Financial Statement Spreading & Analysis — Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.1',
    "display_name": 'Financial Statement Spreading & Analysis',
    "description": 'Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(FinancialStatementSpreading().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
