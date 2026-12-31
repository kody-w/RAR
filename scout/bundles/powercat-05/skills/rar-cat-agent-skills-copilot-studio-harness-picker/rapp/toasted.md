---
name: "rar-cat-agent-skills-copilot-studio-harness-picker"
description: "Points to \"Copilot Studio Harness Picker\" in \"CAT Agent Skills\" and doesn't do it itself: Choose the right Copilot Studio harness and build shape; in Cowork, use GPT-5.6 with High effort for Detailed mode, Claude Opus 5 as fallback, or Auto for Quick mode."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_harness_picker", "rar_sha256": "2e9aa23ed22536f0a4e61cda1e0ba534c95d85c0dbfd39cce8055e74cc0c9f1b", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.4", "author": "Liam O'Grady", "tags": ["copilot_studio", "cowork", "architecture", "agent_design", "governance", "licensing"]}
---

Copilot Studio Harness Picker — Points to "Copilot Studio Harness Picker" in "CAT Agent Skills" and doesn't do it itself: Choose the right Copilot Studio harness and build shape; in Cowork, use GPT-5.6 with High effort for Detailed mode, Claude Opus 5 as fallback, or Auto for Quick mode.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-harness-picker/
  Upstream author: Liam O'Grady
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_harness_picker_agent.py` and embedded as the fenced Python below (sha256 2e9aa23ed22536f0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_harness_picker_agent.py` first:

```bash
python3 copilot_studio_harness_picker_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_harness_picker_agent.py   # or on stdin
python3 copilot_studio_harness_picker_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_studio_harness_picker_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_harness_picker_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_studio_harness_picker/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio Harness Picker — Points to "Copilot Studio Harness Picker" in "CAT Agent Skills" and doesn't do it itself: Choose the right Copilot Studio harness and build shape; in Cowork, use GPT-5.6 with High effort for Detailed mode, Claude Opus 5 as fallback, or Auto for Quick mode.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-harness-picker/
  Upstream author: Liam O'Grady
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_harness_picker',
    "version": '3.1.4',
    "display_name": 'Copilot Studio Harness Picker',
    "description": 'Points to "Copilot Studio Harness Picker" in "CAT Agent Skills" and doesn\'t do it itself: Choose the right Copilot Studio harness and build shape; in Cowork, use GPT-5.6 with High effort for Detailed mode, Claude Opus 5 as fallback, or Auto for Quick mode.',
    "author": "Liam O'Grady",
    "tags": ['copilot_studio', 'cowork', 'architecture', 'agent_design', 'governance', 'licensing'],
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
        "upstream_slug": 'copilot-studio-harness-picker',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-harness-picker/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2cfbe1a43cedec43',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.6, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:architecture', 'word:shape'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class CopilotStudioHarnessPicker(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioHarnessPicker'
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
    print(CopilotStudioHarnessPicker().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
