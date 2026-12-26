---
name: "rar-cat-agent-skills-video-analysis-studio"
description: "Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/video_analysis_studio", "rar_sha256": "a72d0c787461a8304d971992085b426b415ef631cddf2bc2302e69001f12740f", "source_kind": "rar-agent", "source_commit": "ee40fb51f0347d0d813ad3d4deb80eaacb3a7509", "version": "3.0.0", "author": "Rocky Quach", "tags": ["video", "demo", "talk_track", "narration", "dubbing", "editing", "ffmpeg"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#video-analysis-studio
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `video_analysis_studio_agent.py` and embedded as the fenced Python below (sha256 a72d0c787461a830…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `video_analysis_studio_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#video-analysis-studio
  Upstream author: Rocky Quach
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/video_analysis_studio',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#video-analysis-studio',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '963c9b3ed6046b8e',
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
