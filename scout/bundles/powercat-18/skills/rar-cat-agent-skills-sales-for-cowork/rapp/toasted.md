---
name: "rar-cat-agent-skills-sales-for-cowork"
description: "Delegate sales work and turn customer context into action with Copilot Cowork."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/sales_for_cowork", "rar_sha256": "53a76c145e2eb06e11f81026bd723d2621ecc9366954c391ed4b9b52f0096910", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["sales", "pipeline", "customer_engagement", "presentations"]}
---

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
