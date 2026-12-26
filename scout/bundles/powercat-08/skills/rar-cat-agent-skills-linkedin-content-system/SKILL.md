---
name: "rar-cat-agent-skills-linkedin-content-system"
description: "Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/linkedin_content_system", "rar_sha256": "4e44f9e7632bf4d517cc5039fffb186d21d87c45d9639c914a79bb779276efb5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["linkedin", "social_media", "writing", "marketing", "content"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/linkedin_content_system`. The original RAPP
agent is preserved byte-for-byte in `linkedin_content_system_agent.py` and in the RCI capsule.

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

LinkedIn Content System — Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-system/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `linkedin_content_system_agent.py` and embedded as the fenced Python below (sha256 4e44f9e7632bf4d5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `linkedin_content_system_agent.py` first:

```bash
python3 linkedin_content_system_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 linkedin_content_system_agent.py   # or on stdin
python3 linkedin_content_system_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/linkedin_content_system_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/linkedin_content_system_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/linkedin_content_system/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
LinkedIn Content System — Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-system/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/linkedin_content_system',
    "version": '2.1.3',
    "display_name": 'LinkedIn Content System',
    "description": 'Create evidence-led LinkedIn posts, promos, newsletter intros, and long-form copy from supplied facts or drafts.',
    "author": 'Simon Owen',
    "tags": ['linkedin', 'social_media', 'writing', 'marketing', 'content'],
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
        "upstream_slug": 'linkedin-content-system',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/linkedin-content-system/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '98bb5eb003a961be',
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


class LinkedinContentSystem(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LinkedinContentSystem'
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
    print(LinkedinContentSystem().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
