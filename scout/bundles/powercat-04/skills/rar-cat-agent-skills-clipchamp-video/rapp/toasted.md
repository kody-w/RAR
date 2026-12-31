---
name: "rar-cat-agent-skills-clipchamp-video"
description: "Points to \"Clipchamp Narrated Demo Video\" in \"CAT Agent Skills\" and doesn't do it itself: Produce a polished, narrated demo video of a live web app or Copilot Studio agent \u2014 real screen-flow footage under an AI (Ava neural) voiceover \u2014 either fully headless (ffmpeg + edge-tts) or assembled in the Clipchamp web UI as an editable project."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/clipchamp_video", "rar_sha256": "6c7d3c76c56fde485e68b649b2cdfc98b7e648d1ad811bc83e355281a8e7da14", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Phi-Lay Nguyen", "tags": ["video", "demo", "narration", "playwright", "ffmpeg", "copilot_studio", "clipchamp", "tts"]}
---

Clipchamp Narrated Demo Video — Points to "Clipchamp Narrated Demo Video" in "CAT Agent Skills" and doesn't do it itself: Produce a polished, narrated demo video of a live web app or Copilot Studio agent — real screen-flow footage under an AI (Ava neural) voiceover — either fully headless (ffmpeg + edge-tts) or assembled in the Clipchamp web UI as an editable project.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clipchamp_video_agent.py` and embedded as the fenced Python below (sha256 6c7d3c76c56fde48…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clipchamp_video_agent.py` first:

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
Clipchamp Narrated Demo Video — Points to "Clipchamp Narrated Demo Video" in "CAT Agent Skills" and doesn't do it itself: Produce a polished, narrated demo video of a live web app or Copilot Studio agent — real screen-flow footage under an AI (Ava neural) voiceover — either fully headless (ffmpeg + edge-tts) or assembled in the Clipchamp web UI as an editable project.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Clipchamp Narrated Demo Video',
    "description": 'Points to "Clipchamp Narrated Demo Video" in "CAT Agent Skills" and doesn\'t do it itself: Produce a polished, narrated demo video of a live web app or Copilot Studio agent — real screen-flow footage under an AI (Ava neural) voiceover — either fully headless (ffmpeg + edge-tts) or assembled in the Clipchamp web UI as an editable project.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
