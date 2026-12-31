---
name: "rar-cat-agent-skills-copilot-studio-agent-test"
description: "Points to \"Copilot Studio Agent Test\" in \"CAT Agent Skills\" and doesn't do it itself: Test a Copilot Studio agent against your own Q&A set and get a graded pass/fail report \u2014 no browser automation."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_agent_test", "rar_sha256": "3b25ab91ea9456bbd3cde6df4689f57508e6bb2aa9da8ccd2cf1e9dc48447c6d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Matteo Pagani", "tags": ["copilot_studio", "testing", "evaluation", "quality", "agents", "power_platform"]}
---

Copilot Studio Agent Test — Points to "Copilot Studio Agent Test" in "CAT Agent Skills" and doesn't do it itself: Test a Copilot Studio agent against your own Q&A set and get a graded pass/fail report — no browser automation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_agent_test_agent.py` and embedded as the fenced Python below (sha256 3b25ab91ea9456bb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_agent_test_agent.py` first:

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
Copilot Studio Agent Test — Points to "Copilot Studio Agent Test" in "CAT Agent Skills" and doesn't do it itself: Test a Copilot Studio agent against your own Q&A set and get a graded pass/fail report — no browser automation.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Copilot Studio Agent Test',
    "description": 'Points to "Copilot Studio Agent Test" in "CAT Agent Skills" and doesn\'t do it itself: Test a Copilot Studio agent against your own Q&A set and get a graded pass/fail report — no browser automation.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CopilotStudioAgentTest().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
