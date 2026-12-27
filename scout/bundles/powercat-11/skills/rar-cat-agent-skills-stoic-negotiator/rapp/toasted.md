---
name: "rar-cat-agent-skills-stoic-negotiator"
description: "A principled negotiation intelligence skill that combines Stoic decision disciplines with evidence-backed research to help individuals, executives, and analyst agents prepare, analyze, and execute high-quality negotiations. Supports interactive scoping workflows, Deep Research sourcing (citations and source URLs), and audit-ready outputs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/stoic_negotiator", "rar_sha256": "a44533d48aa105091ed908d568a4ed31501917f50092f2fa62b27639f5d5f610", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Faride Ilanda", "tags": ["negotiation", "decision_making", "offers", "salary", "sales", "commerce", "batna", "zopa"]}
---

Stoic Negotiator — A principled negotiation intelligence skill that combines Stoic decision disciplines with evidence-backed research to help individuals, executives, and analyst agents prepare, analyze, and execute high-quality negotiations. Supports interactive scoping workflows, Deep Research sourcing (citations and source URLs), and audit-ready outputs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/stoic-negotiator/
  Upstream author: Faride Ilanda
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `stoic_negotiator_agent.py` and embedded as the fenced Python below (sha256 a44533d48aa10509…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `stoic_negotiator_agent.py` first:

```bash
python3 stoic_negotiator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 stoic_negotiator_agent.py   # or on stdin
python3 stoic_negotiator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/stoic_negotiator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/stoic_negotiator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/stoic_negotiator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Stoic Negotiator — A principled negotiation intelligence skill that combines Stoic decision disciplines with evidence-backed research to help individuals, executives, and analyst agents prepare, analyze, and execute high-quality negotiations. Supports interactive scoping workflows, Deep Research sourcing (citations and source URLs), and audit-ready outputs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/stoic-negotiator/
  Upstream author: Faride Ilanda
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/stoic_negotiator',
    "version": '3.0.3',
    "display_name": 'Stoic Negotiator',
    "description": 'A principled negotiation intelligence skill that combines Stoic decision disciplines with evidence-backed research to help individuals, executives, and analyst agents prepare, analyze, and execute high-quality negotiations. Supports interactive scoping workflows, Deep Research sourcing (citations and source URLs), and audit-ready outputs.',
    "author": 'Faride Ilanda',
    "tags": ['negotiation', 'decision_making', 'offers', 'salary', 'sales', 'commerce', 'batna', 'zopa'],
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
        "upstream_slug": 'stoic-negotiator',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/stoic-negotiator/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '230fb8cf8261c707',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.8, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:decision_making', 'word:analyze', 'word:research'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class StoicNegotiator(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'StoicNegotiator'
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
    print(StoicNegotiator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
