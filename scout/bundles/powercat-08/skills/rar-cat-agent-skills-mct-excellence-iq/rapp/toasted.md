---
name: "rar-cat-agent-skills-mct-excellence-iq"
description: "An AI-powered Instructional Intelligence Skill that helps Microsoft Certified Trainers design, deliver, assess, localize, and continuously improve world-class Microsoft learning experiences across Azure, Business Applications, Data & AI, Modern Work, and Security."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/mct_excellence_iq", "rar_sha256": "4852bb090336712fc8acec7660fd97ffc4d9dd9451cb4f8947244af1c636d822", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Faride Ilanda", "tags": ["mct", "instructional_intelligence", "microsoft_learning", "courseware", "microsoft_learn", "azure", "business_applications", "data_ai"]}
---

MCT Excellence IQ — An AI-powered Instructional Intelligence Skill that helps Microsoft Certified Trainers design, deliver, assess, localize, and continuously improve world-class Microsoft learning experiences across Azure, Business Applications, Data & AI, Modern Work, and Security.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `mct_excellence_iq_agent.py` and embedded as the fenced Python below (sha256 4852bb090336712f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `mct_excellence_iq_agent.py` first:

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
MCT Excellence IQ — An AI-powered Instructional Intelligence Skill that helps Microsoft Certified Trainers design, deliver, assess, localize, and continuously improve world-class Microsoft learning experiences across Azure, Business Applications, Data & AI, Modern Work, and Security.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.3',
    "display_name": 'MCT Excellence IQ',
    "description": 'An AI-powered Instructional Intelligence Skill that helps Microsoft Certified Trainers design, deliver, assess, localize, and continuously improve world-class Microsoft learning experiences across Azure, Business Applications, Data & AI, Modern Work, and Security.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(MctExcellenceIq().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
