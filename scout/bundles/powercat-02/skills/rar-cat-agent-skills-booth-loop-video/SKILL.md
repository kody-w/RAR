---
name: "rar-cat-agent-skills-booth-loop-video"
description: "Generate a silent, looping 1920x1080 MP4 for a conference booth, kiosk, or lobby screen \u2014 rendered frame-by-frame in Python (Pillow + ffmpeg), with previews before the full render."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/booth_loop_video", "rar_sha256": "a19cad9644f608ec819e84bb8a1973c72eb7257c5ec81298b6133440ca431c3b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Al Macey", "tags": ["video", "animation", "python", "marketing", "events", "design", "ffmpeg"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/booth_loop_video`. The original RAPP
agent is preserved byte-for-byte in `booth_loop_video_agent.py` and in the RCI capsule.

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
