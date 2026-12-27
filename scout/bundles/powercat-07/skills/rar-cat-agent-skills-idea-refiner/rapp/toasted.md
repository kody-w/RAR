---
name: "rar-cat-agent-skills-idea-refiner"
description: "Refines an existing plan, decision, or draft through relentless, branch-by-branch questioning. Grouped in batches of 2-5 with recommended answers, pulling facts from Work IQ where possible, until every part has been fully thought through."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/idea_refiner", "rar_sha256": "4301439aca611c354eae7d355090de66f64b635e834e87e33b822a909cb937e9", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Mathias Salomonsen", "tags": ["productivity", "planning", "decision_making", "refinement", "brainstorming"]}
---

Idea Refiner — Refines an existing plan, decision, or draft through relentless, branch-by-branch questioning. Grouped in batches of 2-5 with recommended answers, pulling facts from Work IQ where possible, until every part has been fully thought through.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/idea-refiner/
  Upstream author: Mathias Salomonsen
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `idea_refiner_agent.py` and embedded as the fenced Python below (sha256 4301439aca611c35…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `idea_refiner_agent.py` first:

```bash
python3 idea_refiner_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 idea_refiner_agent.py   # or on stdin
python3 idea_refiner_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/idea_refiner_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/idea_refiner_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/idea_refiner/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Idea Refiner — Refines an existing plan, decision, or draft through relentless, branch-by-branch questioning. Grouped in batches of 2-5 with recommended answers, pulling facts from Work IQ where possible, until every part has been fully thought through.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/idea-refiner/
  Upstream author: Mathias Salomonsen
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/idea_refiner',
    "version": '3.0.3',
    "display_name": 'Idea Refiner',
    "description": 'Refines an existing plan, decision, or draft through relentless, branch-by-branch questioning. Grouped in batches of 2-5 with recommended answers, pulling facts from Work IQ where possible, until every part has been fully thought through.',
    "author": 'Mathias Salomonsen',
    "tags": ['productivity', 'planning', 'decision_making', 'refinement', 'brainstorming'],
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
        "upstream_slug": 'idea-refiner',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/idea-refiner/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c2953430c0264e89',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.5, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:planning', 'word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class IdeaRefiner(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'IdeaRefiner'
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
    print(IdeaRefiner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
