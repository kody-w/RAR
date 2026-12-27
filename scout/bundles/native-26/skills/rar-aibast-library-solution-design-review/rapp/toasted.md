---
name: "rar-aibast-library-solution-design-review"
description: "Help architects draft and self-check a solution design document before the architecture review board: intake of the template, discovery notes and initiative brief, an architecture vision, the current-state baseline, the non-functional requirements matrix with owners and gaps, the target design with its inventory changes, and a readiness check with a confidence score and severity-ranked gaps. The\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/solution_design_review", "rar_sha256": "3e0c2b01dd3f95a2700d5d9982042004a5f220a5745643761986751e26b37573", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["architecture", "solution_design", "design_review", "non_functional_requirements", "professional_services"]}
---

Solution Design Review Agent — Help architects draft and self-check a solution design document before the architecture review board: intake of the template, discovery notes and initiative brief, an architecture vision, the current-state baseline, the non-functional requirements matrix with owners and gaps, the target design with its inventory changes, and a readiness check with a confidence score and severity-ranked gaps. The…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/solution_design_review_stack/solution_design_review_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `solution_design_review_agent.py` and embedded as the fenced Python below (sha256 3e0c2b01dd3f95a2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `solution_design_review_agent.py` first:

```bash
python3 solution_design_review_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 solution_design_review_agent.py   # or on stdin
python3 solution_design_review_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/solution_design_review_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/solution_design_review_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/solution_design_review/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Solution Design Review Agent — Help architects draft and self-check a solution design document before the architecture review board: intake of the template, discovery notes and initiative brief, an architecture vision, the current-state baseline, the non-functional requirements matrix with owners and gaps, the target design with its inventory changes, and a readiness check with a confidence score and severity-ranked gaps. The…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/solution_design_review_stack/solution_design_review_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/solution_design_review',
    "version": '3.0.0',
    "display_name": 'Solution Design Review Agent',
    "description": 'Help architects draft and self-check a solution design document before the architecture review board: intake of the template, discovery notes and initiative brief, an architecture vision, the current-state baseline, the non-functional requirements matrix with owners and gaps, the target design with its inventory changes, and a readiness check with a confidence score and severity-ranked gaps. The…',
    "author": 'AIBAST',
    "tags": ['architecture', 'solution_design', 'design_review', 'non_functional_requirements', 'professional_services'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'solution-design-review',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/solution_design_review_stack/solution_design_review_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'b66df2959e17ec6e',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/professional_services_stacks/solution_design_review_stack/solution_design_review_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.429, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:architecture', 'word:design'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class SolutionDesignReview(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SolutionDesignReview'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(SolutionDesignReview().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
