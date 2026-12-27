---
name: "rar-cat-agent-skills-inbox-triage"
description: "Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/inbox_triage", "rar_sha256": "048367890d4997ec717b36aa213b02aa6736ee205f8be3d8f7394739a1c5edcc", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Jagmeet Chabra (Microsoft)", "tags": ["productivity", "email", "inbox", "outlook", "cleanup", "triage"]}
---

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
