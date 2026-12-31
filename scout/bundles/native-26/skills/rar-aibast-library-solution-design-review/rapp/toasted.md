---
name: "rar-aibast-library-solution-design-review"
description: "Points to \"Solution Design Review Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Help architects draft and self-check a solution design document before the architecture review board: intake of the template, discovery notes and initiative brief, an architecture vision, the current-state baseline, the non-functional requirements matrix with owners and gaps, the target design with its inventory changes, and a readiness check with a confidence score and severity-ranked gaps. The\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/solution_design_review", "rar_sha256": "cf45040c6f27e01da61269f11261bb060f4ab942cccf2a88f9d5ba5c2325345a", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["architecture", "solution_design", "design_review", "non_functional_requirements", "professional_services"]}
---

Solution Design Review Agent — Points to "Solution Design Review Agent" in "AIBAST Agents Library" and doesn't do it itself: Help architects draft and self-check a solution design document before the architecture review board: intake of the template, discovery notes and initiative brief, an architecture vision, the current-state baseline, the non-functional requirements matrix with owners and gaps, the target design with its inventory changes, and a readiness check with a confidence score and severity-ranked gaps. The…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `solution_design_review_agent.py` and embedded as the fenced Python below (sha256 cf45040c6f27e01d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `solution_design_review_agent.py` first:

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
Solution Design Review Agent — Points to "Solution Design Review Agent" in "AIBAST Agents Library" and doesn't do it itself: Help architects draft and self-check a solution design document before the architecture review board: intake of the template, discovery notes and initiative brief, an architecture vision, the current-state baseline, the non-functional requirements matrix with owners and gaps, the target design with its inventory changes, and a readiness check with a confidence score and severity-ranked gaps. The…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Solution Design Review Agent',
    "description": 'Points to "Solution Design Review Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Help architects draft and self-check a solution design document before the architecture review board: intake of the template, discovery notes and initiative brief, an architecture vision, the current-state baseline, the non-functional requirements matrix with owners and gaps, the target design with its inventory changes, and a readiness check with a confidence score and severity-ranked gaps. The…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(SolutionDesignReview().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
