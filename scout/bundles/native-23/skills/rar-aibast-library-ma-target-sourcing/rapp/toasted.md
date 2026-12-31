---
name: "rar-aibast-library-ma-target-sourcing"
description: "Points to \"M&A Target Sourcing Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Turn an acquisition thesis into a transparent, cited target shortlist: screening criteria, a weighted ranking of a synthetic market universe, target dossiers with sources and diligence questions, a weighting challenge, evidence-gap review, and an investment committee screening memo draft. The agent is read-only; it never contacts a target, updates a CRM, shares a document, or makes an investment\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/ma_target_sourcing", "rar_sha256": "01badf6ad724b47709a4a3cf7323ab68aeef0818e3c4e4c53b08465f3d50f215", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["m_and_a", "corporate_development", "deal_sourcing", "target_screening", "financial_services"]}
---

M&A Target Sourcing Agent — Points to "M&A Target Sourcing Agent" in "AIBAST Agents Library" and doesn't do it itself: Turn an acquisition thesis into a transparent, cited target shortlist: screening criteria, a weighted ranking of a synthetic market universe, target dossiers with sources and diligence questions, a weighting challenge, evidence-gap review, and an investment committee screening memo draft. The agent is read-only; it never contacts a target, updates a CRM, shares a document, or makes an investment…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/ma_target_sourcing_stack/ma_target_sourcing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ma_target_sourcing_agent.py` and embedded as the fenced Python below (sha256 01badf6ad724b477…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ma_target_sourcing_agent.py` first:

```bash
python3 ma_target_sourcing_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 ma_target_sourcing_agent.py   # or on stdin
python3 ma_target_sourcing_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/ma_target_sourcing_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/ma_target_sourcing_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/ma_target_sourcing/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
M&A Target Sourcing Agent — Points to "M&A Target Sourcing Agent" in "AIBAST Agents Library" and doesn't do it itself: Turn an acquisition thesis into a transparent, cited target shortlist: screening criteria, a weighted ranking of a synthetic market universe, target dossiers with sources and diligence questions, a weighting challenge, evidence-gap review, and an investment committee screening memo draft. The agent is read-only; it never contacts a target, updates a CRM, shares a document, or makes an investment…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/ma_target_sourcing_stack/ma_target_sourcing_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/ma_target_sourcing',
    "version": '3.0.1',
    "display_name": 'M&A Target Sourcing Agent',
    "description": 'Points to "M&A Target Sourcing Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Turn an acquisition thesis into a transparent, cited target shortlist: screening criteria, a weighted ranking of a synthetic market universe, target dossiers with sources and diligence questions, a weighting challenge, evidence-gap review, and an investment committee screening memo draft. The agent is read-only; it never contacts a target, updates a CRM, shares a document, or makes an investment…',
    "author": 'AIBAST',
    "tags": ['m_and_a', 'corporate_development', 'deal_sourcing', 'target_screening', 'financial_services'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'ma-target-sourcing',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/ma_target_sourcing_stack/ma_target_sourcing_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '187bcb5bb25a01a6',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/ma_target_sourcing_stack/ma_target_sourcing_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:document', 'word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class MaTargetSourcing(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MaTargetSourcing'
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
    print(MaTargetSourcing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
