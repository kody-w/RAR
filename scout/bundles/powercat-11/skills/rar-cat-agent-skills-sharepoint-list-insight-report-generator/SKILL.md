---
name: "rar-cat-agent-skills-sharepoint-list-insight-report-generator"
description: "Automatically discovers and validates a SharePoint list within a connected knowledge source, analyzes its structure and data, identifies key business insights, and generates a downloadable interactive HTML report. The report includes dynamic filters, interactive charts, sortable and searchable tables with pagination, detailed record drill-down through modal popups, and direct links to open items\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_list_insight_report_generator", "rar_sha256": "e95243b27ef1d9dff4fc9fc6287342061d00ed6d10580ef2c99f512c90c68166", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Marco Rocca", "tags": ["sharepoint", "microsoft_365", "lists", "report", "html"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/sharepoint_list_insight_report_generator`. The original RAPP
agent is preserved byte-for-byte in `sharepoint_list_insight_report_generator_agent.py` and in the RCI capsule.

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
