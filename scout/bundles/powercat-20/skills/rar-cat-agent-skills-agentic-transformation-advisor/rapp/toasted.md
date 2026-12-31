---
name: "rar-cat-agent-skills-agentic-transformation-advisor"
description: "Points to \"Agentic Transformation Advisor\" in \"CAT Agent Skills\" and doesn't do it itself: Build a leader-ready agent adoption pack from Microsoft Learn's transformation patterns, maturity model and agentic Center of Excellence guidance."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agentic_transformation_advisor", "rar_sha256": "dc88e37ee0c12ca4df43c336cd3ac7307123cae12e8b837781327dbc3a3ca65c", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Manuela Pichler", "tags": ["agents", "adoption", "maturity_model", "center_of_excellence", "transformation", "strategy", "microsoft_learn"]}
---

Agentic Transformation Advisor — Points to "Agentic Transformation Advisor" in "CAT Agent Skills" and doesn't do it itself: Build a leader-ready agent adoption pack from Microsoft Learn's transformation patterns, maturity model and agentic Center of Excellence guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agentic-transformation-advisor/
  Upstream author: Manuela Pichler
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agentic_transformation_advisor_agent.py` and embedded as the fenced Python below (sha256 dc88e37ee0c12ca4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agentic_transformation_advisor_agent.py` first:

```bash
python3 agentic_transformation_advisor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agentic_transformation_advisor_agent.py   # or on stdin
python3 agentic_transformation_advisor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agentic_transformation_advisor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agentic_transformation_advisor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agentic_transformation_advisor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agentic Transformation Advisor — Points to "Agentic Transformation Advisor" in "CAT Agent Skills" and doesn't do it itself: Build a leader-ready agent adoption pack from Microsoft Learn's transformation patterns, maturity model and agentic Center of Excellence guidance.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agentic-transformation-advisor/
  Upstream author: Manuela Pichler
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agentic_transformation_advisor',
    "version": '3.0.2',
    "display_name": 'Agentic Transformation Advisor',
    "description": 'Points to "Agentic Transformation Advisor" in "CAT Agent Skills" and doesn\'t do it itself: Build a leader-ready agent adoption pack from Microsoft Learn\'s transformation patterns, maturity model and agentic Center of Excellence guidance.',
    "author": 'Manuela Pichler',
    "tags": ['agents', 'adoption', 'maturity_model', 'center_of_excellence', 'transformation', 'strategy', 'microsoft_learn'],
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
        "upstream_slug": 'agentic-transformation-advisor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agentic-transformation-advisor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fda5805e752ba5a8',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.5, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:strategy'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class AgenticTransformationAdvisor(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgenticTransformationAdvisor'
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
    print(AgenticTransformationAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
