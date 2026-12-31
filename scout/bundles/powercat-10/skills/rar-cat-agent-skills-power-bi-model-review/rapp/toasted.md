---
name: "rar-cat-agent-skills-power-bi-model-review"
description: "Points to \"Power BI Model Review\" in \"CAT Agent Skills\" and doesn't do it itself: Review a Power BI or Analysis Services semantic model (TMDL, BIM/JSON, or a pasted table/measure list) for relationship, DAX, date-handling, and naming issues, with corrected DAX for anything flagged."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_bi_model_review", "rar_sha256": "577a6d83bdcf783f52265791168a55c685b27a289bcc3b98175ec7c9b646736e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Tim Karlsson", "tags": ["power_bi", "dax", "semantic_model", "data", "review", "fabric"]}
---

Power BI Model Review — Points to "Power BI Model Review" in "CAT Agent Skills" and doesn't do it itself: Review a Power BI or Analysis Services semantic model (TMDL, BIM/JSON, or a pasted table/measure list) for relationship, DAX, date-handling, and naming issues, with corrected DAX for anything flagged.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_bi_model_review_agent.py` and embedded as the fenced Python below (sha256 577a6d83bdcf783f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_bi_model_review_agent.py` first:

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
Power BI Model Review — Points to "Power BI Model Review" in "CAT Agent Skills" and doesn't do it itself: Review a Power BI or Analysis Services semantic model (TMDL, BIM/JSON, or a pasted table/measure list) for relationship, DAX, date-handling, and naming issues, with corrected DAX for anything flagged.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Power BI Model Review',
    "description": 'Points to "Power BI Model Review" in "CAT Agent Skills" and doesn\'t do it itself: Review a Power BI or Analysis Services semantic model (TMDL, BIM/JSON, or a pasted table/measure list) for relationship, DAX, date-handling, and naming issues, with corrected DAX for anything flagged.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(PowerBiModelReview().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
