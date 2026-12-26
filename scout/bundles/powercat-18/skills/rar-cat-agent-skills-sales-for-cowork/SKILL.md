---
name: "rar-cat-agent-skills-sales-for-cowork"
description: "Delegate sales work and turn customer context into action with Copilot Cowork."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sales_for_cowork", "rar_sha256": "53a76c145e2eb06e11f81026bd723d2621ecc9366954c391ed4b9b52f0096910", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["sales", "pipeline", "customer_engagement", "presentations"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sales-for-cowork/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sales_for_cowork_agent.py` and embedded as the fenced Python below (sha256 53a76c145e2eb06e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sales_for_cowork_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/sales-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/sales_for_cowork',
    "version": '3.0.4',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/sales-for-cowork/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c6eb2a22189bad20',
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
