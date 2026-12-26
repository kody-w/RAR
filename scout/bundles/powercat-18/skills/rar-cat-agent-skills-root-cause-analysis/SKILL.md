---
name: "rar-cat-agent-skills-root-cause-analysis"
description: "Diagnose the true cause of a problem \u2014 not just its symptoms \u2014 using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/root_cause_analysis", "rar_sha256": "3dcddc303b368398a31313b59fed372ca3e5e681e7f738d75ba360f6b49ddb6e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Nayananshu Garai", "tags": ["problem_solving", "analysis", "decision_making", "investigation", "debugging"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/root_cause_analysis`. The original RAPP
agent is preserved byte-for-byte in `root_cause_analysis_agent.py` and in the RCI capsule.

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

Root Cause Analysis — Diagnose the true cause of a problem — not just its symptoms — using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `root_cause_analysis_agent.py` and embedded as the fenced Python below (sha256 3dcddc303b368398…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `root_cause_analysis_agent.py` first:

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
Root Cause Analysis — Diagnose the true cause of a problem — not just its symptoms — using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.1',
    "display_name": 'Root Cause Analysis',
    "description": 'Diagnose the true cause of a problem — not just its symptoms — using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(RootCauseAnalysis().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
