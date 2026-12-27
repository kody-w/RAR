---
name: "rar-cat-agent-skills-ai-usecase-assessment"
description: "Turn any AI/agentic use case idea (chat, uploaded doc, or attached file) into an evidence-grounded, rubric-scored assessment with a customer-branded HTML report. Guides the user question-by-question through intake, categorisation, strengthening, scoring, and reporting \u2014 grounded in the Agentic Use Case Assessment Rubric v2. Runs in Microsoft Scout and Microsoft 365 Copilot Cowork."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/ai_usecase_assessment", "rar_sha256": "734981b46016e679a72ace8b5843403e8cc0933d572984d8be3e92b8184b53da", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Alicja Gilderdale", "tags": ["assessment", "ai", "agent", "use_case", "scoring", "report", "html", "intake"]}
---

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
