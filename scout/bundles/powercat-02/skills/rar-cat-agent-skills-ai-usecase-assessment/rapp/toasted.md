---
name: "rar-cat-agent-skills-ai-usecase-assessment"
description: "Points to \"AI Use Case Assessment\" in \"CAT Agent Skills\" and doesn't do it itself: Turn any AI/agentic use case idea (chat, uploaded doc, or attached file) into an evidence-grounded, rubric-scored assessment with a customer-branded HTML report. Guides the user question-by-question through intake, categorisation, strengthening, scoring, and reporting \u2014 grounded in the Agentic Use Case Assessment Rubric v2. Runs in Microsoft Scout and Microsoft 365 Copilot Cowork."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/ai_usecase_assessment", "rar_sha256": "281ddb9f2398d9c13418e3cdbdb26bcc337e34f6e0eb8408e17cdb64c51b47ca", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Alicja Gilderdale", "tags": ["assessment", "ai", "agent", "use_case", "scoring", "report", "html", "intake"]}
---

AI Use Case Assessment — Points to "AI Use Case Assessment" in "CAT Agent Skills" and doesn't do it itself: Turn any AI/agentic use case idea (chat, uploaded doc, or attached file) into an evidence-grounded, rubric-scored assessment with a customer-branded HTML report. Guides the user question-by-question through intake, categorisation, strengthening, scoring, and reporting — grounded in the Agentic Use Case Assessment Rubric v2. Runs in Microsoft Scout and Microsoft 365 Copilot Cowork.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ai_usecase_assessment_agent.py` and embedded as the fenced Python below (sha256 281ddb9f2398d9c1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ai_usecase_assessment_agent.py` first:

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
AI Use Case Assessment — Points to "AI Use Case Assessment" in "CAT Agent Skills" and doesn't do it itself: Turn any AI/agentic use case idea (chat, uploaded doc, or attached file) into an evidence-grounded, rubric-scored assessment with a customer-branded HTML report. Guides the user question-by-question through intake, categorisation, strengthening, scoring, and reporting — grounded in the Agentic Use Case Assessment Rubric v2. Runs in Microsoft Scout and Microsoft 365 Copilot Cowork.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'AI Use Case Assessment',
    "description": 'Points to "AI Use Case Assessment" in "CAT Agent Skills" and doesn\'t do it itself: Turn any AI/agentic use case idea (chat, uploaded doc, or attached file) into an evidence-grounded, rubric-scored assessment with a customer-branded HTML report. Guides the user question-by-question through intake, categorisation, strengthening, scoring, and reporting — grounded in the Agentic Use Case Assessment Rubric v2. Runs in Microsoft Scout and Microsoft 365 Copilot Cowork.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(AiUsecaseAssessment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
