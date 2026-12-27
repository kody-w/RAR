---
name: "rar-cat-agent-skills-redlining-content"
description: "Redlines a document based on changes from a template with Track Changes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/redlining_content", "rar_sha256": "05a9a2ab6afdabadc3fe3c8893251d47c0eabeaf0e3095e4318ec49416612b9e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "AndrewHessMSFT", "tags": ["documents", "productivity"]}
---

Redlining Content — Redlines a document based on changes from a template with Track Changes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/redlining-content/
  Upstream author: AndrewHessMSFT
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `redlining_content_agent.py` and embedded as the fenced Python below (sha256 05a9a2ab6afdabad…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `redlining_content_agent.py` first:

```bash
python3 redlining_content_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 redlining_content_agent.py   # or on stdin
python3 redlining_content_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/redlining_content_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/redlining_content_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/redlining_content/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Redlining Content — Redlines a document based on changes from a template with Track Changes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/redlining-content/
  Upstream author: AndrewHessMSFT
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/redlining_content',
    "version": '3.0.3',
    "display_name": 'Redlining Content',
    "description": 'Redlines a document based on changes from a template with Track Changes.',
    "author": 'AndrewHessMSFT',
    "tags": ['documents', 'productivity'],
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
        "upstream_slug": 'redlining-content',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/redlining-content/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1a39b6b734e2ff39',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents', 'word:document'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class RedliningContent(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RedliningContent'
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
    print(RedliningContent().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
