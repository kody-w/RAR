---
name: "rar-cat-agent-skills-mct-excellence-iq"
description: "Points to \"MCT Excellence IQ\" in \"CAT Agent Skills\" and doesn't do it itself: An AI-powered Instructional Intelligence Skill that helps Microsoft Certified Trainers design, deliver, assess, localize, and continuously improve world-class Microsoft learning experiences across Azure, Business Applications, Data & AI, Modern Work, and Security."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/mct_excellence_iq", "rar_sha256": "ed4fc8164b86b37c87cefa0ff049757120a73293e2ff1ef93965a40a7c856f32", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Faride Ilanda", "tags": ["mct", "instructional_intelligence", "microsoft_learning", "courseware", "microsoft_learn", "azure", "business_applications", "data_ai"]}
---

MCT Excellence IQ — Points to "MCT Excellence IQ" in "CAT Agent Skills" and doesn't do it itself: An AI-powered Instructional Intelligence Skill that helps Microsoft Certified Trainers design, deliver, assess, localize, and continuously improve world-class Microsoft learning experiences across Azure, Business Applications, Data & AI, Modern Work, and Security.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/mct-excellence-iq/
  Upstream author: Faride Ilanda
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `mct_excellence_iq_agent.py` and embedded as the fenced Python below (sha256 ed4fc8164b86b37c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `mct_excellence_iq_agent.py` first:

```bash
python3 mct_excellence_iq_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 mct_excellence_iq_agent.py   # or on stdin
python3 mct_excellence_iq_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/mct_excellence_iq_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/mct_excellence_iq_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/mct_excellence_iq/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
MCT Excellence IQ — Points to "MCT Excellence IQ" in "CAT Agent Skills" and doesn't do it itself: An AI-powered Instructional Intelligence Skill that helps Microsoft Certified Trainers design, deliver, assess, localize, and continuously improve world-class Microsoft learning experiences across Azure, Business Applications, Data & AI, Modern Work, and Security.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/mct-excellence-iq/
  Upstream author: Faride Ilanda
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/mct_excellence_iq',
    "version": '3.0.4',
    "display_name": 'MCT Excellence IQ',
    "description": 'Points to "MCT Excellence IQ" in "CAT Agent Skills" and doesn\'t do it itself: An AI-powered Instructional Intelligence Skill that helps Microsoft Certified Trainers design, deliver, assess, localize, and continuously improve world-class Microsoft learning experiences across Azure, Business Applications, Data & AI, Modern Work, and Security.',
    "author": 'Faride Ilanda',
    "tags": ['mct', 'instructional_intelligence', 'microsoft_learning', 'courseware', 'microsoft_learn', 'azure', 'business_applications', 'data_ai'],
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
        "upstream_slug": 'mct-excellence-iq',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/mct-excellence-iq/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f4614351c3bbf2bc',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.6, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:security', 'word:assess'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class MctExcellenceIq(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'MctExcellenceIq'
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
    print(MctExcellenceIq().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
