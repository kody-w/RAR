---
name: "rar-cat-agent-skills-copilot-agent-advisor"
description: "Tells you which Microsoft 365 / Copilot Studio agent option fits your scenario \u2014 use M365 Copilot as-is, build a standard (declarative) agent, or build a custom (custom engine) agent \u2014 and which Copilot Studio harness (GitHub Copilot, standard, or Copilot chat) to build on."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_agent_advisor", "rar_sha256": "bd4be284158b4a084334a3b41a72822cd3ab1eb4498b9b90575f9de5b74347c5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Sandra Boucenna", "tags": ["copilot_studio", "agents", "decision_support", "architecture", "advisor"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_agent_advisor`. The original RAPP
agent is preserved byte-for-byte in `copilot_agent_advisor_agent.py` and in the RCI capsule.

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
