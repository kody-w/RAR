---
name: "rar-aibast-library-tiered-huddle-board"
description: "Run a hospital's daily tiered huddles from one live board built on a synthetic snapshot: every lane from Tier 1 through the Executive tier with each issue's clock against its tier's target, what is past target and what is waiting on the person asking, an escalation draft that restarts the clock at the next tier's target with the reason the next tier reads first and the people to page by name, the\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/tiered_huddle_board", "rar_sha256": "b44f8c034ead81bf0274d775fdfdb96375110ecb077a2dbc2cf4ef7627a0037a", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["healthcare", "tiered_huddles", "nursing_operations", "escalation", "hospital_operations"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/tiered_huddle_board`. The original RAPP
agent is preserved byte-for-byte in `tiered_huddle_board_agent.py` and in the RCI capsule.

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
