---
name: "rar-cat-agent-skills-holiday-recap"
description: "Catch up after annual leave in one pass \u2014 a single prioritised briefing of the mail, meetings, and Teams conversations you missed, with deep links and one-click follow-up actions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/holiday_recap", "rar_sha256": "a4c2175843265e5b8f24be54fe1129e35d10f097991646a39a99b0dcc31d16cf", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Suparna Banerjee", "tags": ["productivity", "outlook", "teams", "email", "meetings", "calendar", "summarization", "catch_up"]}
---

Holiday Recap — Catch up after annual leave in one pass — a single prioritised briefing of the mail, meetings, and Teams conversations you missed, with deep links and one-click follow-up actions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `holiday_recap_agent.py` and embedded as the fenced Python below (sha256 a4c2175843265e5b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `holiday_recap_agent.py` first:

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
Holiday Recap — Catch up after annual leave in one pass — a single prioritised briefing of the mail, meetings, and Teams conversations you missed, with deep links and one-click follow-up actions.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Holiday Recap',
    "description": 'Catch up after annual leave in one pass — a single prioritised briefing of the mail, meetings, and Teams conversations you missed, with deep links and one-click follow-up actions.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(HolidayRecap().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
