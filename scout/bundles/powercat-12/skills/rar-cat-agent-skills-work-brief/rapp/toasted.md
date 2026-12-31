---
name: "rar-cat-agent-skills-work-brief"
description: "Points to \"Work Brief\" in \"CAT Agent Skills\" and doesn't do it itself: A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/work_brief", "rar_sha256": "15055dc60208527147f9d1777f13925a303d3c9e3c3f7853840075c1ad462c13", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.4.4", "author": "Allan De Castro", "tags": ["productivity", "automation", "teams", "email", "calendar", "briefing", "multilingual"]}
---

Work Brief — Points to "Work Brief" in "CAT Agent Skills" and doesn't do it itself: A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-brief/
  Upstream author: Allan De Castro
  Upstream version: 0.4.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `work_brief_agent.py` and embedded as the fenced Python below (sha256 15055dc602085271…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `work_brief_agent.py` first:

```bash
python3 work_brief_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 work_brief_agent.py   # or on stdin
python3 work_brief_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/work_brief_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/work_brief_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/work_brief/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Work Brief — Points to "Work Brief" in "CAT Agent Skills" and doesn't do it itself: A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/work-brief/
  Upstream author: Allan De Castro
  Upstream version: 0.4.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/work_brief',
    "version": '2.4.4',
    "display_name": 'Work Brief',
    "description": 'Points to "Work Brief" in "CAT Agent Skills" and doesn\'t do it itself: A morning brief that reads your mail, calendar, and Teams, then tells you what you owe people before the week starts.',
    "author": 'Allan De Castro',
    "tags": ['productivity', 'automation', 'teams', 'email', 'calendar', 'briefing', 'multilingual'],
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
        "upstream_slug": 'work-brief',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/work-brief/',
        "upstream_version": '0.4.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8e7ed66b052a95fc',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class WorkBrief(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'WorkBrief'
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
    print(WorkBrief().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
