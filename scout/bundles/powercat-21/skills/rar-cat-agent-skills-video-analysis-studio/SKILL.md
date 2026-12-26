---
name: "rar-cat-agent-skills-video-analysis-studio"
description: "Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/video_analysis_studio", "rar_sha256": "045f616db819752465da7fa37ee8f026e7779fff1224e9b620caf4b2b3f552ef", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Rocky Quach", "tags": ["video", "demo", "talk_track", "narration", "dubbing", "editing", "ffmpeg"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/video_analysis_studio`. The original RAPP
agent is preserved byte-for-byte in `video_analysis_studio_agent.py` and in the RCI capsule.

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

Video Analysis Studio — Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/video-analysis-studio/
  Upstream author: Rocky Quach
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
      "description": "The input to convert \u2014 path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `video_analysis_studio_agent.py` and embedded as the fenced Python below (sha256 045f616db8197524…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `video_analysis_studio_agent.py` first:

```bash
python3 video_analysis_studio_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 video_analysis_studio_agent.py   # or on stdin
python3 video_analysis_studio_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/video_analysis_studio_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/video_analysis_studio_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/video_analysis_studio/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Video Analysis Studio — Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/video-analysis-studio/
  Upstream author: Rocky Quach
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/video_analysis_studio',
    "version": '3.0.1',
    "display_name": 'Video Analysis Studio',
    "description": "Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen.",
    "author": 'Rocky Quach',
    "tags": ['video', 'demo', 'talk_track', 'narration', 'dubbing', 'editing', 'ffmpeg'],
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
        "upstream_slug": 'video-analysis-studio',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/video-analysis-studio/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '876e5d7270ca766f',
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['word:into'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class VideoAnalysisStudio(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'VideoAnalysisStudio'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The input to convert — path, URL or payload.', 'type': 'string'}, 'target_format': {'description': 'Optional. The desired output format.', 'type': 'string'}},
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
    print(VideoAnalysisStudio().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
