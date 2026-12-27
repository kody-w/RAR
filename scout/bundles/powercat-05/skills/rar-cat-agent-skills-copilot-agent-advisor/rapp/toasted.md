---
name: "rar-cat-agent-skills-copilot-agent-advisor"
description: "Tells you which Microsoft 365 / Copilot Studio agent option fits your scenario \u2014 use M365 Copilot as-is, build a standard (declarative) agent, or build a custom (custom engine) agent \u2014 and which Copilot Studio harness (GitHub Copilot, standard, or Copilot chat) to build on."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_agent_advisor", "rar_sha256": "bd4be284158b4a084334a3b41a72822cd3ab1eb4498b9b90575f9de5b74347c5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Sandra Boucenna", "tags": ["copilot_studio", "agents", "decision_support", "architecture", "advisor"]}
---

Copilot Agent Advisor — Tells you which Microsoft 365 / Copilot Studio agent option fits your scenario — use M365 Copilot as-is, build a standard (declarative) agent, or build a custom (custom engine) agent — and which Copilot Studio harness (GitHub Copilot, standard, or Copilot chat) to build on.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-agent-advisor/
  Upstream author: Sandra Boucenna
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_agent_advisor_agent.py` and embedded as the fenced Python below (sha256 bd4be284158b4a08…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_agent_advisor_agent.py` first:

```bash
python3 copilot_agent_advisor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_agent_advisor_agent.py   # or on stdin
python3 copilot_agent_advisor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_agent_advisor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_agent_advisor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_agent_advisor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Agent Advisor — Tells you which Microsoft 365 / Copilot Studio agent option fits your scenario — use M365 Copilot as-is, build a standard (declarative) agent, or build a custom (custom engine) agent — and which Copilot Studio harness (GitHub Copilot, standard, or Copilot chat) to build on.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-agent-advisor/
  Upstream author: Sandra Boucenna
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_agent_advisor',
    "version": '3.0.3',
    "display_name": 'Copilot Agent Advisor',
    "description": 'Tells you which Microsoft 365 / Copilot Studio agent option fits your scenario — use M365 Copilot as-is, build a standard (declarative) agent, or build a custom (custom engine) agent — and which Copilot Studio harness (GitHub Copilot, standard, or Copilot chat) to build on.',
    "author": 'Sandra Boucenna',
    "tags": ['copilot_studio', 'agents', 'decision_support', 'architecture', 'advisor'],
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
        "upstream_slug": 'copilot-agent-advisor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-agent-advisor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '6c7ddee7045458cd',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.5, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:architecture'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class CopilotAgentAdvisor(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotAgentAdvisor'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(CopilotAgentAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
