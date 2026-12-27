---
name: "rar-cat-agent-skills-education-for-cowork"
description: "Helps education teams with teaching, governance, and institution workflows."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/education_for_cowork", "rar_sha256": "c421d72cc3f68fed8b7ca7574fc1d0ad3122f2a5fa5d69720b308df97937b892", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Microsoft", "tags": ["education", "teaching", "governance"]}
---

Education — Helps education teams with teaching, governance, and institution workflows.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/education-for-cowork/
  Upstream author: Microsoft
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `education_for_cowork_agent.py` and embedded as the fenced Python below (sha256 c421d72cc3f68fed…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `education_for_cowork_agent.py` first:

```bash
python3 education_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 education_for_cowork_agent.py   # or on stdin
python3 education_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/education_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/education_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/education_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Education — Helps education teams with teaching, governance, and institution workflows.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/education-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/education_for_cowork',
    "version": '3.0.1',
    "display_name": 'Education',
    "description": 'Helps education teams with teaching, governance, and institution workflows.',
    "author": 'Microsoft',
    "tags": ['education', 'teaching', 'governance'],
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
        "upstream_slug": 'education-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/education-for-cowork/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7bff8589117bef66',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EducationForCowork(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EducationForCowork'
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
    print(EducationForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
