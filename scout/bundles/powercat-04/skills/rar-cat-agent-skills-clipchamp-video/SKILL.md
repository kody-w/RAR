---
name: "rar-cat-agent-skills-clipchamp-video"
description: "Produce a polished, narrated demo video of a live web app or Copilot Studio agent \u2014 real screen-flow footage under an AI (Ava neural) voiceover \u2014 either fully headless (ffmpeg + edge-tts) or assembled in the Clipchamp web UI as an editable project."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/clipchamp_video", "rar_sha256": "ba2cb966dadee600d07f8bcd463c5a3895b990429b084e4f8f92e979e8a2c315", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Phi-Lay Nguyen", "tags": ["video", "demo", "narration", "playwright", "ffmpeg", "copilot_studio", "clipchamp", "tts"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/clipchamp_video`. The original RAPP
agent is preserved byte-for-byte in `clipchamp_video_agent.py` and in the RCI capsule.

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
