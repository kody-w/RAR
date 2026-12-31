---
name: "rar-cat-agent-skills-breathing-room"
description: "Points to \"Breathing Room\" in \"CAT Agent Skills\" and doesn't do it itself: Shows where your own week has room to breathe and where it does not, from your calendar and what you send: meeting density, back-to-back runs, deep-work blocks, evenings and weekends, and the load already building three to ten days out. When a day or a coming week is overloaded it points to the most movable meetings, and it recognises time off rather than reading it as a quiet week. Reports on yo\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/breathing_room", "rar_sha256": "d02985e893ab6b0f5c0a48c53b233c3840f3ddbbf46d50fbcc8f4abfadb83897", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.5", "author": "Allan De Castro", "tags": ["calendar", "workload", "focus", "work_life_balance", "meetings", "deep_work", "self_service"]}
---

Breathing Room — Points to "Breathing Room" in "CAT Agent Skills" and doesn't do it itself: Shows where your own week has room to breathe and where it does not, from your calendar and what you send: meeting density, back-to-back runs, deep-work blocks, evenings and weekends, and the load already building three to ten days out. When a day or a coming week is overloaded it points to the most movable meetings, and it recognises time off rather than reading it as a quiet week. Reports on yo…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/breathing-room/
  Upstream author: Allan De Castro
  Upstream version: 1.1.1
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `breathing_room_agent.py` and embedded as the fenced Python below (sha256 d02985e893ab6b0f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `breathing_room_agent.py` first:

```bash
python3 breathing_room_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 breathing_room_agent.py   # or on stdin
python3 breathing_room_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/breathing_room_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/breathing_room_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/breathing_room/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Breathing Room — Points to "Breathing Room" in "CAT Agent Skills" and doesn't do it itself: Shows where your own week has room to breathe and where it does not, from your calendar and what you send: meeting density, back-to-back runs, deep-work blocks, evenings and weekends, and the load already building three to ten days out. When a day or a coming week is overloaded it points to the most movable meetings, and it recognises time off rather than reading it as a quiet week. Reports on yo…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/breathing-room/
  Upstream author: Allan De Castro
  Upstream version: 1.1.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/breathing_room',
    "version": '3.1.5',
    "display_name": 'Breathing Room',
    "description": 'Points to "Breathing Room" in "CAT Agent Skills" and doesn\'t do it itself: Shows where your own week has room to breathe and where it does not, from your calendar and what you send: meeting density, back-to-back runs, deep-work blocks, evenings and weekends, and the load already building three to ten days out. When a day or a coming week is overloaded it points to the most movable meetings, and it recognises time off rather than reading it as a quiet week. Reports on yo…',
    "author": 'Allan De Castro',
    "tags": ['calendar', 'workload', 'focus', 'work_life_balance', 'meetings', 'deep_work', 'self_service'],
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
        "upstream_slug": 'breathing-room',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/breathing-room/',
        "upstream_version": '1.1.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2167ab95610dc4b9',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout'],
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


class BreathingRoom(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BreathingRoom'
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
    print(BreathingRoom().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
