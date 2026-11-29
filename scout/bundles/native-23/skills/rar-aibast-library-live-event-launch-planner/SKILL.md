---
name: "rar-aibast-library-live-event-launch-planner"
description: "Help live operations, community and marketing teams launch a seasonal in-game event from one plan built on a synthetic snapshot: the launch timeline with every milestone to launch day, the readiness checklist across teams with owners and status, the player announcement with its approval and publishing permission, and a summary of late, missing and blocked work. The agent never publishes an announ\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/live_event_launch_planner", "rar_sha256": "e4d45ba5bcb863a74756ba221ce6fca08c865110b666b7cc5f35192a3fb8190d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["gaming", "live_operations", "community", "event_launch", "readiness"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/live_event_launch_planner`. The original RAPP
agent is preserved byte-for-byte in `live_event_launch_planner_agent.py` and in the RCI capsule.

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

Live Event Launch Planner Agent — Help live operations, community and marketing teams launch a seasonal in-game event from one plan built on a synthetic snapshot: the launch timeline with every milestone to launch day, the readiness checklist across teams with owners and status, the player announcement with its approval and publishing permission, and a summary of late, missing and blocked work. The agent never publishes an announ…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/live_event_launch_planner_stack/live_event_launch_planner_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `live_event_launch_planner_agent.py` and embedded as the fenced Python below (sha256 e4d45ba5bcb863a7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `live_event_launch_planner_agent.py` first:

```bash
python3 live_event_launch_planner_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 live_event_launch_planner_agent.py   # or on stdin
python3 live_event_launch_planner_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/live_event_launch_planner_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/live_event_launch_planner_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/live_event_launch_planner/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Live Event Launch Planner Agent — Help live operations, community and marketing teams launch a seasonal in-game event from one plan built on a synthetic snapshot: the launch timeline with every milestone to launch day, the readiness checklist across teams with owners and status, the player announcement with its approval and publishing permission, and a summary of late, missing and blocked work. The agent never publishes an announ…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/live_event_launch_planner_stack/live_event_launch_planner_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/live_event_launch_planner',
    "version": '3.0.0',
    "display_name": 'Live Event Launch Planner Agent',
    "description": 'Help live operations, community and marketing teams launch a seasonal in-game event from one plan built on a synthetic snapshot: the launch timeline with every milestone to launch day, the readiness checklist across teams with owners and status, the player announcement with its approval and publishing permission, and a summary of late, missing and blocked work. The agent never publishes an announ…',
    "author": 'AIBAST',
    "tags": ['gaming', 'live_operations', 'community', 'event_launch', 'readiness'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'live-event-launch-planner',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/telecom_media_gaming_stacks/live_event_launch_planner_stack/live_event_launch_planner_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '435965ec4a9349c2',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/telecom_media_gaming_stacks/live_event_launch_planner_stack/live_event_launch_planner_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class LiveEventLaunchPlanner(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LiveEventLaunchPlanner'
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
    print(LiveEventLaunchPlanner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
