---
name: "rar-cat-agent-skills-holiday-recap"
description: "Points to \"Holiday Recap\" in \"CAT Agent Skills\" and doesn't do it itself: Catch up after annual leave in one pass \u2014 a single prioritised briefing of the mail, meetings, and Teams conversations you missed, with deep links and one-click follow-up actions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/holiday_recap", "rar_sha256": "d31a72fe2c8ab0f32c8e9da5e4d62e85a945aedf85b430ef9a1478932496e770", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Suparna Banerjee", "tags": ["productivity", "outlook", "teams", "email", "meetings", "calendar", "summarization", "catch_up"]}
---

Holiday Recap — Points to "Holiday Recap" in "CAT Agent Skills" and doesn't do it itself: Catch up after annual leave in one pass — a single prioritised briefing of the mail, meetings, and Teams conversations you missed, with deep links and one-click follow-up actions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/holiday-recap/
  Upstream author: Suparna Banerjee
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `holiday_recap_agent.py` and embedded as the fenced Python below (sha256 d31a72fe2c8ab0f3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `holiday_recap_agent.py` first:

```bash
python3 holiday_recap_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 holiday_recap_agent.py   # or on stdin
python3 holiday_recap_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/holiday_recap_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/holiday_recap_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/holiday_recap/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Holiday Recap — Points to "Holiday Recap" in "CAT Agent Skills" and doesn't do it itself: Catch up after annual leave in one pass — a single prioritised briefing of the mail, meetings, and Teams conversations you missed, with deep links and one-click follow-up actions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/holiday-recap/
  Upstream author: Suparna Banerjee
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/holiday_recap',
    "version": '3.0.4',
    "display_name": 'Holiday Recap',
    "description": 'Points to "Holiday Recap" in "CAT Agent Skills" and doesn\'t do it itself: Catch up after annual leave in one pass — a single prioritised briefing of the mail, meetings, and Teams conversations you missed, with deep links and one-click follow-up actions.',
    "author": 'Suparna Banerjee',
    "tags": ['productivity', 'outlook', 'teams', 'email', 'meetings', 'calendar', 'summarization', 'catch_up'],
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
        "upstream_slug": 'holiday-recap',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/holiday-recap/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f5362dc1379b925a',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:email'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class HolidayRecap(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'HolidayRecap'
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
    print(HolidayRecap().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
