---
name: "rar-cat-agent-skills-pdf-table-data-conversion"
description: "Extract tables from a PDF document (e.g. contract rebate or pricing schedules) and convert them into a clean, workable Excel spreadsheet or CSV."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pdf_table_data_conversion", "rar_sha256": "b40c530e10e5d1bb8c2fe73319b664cfac933d81d0e19a10cc741a5be02f4a43", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Lewis Baybutt", "tags": ["documents", "extraction", "pdf", "csv", "xlsx", "tables", "sharepoint"]}
---

PDF Table Data Conversion — Extract tables from a PDF document (e.g. contract rebate or pricing schedules) and convert them into a clean, workable Excel spreadsheet or CSV.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pdf_table_data_conversion_agent.py` and embedded as the fenced Python below (sha256 b40c530e10e5d1bb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pdf_table_data_conversion_agent.py` first:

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
PDF Table Data Conversion — Extract tables from a PDF document (e.g. contract rebate or pricing schedules) and convert them into a clean, workable Excel spreadsheet or CSV.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'PDF Table Data Conversion',
    "description": 'Extract tables from a PDF document (e.g. contract rebate or pricing schedules) and convert them into a clean, workable Excel spreadsheet or CSV.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(PdfTableDataConversion().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
