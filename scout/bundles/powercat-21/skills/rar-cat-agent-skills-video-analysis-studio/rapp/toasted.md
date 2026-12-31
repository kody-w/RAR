---
name: "rar-cat-agent-skills-video-analysis-studio"
description: "Points to \"Video Analysis Studio\" in \"CAT Agent Skills\" and doesn't do it itself: Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/video_analysis_studio", "rar_sha256": "8002115c9bc68cfde239bc1fb42477a6bbcff0407f748c96ce3237bc1e42c108", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Rocky Quach", "tags": ["video", "demo", "talk_track", "narration", "dubbing", "editing", "ffmpeg"]}
---

Video Analysis Studio — Points to "Video Analysis Studio" in "CAT Agent Skills" and doesn't do it itself: Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `video_analysis_studio_agent.py` and embedded as the fenced Python below (sha256 8002115c9bc68cfd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `video_analysis_studio_agent.py` first:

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
Video Analysis Studio — Points to "Video Analysis Studio" in "CAT Agent Skills" and doesn't do it itself: Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Video Analysis Studio',
    "description": 'Points to "Video Analysis Studio" in "CAT Agent Skills" and doesn\'t do it itself: Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what\'s actually on screen.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(VideoAnalysisStudio().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
