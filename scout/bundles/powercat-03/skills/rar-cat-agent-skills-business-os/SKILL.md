---
name: "rar-cat-agent-skills-business-os"
description: "A practical operating system for Copilot Studio that gives agents a consistent way to clarify outcomes, choose the right approach, solve problems, make decisions, plan projects, improve processes, handle incidents, and turn repeatable work into reusable skills. Unlike a standard Copilot experience that relies mainly on the prompt and available context, Business OS adds a structured way of working\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/business_os", "rar_sha256": "84c2cd7e4ac773d29a488e65adca2881ea38843e869956dc0fc428dd1e312687", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Matthew James Davis", "tags": ["business", "decision_making", "problem_solving", "project_planning", "process_improvement", "governance", "skill_generation"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/business_os`. The original RAPP
agent is preserved byte-for-byte in `business_os_agent.py` and in the RCI capsule.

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
