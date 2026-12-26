---
name: "rar-cat-agent-skills-mct-excellence-iq"
description: "An AI-powered Instructional Intelligence Skill that helps Microsoft Certified Trainers design, deliver, assess, localize, and continuously improve world-class Microsoft learning experiences across Azure, Business Applications, Data & AI, Modern Work, and Security."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/mct_excellence_iq", "rar_sha256": "4852bb090336712fc8acec7660fd97ffc4d9dd9451cb4f8947244af1c636d822", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Faride Ilanda", "tags": ["mct", "instructional_intelligence", "microsoft_learning", "courseware", "microsoft_learn", "azure", "business_applications", "data_ai"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/mct_excellence_iq`. The original RAPP
agent is preserved byte-for-byte in `mct_excellence_iq_agent.py` and in the RCI capsule.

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
