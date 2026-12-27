---
name: "rar-cat-agent-skills-video-analysis-studio"
description: "Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/video_analysis_studio", "rar_sha256": "045f616db819752465da7fa37ee8f026e7779fff1224e9b620caf4b2b3f552ef", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Rocky Quach", "tags": ["video", "demo", "talk_track", "narration", "dubbing", "editing", "ffmpeg"]}
---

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
