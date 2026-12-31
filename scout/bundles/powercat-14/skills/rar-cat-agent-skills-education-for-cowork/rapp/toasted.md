---
name: "rar-cat-agent-skills-education-for-cowork"
description: "Points to \"Education\" in \"CAT Agent Skills\" and doesn't do it itself: Helps education teams with teaching, governance, and institution workflows."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/education_for_cowork", "rar_sha256": "304c3d8c07f8f5cdb7119673dbf9a4d6978da86c6422ceb4e20424db5799e140", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Microsoft", "tags": ["education", "teaching", "governance"]}
---

Education — Points to "Education" in "CAT Agent Skills" and doesn't do it itself: Helps education teams with teaching, governance, and institution workflows.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `education_for_cowork_agent.py` and embedded as the fenced Python below (sha256 304c3d8c07f8f5cd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `education_for_cowork_agent.py` first:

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
Education — Points to "Education" in "CAT Agent Skills" and doesn't do it itself: Helps education teams with teaching, governance, and institution workflows.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.2',
    "display_name": 'Education',
    "description": 'Points to "Education" in "CAT Agent Skills" and doesn\'t do it itself: Helps education teams with teaching, governance, and institution workflows.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(EducationForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
