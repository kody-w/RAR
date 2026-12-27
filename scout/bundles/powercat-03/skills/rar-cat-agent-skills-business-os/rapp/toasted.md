---
name: "rar-cat-agent-skills-business-os"
description: "A practical operating system for Copilot Studio that gives agents a consistent way to clarify outcomes, choose the right approach, solve problems, make decisions, plan projects, improve processes, handle incidents, and turn repeatable work into reusable skills. Unlike a standard Copilot experience that relies mainly on the prompt and available context, Business OS adds a structured way of working\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/business_os", "rar_sha256": "84c2cd7e4ac773d29a488e65adca2881ea38843e869956dc0fc428dd1e312687", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Matthew James Davis", "tags": ["business", "decision_making", "problem_solving", "project_planning", "process_improvement", "governance", "skill_generation"]}
---

Business OS — A practical operating system for Copilot Studio that gives agents a consistent way to clarify outcomes, choose the right approach, solve problems, make decisions, plan projects, improve processes, handle incidents, and turn repeatable work into reusable skills. Unlike a standard Copilot experience that relies mainly on the prompt and available context, Business OS adds a structured way of working…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/business-os/
  Upstream author: Matthew James Davis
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `business_os_agent.py` and embedded as the fenced Python below (sha256 84c2cd7e4ac773d2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `business_os_agent.py` first:

```bash
python3 business_os_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 business_os_agent.py   # or on stdin
python3 business_os_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/business_os_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/business_os_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/business_os/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Business OS — A practical operating system for Copilot Studio that gives agents a consistent way to clarify outcomes, choose the right approach, solve problems, make decisions, plan projects, improve processes, handle incidents, and turn repeatable work into reusable skills. Unlike a standard Copilot experience that relies mainly on the prompt and available context, Business OS adds a structured way of working…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/business-os/
  Upstream author: Matthew James Davis
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/business_os',
    "version": '3.0.3',
    "display_name": 'Business OS',
    "description": 'A practical operating system for Copilot Studio that gives agents a consistent way to clarify outcomes, choose the right approach, solve problems, make decisions, plan projects, improve processes, handle incidents, and turn repeatable work into reusable skills. Unlike a standard Copilot experience that relies mainly on the prompt and available context, Business OS adds a structured way of working…',
    "author": 'Matthew James Davis',
    "tags": ['business', 'decision_making', 'problem_solving', 'project_planning', 'process_improvement', 'governance', 'skill_generation'],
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
        "upstream_slug": 'business-os',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/business-os/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '49253afcf025188a',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class BusinessOs(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'BusinessOs'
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
    print(BusinessOs().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
