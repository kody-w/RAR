---
name: "rar-cat-agent-skills-action-items-todo"
description: "Watches your Teams chats, meeting transcripts, and Outlook mail for things people actually asked you to do, and files each one as a Microsoft To Do task with a due date, priority, and source link."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/action_items_todo", "rar_sha256": "ad543970d4bf66e9e2f357b49a73f3e8431b4215a8148c2f6d494044d95f9698", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Matteo Pagani", "tags": ["productivity", "automation", "tasks", "teams", "email", "meetings", "microsoft_365", "action_items"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/action_items_todo`. The original RAPP
agent is preserved byte-for-byte in `action_items_todo_agent.py` and in the RCI capsule.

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

Action Items to To Do — Watches your Teams chats, meeting transcripts, and Outlook mail for things people actually asked you to do, and files each one as a Microsoft To Do task with a due date, priority, and source link.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/action-items-todo/
  Upstream author: Matteo Pagani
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `action_items_todo_agent.py` and embedded as the fenced Python below (sha256 ad543970d4bf66e9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `action_items_todo_agent.py` first:

```bash
python3 action_items_todo_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 action_items_todo_agent.py   # or on stdin
python3 action_items_todo_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/action_items_todo_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/action_items_todo_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/action_items_todo/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Action Items to To Do — Watches your Teams chats, meeting transcripts, and Outlook mail for things people actually asked you to do, and files each one as a Microsoft To Do task with a due date, priority, and source link.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/action-items-todo/
  Upstream author: Matteo Pagani
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/action_items_todo',
    "version": '3.0.3',
    "display_name": 'Action Items to To Do',
    "description": 'Watches your Teams chats, meeting transcripts, and Outlook mail for things people actually asked you to do, and files each one as a Microsoft To Do task with a due date, priority, and source link.',
    "author": 'Matteo Pagani',
    "tags": ['productivity', 'automation', 'tasks', 'teams', 'email', 'meetings', 'microsoft_365', 'action_items'],
    "category": 'productivity',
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
        "upstream_slug": 'action-items-todo',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/action-items-todo/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2213620b4b3550ec',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class ActionItemsTodo(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ActionItemsTodo'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(ActionItemsTodo().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
