---
name: "rar-cat-agent-skills-booth-loop-video"
description: "Points to \"Booth Loop Video\" in \"CAT Agent Skills\" and doesn't do it itself: Generate a silent, looping 1920x1080 MP4 for a conference booth, kiosk, or lobby screen \u2014 rendered frame-by-frame in Python (Pillow + ffmpeg), with previews before the full render."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/booth_loop_video", "rar_sha256": "9aef92319a4d6a06980d4acbbda40e898e048b922cd94a853eb0bfb71b5687b4", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Al Macey", "tags": ["video", "animation", "python", "marketing", "events", "design", "ffmpeg"]}
---

Booth Loop Video — Points to "Booth Loop Video" in "CAT Agent Skills" and doesn't do it itself: Generate a silent, looping 1920x1080 MP4 for a conference booth, kiosk, or lobby screen — rendered frame-by-frame in Python (Pillow + ffmpeg), with previews before the full render.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/booth-loop-video/
  Upstream author: Al Macey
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `booth_loop_video_agent.py` and embedded as the fenced Python below (sha256 9aef92319a4d6a06…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `booth_loop_video_agent.py` first:

```bash
python3 booth_loop_video_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 booth_loop_video_agent.py   # or on stdin
python3 booth_loop_video_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/booth_loop_video_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/booth_loop_video_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/booth_loop_video/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Booth Loop Video — Points to "Booth Loop Video" in "CAT Agent Skills" and doesn't do it itself: Generate a silent, looping 1920x1080 MP4 for a conference booth, kiosk, or lobby screen — rendered frame-by-frame in Python (Pillow + ffmpeg), with previews before the full render.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/booth-loop-video/
  Upstream author: Al Macey
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/booth_loop_video',
    "version": '3.0.4',
    "display_name": 'Booth Loop Video',
    "description": 'Points to "Booth Loop Video" in "CAT Agent Skills" and doesn\'t do it itself: Generate a silent, looping 1920x1080 MP4 for a conference booth, kiosk, or lobby screen — rendered frame-by-frame in Python (Pillow + ffmpeg), with previews before the full render.',
    "author": 'Al Macey',
    "tags": ['video', 'animation', 'python', 'marketing', 'events', 'design', 'ffmpeg'],
    "category": 'devtools',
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
        "upstream_slug": 'booth-loop-video',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/booth-loop-video/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '6437ab76634bad98',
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.667, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:design'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class BoothLoopVideo(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BoothLoopVideo'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(BoothLoopVideo().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
