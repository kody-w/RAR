---
name: "rar-aibast-library-tiered-huddle-board"
description: "Run a hospital's daily tiered huddles from one live board built on a synthetic snapshot: every lane from Tier 1 through the Executive tier with each issue's clock against its tier's target, what is past target and what is waiting on the person asking, an escalation draft that restarts the clock at the next tier's target with the reason the next tier reads first and the people to page by name, the\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/tiered_huddle_board", "rar_sha256": "b44f8c034ead81bf0274d775fdfdb96375110ecb077a2dbc2cf4ef7627a0037a", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["healthcare", "tiered_huddles", "nursing_operations", "escalation", "hospital_operations"]}
---

Tiered Huddle Board Agent — Run a hospital's daily tiered huddles from one live board built on a synthetic snapshot: every lane from Tier 1 through the Executive tier with each issue's clock against its tier's target, what is past target and what is waiting on the person asking, an escalation draft that restarts the clock at the next tier's target with the reason the next tier reads first and the people to page by name, the…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/tiered_huddle_board_stack/tiered_huddle_board_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `tiered_huddle_board_agent.py` and embedded as the fenced Python below (sha256 b44f8c034ead81bf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `tiered_huddle_board_agent.py` first:

```bash
python3 tiered_huddle_board_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 tiered_huddle_board_agent.py   # or on stdin
python3 tiered_huddle_board_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/tiered_huddle_board_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/tiered_huddle_board_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/tiered_huddle_board/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Tiered Huddle Board Agent — Run a hospital's daily tiered huddles from one live board built on a synthetic snapshot: every lane from Tier 1 through the Executive tier with each issue's clock against its tier's target, what is past target and what is waiting on the person asking, an escalation draft that restarts the clock at the next tier's target with the reason the next tier reads first and the people to page by name, the…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/tiered_huddle_board_stack/tiered_huddle_board_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/tiered_huddle_board',
    "version": '3.0.0',
    "display_name": 'Tiered Huddle Board Agent',
    "description": "Run a hospital's daily tiered huddles from one live board built on a synthetic snapshot: every lane from Tier 1 through the Executive tier with each issue's clock against its tier's target, what is past target and what is waiting on the person asking, an escalation draft that restarts the clock at the next tier's target with the reason the next tier reads first and the people to page by name, the…",
    "author": 'AIBAST',
    "tags": ['healthcare', 'tiered_huddles', 'nursing_operations', 'escalation', 'hospital_operations'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'tiered-huddle-board',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/tiered_huddle_board_stack/tiered_huddle_board_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '85e47ccc056e852f',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/healthcare_stacks/tiered_huddle_board_stack/tiered_huddle_board_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class TieredHuddleBoard(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'TieredHuddleBoard'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(TieredHuddleBoard().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
