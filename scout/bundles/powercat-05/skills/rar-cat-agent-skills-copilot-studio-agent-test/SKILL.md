---
name: "rar-cat-agent-skills-copilot-studio-agent-test"
description: "Test a Copilot Studio agent against your own Q&A set and get a graded pass/fail report \u2014 no browser automation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_agent_test", "rar_sha256": "d3e2d380f079adcfc58e4a41249e3e6b1c3cec7bc582cdb41d0b064182abd0c8", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Matteo Pagani", "tags": ["copilot_studio", "testing", "evaluation", "quality", "agents", "power_platform"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_studio_agent_test`. The original RAPP
agent is preserved byte-for-byte in `copilot_studio_agent_test_agent.py` and in the RCI capsule.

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

Copilot Studio Agent Test — Test a Copilot Studio agent against your own Q&A set and get a graded pass/fail report — no browser automation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-agent-test/
  Upstream author: Matteo Pagani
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_agent_test_agent.py` and embedded as the fenced Python below (sha256 d3e2d380f079adcf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_agent_test_agent.py` first:

```bash
python3 copilot_studio_agent_test_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_agent_test_agent.py   # or on stdin
python3 copilot_studio_agent_test_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_studio_agent_test_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_agent_test_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_studio_agent_test/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio Agent Test — Test a Copilot Studio agent against your own Q&A set and get a graded pass/fail report — no browser automation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-agent-test/
  Upstream author: Matteo Pagani
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_agent_test',
    "version": '3.0.3',
    "display_name": 'Copilot Studio Agent Test',
    "description": 'Test a Copilot Studio agent against your own Q&A set and get a graded pass/fail report — no browser automation.',
    "author": 'Matteo Pagani',
    "tags": ['copilot_studio', 'testing', 'evaluation', 'quality', 'agents', 'power_platform'],
    "category": 'general',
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
        "upstream_slug": 'copilot-studio-agent-test',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-agent-test/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd428d1d6c9e2b7e0',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.556, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:quality', 'tag:testing', 'word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CopilotStudioAgentTest(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioAgentTest'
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
    print(CopilotStudioAgentTest().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
