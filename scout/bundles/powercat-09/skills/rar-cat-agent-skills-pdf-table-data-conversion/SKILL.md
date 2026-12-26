---
name: "rar-cat-agent-skills-pdf-table-data-conversion"
description: "Extract tables from a PDF document (e.g. contract rebate or pricing schedules) and convert them into a clean, workable Excel spreadsheet or CSV."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pdf_table_data_conversion", "rar_sha256": "b40c530e10e5d1bb8c2fe73319b664cfac933d81d0e19a10cc741a5be02f4a43", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Lewis Baybutt", "tags": ["documents", "extraction", "pdf", "csv", "xlsx", "tables", "sharepoint"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/pdf_table_data_conversion`. The original RAPP
agent is preserved byte-for-byte in `pdf_table_data_conversion_agent.py` and in the RCI capsule.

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
