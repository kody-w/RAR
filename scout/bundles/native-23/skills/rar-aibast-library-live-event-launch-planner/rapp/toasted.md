---
name: "rar-aibast-library-live-event-launch-planner"
description: "Points to \"Live Event Launch Planner Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Help live operations, community and marketing teams launch a seasonal in-game event from one plan built on a synthetic snapshot: the launch timeline with every milestone to launch day, the readiness checklist across teams with owners and status, the player announcement with its approval and publishing permission, and a summary of late, missing and blocked work. The agent never publishes an announ\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/live_event_launch_planner", "rar_sha256": "015c739ce04444da768ad75d1358820c1acc4165ed34eda2cbd69693b534bcc7", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["gaming", "live_operations", "community", "event_launch", "readiness"]}
---

Live Event Launch Planner Agent — Points to "Live Event Launch Planner Agent" in "AIBAST Agents Library" and doesn't do it itself: Help live operations, community and marketing teams launch a seasonal in-game event from one plan built on a synthetic snapshot: the launch timeline with every milestone to launch day, the readiness checklist across teams with owners and status, the player announcement with its approval and publishing permission, and a summary of late, missing and blocked work. The agent never publishes an announ…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `live_event_launch_planner_agent.py` and embedded as the fenced Python below (sha256 015c739ce04444da…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `live_event_launch_planner_agent.py` first:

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
Live Event Launch Planner Agent — Points to "Live Event Launch Planner Agent" in "AIBAST Agents Library" and doesn't do it itself: Help live operations, community and marketing teams launch a seasonal in-game event from one plan built on a synthetic snapshot: the launch timeline with every milestone to launch day, the readiness checklist across teams with owners and status, the player announcement with its approval and publishing permission, and a summary of late, missing and blocked work. The agent never publishes an announ…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Live Event Launch Planner Agent',
    "description": 'Points to "Live Event Launch Planner Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Help live operations, community and marketing teams launch a seasonal in-game event from one plan built on a synthetic snapshot: the launch timeline with every milestone to launch day, the readiness checklist across teams with owners and status, the player announcement with its approval and publishing permission, and a summary of late, missing and blocked work. The agent never publishes an announ…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(LiveEventLaunchPlanner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
