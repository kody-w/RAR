---
name: "rar-cat-agent-skills-meeting-moments-library-builder-cowork"
description: "Discover authorized Microsoft 365 meeting transcripts and turn them into a reviewed, searchable library of verified timestamped moments, delivered as portable HTML, CSV, and JSON files."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/meeting_moments_library_builder_cowork", "rar_sha256": "c056dbcf5638f42d31ce1342feae13b1d1d8dc3c22c05e43b1f94a4a055234cc", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.2.0", "author": "Sandra Boucenna", "tags": ["meetings", "transcripts", "knowledge", "library", "deep_links", "productivity"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/meeting_moments_library_builder_cowork`. The original RAPP
agent is preserved byte-for-byte in `meeting_moments_library_builder_cowork_agent.py` and in the RCI capsule.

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#meeting-moments-library-builder-cowork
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `meeting_moments_library_builder_cowork_agent.py` and embedded as the fenced Python below (sha256 c056dbcf5638f42d…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `meeting_moments_library_builder_cowork_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#meeting-moments-library-builder-cowork
  Upstream author: Sandra Boucenna
  Upstream version: 1.2.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/meeting_moments_library_builder_cowork',
    "version": '3.2.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#meeting-moments-library-builder-cowork',
        "upstream_version": '1.2.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'fef8b3e3a15ad022',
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
