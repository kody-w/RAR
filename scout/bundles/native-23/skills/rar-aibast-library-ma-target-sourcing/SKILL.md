---
name: "rar-aibast-library-ma-target-sourcing"
description: "Turn an acquisition thesis into a transparent, cited target shortlist: screening criteria, a weighted ranking of a synthetic market universe, target dossiers with sources and diligence questions, a weighting challenge, evidence-gap review, and an investment committee screening memo draft. The agent is read-only; it never contacts a target, updates a CRM, shares a document, or makes an investment\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/ma_target_sourcing", "rar_sha256": "394fbca06a2bed77be5c265c12f0ed68cb3df949f0ba86d0569b8f2106c97087", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["m_and_a", "corporate_development", "deal_sourcing", "target_screening", "financial_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/ma_target_sourcing`. The original RAPP
agent is preserved byte-for-byte in `ma_target_sourcing_agent.py` and in the RCI capsule.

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
