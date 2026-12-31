---
name: "rar-aibast-library-tiered-huddle-board"
description: "Points to \"Tiered Huddle Board Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Run a hospital's daily tiered huddles from one live board built on a synthetic snapshot: every lane from Tier 1 through the Executive tier with each issue's clock against its tier's target, what is past target and what is waiting on the person asking, an escalation draft that restarts the clock at the next tier's target with the reason the next tier reads first and the people to page by name, the\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/tiered_huddle_board", "rar_sha256": "792b3ebc8c29f4cac6e30a5e3af6961edb9e72e69f315b45ae9a31364d85065b", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["healthcare", "tiered_huddles", "nursing_operations", "escalation", "hospital_operations"]}
---

Tiered Huddle Board Agent — Points to "Tiered Huddle Board Agent" in "AIBAST Agents Library" and doesn't do it itself: Run a hospital's daily tiered huddles from one live board built on a synthetic snapshot: every lane from Tier 1 through the Executive tier with each issue's clock against its tier's target, what is past target and what is waiting on the person asking, an escalation draft that restarts the clock at the next tier's target with the reason the next tier reads first and the people to page by name, the…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `tiered_huddle_board_agent.py` and embedded as the fenced Python below (sha256 792b3ebc8c29f4ca…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `tiered_huddle_board_agent.py` first:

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
Tiered Huddle Board Agent — Points to "Tiered Huddle Board Agent" in "AIBAST Agents Library" and doesn't do it itself: Run a hospital's daily tiered huddles from one live board built on a synthetic snapshot: every lane from Tier 1 through the Executive tier with each issue's clock against its tier's target, what is past target and what is waiting on the person asking, an escalation draft that restarts the clock at the next tier's target with the reason the next tier reads first and the people to page by name, the…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.1',
    "display_name": 'Tiered Huddle Board Agent',
    "description": 'Points to "Tiered Huddle Board Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Run a hospital\'s daily tiered huddles from one live board built on a synthetic snapshot: every lane from Tier 1 through the Executive tier with each issue\'s clock against its tier\'s target, what is past target and what is waiting on the person asking, an escalation draft that restarts the clock at the next tier\'s target with the reason the next tier reads first and the people to page by name, the…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(TieredHuddleBoard().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
