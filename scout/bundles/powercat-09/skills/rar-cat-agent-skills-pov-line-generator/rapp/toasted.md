---
name: "rar-cat-agent-skills-pov-line-generator"
description: "Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/pov_line_generator", "rar_sha256": "8ea95f0160c6c084b113da7b1c893c09332c2b5479e8b63edc63bac461c60965", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["writing", "positioning", "marketing", "content", "social_media"]}
---

POV Line Generator — Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pov-line-generator/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `pov_line_generator_agent.py` and embedded as the fenced Python below (sha256 8ea95f0160c6c084…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `pov_line_generator_agent.py` first:

```bash
python3 pov_line_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 pov_line_generator_agent.py   # or on stdin
python3 pov_line_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/pov_line_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pov_line_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/pov_line_generator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
POV Line Generator — Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/pov-line-generator/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/pov_line_generator',
    "version": '2.1.3',
    "display_name": 'POV Line Generator',
    "description": 'Generate sharp, specific point-of-view lines for posts, slides, talks, campaigns, or positioning work.',
    "author": 'Simon Owen',
    "tags": ['writing', 'positioning', 'marketing', 'content', 'social_media'],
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
        "upstream_slug": 'pov-line-generator',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/pov-line-generator/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'a5bb87c7c037065c',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:writing', 'word:generate'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PovLineGenerator(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PovLineGenerator'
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
    print(PovLineGenerator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
