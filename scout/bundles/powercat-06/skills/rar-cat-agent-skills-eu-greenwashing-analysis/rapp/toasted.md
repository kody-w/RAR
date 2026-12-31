---
name: "rar-cat-agent-skills-eu-greenwashing-analysis"
description: "Points to \"EU Greenwashing Analysis\" in \"CAT Agent Skills\" and doesn't do it itself: Detect greenwashing in product descriptions, marketing copy, and catalog entries against EU Directive 2024/825 and the Green Claims Directive. Returns a structured per-claim findings report with risk levels, regulation references, and recommended corrections."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/eu_greenwashing_analysis", "rar_sha256": "228d777372aa27f56b6f548fa78702f496ea28945768dc8e76fd6fdf03f183de", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Remi Dyon", "tags": ["compliance", "sustainability", "greenwashing", "eu_regulation", "marketing_review", "esg"]}
---

EU Greenwashing Analysis — Points to "EU Greenwashing Analysis" in "CAT Agent Skills" and doesn't do it itself: Detect greenwashing in product descriptions, marketing copy, and catalog entries against EU Directive 2024/825 and the Green Claims Directive. Returns a structured per-claim findings report with risk levels, regulation references, and recommended corrections.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/eu-greenwashing-analysis/
  Upstream author: Remi Dyon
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `eu_greenwashing_analysis_agent.py` and embedded as the fenced Python below (sha256 228d777372aa27f5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `eu_greenwashing_analysis_agent.py` first:

```bash
python3 eu_greenwashing_analysis_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 eu_greenwashing_analysis_agent.py   # or on stdin
python3 eu_greenwashing_analysis_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/eu_greenwashing_analysis_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/eu_greenwashing_analysis_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/eu_greenwashing_analysis/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
EU Greenwashing Analysis — Points to "EU Greenwashing Analysis" in "CAT Agent Skills" and doesn't do it itself: Detect greenwashing in product descriptions, marketing copy, and catalog entries against EU Directive 2024/825 and the Green Claims Directive. Returns a structured per-claim findings report with risk levels, regulation references, and recommended corrections.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/eu-greenwashing-analysis/
  Upstream author: Remi Dyon
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/eu_greenwashing_analysis',
    "version": '3.0.4',
    "display_name": 'EU Greenwashing Analysis',
    "description": 'Points to "EU Greenwashing Analysis" in "CAT Agent Skills" and doesn\'t do it itself: Detect greenwashing in product descriptions, marketing copy, and catalog entries against EU Directive 2024/825 and the Green Claims Directive. Returns a structured per-claim findings report with risk levels, regulation references, and recommended corrections.',
    "author": 'Remi Dyon',
    "tags": ['compliance', 'sustainability', 'greenwashing', 'eu_regulation', 'marketing_review', 'esg'],
    "category": 'general',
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
        "upstream_slug": 'eu-greenwashing-analysis',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/eu-greenwashing-analysis/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '78d448452d472d86',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:compliance', 'word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EuGreenwashingAnalysis(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EuGreenwashingAnalysis'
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
    print(EuGreenwashingAnalysis().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
