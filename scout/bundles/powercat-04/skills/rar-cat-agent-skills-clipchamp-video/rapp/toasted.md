---
name: "rar-cat-agent-skills-clipchamp-video"
description: "Produce a polished, narrated demo video of a live web app or Copilot Studio agent \u2014 real screen-flow footage under an AI (Ava neural) voiceover \u2014 either fully headless (ffmpeg + edge-tts) or assembled in the Clipchamp web UI as an editable project."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/clipchamp_video", "rar_sha256": "ba2cb966dadee600d07f8bcd463c5a3895b990429b084e4f8f92e979e8a2c315", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Phi-Lay Nguyen", "tags": ["video", "demo", "narration", "playwright", "ffmpeg", "copilot_studio", "clipchamp", "tts"]}
---

Clipchamp Narrated Demo Video — Produce a polished, narrated demo video of a live web app or Copilot Studio agent — real screen-flow footage under an AI (Ava neural) voiceover — either fully headless (ffmpeg + edge-tts) or assembled in the Clipchamp web UI as an editable project.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/clipchamp-video/
  Upstream author: Phi-Lay Nguyen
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clipchamp_video_agent.py` and embedded as the fenced Python below (sha256 ba2cb966dadee600…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clipchamp_video_agent.py` first:

```bash
python3 clipchamp_video_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 clipchamp_video_agent.py   # or on stdin
python3 clipchamp_video_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/clipchamp_video_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/clipchamp_video_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/clipchamp_video/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Clipchamp Narrated Demo Video — Produce a polished, narrated demo video of a live web app or Copilot Studio agent — real screen-flow footage under an AI (Ava neural) voiceover — either fully headless (ffmpeg + edge-tts) or assembled in the Clipchamp web UI as an editable project.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/clipchamp-video/
  Upstream author: Phi-Lay Nguyen
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/clipchamp_video',
    "version": '3.0.3',
    "display_name": 'Clipchamp Narrated Demo Video',
    "description": 'Produce a polished, narrated demo video of a live web app or Copilot Studio agent — real screen-flow footage under an AI (Ava neural) voiceover — either fully headless (ffmpeg + edge-tts) or assembled in the Clipchamp web UI as an editable project.',
    "author": 'Phi-Lay Nguyen',
    "tags": ['video', 'demo', 'narration', 'playwright', 'ffmpeg', 'copilot_studio', 'clipchamp', 'tts'],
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
        "upstream_slug": 'clipchamp-video',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/clipchamp-video/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'ceb2b97a648f0241',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:produce'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class ClipchampVideo(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ClipchampVideo'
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
    print(ClipchampVideo().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
