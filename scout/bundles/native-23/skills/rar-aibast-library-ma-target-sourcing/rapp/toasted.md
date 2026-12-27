---
name: "rar-aibast-library-ma-target-sourcing"
description: "Turn an acquisition thesis into a transparent, cited target shortlist: screening criteria, a weighted ranking of a synthetic market universe, target dossiers with sources and diligence questions, a weighting challenge, evidence-gap review, and an investment committee screening memo draft. The agent is read-only; it never contacts a target, updates a CRM, shares a document, or makes an investment\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/ma_target_sourcing", "rar_sha256": "394fbca06a2bed77be5c265c12f0ed68cb3df949f0ba86d0569b8f2106c97087", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["m_and_a", "corporate_development", "deal_sourcing", "target_screening", "financial_services"]}
---

M&A Target Sourcing Agent — Turn an acquisition thesis into a transparent, cited target shortlist: screening criteria, a weighted ranking of a synthetic market universe, target dossiers with sources and diligence questions, a weighting challenge, evidence-gap review, and an investment committee screening memo draft. The agent is read-only; it never contacts a target, updates a CRM, shares a document, or makes an investment…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `ma_target_sourcing_agent.py` and embedded as the fenced Python below (sha256 394fbca06a2bed77…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `ma_target_sourcing_agent.py` first:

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
M&A Target Sourcing Agent — Turn an acquisition thesis into a transparent, cited target shortlist: screening criteria, a weighted ranking of a synthetic market universe, target dossiers with sources and diligence questions, a weighting challenge, evidence-gap review, and an investment committee screening memo draft. The agent is read-only; it never contacts a target, updates a CRM, shares a document, or makes an investment…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.0',
    "display_name": 'M&A Target Sourcing Agent',
    "description": 'Turn an acquisition thesis into a transparent, cited target shortlist: screening criteria, a weighted ranking of a synthetic market universe, target dossiers with sources and diligence questions, a weighting challenge, evidence-gap review, and an investment committee screening memo draft. The agent is read-only; it never contacts a target, updates a CRM, shares a document, or makes an investment…',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(MaTargetSourcing().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
