---
name: "rar-cat-agent-skills-conference-session-abstract-pack"
description: "Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/conference_session_abstract_pack", "rar_sha256": "57398500a806fa78be1bf84b8ad0bb2210eb968ac44ef66c4a0eb841256d7526", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["writing", "conference", "abstract", "speaking", "content", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/conference_session_abstract_pack`. The original RAPP
agent is preserved byte-for-byte in `conference_session_abstract_pack_agent.py` and in the RCI capsule.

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

Conference Session Abstract Pack — Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/conference-session-abstract-pack/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `conference_session_abstract_pack_agent.py` and embedded as the fenced Python below (sha256 57398500a806fa78…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `conference_session_abstract_pack_agent.py` first:

```bash
python3 conference_session_abstract_pack_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 conference_session_abstract_pack_agent.py   # or on stdin
python3 conference_session_abstract_pack_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/conference_session_abstract_pack_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/conference_session_abstract_pack_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/conference_session_abstract_pack/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Conference Session Abstract Pack — Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/conference-session-abstract-pack/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/conference_session_abstract_pack',
    "version": '2.1.3',
    "display_name": 'Conference Session Abstract Pack',
    "description": 'Create CFP-ready talk titles, abstracts, takeaways, speaker notes, and submission copy from a topic.',
    "author": 'Simon Owen',
    "tags": ['writing', 'conference', 'abstract', 'speaking', 'content', 'productivity'],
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
        "upstream_slug": 'conference-session-abstract-pack',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/conference-session-abstract-pack/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'af1f6bbe55f99d05',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class ConferenceSessionAbstractPack(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ConferenceSessionAbstractPack'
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
    print(ConferenceSessionAbstractPack().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
