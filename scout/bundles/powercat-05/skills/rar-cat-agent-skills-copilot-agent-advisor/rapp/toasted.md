---
name: "rar-cat-agent-skills-copilot-agent-advisor"
description: "Points to \"Copilot Agent Advisor\" in \"CAT Agent Skills\" and doesn't do it itself: Tells you which Microsoft 365 / Copilot Studio agent option fits your scenario \u2014 use M365 Copilot as-is, build a standard (declarative) agent, or build a custom (custom engine) agent \u2014 and which Copilot Studio harness (GitHub Copilot, standard, or Copilot chat) to build on."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_agent_advisor", "rar_sha256": "aeeaff74836e160cb01e937e8b47b4adbfc2c51a25dc090874a725c155a52694", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Sandra Boucenna", "tags": ["copilot_studio", "agents", "decision_support", "architecture", "advisor"]}
---

Copilot Agent Advisor — Points to "Copilot Agent Advisor" in "CAT Agent Skills" and doesn't do it itself: Tells you which Microsoft 365 / Copilot Studio agent option fits your scenario — use M365 Copilot as-is, build a standard (declarative) agent, or build a custom (custom engine) agent — and which Copilot Studio harness (GitHub Copilot, standard, or Copilot chat) to build on.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_agent_advisor_agent.py` and embedded as the fenced Python below (sha256 aeeaff74836e160c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_agent_advisor_agent.py` first:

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
Copilot Agent Advisor — Points to "Copilot Agent Advisor" in "CAT Agent Skills" and doesn't do it itself: Tells you which Microsoft 365 / Copilot Studio agent option fits your scenario — use M365 Copilot as-is, build a standard (declarative) agent, or build a custom (custom engine) agent — and which Copilot Studio harness (GitHub Copilot, standard, or Copilot chat) to build on.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Copilot Agent Advisor',
    "description": 'Points to "Copilot Agent Advisor" in "CAT Agent Skills" and doesn\'t do it itself: Tells you which Microsoft 365 / Copilot Studio agent option fits your scenario — use M365 Copilot as-is, build a standard (declarative) agent, or build a custom (custom engine) agent — and which Copilot Studio harness (GitHub Copilot, standard, or Copilot chat) to build on.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CopilotAgentAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
