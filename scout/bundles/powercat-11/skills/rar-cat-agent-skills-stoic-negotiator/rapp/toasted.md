---
name: "rar-cat-agent-skills-stoic-negotiator"
description: "Points to \"Stoic Negotiator\" in \"CAT Agent Skills\" and doesn't do it itself: A principled negotiation intelligence skill that combines Stoic decision disciplines with evidence-backed research to help individuals, executives, and analyst agents prepare, analyze, and execute high-quality negotiations. Supports interactive scoping workflows, Deep Research sourcing (citations and source URLs), and audit-ready outputs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/stoic_negotiator", "rar_sha256": "72bd74566a04979977704b5444cc985e7f2cde40e18def8d9690159b7cd135ce", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Faride Ilanda", "tags": ["negotiation", "decision_making", "offers", "salary", "sales", "commerce", "batna", "zopa"]}
---

Stoic Negotiator — Points to "Stoic Negotiator" in "CAT Agent Skills" and doesn't do it itself: A principled negotiation intelligence skill that combines Stoic decision disciplines with evidence-backed research to help individuals, executives, and analyst agents prepare, analyze, and execute high-quality negotiations. Supports interactive scoping workflows, Deep Research sourcing (citations and source URLs), and audit-ready outputs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `stoic_negotiator_agent.py` and embedded as the fenced Python below (sha256 72bd74566a049799…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `stoic_negotiator_agent.py` first:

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
Stoic Negotiator — Points to "Stoic Negotiator" in "CAT Agent Skills" and doesn't do it itself: A principled negotiation intelligence skill that combines Stoic decision disciplines with evidence-backed research to help individuals, executives, and analyst agents prepare, analyze, and execute high-quality negotiations. Supports interactive scoping workflows, Deep Research sourcing (citations and source URLs), and audit-ready outputs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Stoic Negotiator',
    "description": 'Points to "Stoic Negotiator" in "CAT Agent Skills" and doesn\'t do it itself: A principled negotiation intelligence skill that combines Stoic decision disciplines with evidence-backed research to help individuals, executives, and analyst agents prepare, analyze, and execute high-quality negotiations. Supports interactive scoping workflows, Deep Research sourcing (citations and source URLs), and audit-ready outputs.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(StoicNegotiator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
