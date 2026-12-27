---
name: "rar-cat-agent-skills-agent-red-team"
description: "Adversarial assurance review for agents you own: prompt injection, oversharing, leakage and tool misuse, mapped to fixes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_red_team", "rar_sha256": "31922ddcb7d0dd9a846a07ffa4e213b1addcf90ce991f40693ee4b0ba787c6c7", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Marco Zama", "tags": ["copilot_studio", "security", "prompt_injection", "governance", "responsible_ai", "testing", "risk", "assessment"]}
---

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
