---
name: "rar-cat-agent-skills-inbox-triage"
description: "Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/inbox_triage", "rar_sha256": "048367890d4997ec717b36aa213b02aa6736ee205f8be3d8f7394739a1c5edcc", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Jagmeet Chabra (Microsoft)", "tags": ["productivity", "email", "inbox", "outlook", "cleanup", "triage"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/inbox_triage`. The original RAPP
agent is preserved byte-for-byte in `inbox_triage_agent.py` and in the RCI capsule.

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

Inbox Triage — Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/inbox-triage/
  Upstream author: Jagmeet Chabra (Microsoft)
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `inbox_triage_agent.py` and embedded as the fenced Python below (sha256 048367890d4997ec…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `inbox_triage_agent.py` first:

```bash
python3 inbox_triage_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 inbox_triage_agent.py   # or on stdin
python3 inbox_triage_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/inbox_triage_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/inbox_triage_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/inbox_triage/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Inbox Triage — Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/inbox-triage/
  Upstream author: Jagmeet Chabra (Microsoft)
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/inbox_triage',
    "version": '3.0.1',
    "display_name": 'Inbox Triage',
    "description": 'Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from.',
    "author": 'Jagmeet Chabra (Microsoft)',
    "tags": ['productivity', 'email', 'inbox', 'outlook', 'cleanup', 'triage'],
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
        "upstream_slug": 'inbox-triage',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/inbox-triage/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '5014b5864b01be27',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Scout'],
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


class InboxTriage(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'InboxTriage'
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
    print(InboxTriage().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
