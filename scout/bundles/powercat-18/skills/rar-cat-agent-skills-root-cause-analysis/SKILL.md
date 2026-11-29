---
name: "rar-cat-agent-skills-root-cause-analysis"
description: "Diagnose the true cause of a problem \u2014 not just its symptoms \u2014 using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/root_cause_analysis", "rar_sha256": "83fd58afdc1fd986488ab7a8ceac4cd9d9d09d1d0d98f75207490e6e644142a2", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Nayananshu Garai", "tags": ["problem_solving", "analysis", "decision_making", "investigation", "debugging"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#root-cause-analysis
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `root_cause_analysis_agent.py` and embedded as the fenced Python below (sha256 83fd58afdc1fd986…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `root_cause_analysis_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#root-cause-analysis
  Upstream author: Nayananshu Garai
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/root_cause_analysis',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#root-cause-analysis',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a6c2ac1e1a44a08d',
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
