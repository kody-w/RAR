---
name: "rar-cat-agent-skills-agent-harness-explorer"
description: "Points to \"Agent Harness Explorer\" in \"CAT Agent Skills\" and doesn't do it itself: Discover, document, and monitor what the agent harness can do \u2014 Python libraries, tools, MCP servers, and runtime capabilities \u2014 with repeatable, comparable snapshots."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_harness_explorer", "rar_sha256": "612d5feff93d9a2696069852d8ae00b1197a1626407a0a4a35021e826cbf4a40", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Chris Garty and Andrew Hess", "tags": ["diagnostics", "runtime", "python", "capabilities", "snapshots", "scripts"]}
---

Agent Harness Explorer — Points to "Agent Harness Explorer" in "CAT Agent Skills" and doesn't do it itself: Discover, document, and monitor what the agent harness can do — Python libraries, tools, MCP servers, and runtime capabilities — with repeatable, comparable snapshots.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_harness_explorer_agent.py` and embedded as the fenced Python below (sha256 612d5feff93d9a26…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_harness_explorer_agent.py` first:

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
Agent Harness Explorer — Points to "Agent Harness Explorer" in "CAT Agent Skills" and doesn't do it itself: Discover, document, and monitor what the agent harness can do — Python libraries, tools, MCP servers, and runtime capabilities — with repeatable, comparable snapshots.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (diagnose), made from the metadata we index.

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
    "version": '2.1.4',
    "display_name": 'Agent Harness Explorer',
    "description": 'Points to "Agent Harness Explorer" in "CAT Agent Skills" and doesn\'t do it itself: Discover, document, and monitor what the agent harness can do — Python libraries, tools, MCP servers, and runtime capabilities — with repeatable, comparable snapshots.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AgentHarnessExplorer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
