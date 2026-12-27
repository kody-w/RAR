---
name: "rar-cat-agent-skills-copilot-studio-test-planner"
description: "Reads an exported Copilot Studio agent and generates a graded, runnable test suite (happy-path, paraphrase, disambiguation, negative, knowledge-grounding, multilingual, and safety cases) plus a regression set, ready to run in the free Copilot Studio test panel."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_test_planner", "rar_sha256": "1b2316c4b9d554b1ad289bbf6b06edaa611e81c340f0a41eec62284b6661886d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Elliot Margot", "tags": ["qa", "eval", "regression", "agent"]}
---

Copilot Studio Test Planner — Reads an exported Copilot Studio agent and generates a graded, runnable test suite (happy-path, paraphrase, disambiguation, negative, knowledge-grounding, multilingual, and safety cases) plus a regression set, ready to run in the free Copilot Studio test panel.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_test_planner_agent.py` and embedded as the fenced Python below (sha256 1b2316c4b9d554b1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_test_planner_agent.py` first:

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
Copilot Studio Test Planner — Reads an exported Copilot Studio agent and generates a graded, runnable test suite (happy-path, paraphrase, disambiguation, negative, knowledge-grounding, multilingual, and safety cases) plus a regression set, ready to run in the free Copilot Studio test panel.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Copilot Studio Test Planner',
    "description": 'Reads an exported Copilot Studio agent and generates a graded, runnable test suite (happy-path, paraphrase, disambiguation, negative, knowledge-grounding, multilingual, and safety cases) plus a regression set, ready to run in the free Copilot Studio test panel.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(CopilotStudioTestPlanner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
