---
name: "rar-cat-agent-skills-explainer-video"
description: "Create narrated, captioned 1080p explainer videos with researched scripts, generated b-roll, and supplied screenshots."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/explainer_video", "rar_sha256": "00a0778f37716a4dee788bcb27312bc57bba061d5a55466b754f17aaee35d76c", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Damien Bird", "tags": ["video", "education", "training", "communication"]}
---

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
