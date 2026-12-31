---
name: "rar-cat-agent-skills-root-cause-analysis"
description: "Points to \"Root Cause Analysis\" in \"CAT Agent Skills\" and doesn't do it itself: Diagnose the true cause of a problem \u2014 not just its symptoms \u2014 using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/root_cause_analysis", "rar_sha256": "9595ee8c8c0741a0a89d495b555028f07869fc6429f31ca1968736f86f806f77", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Nayananshu Garai", "tags": ["problem_solving", "analysis", "decision_making", "investigation", "debugging"]}
---

Root Cause Analysis — Points to "Root Cause Analysis" in "CAT Agent Skills" and doesn't do it itself: Diagnose the true cause of a problem — not just its symptoms — using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/root-cause-analysis/
  Upstream author: Nayananshu Garai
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
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `root_cause_analysis_agent.py` and embedded as the fenced Python below (sha256 9595ee8c8c0741a0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `root_cause_analysis_agent.py` first:

```bash
python3 root_cause_analysis_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 root_cause_analysis_agent.py   # or on stdin
python3 root_cause_analysis_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/root_cause_analysis_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/root_cause_analysis_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/root_cause_analysis/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Root Cause Analysis — Points to "Root Cause Analysis" in "CAT Agent Skills" and doesn't do it itself: Diagnose the true cause of a problem — not just its symptoms — using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/root-cause-analysis/
  Upstream author: Nayananshu Garai
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/root_cause_analysis',
    "version": '3.0.2',
    "display_name": 'Root Cause Analysis',
    "description": 'Points to "Root Cause Analysis" in "CAT Agent Skills" and doesn\'t do it itself: Diagnose the true cause of a problem — not just its symptoms — using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis.',
    "author": 'Nayananshu Garai',
    "tags": ['problem_solving', 'analysis', 'decision_making', 'investigation', 'debugging'],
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
        "upstream_slug": 'root-cause-analysis',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/root-cause-analysis/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4faafad8626b2b63',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.8, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:analysis', 'tag:decision_making'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class RootCauseAnalysis(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RootCauseAnalysis'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(RootCauseAnalysis().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
