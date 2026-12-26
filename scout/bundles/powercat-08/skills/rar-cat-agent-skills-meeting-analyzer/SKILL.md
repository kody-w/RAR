---
name: "rar-cat-agent-skills-meeting-analyzer"
description: "Analyzes meeting content pasted as text or provided as audio/video transcripts. Delivers a structured intelligence report: explicit decisions and action items, participant persona profiles, and \u2014 most importantly \u2014 hidden insights: unspoken tensions, implicit risks, unresolved topics, and signals that were not made explicit during the meeting but are critical to the context."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/meeting_analyzer", "rar_sha256": "9c35426fc8f91ad6066e86219e7ec300b9d290eed0877638bf21e43d3670fbb4", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Michael Ferro Pereira", "tags": ["meetings", "analysis", "insights", "personas", "transcription", "productivity", "communication"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/meeting_analyzer`. The original RAPP
agent is preserved byte-for-byte in `meeting_analyzer_agent.py` and in the RCI capsule.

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
