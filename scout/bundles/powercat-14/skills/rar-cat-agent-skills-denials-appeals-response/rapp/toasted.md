---
name: "rar-cat-agent-skills-denials-appeals-response"
description: "A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/denials_appeals_response", "rar_sha256": "102c2ee82b2993d36f329f7855224862949858f24323d3e1e1d003ba86c246f4", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["healthcare", "denials", "appeals", "revenue_cycle", "payer", "claims"]}
---

Denials & Appeals Response — A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/denials-appeals-response/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `denials_appeals_response_agent.py` and embedded as the fenced Python below (sha256 102c2ee82b2993d3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `denials_appeals_response_agent.py` first:

```bash
python3 denials_appeals_response_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 denials_appeals_response_agent.py   # or on stdin
python3 denials_appeals_response_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/denials_appeals_response_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/denials_appeals_response_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/denials_appeals_response/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Denials & Appeals Response — A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/denials-appeals-response/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/denials_appeals_response',
    "version": '3.0.4',
    "display_name": 'Denials & Appeals Response',
    "description": 'A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level.',
    "author": 'Microsoft',
    "tags": ['healthcare', 'denials', 'appeals', 'revenue_cycle', 'payer', 'claims'],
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
        "upstream_slug": 'denials-appeals-response',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/denials-appeals-response/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e4c2e5d0bdc1fe7f',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class DenialsAppealsResponse(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DenialsAppealsResponse'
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
    print(DenialsAppealsResponse().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
