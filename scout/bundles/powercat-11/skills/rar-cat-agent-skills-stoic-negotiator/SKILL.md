---
name: "rar-cat-agent-skills-stoic-negotiator"
description: "A principled negotiation intelligence skill that combines Stoic decision disciplines with evidence-backed research to help individuals, executives, and analyst agents prepare, analyze, and execute high-quality negotiations. Supports interactive scoping workflows, Deep Research sourcing (citations and source URLs), and audit-ready outputs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/stoic_negotiator", "rar_sha256": "a44533d48aa105091ed908d568a4ed31501917f50092f2fa62b27639f5d5f610", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Faride Ilanda", "tags": ["negotiation", "decision_making", "offers", "salary", "sales", "commerce", "batna", "zopa"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/stoic_negotiator`. The original RAPP
agent is preserved byte-for-byte in `stoic_negotiator_agent.py` and in the RCI capsule.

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
