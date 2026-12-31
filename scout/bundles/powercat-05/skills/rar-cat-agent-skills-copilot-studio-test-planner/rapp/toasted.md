---
name: "rar-cat-agent-skills-copilot-studio-test-planner"
description: "Points to \"Copilot Studio Test Planner\" in \"CAT Agent Skills\" and doesn't do it itself: Reads an exported Copilot Studio agent and generates a graded, runnable test suite (happy-path, paraphrase, disambiguation, negative, knowledge-grounding, multilingual, and safety cases) plus a regression set, ready to run in the free Copilot Studio test panel."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_test_planner", "rar_sha256": "1592f1ace919c3c5dd86600aa4663c305ad5c11b33c1a347a42ba2daec8dd9fa", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Elliot Margot", "tags": ["qa", "eval", "regression", "agent"]}
---

Copilot Studio Test Planner — Points to "Copilot Studio Test Planner" in "CAT Agent Skills" and doesn't do it itself: Reads an exported Copilot Studio agent and generates a graded, runnable test suite (happy-path, paraphrase, disambiguation, negative, knowledge-grounding, multilingual, and safety cases) plus a regression set, ready to run in the free Copilot Studio test panel.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-test-planner/
  Upstream author: Elliot Margot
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_test_planner_agent.py` and embedded as the fenced Python below (sha256 1592f1ace919c3c5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_test_planner_agent.py` first:

```bash
python3 copilot_studio_test_planner_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_test_planner_agent.py   # or on stdin
python3 copilot_studio_test_planner_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_studio_test_planner_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_test_planner_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_studio_test_planner/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio Test Planner — Points to "Copilot Studio Test Planner" in "CAT Agent Skills" and doesn't do it itself: Reads an exported Copilot Studio agent and generates a graded, runnable test suite (happy-path, paraphrase, disambiguation, negative, knowledge-grounding, multilingual, and safety cases) plus a regression set, ready to run in the free Copilot Studio test panel.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-test-planner/
  Upstream author: Elliot Margot
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_test_planner',
    "version": '3.0.4',
    "display_name": 'Copilot Studio Test Planner',
    "description": 'Points to "Copilot Studio Test Planner" in "CAT Agent Skills" and doesn\'t do it itself: Reads an exported Copilot Studio agent and generates a graded, runnable test suite (happy-path, paraphrase, disambiguation, negative, knowledge-grounding, multilingual, and safety cases) plus a regression set, ready to run in the free Copilot Studio test panel.',
    "author": 'Elliot Margot',
    "tags": ['qa', 'eval', 'regression', 'agent'],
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
        "upstream_slug": 'copilot-studio-test-planner',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-test-planner/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '5d3af18523f6eb9b',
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class CopilotStudioTestPlanner(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioTestPlanner'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(CopilotStudioTestPlanner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
