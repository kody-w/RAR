---
name: "rar-aibast-library-solution-design-review"
description: "Help architects draft and self-check a solution design document before the architecture review board: intake of the template, discovery notes and initiative brief, an architecture vision, the current-state baseline, the non-functional requirements matrix with owners and gaps, the target design with its inventory changes, and a readiness check with a confidence score and severity-ranked gaps. The\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/solution_design_review", "rar_sha256": "3e0c2b01dd3f95a2700d5d9982042004a5f220a5745643761986751e26b37573", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["architecture", "solution_design", "design_review", "non_functional_requirements", "professional_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/solution_design_review`. The original RAPP
agent is preserved byte-for-byte in `solution_design_review_agent.py` and in the RCI capsule.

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
