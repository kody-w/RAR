---
name: "rar-cat-agent-skills-copilot-studio-test-planner"
description: "Reads an exported Copilot Studio agent and generates a graded, runnable test suite (happy-path, paraphrase, disambiguation, negative, knowledge-grounding, multilingual, and safety cases) plus a regression set, ready to run in the free Copilot Studio test panel."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_test_planner", "rar_sha256": "1b2316c4b9d554b1ad289bbf6b06edaa611e81c340f0a41eec62284b6661886d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Elliot Margot", "tags": ["qa", "eval", "regression", "agent"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_studio_test_planner`. The original RAPP
agent is preserved byte-for-byte in `copilot_studio_test_planner_agent.py` and in the RCI capsule.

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
