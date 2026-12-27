---
name: "rar-cat-agent-skills-copilot-studio-agent-test"
description: "Test a Copilot Studio agent against your own Q&A set and get a graded pass/fail report \u2014 no browser automation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_agent_test", "rar_sha256": "d3e2d380f079adcfc58e4a41249e3e6b1c3cec7bc582cdb41d0b064182abd0c8", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Matteo Pagani", "tags": ["copilot_studio", "testing", "evaluation", "quality", "agents", "power_platform"]}
---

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
