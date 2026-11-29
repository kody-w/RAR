---
name: "rar-cat-agent-skills-financial-statement-spreading"
description: "Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/financial_statement_spreading", "rar_sha256": "effdfc7dfa22d88ffcd8b042030a3ac51f5a5a204007d688b478dd703049c06a", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "sgshaji", "tags": ["finance", "financial_statements", "spreading", "credit_analysis", "annual_report", "ratios", "excel", "xlsx"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#financial-statement-spreading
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `financial_statement_spreading_agent.py` and embedded as the fenced Python below (sha256 effdfc7dfa22d88f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `financial_statement_spreading_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#financial-statement-spreading
  Upstream author: sgshaji
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/financial_statement_spreading',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#financial-statement-spreading',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'b11e5a94b6686dc0',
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

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16abOjRrrmX9GcjhiXr6oKkFhEdThiEKvYhABJgMtRZhVIbGIHj//7JNI5p+zb7r59I2a+jU5UCUHmm+/6PG8q9duL2zZxUb18eakvdexek5ePL0FY+1VSNkmRg/tGWYVusHDz+Z+bjnW4KFsvTeo4nO/krZsuimqR5E1YJdkiSnI39xNws27cJszCvKkXHzSG+7jY0/qiCYfm48KSDWueRBunHxcRuHDzcQFGJs24aMYy/AjE+WkbJPll4bn5rX4sn+R1W4VV/WWRueWiiUPwrwrDPy4EtCgW7nwnD9wqWNQP5T8uqjZfuL5ftGANILNJwk9F29QfF36RlW0TLlywWON6abioXGD4c8GmCvMADJqvgzBNuhBoOuubtan7KajAjXzBDn6YLvqiunlFcXuMFUxFXlRhWVTNok+aeFEXbeUDv7mXcOGDdWbX1p+Bq8PBzco0rF++/PzLx5cEXL98+e3FT90a3Hrh3nxpvFn4DAYwAcxNXfD25aUcQQBz8LkMq1k1cCsIo8Xrpw91mEYfF//xH7ferS71j1++5ovX19eX+U8Hnnm4snDrBkTUd0vXS1IQic8LKu3dsQaWNG2V1w+/VmDtz8+Z3yUV5eKn+dmH5yKfL2Hz4etLAVR4WPr15cc52F9fQBTA9edZSvnhx89p0YfVhx+/y6lb7xr6zSwMaP352+vnV7Fg4PehSbT4Zmgs/bpWFfpJGQLhf7Bvfj1VfxX36pJvz8EfivLj4q8lz/b8BPR9FoIH5P61WOADMPPl87VI8g+va1QFSAoQtfDDj/9MrB+H/g0UUPNvyf35KTgGcQfeenXJjx8f4ftlsXy17V3mP1+2BAnz37EEDH9b7t1R/0z2I7L/SXSa5GH9Hsu/FPdXE5Y/LX7+p7b9qwkfF9HXF+ZZpnMlf1n89kiRn38Ivt/84Zffgej/UozxKNhZwrfMzZMorJtv337+4VnHP/zy8w9tCbI4dLNvbZX+lcy/8utjnT958HXUhz/PBesf81te9PnivYYWvxXl/6h+/7w4uWkSfL8PwPCPlTi/lovZiLdFny74QzXWQNc/+PHHl98B8OTAmtZ/PAb48be/LZTEr4q6iJqFAVCzmQG0SbJwVt6MEwC09QM1qhD4tU5m3HyOA/k/R3jWuIgWv/4v320+AdTLm0/1LUnTGnrnh2/vsP2tfkO1Xz8vTCC1qJILGJYudErTvuaP+fOKYFgdVh1AKW9swk+gmD/NFwD1F7/+S7nfHiI+l+Ovr0TyUF6ndzPc1W0afp4NO8cAzp9m+G6+CIfQn6khLXygSpQAmAZEEtZF2s3MA/R5mLQIEgAoTVGND9nAUV9mYb/++qvn1vHX/InP68WTU2sIDHhXZ/HpE1AxSpNL3HzNQz8uFj/89vsPi/+9+FezHsLnNTRAE69hABqKxl5dgLJq36gQ4Dkg7jkMv/3+6lkgJgckBoKWREn4nAzS8hYGb242BOrTCsMXXgjcC1ybzSw2c2bSfF7sosW7vq8EN9NCXNQNIMgSsGWY+4DCYxeY8+7JvGgWNci9Oho/Lto6fKz6q1e5DxUzUN9u8+tCoTVAQkUK/nvQ9TwITC7yBLj/PQme94GQ6od6sX0T8XmhzokICLZyy7hyX9eI3Gdc5gbjdfqjPcjD/ms+k+0jTR5V8XQPGAQ847+G9NMc87lDABAQ1G9rP8a4M1WaD8qsvub1a8a71RwKHzAAWPTSJsHMA39/Tak6Lto0ePgPaDpLeo1C8BqVRw6+U/7infMX76S/+J8L6tGCgdz72q5gBF38/+7s/1V3NkeD4nmd5SmTZRasaur2M0v8AngTxOXZOs9emZ30QITv3dMbQr4Rxdc8TUDKV+PfnyMfufU65gm+wHsBQDz9IR8kNjBnlvuou7mOqmquWPdr/sZIwPTFA35B6gGQAkU8187bgvPTN01jgETz5+/dySNPq0figNp65oy/iMIw8Fz/9ggdSKvXJANFGM440seJH//JqjktQK4D+QugRAJiDFjr4Tq1AGaCYEZVkX0fnszdJNAiaH2gbRxW4efFGZT/nAI1wBzQEs5jgBd+eIhaZCHwMVDx3cNgk1I+lQExfVPQfSb/FP4xAK/PvtfrQ5VZeyDUDdwGuLKfySMIh2dg39V8DRXQNZsR5jHpz9F+NXXxR+b8+9f8oeI7XwHgSh9Z+903oMSq7Jm/M+7WADuz8DV/wtdM/PxsEZ49yLsuXxY0ZS6oJ0g/uHTxIXtj6QehH/8clC+LuGnK+gsEvQ/7fAH53nqfkwL6B2L+2zs2fHov2U/vDPon+U9XfFm8bhn/9Ow1Ib8skM/wZ3h+JCd+OGfc6+vLos3fke/DH65f4/WIRwhQIX9AOkiXNzx7tE56+D2gQI8iA+U6+3kEPcE7W74NAZR5qcLLPPjJnvVMuj3g+Yds4PKv+XvQXysCsFF+mam+Lv5QqQ+EAyF8xYo3VgOP8gasHczocwnnLV06m1uHL1/yNk0/vuRuFv6XW7mZt0BSAtfN2z9QH6BZAyj4+DQn6rfnso+Pf9qc7x8XbjpXESimRxKFXRI8HA7QEwDGnPWzXjNyz9v8xxZubvreO8J/FPsoSYAlQfFlrsyPi7l7B3D81oh/XLxtjR6b2LwFu86f503AbAsYCt7ex75/oeCFL7/8hRqve4J/VGKuyHsLcG7Gt5k48hrsFz8+CQUEf+483p7/hYFAdBXeW8Dkwazcd2u/K1E8V/79oXTz3Dz/9vKGDq+heG1nwXBQhp/qmcshkNtgQfD5mVXg2X+z0X2dDcoH9FpgehhFQeQTQeSuVsFmE0V+sPFgdAWvYXft+hgSYS7mrmAUhokA32w8lNgEAQEeo6QP4y6Q90yRb3O7kswaEW5AhAjquZHvhu4aJddegCGuR5IeQZAECvuhtw68zfepN1B6r2Y+zZp9+N5zz+54tfa3Fw9HwUgBrXfU80VDS8TF1/J1aARywkPblhpaSYStZQSOSA61J9y66706n48n1xokbjiM2+Jwkbd7yjlsjasknoVxq2WGJeFOT9E7KZEtF5Pwrl05u5p28hJf5jJOUmOUCBCEYxDKuoEgjn5yRUU5dUJtk55uAyNJqb/t3GO0ozHrdsTYzMiGs3RCA+HQTLx/HpKtuAwrWT2tchpe9zmu4tE6Vodua3qNSiVHsry0V6DJ/ZDvbiSXK+VB19LdyOsy3q8NvxkOW2bnwIGMGUmdmhI6KugZdQgCNZW66O09wtPT4F0Ow8UeBDtZMeQqNAOEMyx5c7DgQMx4QjkJA0lmRHEb3EpTltmtv2nW/Zjla2JD7tX8hp0N30MN270rhrrzszJR4epgQH0tCXY3wOVIotCNpxLC9JkuXG4DvUuKc1Tq+0YZR+V8u6HItUyi7pZhFtoi8a5Gpfq6nobldIjgNSacWaeITdbFrt5oNFZw86n78lg1ZHNZI1fFvilevJuOhGbeg5WamWa/d65QPmUychfrurgdb4fRuuwtjzKsGlHL8qgUSz2Zbhrp0R1/j67CwC2Py9uoMPlV2JDwtdmYzJarSG1Fa4Dd9rpHG+3pUtkQHUY0KlGTdtMKj+zjINrEy91469P1AfVp31TGqJ2YlUwXGbqhVWaSlExai7U0QQFJQDa3QgwQWcwY6P1dEy4XY9hfNa4q0+OEt8GW2xUi3DmO6Co6lRSIe9bO+2sRRomyuYZSEY76trR4Bkcv5t1cksPAq6Sy4zJmM04QVkOaD01hRsosep/gwkwqxoiX0g01MmOjRgzeQRAmQz5tHAkItpS0zna6vnJTnE2NAzUl9DkrAvlwTq2GxXSMHeq8akZtgJpzOW4FagcJakuonatKVY0veYOTVXvn6kcPPS1Nx4x5cWvJFE5jqc+naHg/qcVW3R1r8TSEokOdxjVr00xp6KIkHAqPp/f743BjXZtFdsxeQ5hL41/3CcpaR2nkhzONWv1WaTZjgtBLx925mAAx6VFxd05WSkt8lM4owlwPhhxalH/nyuZojYRBirIAdQTDLTdFcJKCpIfpc3y9HSia8H0xEdzxwMuQtYeqzYZU1jlI9VBT3U7LmZhUoKUz3Q6H0uuT83jQrIOzVUbWUEOgI5bwIh5X0G7LnrJCcnxyudvhkrSWsfspKZzLYSvcFG61q3NLQi8cs6JacXvGd/aKlhCmoPMa7MiuqUtl7eDZrMrjsYTYosTygyffgs6YEIviJ3xPKiVDyR27Qtl76F7w482TC86W4mPrCIxo3VT2aFHpibZM0S9zTurdJc71MNca12MhyRFX3TbbWwQng0bE/T3QEO+6XdF5V6l0T+NyavCdtXI3u3iv4rvYrkzGXm/Jrq5pjRJXqEuO1TYTzX1F65N4v908IifNwNVMGqX1Q7m9CIG7TXc2zPulT16d4xUWEU9HnHsYbKhhbZ2oLWo2e8IrlCO67Bu6pCzt5Krwcdlvlnv7sNZzdm+YVtNcroYm3ZAzfkowP6VqgmdXO2Vot6UhmpuwKi5TnIznULmvpP56kYIsNxxmEpYjbnvBNQ6ubrkldYzX8PRgc32KERca90rU7Y9H8tCgqNoWUF1w68HcYG4OcTwU6jafoIIMlXdxp9COq+cMV2iukyt6eFQOPscfm8tdYyue7wK8XGnFgcb1QgTAFyT16ZyxW4E/ltP+oJ+WrFTRQ1nThBSzFelIRu0ELXaKcie+9nfboi9UDKfVygcpUvmYwjKx2Im3DV2JtaXvNsJu6w0cTS69SblAuQ9xxlrTiwFDxVNxudwbTim4JKD96XoNJ0KX0NO6s6OzaRFedZ/2bI5ug2wTbTFeLLo0SHEpWl3J+96uXOSQL6FNNRbk6Xi8MyscZDbRbqQUum1q+bKx8ohPLUTH5YjV73zeRPQBOjCn3abIN51U42Knmef1uWGZFobwkr8I5J7F1SYis1PtH9xbe6zgtDuKSOoGpbWzdsFAcdYGiXVS9ijikEFqRiLLO7G77La5292Sq93f4Z2sMj4rS1sUtrTuuLkrtHXfSTJT4lUWmxtdPDnkZnMKrG7vxDE7qRBc6sGdgwHdjOFdOaxcfdkbmbYVPBopKU6fXKkKiJhObfuK8U1vnNhxTFZKHHDczmfXEAWz6iFVvdoYm/rW9HitUJGmLWP6ankdocWYLkE4cTQ7ot/UNeGqyy3CwDqkj2wQRydEcT2AA3Yt33I9F8LEX1rIMdRk1DmXBxLv+cDsi/JaXle8S9yb3WBzOEj4ZK1cHUScLCaBD01+RcwOk6BlaCXLSI20fsn4teUp17uoUNvU73cMDJ85WENCiTtEG9MzxHgj1ObhfJLRKlVRA07pyFI80O1vjzTJry+67ahc4QNec1h6JaV2M+pcejPkskELS6jwrNS27iCL4gULDwNTYVI9xjxsVjJ1xstsT203+FncU4qBNcSONVNB269iGoSwHBLxhhjIaNZJm1JjiexPcWBKucvYmr43jj1t++eby8Zhbe3LI5mJSr0pDgRjIiJF40R0wlnmmob+5Fn0qtvZ5x1yGfucZK9TeQipU3ZORpKSeYXDu9s53C6XsH4/xsbJEZd9Zkr1jlZPxqRyJjWZOYVrieiMjL4dTpbAozzcQe4u1nYI0+BBtBzXu2Sb6puaDKeLs8/hmPZWJ+F0tFf5pTlt3K4DuNasvSKoAFpdroUh41smoQRfv8s0EpG3c0Pxup4wOAczm0aPe90Rsequcgf7VCR8si213BmdxsIwNCBqJOwVwHqtAoPtRKMG1W2tcnZM702/j2FS7S0HLp11jSzZM+seGKulr3RK0Ed0rcGhC7PHe7JBKDHfHQQScEInaoG/umS5WQ4UYCIpYPYrusgTsWFdyR+ydbQ7j1vaVo92T8OMG21Vumbl7mYVNztmhUu8kph1YQ30FjvA7IhdGZXLtf1GHsWrwTcIZ4PskdlkaaI3gPWJX6Rstb0kl5hVttWZw3Jc3DiVMRAufReXRdrrvFbvghC+m6V+liJzjeQTBIUsyLLhJhC2o/jcodQ84qCkZnrQ0cCycXV3oeSVgsTc/nDFsJNehvAOkjujP+3cbUGq5/qQbpd2cBj8wmzbHsuyrNkfK0/YHSTrLp1AQ+OglKzc9/0g8HHItg4iiKq/InCOFaczoRa75dI513c7vBLpxE0OJ/QKgP4SdFae3bGNxkYmX6NZWkeegIGWD9V3mNVCEVwrOi4YBUXaHp8t9XZwylgPbOFMCCZdu/7ZMHh4Sbiitb6nyegOYWNgbkzHXewU3bIO+Gi3L0aHT3PIHPoQTyCs2lsyuWU4/ipBoMn3VquLfaKWkZJHxraHiCMtZeld3x2VirgEDmgOe7VZm8MZQxgfuRe67mh7/3qxJHbk+SnbyAeCPY/yBOMWt7OEFvOcMrQKAUvljOnlfH9hFP2Q50dBCUSm5aqsXy5jaysXK5iqXG4X08XIlrpjynGzgmH0El2SsMSZK7IvWdWwvOPZPQUVCRue0MR4Hwulk9yWtCCzWTfRiuimjSahtzwUI93TCf+yEupjXXJ5eaNHr7yY3pK69LfqxgtatOlu6HVNI8sOLuDmylIDAbov2I/hfWEM9Vli/B6/XszNdaDvW4npjlJjFuqG7RyCZZR72TfxcCJOOfiz1NV5a93TiTx4USmqibSXynvirgxakqSEsG2AwIGbhcN9OK/DTKjWOOd267BYNTDsZoKDcc6ob9ZWdXaR9S2JVATar66K553Lym6RIBxQ5gbLSka5YkVi5ujyoZhZeXjXSBZkKKVYoL/ZNqHclcjgQLI6njCfOOu9O9D5kgCxinmP6k0pOqIFvru1MmDvu6bvclHm0HSIykFS8RimcIMETYrA6utEhppa9irxqLXc2FSNirjZOiPoDUz3fcB0g1Crl7tnm12997yqupBgz2cTN22Zjmjqutda2+sY0R7Z3M6K0rxP1TGDRfLghjzaSJh680qdDfYIU/UlRE3Uvhus1bY5WFsK61e1IpLMlqQwkdkHzNDhogLVG75XDMRdlbmp6UGV6j5en0misn114oot2MQd2nGZh0cYGzLOmGQ0dhwv9BA28ZJx7R2EFSHaNOiN97EHTau2bjtrZ+ygqOZaYQ+viIrOhSgU1gc4T1I2OnRDlNUjdN/7pzbDlFXmWZpei36nh+drBN6WKfDkFrK0te119VRseJsaYeq4svfCel0xTbuul+LdofnQtdq6P13Gdqi8ZJKGDeH1m9UU3oVTiPdKXiGec9Unb20jEbZ3vEFSttEqSE1vdJZyjVt5TK1XW5ZIjMzhTKESnHhZNAqFsWhF7y92D0nJGYF8VkJg/67oFp6NwZ4a1DXMcH2laBeuQdO06cmLKEyIZwyTO12xPiiNtrQCOlX2YthlYLObm9eJGKMA7B6UONQFszW8wyhBEW/Q+IbJ2Iwablw9jbYtYHKM3IgTd4XCm3RK3atqkBPqg71NscWj0JObLd8u94M/+bqC7vsQ4WTl2gVZLZTmaRnuwi252/b3TpTUcVivesgSGtCN9TDWWRW3sw/OmjnxLb1vum27YsQz2HJo5ZQ0ybHrkBDbX+VucsPzYDm+innTuVH4vc75pntH7sflOXAtL7dvcKVcppNZsPa1Rr3LCScJ6jqxBb05EkVaSm22tlGdcgwNqqKCPbin257vA3iZEGJ3X3EYpxjhJJH9RYgZt12qjicM3blTeC8t1Tu2PK6vWddxhVlFST9BYd5crTUuy/b6vne6oMm7K+I4aw4zUBnymADgVmSQcremRpKGPHdDQmbAlaWcYhgtN7tqiHWWwvAMV8/3DEnX26BwTlG7OwY8skpY29AyGIeG6rRdUawRZiESHw4xox+2U3a0vIwc81E8KGWCmOLIAJ6iw7oZm3Z/iLeOCZ3uS4zh/RMkjGS/vdhGRewZsjmzu3o1jRZ8QNowTI87O0KpslEn7NLHzKBPpbnzNS1KKv90bPgGYnY9ftTwICEsZhWS56yFxxVAa7TtVdk7CU6Zn7kxGqvWvhNlMHkHoqbyTpKOa07bueZVIq/ttrtf7suJXmnI6LAhBq82d40giLI2YavSm5OAp3ezR12iRQ1CFYYS5yUtOmcNFaqDTJ+TLlyrzlXarOyRqAvPd+xV2G1Ei9u7B6M2+mUuKGdrWAlnnjtoWcj37orrfWlTNWKW57EwYAJNDiukIHgIDj3QWwcHGzkP400jzi2/NJf7ginlyJRZAiYnldINWDv7AjFtCQJGgjUe1fQxwLM0OXMAhfc3SUMDRT60ZyUIg0mSq+ioWpcxMthUtsR7bUfEUS3pLIhWxqa4Z6HUuXlud8ZZsrtJaLgU43KTcjjHvh6v3elA3GL5uPXOblhCGn3XunUHGcvyotrLyw4AhxWCcGPd6MQR2SFlYCCiVEwiGR28EA/GcUXu1lp5p/rQQkBhuqbfGQewBbwIe821u5gyBuiQ+jY6yVwvK6mh4vLUHbO1FJG6tuKdlMsF9OCn49re6814UaozlFniLnK6S3M+7xrcAB01kxdZugv5XA02tgE4ddgy48VORY+gWYMnD7hzkTAeS9lluVxCa9ADiIJ+3fBD5DFIa8bJeTDo62YdEKBzNdwpQbLKMqtYOzAYv1/GHBMcvWEPtqMOeoyQVIhkayq7gAjsFsenrjph1/Vy7FN3k98uFWZsVCyEpIo8nre7Lb+hVD6AZbBZUeOezrJpKMi1JzpHWT1ap0I+EwZB+6AFb6Qh5dEQRTfuWgrCa1QxMuoRCrKSCF+rWjjoPLhcYhusFpzNtOWHHELqK+pgQmdtyLiBQmQZbJST3omchxLDZblvoEBcUxyCpzQlXYI2MFt41Qs6sz2SR3Zp8XgRtMx2CpDAGyqY3WXXWt2PrX93xf0BuccFseS45YEWKy7KzZwXQpUPuz3OrAyPJnyia+OosiUe7IHtCSWd0ncjpYetlLndhJCY9l1ktlJ50w7e1cl16Q7oyaGCVYBmI1StUxuK1l0v+WF5UC0/KltVG7gMHY1l0GNXD2L33rXi8gn027EuR7KBtfeeHMgd7TPj1rxQFPXTTy8fX+bDn9cjnH/vFybz1+n/177Vf34B/3Zm+zhjAct9eaz15d/U55ePL5WfAG2ehxZ12l5ev+T/z0cWn/7lCeA8d3z+XmM+VR6atxOuxr3Mv1989U/4cNo/aFbP0/8gyq/CIGm+ua8/ZwB3nj9W+PY8mH+cj8wn/Y/fSPphCt6HtB5ma15PGIER6/mI8eX3/wPDxNcExSoAAA== -->
