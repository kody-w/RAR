---
name: "rar-cat-agent-skills-agent-harness-explorer"
description: "Discover, document, and monitor what the agent harness can do \u2014 Python libraries, tools, MCP servers, and runtime capabilities \u2014 with repeatable, comparable snapshots."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_harness_explorer", "rar_sha256": "70159f6ee5b1a6dabebdf55d3b9ae9fafa338fbd06dab27d1ee8b6e420260bc9", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Chris Garty and Andrew Hess", "tags": ["diagnostics", "runtime", "python", "capabilities", "snapshots", "scripts"]}
---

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
