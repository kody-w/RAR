---
name: "rar-cat-agent-skills-pdf-table-data-conversion"
description: "Points to \"PDF Table Data Conversion\" in \"CAT Agent Skills\" and doesn't do it itself: Extract tables from a PDF document (e.g. contract rebate or pricing schedules) and convert them into a clean, workable Excel spreadsheet or CSV."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pdf_table_data_conversion", "rar_sha256": "177a02cf0b7bd28d2d715ff1feddf5712f72569e686a1868b010dec8bb6787cc", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Lewis Baybutt", "tags": ["documents", "extraction", "pdf", "csv", "xlsx", "tables", "sharepoint"]}
---

PDF Table Data Conversion — Points to "PDF Table Data Conversion" in "CAT Agent Skills" and doesn't do it itself: Extract tables from a PDF document (e.g. contract rebate or pricing schedules) and convert them into a clean, workable Excel spreadsheet or CSV.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pdf-table-data-conversion/
  Upstream author: Lewis Baybutt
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
      "description": "The input to convert \u2014 path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pdf_table_data_conversion_agent.py` and embedded as the fenced Python below (sha256 177a02cf0b7bd28d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pdf_table_data_conversion_agent.py` first:

```bash
python3 pdf_table_data_conversion_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pdf_table_data_conversion_agent.py   # or on stdin
python3 pdf_table_data_conversion_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/pdf_table_data_conversion_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pdf_table_data_conversion_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/pdf_table_data_conversion/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
PDF Table Data Conversion — Points to "PDF Table Data Conversion" in "CAT Agent Skills" and doesn't do it itself: Extract tables from a PDF document (e.g. contract rebate or pricing schedules) and convert them into a clean, workable Excel spreadsheet or CSV.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pdf-table-data-conversion/
  Upstream author: Lewis Baybutt
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pdf_table_data_conversion',
    "version": '3.0.4',
    "display_name": 'PDF Table Data Conversion',
    "description": 'Points to "PDF Table Data Conversion" in "CAT Agent Skills" and doesn\'t do it itself: Extract tables from a PDF document (e.g. contract rebate or pricing schedules) and convert them into a clean, workable Excel spreadsheet or CSV.',
    "author": 'Lewis Baybutt',
    "tags": ['documents', 'extraction', 'pdf', 'csv', 'xlsx', 'tables', 'sharepoint'],
    "category": 'productivity',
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
        "upstream_slug": 'pdf-table-data-conversion',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/pdf-table-data-conversion/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '12f1ef556aa31285',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 0.625, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['tag:extraction', 'word:convert', 'word:extract', 'word:into'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class PdfTableDataConversion(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PdfTableDataConversion'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The input to convert — path, URL or payload.', 'type': 'string'}, 'target_format': {'description': 'Optional. The desired output format.', 'type': 'string'}},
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
    print(PdfTableDataConversion().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
