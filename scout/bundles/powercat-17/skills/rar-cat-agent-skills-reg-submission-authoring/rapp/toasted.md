---
name: "rar-cat-agent-skills-reg-submission-authoring"
description: "Points to \"Reg Submission Authoring\" in \"CAT Agent Skills\" and doesn't do it itself: A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/reg_submission_authoring", "rar_sha256": "57a206cb463e26fa402859d04c2c530c69b180c3671d36370856af38ddd17004", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.5", "author": "Microsoft", "tags": ["healthcare", "life_sciences", "regulatory", "clinical_study_report", "510k", "medical_writing"]}
---

Reg Submission Authoring — Points to "Reg Submission Authoring" in "CAT Agent Skills" and doesn't do it itself: A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `reg_submission_authoring_agent.py` and embedded as the fenced Python below (sha256 57a206cb463e26fa…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `reg_submission_authoring_agent.py` first:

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
Reg Submission Authoring — Points to "Reg Submission Authoring" in "CAT Agent Skills" and doesn't do it itself: A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.5',
    "display_name": 'Reg Submission Authoring',
    "description": 'Points to "Reg Submission Authoring" in "CAT Agent Skills" and doesn\'t do it itself: A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(RegSubmissionAuthoring().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
