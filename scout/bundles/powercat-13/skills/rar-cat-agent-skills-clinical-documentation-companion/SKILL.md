---
name: "rar-cat-agent-skills-clinical-documentation-companion"
description: "The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/clinical_documentation_companion", "rar_sha256": "0dd7b10c4d479dcc5350c0804a8c67b10753791f372d94f2ee3e6fc7eb509016", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["healthcare", "clinical_documentation", "referral", "after_visit_summary", "quality_measures", "coding"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/clinical-documentation-companion/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clinical_documentation_companion_agent.py` and embedded as the fenced Python below (sha256 0dd7b10c4d479dcc…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clinical_documentation_companion_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/clinical-documentation-companion/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/clinical_documentation_companion',
    "version": '3.0.4',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/clinical-documentation-companion/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '672f5d102ea9a2f8',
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
