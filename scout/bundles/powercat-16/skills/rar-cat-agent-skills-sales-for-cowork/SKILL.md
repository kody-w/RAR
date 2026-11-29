---
name: "rar-cat-agent-skills-sales-for-cowork"
description: "Delegate sales work and turn customer context into action with Copilot Cowork."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sales_for_cowork", "rar_sha256": "fe2c3f84f518ad1c4f9bc373e17ea9dd459db038187ca23d47ffa3b9698e9aa4", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.3", "author": "Microsoft", "tags": ["sales", "pipeline", "customer_engagement", "presentations"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/sales_for_cowork`. The original RAPP
agent is preserved byte-for-byte in `sales_for_cowork_agent.py` and in the RCI capsule.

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

Sales — Delegate sales work and turn customer context into action with Copilot Cowork.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#sales-for-cowork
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sales_for_cowork_agent.py` and embedded as the fenced Python below (sha256 fe2c3f84f518ad1c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sales_for_cowork_agent.py` first:

```bash
python3 sales_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sales_for_cowork_agent.py   # or on stdin
python3 sales_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/sales_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sales_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sales_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Sales — Delegate sales work and turn customer context into action with Copilot Cowork.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#sales-for-cowork
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sales_for_cowork',
    "version": '3.0.3',
    "display_name": 'Sales',
    "description": 'Delegate sales work and turn customer context into action with Copilot Cowork.',
    "author": 'Microsoft',
    "tags": ['sales', 'pipeline', 'customer_engagement', 'presentations'],
    "category": 'productivity',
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
        "upstream_slug": 'sales-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#sales-for-cowork',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c5fff4fb49249661',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.4, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:presentations'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class SalesForCowork(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SalesForCowork'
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
    print(SalesForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
