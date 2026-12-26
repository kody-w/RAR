---
name: "rar-cat-agent-skills-holiday-recap"
description: "Catch up after annual leave in one pass \u2014 a single prioritised briefing of the mail, meetings, and Teams conversations you missed, with deep links and one-click follow-up actions."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/holiday_recap", "rar_sha256": "a4c2175843265e5b8f24be54fe1129e35d10f097991646a39a99b0dcc31d16cf", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Suparna Banerjee", "tags": ["productivity", "outlook", "teams", "email", "meetings", "calendar", "summarization", "catch_up"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/holiday_recap`. The original RAPP
agent is preserved byte-for-byte in `holiday_recap_agent.py` and in the RCI capsule.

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
