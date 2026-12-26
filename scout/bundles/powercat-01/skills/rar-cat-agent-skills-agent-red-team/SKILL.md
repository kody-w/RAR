---
name: "rar-cat-agent-skills-agent-red-team"
description: "Adversarial assurance review for agents you own: prompt injection, oversharing, leakage and tool misuse, mapped to fixes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_red_team", "rar_sha256": "31922ddcb7d0dd9a846a07ffa4e213b1addcf90ce991f40693ee4b0ba787c6c7", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Marco Zama", "tags": ["copilot_studio", "security", "prompt_injection", "governance", "responsible_ai", "testing", "risk", "assessment"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/agent_red_team`. The original RAPP
agent is preserved byte-for-byte in `agent_red_team_agent.py` and in the RCI capsule.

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

Agent Red Team — Adversarial assurance review for agents you own: prompt injection, oversharing, leakage and tool misuse, mapped to fixes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-red-team/
  Upstream author: Marco Zama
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_red_team_agent.py` and embedded as the fenced Python below (sha256 31922ddcb7d0dd9a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_red_team_agent.py` first:

```bash
python3 agent_red_team_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_red_team_agent.py   # or on stdin
python3 agent_red_team_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agent_red_team_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_red_team_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agent_red_team/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent Red Team — Adversarial assurance review for agents you own: prompt injection, oversharing, leakage and tool misuse, mapped to fixes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-red-team/
  Upstream author: Marco Zama
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agent_red_team',
    "version": '3.0.3',
    "display_name": 'Agent Red Team',
    "description": 'Adversarial assurance review for agents you own: prompt injection, oversharing, leakage and tool misuse, mapped to fixes.',
    "author": 'Marco Zama',
    "tags": ['copilot_studio', 'security', 'prompt_injection', 'governance', 'responsible_ai', 'testing', 'risk', 'assessment'],
    "category": 'analysis',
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
        "upstream_slug": 'agent-red-team',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agent-red-team/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '53865363e5b0d1e3',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.818, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance', 'tag:risk', 'tag:security', 'tag:testing', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class AgentRedTeam(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgentRedTeam'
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
    print(AgentRedTeam().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
