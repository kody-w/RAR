---
name: "rar-cat-agent-skills-ai-usecase-assessment"
description: "Turn any AI/agentic use case idea (chat, uploaded doc, or attached file) into an evidence-grounded, rubric-scored assessment with a customer-branded HTML report. Guides the user question-by-question through intake, categorisation, strengthening, scoring, and reporting \u2014 grounded in the Agentic Use Case Assessment Rubric v2. Runs in Microsoft Scout and Microsoft 365 Copilot Cowork."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/ai_usecase_assessment", "rar_sha256": "734981b46016e679a72ace8b5843403e8cc0933d572984d8be3e92b8184b53da", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Alicja Gilderdale", "tags": ["assessment", "ai", "agent", "use_case", "scoring", "report", "html", "intake"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/ai_usecase_assessment`. The original RAPP
agent is preserved byte-for-byte in `ai_usecase_assessment_agent.py` and in the RCI capsule.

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

AI Use Case Assessment — Turn any AI/agentic use case idea (chat, uploaded doc, or attached file) into an evidence-grounded, rubric-scored assessment with a customer-branded HTML report. Guides the user question-by-question through intake, categorisation, strengthening, scoring, and reporting — grounded in the Agentic Use Case Assessment Rubric v2. Runs in Microsoft Scout and Microsoft 365 Copilot Cowork.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/ai-usecase-assessment/
  Upstream author: Alicja Gilderdale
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ai_usecase_assessment_agent.py` and embedded as the fenced Python below (sha256 734981b46016e679…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ai_usecase_assessment_agent.py` first:

```bash
python3 ai_usecase_assessment_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ai_usecase_assessment_agent.py   # or on stdin
python3 ai_usecase_assessment_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/ai_usecase_assessment_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ai_usecase_assessment_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/ai_usecase_assessment/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
AI Use Case Assessment — Turn any AI/agentic use case idea (chat, uploaded doc, or attached file) into an evidence-grounded, rubric-scored assessment with a customer-branded HTML report. Guides the user question-by-question through intake, categorisation, strengthening, scoring, and reporting — grounded in the Agentic Use Case Assessment Rubric v2. Runs in Microsoft Scout and Microsoft 365 Copilot Cowork.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/ai-usecase-assessment/
  Upstream author: Alicja Gilderdale
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/ai_usecase_assessment',
    "version": '3.0.3',
    "display_name": 'AI Use Case Assessment',
    "description": 'Turn any AI/agentic use case idea (chat, uploaded doc, or attached file) into an evidence-grounded, rubric-scored assessment with a customer-branded HTML report. Guides the user question-by-question through intake, categorisation, strengthening, scoring, and reporting — grounded in the Agentic Use Case Assessment Rubric v2. Runs in Microsoft Scout and Microsoft 365 Copilot Cowork.',
    "author": 'Alicja Gilderdale',
    "tags": ['assessment', 'ai', 'agent', 'use_case', 'scoring', 'report', 'html', 'intake'],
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
        "upstream_slug": 'ai-usecase-assessment',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/ai-usecase-assessment/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e73182594763c33f',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout', 'Cowork'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.4, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:report'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class AiUsecaseAssessment(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AiUsecaseAssessment'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(AiUsecaseAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
