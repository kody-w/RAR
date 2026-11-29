---
name: "rar-cat-agent-skills-inbox-triage"
description: "Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/inbox_triage", "rar_sha256": "a4a35cacf1163b1c4218913d597cfe306b584f6294a70c6afec0b4d80bcac2ca", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Jagmeet Chabra (Microsoft)", "tags": ["productivity", "email", "inbox", "outlook", "cleanup", "triage"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#inbox-triage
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `inbox_triage_agent.py` and embedded as the fenced Python below (sha256 a4a35cacf1163b1c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `inbox_triage_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#inbox-triage
  Upstream author: Jagmeet Chabra (Microsoft)
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/inbox_triage',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#inbox-triage',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'deedd54620322de9',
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
