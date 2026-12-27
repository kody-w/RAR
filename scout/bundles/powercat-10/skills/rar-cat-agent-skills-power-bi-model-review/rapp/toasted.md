---
name: "rar-cat-agent-skills-power-bi-model-review"
description: "Review a Power BI or Analysis Services semantic model (TMDL, BIM/JSON, or a pasted table/measure list) for relationship, DAX, date-handling, and naming issues, with corrected DAX for anything flagged."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_bi_model_review", "rar_sha256": "1d595d7c646f207b30bd882acf67c918b793dd6b4a13e3cf059ff8489796c400", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Tim Karlsson", "tags": ["power_bi", "dax", "semantic_model", "data", "review", "fabric"]}
---

Power BI Model Review — Review a Power BI or Analysis Services semantic model (TMDL, BIM/JSON, or a pasted table/measure list) for relationship, DAX, date-handling, and naming issues, with corrected DAX for anything flagged.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-bi-model-review/
  Upstream author: Tim Karlsson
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
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_bi_model_review_agent.py` and embedded as the fenced Python below (sha256 1d595d7c646f207b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_bi_model_review_agent.py` first:

```bash
python3 power_bi_model_review_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 power_bi_model_review_agent.py   # or on stdin
python3 power_bi_model_review_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/power_bi_model_review_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/power_bi_model_review_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/power_bi_model_review/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Power BI Model Review — Review a Power BI or Analysis Services semantic model (TMDL, BIM/JSON, or a pasted table/measure list) for relationship, DAX, date-handling, and naming issues, with corrected DAX for anything flagged.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-bi-model-review/
  Upstream author: Tim Karlsson
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/power_bi_model_review',
    "version": '3.0.3',
    "display_name": 'Power BI Model Review',
    "description": 'Review a Power BI or Analysis Services semantic model (TMDL, BIM/JSON, or a pasted table/measure list) for relationship, DAX, date-handling, and naming issues, with corrected DAX for anything flagged.',
    "author": 'Tim Karlsson',
    "tags": ['power_bi', 'dax', 'semantic_model', 'data', 'review', 'fabric'],
    "category": 'pipeline',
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
        "upstream_slug": 'power-bi-model-review',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/power-bi-model-review/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '17f5fccc7ec3c1c7',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork', 'Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:review', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PowerBiModelReview(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PowerBiModelReview'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(PowerBiModelReview().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
