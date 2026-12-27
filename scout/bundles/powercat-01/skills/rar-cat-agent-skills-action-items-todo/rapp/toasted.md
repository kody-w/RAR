---
name: "rar-cat-agent-skills-action-items-todo"
description: "Watches your Teams chats, meeting transcripts, and Outlook mail for things people actually asked you to do, and files each one as a Microsoft To Do task with a due date, priority, and source link."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/action_items_todo", "rar_sha256": "ad543970d4bf66e9e2f357b49a73f3e8431b4215a8148c2f6d494044d95f9698", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Matteo Pagani", "tags": ["productivity", "automation", "tasks", "teams", "email", "meetings", "microsoft_365", "action_items"]}
---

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
