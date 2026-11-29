---
name: "rar-cat-agent-skills-denials-appeals-response"
description: "A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/denials_appeals_response", "rar_sha256": "e7108ef26bc6420365a92573a9a95a53e91c61eccc5d3c1b57057bc9cf687ac9", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.3", "author": "Microsoft", "tags": ["healthcare", "denials", "appeals", "revenue_cycle", "payer", "claims"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/denials_appeals_response`. The original RAPP
agent is preserved byte-for-byte in `denials_appeals_response_agent.py` and in the RCI capsule.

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#denials-appeals-response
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `denials_appeals_response_agent.py` and embedded as the fenced Python below (sha256 e7108ef26bc64203…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `denials_appeals_response_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#denials-appeals-response
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/denials_appeals_response',
    "version": '3.0.3',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#denials-appeals-response',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a04c70d11397845e',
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
