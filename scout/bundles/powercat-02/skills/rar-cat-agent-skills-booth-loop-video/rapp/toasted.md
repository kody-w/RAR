---
name: "rar-cat-agent-skills-booth-loop-video"
description: "Generate a silent, looping 1920x1080 MP4 for a conference booth, kiosk, or lobby screen \u2014 rendered frame-by-frame in Python (Pillow + ffmpeg), with previews before the full render."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/booth_loop_video", "rar_sha256": "a19cad9644f608ec819e84bb8a1973c72eb7257c5ec81298b6133440ca431c3b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Al Macey", "tags": ["video", "animation", "python", "marketing", "events", "design", "ffmpeg"]}
---

Booth Loop Video — Generate a silent, looping 1920x1080 MP4 for a conference booth, kiosk, or lobby screen — rendered frame-by-frame in Python (Pillow + ffmpeg), with previews before the full render.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `booth_loop_video_agent.py` and embedded as the fenced Python below (sha256 a19cad9644f608ec…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `booth_loop_video_agent.py` first:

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
Booth Loop Video — Generate a silent, looping 1920x1080 MP4 for a conference booth, kiosk, or lobby screen — rendered frame-by-frame in Python (Pillow + ffmpeg), with previews before the full render.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'Booth Loop Video',
    "description": 'Generate a silent, looping 1920x1080 MP4 for a conference booth, kiosk, or lobby screen — rendered frame-by-frame in Python (Pillow + ffmpeg), with previews before the full render.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(BoothLoopVideo().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
