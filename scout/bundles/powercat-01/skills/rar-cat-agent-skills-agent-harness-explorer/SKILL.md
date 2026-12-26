---
name: "rar-cat-agent-skills-agent-harness-explorer"
description: "Discover, document, and monitor what the agent harness can do \u2014 Python libraries, tools, MCP servers, and runtime capabilities \u2014 with repeatable, comparable snapshots."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_harness_explorer", "rar_sha256": "70159f6ee5b1a6dabebdf55d3b9ae9fafa338fbd06dab27d1ee8b6e420260bc9", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Chris Garty and Andrew Hess", "tags": ["diagnostics", "runtime", "python", "capabilities", "snapshots", "scripts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/agent_harness_explorer`. The original RAPP
agent is preserved byte-for-byte in `agent_harness_explorer_agent.py` and in the RCI capsule.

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

Agent Harness Explorer — Discover, document, and monitor what the agent harness can do — Python libraries, tools, MCP servers, and runtime capabilities — with repeatable, comparable snapshots.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-harness-explorer/
  Upstream author: Chris Garty and Andrew Hess
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "environment": {
      "description": "Optional. Where it happens, and where it does not.",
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
      "description": "The symptom \u2014 what was observed, not what you think caused it.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_harness_explorer_agent.py` and embedded as the fenced Python below (sha256 70159f6ee5b1a6da…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_harness_explorer_agent.py` first:

```bash
python3 agent_harness_explorer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_harness_explorer_agent.py   # or on stdin
python3 agent_harness_explorer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agent_harness_explorer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_harness_explorer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agent_harness_explorer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent Harness Explorer — Discover, document, and monitor what the agent harness can do — Python libraries, tools, MCP servers, and runtime capabilities — with repeatable, comparable snapshots.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a diagnose capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-harness-explorer/
  Upstream author: Chris Garty and Andrew Hess
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agent_harness_explorer',
    "version": '2.1.3',
    "display_name": 'Agent Harness Explorer',
    "description": 'Discover, document, and monitor what the agent harness can do — Python libraries, tools, MCP servers, and runtime capabilities — with repeatable, comparable snapshots.',
    "author": 'Chris Garty and Andrew Hess',
    "tags": ['diagnostics', 'runtime', 'python', 'capabilities', 'snapshots', 'scripts'],
    "category": 'devtools',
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
        "upstream_slug": 'agent-harness-explorer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agent-harness-explorer/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8f732e67e5765a77',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork', 'Scout'],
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
_SPEC = {'archetype': 'diagnose', 'checks': ['The symptom is recorded separately from any theory about it.', 'A reliable reproduction exists.', 'Causation was demonstrated by toggling it, not inferred from correlation.', 'A regression check now covers the failure.'], 'confidence': 0.571, 'deliverable': 'A diagnosis: observed symptom, reproduction, the boundary that isolated it, demonstrated cause, fix, and the check that pins it.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'environment': 'Optional. Where it happens, and where it does not.', 'subject': 'The symptom — what was observed, not what you think caused it.'}, 'refined_by': 'rules', 'signals': ['tag:diagnostics', 'tag:runtime'], 'steps': ['Separate the symptom from the theory. Write down only what was observed, with timestamps.', 'Establish a reliable reproduction. An intermittent bug you cannot trigger is not yet being debugged, it is being guessed at.', 'Find the boundary: the nearest case that works and the nearest that fails. The cause lives between them.', 'Bisect that gap, changing one variable at a time.', 'Confirm the cause by making the failure appear and disappear on demand.', 'Fix the cause, then add the check that would have caught it — otherwise it returns under a different symptom.'], 'subject_label': 'symptom to diagnose', 'verb': 'Diagnose'}


class AgentHarnessExplorer(BasicAgent):
    """Diagnose agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgentHarnessExplorer'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'environment': {'description': 'Optional. Where it happens, and where it does not.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The symptom — what was observed, not what you think caused it.', 'type': 'string'}},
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
    print(AgentHarnessExplorer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
