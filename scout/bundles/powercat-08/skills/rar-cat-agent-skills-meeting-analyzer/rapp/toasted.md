---
name: "rar-cat-agent-skills-meeting-analyzer"
description: "Analyzes meeting content pasted as text or provided as audio/video transcripts. Delivers a structured intelligence report: explicit decisions and action items, participant persona profiles, and \u2014 most importantly \u2014 hidden insights: unspoken tensions, implicit risks, unresolved topics, and signals that were not made explicit during the meeting but are critical to the context."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/meeting_analyzer", "rar_sha256": "9c35426fc8f91ad6066e86219e7ec300b9d290eed0877638bf21e43d3670fbb4", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Michael Ferro Pereira", "tags": ["meetings", "analysis", "insights", "personas", "transcription", "productivity", "communication"]}
---

Meeting Analyzer — Analyzes meeting content pasted as text or provided as audio/video transcripts. Delivers a structured intelligence report: explicit decisions and action items, participant persona profiles, and — most importantly — hidden insights: unspoken tensions, implicit risks, unresolved topics, and signals that were not made explicit during the meeting but are critical to the context.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `meeting_analyzer_agent.py` and embedded as the fenced Python below (sha256 9c35426fc8f91ad6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `meeting_analyzer_agent.py` first:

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
Meeting Analyzer — Analyzes meeting content pasted as text or provided as audio/video transcripts. Delivers a structured intelligence report: explicit decisions and action items, participant persona profiles, and — most importantly — hidden insights: unspoken tensions, implicit risks, unresolved topics, and signals that were not made explicit during the meeting but are critical to the context.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '2.1.3',
    "display_name": 'Meeting Analyzer',
    "description": 'Analyzes meeting content pasted as text or provided as audio/video transcripts. Delivers a structured intelligence report: explicit decisions and action items, participant persona profiles, and — most importantly — hidden insights: unspoken tensions, implicit risks, unresolved topics, and signals that were not made explicit during the meeting but are critical to the context.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(MeetingAnalyzer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
