---
name: "rar-cat-agent-skills-meeting-moments-library-builder-cowork"
description: "Discover authorized Microsoft 365 meeting transcripts and turn them into a reviewed, searchable library of verified timestamped moments, delivered as portable HTML, CSV, and JSON files."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/meeting_moments_library_builder_cowork", "rar_sha256": "707905b7527e5dbc981c5dbe67ec1719b854500cc90099b92e7f7695d16e755e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.2.1", "author": "Sandra Boucenna", "tags": ["meetings", "transcripts", "knowledge", "library", "deep_links", "productivity"]}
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
