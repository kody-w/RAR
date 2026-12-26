---
name: "rar-cat-agent-skills-idea-refiner"
description: "Refines an existing plan, decision, or draft through relentless, branch-by-branch questioning. Grouped in batches of 2-5 with recommended answers, pulling facts from Work IQ where possible, until every part has been fully thought through."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/idea_refiner", "rar_sha256": "4301439aca611c354eae7d355090de66f64b635e834e87e33b822a909cb937e9", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Mathias Salomonsen", "tags": ["productivity", "planning", "decision_making", "refinement", "brainstorming"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/idea_refiner`. The original RAPP
agent is preserved byte-for-byte in `idea_refiner_agent.py` and in the RCI capsule.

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
