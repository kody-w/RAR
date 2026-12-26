---
name: "rar-cat-agent-skills-explainer-video"
description: "Create narrated, captioned 1080p explainer videos with researched scripts, generated b-roll, and supplied screenshots."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/explainer_video", "rar_sha256": "00a0778f37716a4dee788bcb27312bc57bba061d5a55466b754f17aaee35d76c", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Damien Bird", "tags": ["video", "education", "training", "communication"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/explainer_video`. The original RAPP
agent is preserved byte-for-byte in `explainer_video_agent.py` and in the RCI capsule.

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

Explainer Video — Create narrated, captioned 1080p explainer videos with researched scripts, generated b-roll, and supplied screenshots.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/explainer-video/
  Upstream author: Damien Bird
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `explainer_video_agent.py` and embedded as the fenced Python below (sha256 00a0778f37716a4d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `explainer_video_agent.py` first:

```bash
python3 explainer_video_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 explainer_video_agent.py   # or on stdin
python3 explainer_video_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/explainer_video_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/explainer_video_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/explainer_video/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Explainer Video — Create narrated, captioned 1080p explainer videos with researched scripts, generated b-roll, and supplied screenshots.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/explainer-video/
  Upstream author: Damien Bird
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/explainer_video',
    "version": '3.0.3',
    "display_name": 'Explainer Video',
    "description": 'Create narrated, captioned 1080p explainer videos with researched scripts, generated b-roll, and supplied screenshots.',
    "author": 'Damien Bird',
    "tags": ['video', 'education', 'training', 'communication'],
    "category": 'creative',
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
        "upstream_slug": 'explainer-video',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/explainer-video/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'e1b7b2fae05c523e',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:communication'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class ExplainerVideo(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ExplainerVideo'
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
    print(ExplainerVideo().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
