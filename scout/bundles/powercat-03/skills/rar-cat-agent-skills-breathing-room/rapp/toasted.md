---
name: "rar-cat-agent-skills-breathing-room"
description: "Shows where your own week has room to breathe and where it does not, from your calendar and what you send: meeting density, back-to-back runs, deep-work blocks, evenings and weekends, and the load already building three to ten days out. When a day or a coming week is overloaded it points to the most movable meetings, and it recognises time off rather than reading it as a quiet week. Reports on yo\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/breathing_room", "rar_sha256": "916bdb243e6361d219da0850b48f7d00f48184d386af027edee51ae423a634f5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.4", "author": "Allan De Castro", "tags": ["calendar", "workload", "focus", "work_life_balance", "meetings", "deep_work", "self_service"]}
---

Breathing Room — Shows where your own week has room to breathe and where it does not, from your calendar and what you send: meeting density, back-to-back runs, deep-work blocks, evenings and weekends, and the load already building three to ten days out. When a day or a coming week is overloaded it points to the most movable meetings, and it recognises time off rather than reading it as a quiet week. Reports on yo…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `breathing_room_agent.py` and embedded as the fenced Python below (sha256 916bdb243e6361d2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `breathing_room_agent.py` first:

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
Breathing Room — Shows where your own week has room to breathe and where it does not, from your calendar and what you send: meeting density, back-to-back runs, deep-work blocks, evenings and weekends, and the load already building three to ten days out. When a day or a coming week is overloaded it points to the most movable meetings, and it recognises time off rather than reading it as a quiet week. Reports on yo…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.1.4',
    "display_name": 'Breathing Room',
    "description": 'Shows where your own week has room to breathe and where it does not, from your calendar and what you send: meeting density, back-to-back runs, deep-work blocks, evenings and weekends, and the load already building three to ten days out. When a day or a coming week is overloaded it points to the most movable meetings, and it recognises time off rather than reading it as a quiet week. Reports on yo…',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(BreathingRoom().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
