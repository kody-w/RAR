---
name: "rar-cat-agent-skills-meeting-analyzer"
description: "Points to \"Meeting Analyzer\" in \"CAT Agent Skills\" and doesn't do it itself: Analyzes meeting content pasted as text or provided as audio/video transcripts. Delivers a structured intelligence report: explicit decisions and action items, participant persona profiles, and \u2014 most importantly \u2014 hidden insights: unspoken tensions, implicit risks, unresolved topics, and signals that were not made explicit during the meeting but are critical to the context."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/meeting_analyzer", "rar_sha256": "a4f2be89f480d52d7a959371d6d84094760b319fcbd0ab7b722983add1ba928a", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.1.4", "author": "Michael Ferro Pereira", "tags": ["meetings", "analysis", "insights", "personas", "transcription", "productivity", "communication"]}
---

Meeting Analyzer — Points to "Meeting Analyzer" in "CAT Agent Skills" and doesn't do it itself: Analyzes meeting content pasted as text or provided as audio/video transcripts. Delivers a structured intelligence report: explicit decisions and action items, participant persona profiles, and — most importantly — hidden insights: unspoken tensions, implicit risks, unresolved topics, and signals that were not made explicit during the meeting but are critical to the context.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/meeting-analyzer/
  Upstream author: Michael Ferro Pereira
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `meeting_analyzer_agent.py` and embedded as the fenced Python below (sha256 a4f2be89f480d52d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `meeting_analyzer_agent.py` first:

```bash
python3 meeting_analyzer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 meeting_analyzer_agent.py   # or on stdin
python3 meeting_analyzer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/meeting_analyzer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/meeting_analyzer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/meeting_analyzer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Meeting Analyzer — Points to "Meeting Analyzer" in "CAT Agent Skills" and doesn't do it itself: Analyzes meeting content pasted as text or provided as audio/video transcripts. Delivers a structured intelligence report: explicit decisions and action items, participant persona profiles, and — most importantly — hidden insights: unspoken tensions, implicit risks, unresolved topics, and signals that were not made explicit during the meeting but are critical to the context.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/meeting-analyzer/
  Upstream author: Michael Ferro Pereira
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/meeting_analyzer',
    "version": '2.1.4',
    "display_name": 'Meeting Analyzer',
    "description": 'Points to "Meeting Analyzer" in "CAT Agent Skills" and doesn\'t do it itself: Analyzes meeting content pasted as text or provided as audio/video transcripts. Delivers a structured intelligence report: explicit decisions and action items, participant persona profiles, and — most importantly — hidden insights: unspoken tensions, implicit risks, unresolved topics, and signals that were not made explicit during the meeting but are critical to the context.',
    "author": 'Michael Ferro Pereira',
    "tags": ['meetings', 'analysis', 'insights', 'personas', 'transcription', 'productivity', 'communication'],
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
        "upstream_slug": 'meeting-analyzer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/meeting-analyzer/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '291355682a30a3eb',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.667, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:analysis', 'tag:insights'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class MeetingAnalyzer(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MeetingAnalyzer'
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
    print(MeetingAnalyzer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
