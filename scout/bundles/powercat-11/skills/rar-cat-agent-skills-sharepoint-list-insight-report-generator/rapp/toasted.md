---
name: "rar-cat-agent-skills-sharepoint-list-insight-report-generator"
description: "Points to \"SharePoint List Insight Report Generator\" in \"CAT Agent Skills\" and doesn't do it itself: Automatically discovers and validates a SharePoint list within a connected knowledge source, analyzes its structure and data, identifies key business insights, and generates a downloadable interactive HTML report. The report includes dynamic filters, interactive charts, sortable and searchable tables with pagination, detailed record drill-down through modal popups, and direct links to open items\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sharepoint_list_insight_report_generator", "rar_sha256": "dac1e7395e4752799f9bbd9ae99fa977650f54ffca9c5c2b9355f91ffd948ffc", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Marco Rocca", "tags": ["sharepoint", "microsoft_365", "lists", "report", "html"]}
---

SharePoint List Insight Report Generator — Points to "SharePoint List Insight Report Generator" in "CAT Agent Skills" and doesn't do it itself: Automatically discovers and validates a SharePoint list within a connected knowledge source, analyzes its structure and data, identifies key business insights, and generates a downloadable interactive HTML report. The report includes dynamic filters, interactive charts, sortable and searchable tables with pagination, detailed record drill-down through modal popups, and direct links to open items…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_list_insight_report_generator_agent.py` and embedded as the fenced Python below (sha256 dac1e7395e475279…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_list_insight_report_generator_agent.py` first:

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
SharePoint List Insight Report Generator — Points to "SharePoint List Insight Report Generator" in "CAT Agent Skills" and doesn't do it itself: Automatically discovers and validates a SharePoint list within a connected knowledge source, analyzes its structure and data, identifies key business insights, and generates a downloadable interactive HTML report. The report includes dynamic filters, interactive charts, sortable and searchable tables with pagination, detailed record drill-down through modal popups, and direct links to open items…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'SharePoint List Insight Report Generator',
    "description": 'Points to "SharePoint List Insight Report Generator" in "CAT Agent Skills" and doesn\'t do it itself: Automatically discovers and validates a SharePoint list within a connected knowledge source, analyzes its structure and data, identifies key business insights, and generates a downloadable interactive HTML report. The report includes dynamic filters, interactive charts, sortable and searchable tables with pagination, detailed record drill-down through modal popups, and direct links to open items…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(SharepointListInsightReportGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
