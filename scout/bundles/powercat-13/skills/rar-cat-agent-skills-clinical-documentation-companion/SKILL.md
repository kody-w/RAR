---
name: "rar-cat-agent-skills-clinical-documentation-companion"
description: "The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/clinical_documentation_companion", "rar_sha256": "e205f7550bed27bf4527e60b9be0dec047a976c1de773f5c6bc2208d15798c9c", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.3", "author": "Microsoft", "tags": ["healthcare", "clinical_documentation", "referral", "after_visit_summary", "quality_measures", "coding"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/clinical_documentation_companion`. The original RAPP
agent is preserved byte-for-byte in `clinical_documentation_companion_agent.py` and in the RCI capsule.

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

Clinical Docs Companion — The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#clinical-documentation-companion
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clinical_documentation_companion_agent.py` and embedded as the fenced Python below (sha256 e205f7550bed27bf…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clinical_documentation_companion_agent.py` first:

```bash
python3 clinical_documentation_companion_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 clinical_documentation_companion_agent.py   # or on stdin
python3 clinical_documentation_companion_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/clinical_documentation_companion_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/clinical_documentation_companion_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/clinical_documentation_companion/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Clinical Docs Companion — The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#clinical-documentation-companion
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/clinical_documentation_companion',
    "version": '3.0.3',
    "display_name": 'Clinical Docs Companion',
    "description": 'The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note.',
    "author": 'Microsoft',
    "tags": ['healthcare', 'clinical_documentation', 'referral', 'after_visit_summary', 'quality_measures', 'coding'],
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
        "upstream_slug": 'clinical-documentation-companion',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#clinical-documentation-companion',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'cf1bc10c06c22185',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ClinicalDocumentationCompanion(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ClinicalDocumentationCompanion'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(ClinicalDocumentationCompanion().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
