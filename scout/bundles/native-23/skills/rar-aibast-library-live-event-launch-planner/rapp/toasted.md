---
name: "rar-aibast-library-live-event-launch-planner"
description: "Help live operations, community and marketing teams launch a seasonal in-game event from one plan built on a synthetic snapshot: the launch timeline with every milestone to launch day, the readiness checklist across teams with owners and status, the player announcement with its approval and publishing permission, and a summary of late, missing and blocked work. The agent never publishes an announ\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/live_event_launch_planner", "rar_sha256": "e4d45ba5bcb863a74756ba221ce6fca08c865110b666b7cc5f35192a3fb8190d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["gaming", "live_operations", "community", "event_launch", "readiness"]}
---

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
