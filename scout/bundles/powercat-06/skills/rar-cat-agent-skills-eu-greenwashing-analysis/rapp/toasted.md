---
name: "rar-cat-agent-skills-eu-greenwashing-analysis"
description: "Detect greenwashing in product descriptions, marketing copy, and catalog entries against EU Directive 2024/825 and the Green Claims Directive. Returns a structured per-claim findings report with risk levels, regulation references, and recommended corrections."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/eu_greenwashing_analysis", "rar_sha256": "f3c2704b39c7ac89feb9f06ed197b4136cbe8492e1a7a8cd4aa328022eb81ef8", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Remi Dyon", "tags": ["compliance", "sustainability", "greenwashing", "eu_regulation", "marketing_review", "esg"]}
---

EU Greenwashing Analysis — Detect greenwashing in product descriptions, marketing copy, and catalog entries against EU Directive 2024/825 and the Green Claims Directive. Returns a structured per-claim findings report with risk levels, regulation references, and recommended corrections.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `eu_greenwashing_analysis_agent.py` and embedded as the fenced Python below (sha256 f3c2704b39c7ac89…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `eu_greenwashing_analysis_agent.py` first:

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
EU Greenwashing Analysis — Detect greenwashing in product descriptions, marketing copy, and catalog entries against EU Directive 2024/825 and the Green Claims Directive. Returns a structured per-claim findings report with risk levels, regulation references, and recommended corrections.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'EU Greenwashing Analysis',
    "description": 'Detect greenwashing in product descriptions, marketing copy, and catalog entries against EU Directive 2024/825 and the Green Claims Directive. Returns a structured per-claim findings report with risk levels, regulation references, and recommended corrections.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(EuGreenwashingAnalysis().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
