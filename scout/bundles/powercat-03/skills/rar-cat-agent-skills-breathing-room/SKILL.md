---
name: "rar-cat-agent-skills-breathing-room"
description: "Shows where your own week has room to breathe and where it does not, from your calendar and what you send: meeting density, back-to-back runs, deep-work blocks, evenings and weekends, and the load already building three to ten days out. When a day or a coming week is overloaded it points to the most movable meetings, and it recognises time off rather than reading it as a quiet week. Reports on yo\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/breathing_room", "rar_sha256": "916bdb243e6361d219da0850b48f7d00f48184d386af027edee51ae423a634f5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.4", "author": "Allan De Castro", "tags": ["calendar", "workload", "focus", "work_life_balance", "meetings", "deep_work", "self_service"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/breathing_room`. The original RAPP
agent is preserved byte-for-byte in `breathing_room_agent.py` and in the RCI capsule.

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
