---
name: "rar-aibast-library-returns-complaints-resolution"
description: "Draft privacy-safe return reviews, complaint classifications, resolution options, and aggregate trend analysis for authorized human decision-makers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/returns_complaints_resolution", "rar_sha256": "f103ae7874bd7a35563ac72fb6db062facccd5ed0f626f92d7a594fc2c3074b1", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["returns", "complaints", "customer_service", "resolution", "retail"]}
---

Returns and Complaints Resolution Agent — Draft privacy-safe return reviews, complaint classifications, resolution options, and aggregate trend analysis for authorized human decision-makers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/returns_complaints_resolution_stack/returns_complaints_resolution_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `returns_complaints_resolution_agent.py` and embedded as the fenced Python below (sha256 f103ae7874bd7a35…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `returns_complaints_resolution_agent.py` first:

```bash
python3 returns_complaints_resolution_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 returns_complaints_resolution_agent.py   # or on stdin
python3 returns_complaints_resolution_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/returns_complaints_resolution_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/returns_complaints_resolution_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/returns_complaints_resolution/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Returns and Complaints Resolution Agent — Draft privacy-safe return reviews, complaint classifications, resolution options, and aggregate trend analysis for authorized human decision-makers.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/returns_complaints_resolution_stack/returns_complaints_resolution_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/returns_complaints_resolution',
    "version": '3.0.0',
    "display_name": 'Returns and Complaints Resolution Agent',
    "description": 'Draft privacy-safe return reviews, complaint classifications, resolution options, and aggregate trend analysis for authorized human decision-makers.',
    "author": 'AIBAST',
    "tags": ['returns', 'complaints', 'customer_service', 'resolution', 'retail'],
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
        "upstream_slug": 'returns-complaints-resolution',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/returns_complaints_resolution_stack/returns_complaints_resolution_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'f112ff173ff9b0a3',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/retail_cpg_stacks/returns_complaints_resolution_stack/returns_complaints_resolution_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class ReturnsComplaintsResolution(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ReturnsComplaintsResolution'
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
    print(ReturnsComplaintsResolution().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
