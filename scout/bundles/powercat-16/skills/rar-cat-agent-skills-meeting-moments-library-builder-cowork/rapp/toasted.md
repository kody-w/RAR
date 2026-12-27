---
name: "rar-cat-agent-skills-meeting-moments-library-builder-cowork"
description: "Discover authorized Microsoft 365 meeting transcripts and turn them into a reviewed, searchable library of verified timestamped moments, delivered as portable HTML, CSV, and JSON files."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/meeting_moments_library_builder_cowork", "rar_sha256": "707905b7527e5dbc981c5dbe67ec1719b854500cc90099b92e7f7695d16e755e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.2.1", "author": "Sandra Boucenna", "tags": ["meetings", "transcripts", "knowledge", "library", "deep_links", "productivity"]}
---

Meeting Moments Library Builder for Cowork — Discover authorized Microsoft 365 meeting transcripts and turn them into a reviewed, searchable library of verified timestamped moments, delivered as portable HTML, CSV, and JSON files.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `meeting_moments_library_builder_cowork_agent.py` and embedded as the fenced Python below (sha256 707905b7527e5dbc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `meeting_moments_library_builder_cowork_agent.py` first:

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
Meeting Moments Library Builder for Cowork — Discover authorized Microsoft 365 meeting transcripts and turn them into a reviewed, searchable library of verified timestamped moments, delivered as portable HTML, CSV, and JSON files.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.2.1',
    "display_name": 'Meeting Moments Library Builder for Cowork',
    "description": 'Discover authorized Microsoft 365 meeting transcripts and turn them into a reviewed, searchable library of verified timestamped moments, delivered as portable HTML, CSV, and JSON files.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(MeetingMomentsLibraryBuilderCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
