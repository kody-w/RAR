---
name: "rar-cat-agent-skills-eu-greenwashing-analysis"
description: "Detect greenwashing in product descriptions, marketing copy, and catalog entries against EU Directive 2024/825 and the Green Claims Directive. Returns a structured per-claim findings report with risk levels, regulation references, and recommended corrections."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/eu_greenwashing_analysis", "rar_sha256": "f3c2704b39c7ac89feb9f06ed197b4136cbe8492e1a7a8cd4aa328022eb81ef8", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Remi Dyon", "tags": ["compliance", "sustainability", "greenwashing", "eu_regulation", "marketing_review", "esg"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/eu_greenwashing_analysis`. The original RAPP
agent is preserved byte-for-byte in `eu_greenwashing_analysis_agent.py` and in the RCI capsule.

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
