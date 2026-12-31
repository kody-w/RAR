---
name: "rar-cat-agent-skills-meeting-moments-library-builder-cowork"
description: "Points to \"Meeting Moments Library Builder for Cowork\" in \"CAT Agent Skills\" and doesn't do it itself: Discover authorized Microsoft 365 meeting transcripts and turn them into a reviewed, searchable library of verified timestamped moments, delivered as portable HTML, CSV, and JSON files."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/meeting_moments_library_builder_cowork", "rar_sha256": "f8febbfe67bb841033e778ebbb206c8f2b226f095c7b3a0886b070d24b673e8a", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.2", "author": "Sandra Boucenna", "tags": ["meetings", "transcripts", "knowledge", "library", "deep_links", "productivity"]}
---

Meeting Moments Library Builder for Cowork — Points to "Meeting Moments Library Builder for Cowork" in "CAT Agent Skills" and doesn't do it itself: Discover authorized Microsoft 365 meeting transcripts and turn them into a reviewed, searchable library of verified timestamped moments, delivered as portable HTML, CSV, and JSON files.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/meeting-moments-library-builder-cowork/
  Upstream author: Sandra Boucenna
  Upstream version: 1.2.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `meeting_moments_library_builder_cowork_agent.py` and embedded as the fenced Python below (sha256 f8febbfe67bb8410…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `meeting_moments_library_builder_cowork_agent.py` first:

```bash
python3 meeting_moments_library_builder_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 meeting_moments_library_builder_cowork_agent.py   # or on stdin
python3 meeting_moments_library_builder_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/meeting_moments_library_builder_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/meeting_moments_library_builder_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/meeting_moments_library_builder_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Meeting Moments Library Builder for Cowork — Points to "Meeting Moments Library Builder for Cowork" in "CAT Agent Skills" and doesn't do it itself: Discover authorized Microsoft 365 meeting transcripts and turn them into a reviewed, searchable library of verified timestamped moments, delivered as portable HTML, CSV, and JSON files.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/meeting-moments-library-builder-cowork/
  Upstream author: Sandra Boucenna
  Upstream version: 1.2.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/meeting_moments_library_builder_cowork',
    "version": '3.2.2',
    "display_name": 'Meeting Moments Library Builder for Cowork',
    "description": 'Points to "Meeting Moments Library Builder for Cowork" in "CAT Agent Skills" and doesn\'t do it itself: Discover authorized Microsoft 365 meeting transcripts and turn them into a reviewed, searchable library of verified timestamped moments, delivered as portable HTML, CSV, and JSON files.',
    "author": 'Sandra Boucenna',
    "tags": ['meetings', 'transcripts', 'knowledge', 'library', 'deep_links', 'productivity'],
    "category": 'general',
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
        "upstream_slug": 'meeting-moments-library-builder-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/meeting-moments-library-builder-cowork/',
        "upstream_version": '1.2.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '53dea7d463bac4e0',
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


class MeetingMomentsLibraryBuilderCowork(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MeetingMomentsLibraryBuilderCowork'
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
    print(MeetingMomentsLibraryBuilderCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
