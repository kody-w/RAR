---
name: "rar-cat-agent-skills-agent-red-team"
description: "Points to \"Agent Red Team\" in \"CAT Agent Skills\" and doesn't do it itself: Adversarial assurance review for agents you own: prompt injection, oversharing, leakage and tool misuse, mapped to fixes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_red_team", "rar_sha256": "a397e64c5a67ba9c3c425d6947a2fadc2ff33391e4018533a78597e7a028cf22", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Marco Zama", "tags": ["copilot_studio", "security", "prompt_injection", "governance", "responsible_ai", "testing", "risk", "assessment"]}
---

Agent Red Team — Points to "Agent Red Team" in "CAT Agent Skills" and doesn't do it itself: Adversarial assurance review for agents you own: prompt injection, oversharing, leakage and tool misuse, mapped to fixes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_red_team_agent.py` and embedded as the fenced Python below (sha256 a397e64c5a67ba9c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_red_team_agent.py` first:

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
Agent Red Team — Points to "Agent Red Team" in "CAT Agent Skills" and doesn't do it itself: Adversarial assurance review for agents you own: prompt injection, oversharing, leakage and tool misuse, mapped to fixes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Agent Red Team',
    "description": 'Points to "Agent Red Team" in "CAT Agent Skills" and doesn\'t do it itself: Adversarial assurance review for agents you own: prompt injection, oversharing, leakage and tool misuse, mapped to fixes.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AgentRedTeam().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
