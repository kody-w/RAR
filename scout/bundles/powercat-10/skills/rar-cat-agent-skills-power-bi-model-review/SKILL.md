---
name: "rar-cat-agent-skills-power-bi-model-review"
description: "Review a Power BI or Analysis Services semantic model (TMDL, BIM/JSON, or a pasted table/measure list) for relationship, DAX, date-handling, and naming issues, with corrected DAX for anything flagged."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_bi_model_review", "rar_sha256": "1d595d7c646f207b30bd882acf67c918b793dd6b4a13e3cf059ff8489796c400", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Tim Karlsson", "tags": ["power_bi", "dax", "semantic_model", "data", "review", "fabric"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/power_bi_model_review`. The original RAPP
agent is preserved byte-for-byte in `power_bi_model_review_agent.py` and in the RCI capsule.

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
