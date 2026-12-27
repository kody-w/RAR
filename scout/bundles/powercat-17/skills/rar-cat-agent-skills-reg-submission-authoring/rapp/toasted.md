---
name: "rar-cat-agent-skills-reg-submission-authoring"
description: "A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/reg_submission_authoring", "rar_sha256": "3f1035fa4ea92afb5522cd8350e6813a05460780ef32aae8ccf4690a7393bd7b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["healthcare", "life_sciences", "regulatory", "clinical_study_report", "510k", "medical_writing"]}
---

Reg Submission Authoring — A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/reg-submission-authoring/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `reg_submission_authoring_agent.py` and embedded as the fenced Python below (sha256 3f1035fa4ea92afb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `reg_submission_authoring_agent.py` first:

```bash
python3 reg_submission_authoring_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 reg_submission_authoring_agent.py   # or on stdin
python3 reg_submission_authoring_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/reg_submission_authoring_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/reg_submission_authoring_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/reg_submission_authoring/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Reg Submission Authoring — A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/reg-submission-authoring/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/reg_submission_authoring',
    "version": '3.0.4',
    "display_name": 'Reg Submission Authoring',
    "description": 'A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items.',
    "author": 'Microsoft',
    "tags": ['healthcare', 'life_sciences', 'regulatory', 'clinical_study_report', '510k', 'medical_writing'],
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
        "upstream_slug": 'reg-submission-authoring',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/reg-submission-authoring/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '125c60568f2bfd71',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class RegSubmissionAuthoring(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RegSubmissionAuthoring'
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
    print(RegSubmissionAuthoring().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
