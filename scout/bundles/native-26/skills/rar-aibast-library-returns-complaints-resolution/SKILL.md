---
name: "rar-aibast-library-returns-complaints-resolution"
description: "Draft privacy-safe return reviews, complaint classifications, resolution options, and aggregate trend analysis for authorized human decision-makers."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/returns_complaints_resolution", "rar_sha256": "f103ae7874bd7a35563ac72fb6db062facccd5ed0f626f92d7a594fc2c3074b1", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["returns", "complaints", "customer_service", "resolution", "retail"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/returns_complaints_resolution`. The original RAPP
agent is preserved byte-for-byte in `returns_complaints_resolution_agent.py` and in the RCI capsule.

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
