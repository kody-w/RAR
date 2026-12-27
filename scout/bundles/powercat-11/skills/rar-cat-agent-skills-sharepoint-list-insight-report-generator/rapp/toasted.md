---
name: "rar-cat-agent-skills-sharepoint-list-insight-report-generator"
description: "Automatically discovers and validates a SharePoint list within a connected knowledge source, analyzes its structure and data, identifies key business insights, and generates a downloadable interactive HTML report. The report includes dynamic filters, interactive charts, sortable and searchable tables with pagination, detailed record drill-down through modal popups, and direct links to open items\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_list_insight_report_generator", "rar_sha256": "e95243b27ef1d9dff4fc9fc6287342061d00ed6d10580ef2c99f512c90c68166", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Marco Rocca", "tags": ["sharepoint", "microsoft_365", "lists", "report", "html"]}
---

SharePoint List Insight Report Generator — Automatically discovers and validates a SharePoint list within a connected knowledge source, analyzes its structure and data, identifies key business insights, and generates a downloadable interactive HTML report. The report includes dynamic filters, interactive charts, sortable and searchable tables with pagination, detailed record drill-down through modal popups, and direct links to open items…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sharepoint-list-insight-report-generator/
  Upstream author: Marco Rocca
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_list_insight_report_generator_agent.py` and embedded as the fenced Python below (sha256 e95243b27ef1d9df…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_list_insight_report_generator_agent.py` first:

```bash
python3 sharepoint_list_insight_report_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sharepoint_list_insight_report_generator_agent.py   # or on stdin
python3 sharepoint_list_insight_report_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/sharepoint_list_insight_report_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sharepoint_list_insight_report_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sharepoint_list_insight_report_generator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
SharePoint List Insight Report Generator — Automatically discovers and validates a SharePoint list within a connected knowledge source, analyzes its structure and data, identifies key business insights, and generates a downloadable interactive HTML report. The report includes dynamic filters, interactive charts, sortable and searchable tables with pagination, detailed record drill-down through modal popups, and direct links to open items…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sharepoint-list-insight-report-generator/
  Upstream author: Marco Rocca
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sharepoint_list_insight_report_generator',
    "version": '3.0.3',
    "display_name": 'SharePoint List Insight Report Generator',
    "description": 'Automatically discovers and validates a SharePoint list within a connected knowledge source, analyzes its structure and data, identifies key business insights, and generates a downloadable interactive HTML report. The report includes dynamic filters, interactive charts, sortable and searchable tables with pagination, detailed record drill-down through modal popups, and direct links to open items…',
    "author": 'Marco Rocca',
    "tags": ['sharepoint', 'microsoft_365', 'lists', 'report', 'html'],
    "category": 'integrations',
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
        "upstream_slug": 'sharepoint-list-insight-report-generator',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/sharepoint-list-insight-report-generator/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd29318f137e0a5ca',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:report'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class SharepointListInsightReportGenerator(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SharepointListInsightReportGenerator'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(SharepointListInsightReportGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
