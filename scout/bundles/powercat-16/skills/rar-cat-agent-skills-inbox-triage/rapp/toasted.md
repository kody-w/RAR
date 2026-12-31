---
name: "rar-cat-agent-skills-inbox-triage"
description: "Points to \"Inbox Triage\" in \"CAT Agent Skills\" and doesn't do it itself: Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/inbox_triage", "rar_sha256": "e1353fae8e5e8d74392a664b64169a21db57d77eccfdd02d2c54ef1e905ec10a", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Jagmeet Chabra (Microsoft)", "tags": ["productivity", "email", "inbox", "outlook", "cleanup", "triage"]}
---

Inbox Triage — Points to "Inbox Triage" in "CAT Agent Skills" and doesn't do it itself: Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `inbox_triage_agent.py` and embedded as the fenced Python below (sha256 e1353fae8e5e8d74…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `inbox_triage_agent.py` first:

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
Inbox Triage — Points to "Inbox Triage" in "CAT Agent Skills" and doesn't do it itself: Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Inbox Triage',
    "description": 'Points to "Inbox Triage" in "CAT Agent Skills" and doesn\'t do it itself: Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(InboxTriage().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
