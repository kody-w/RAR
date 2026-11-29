---
name: "rar-aibast-library-public-correspondence-response"
description: "Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/public_correspondence_response", "rar_sha256": "dd58cc1d3f5bf8afdb7e9f8af79ea539b35ce9a47477a1ce6d4f920d342323a0", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["government", "correspondence", "constituent_services", "public_works", "drafting", "knowledge_reuse"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/public_correspondence_response`. The original RAPP
agent is preserved byte-for-byte in `public_correspondence_response_agent.py` and in the RCI capsule.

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

Public Correspondence Agent — Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `public_correspondence_response_agent.py` and embedded as the fenced Python below (sha256 dd58cc1d3f5bf8af…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `public_correspondence_response_agent.py` first:

```bash
python3 public_correspondence_response_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 public_correspondence_response_agent.py   # or on stdin
python3 public_correspondence_response_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/public_correspondence_response_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/public_correspondence_response_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/public_correspondence_response/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Public Correspondence Agent — Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/public_correspondence_response',
    "version": '3.0.0',
    "display_name": 'Public Correspondence Agent',
    "description": 'Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply.',
    "author": 'AIBAST',
    "tags": ['government', 'correspondence', 'constituent_services', 'public_works', 'drafting', 'knowledge_reuse'],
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
        "upstream_slug": 'public-correspondence-response',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'abaf5faeced9f781',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PublicCorrespondenceResponse(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PublicCorrespondenceResponse'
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
    print(PublicCorrespondenceResponse().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
