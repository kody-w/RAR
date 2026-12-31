---
name: "rar-cat-agent-skills-business-os"
description: "Points to \"Business OS\" in \"CAT Agent Skills\" and doesn't do it itself: A practical operating system for Copilot Studio that gives agents a consistent way to clarify outcomes, choose the right approach, solve problems, make decisions, plan projects, improve processes, handle incidents, and turn repeatable work into reusable skills. Unlike a standard Copilot experience that relies mainly on the prompt and available context, Business OS adds a structured way of working\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/business_os", "rar_sha256": "c6a7e170a8ccdd93793599701fc3795ef0d70645475ac9b83421cc090888622f", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Matthew James Davis", "tags": ["business", "decision_making", "problem_solving", "project_planning", "process_improvement", "governance", "skill_generation"]}
---

Business OS — Points to "Business OS" in "CAT Agent Skills" and doesn't do it itself: A practical operating system for Copilot Studio that gives agents a consistent way to clarify outcomes, choose the right approach, solve problems, make decisions, plan projects, improve processes, handle incidents, and turn repeatable work into reusable skills. Unlike a standard Copilot experience that relies mainly on the prompt and available context, Business OS adds a structured way of working…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `business_os_agent.py` and embedded as the fenced Python below (sha256 c6a7e170a8ccdd93…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `business_os_agent.py` first:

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
Business OS — Points to "Business OS" in "CAT Agent Skills" and doesn't do it itself: A practical operating system for Copilot Studio that gives agents a consistent way to clarify outcomes, choose the right approach, solve problems, make decisions, plan projects, improve processes, handle incidents, and turn repeatable work into reusable skills. Unlike a standard Copilot experience that relies mainly on the prompt and available context, Business OS adds a structured way of working…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Business OS',
    "description": 'Points to "Business OS" in "CAT Agent Skills" and doesn\'t do it itself: A practical operating system for Copilot Studio that gives agents a consistent way to clarify outcomes, choose the right approach, solve problems, make decisions, plan projects, improve processes, handle incidents, and turn repeatable work into reusable skills. Unlike a standard Copilot experience that relies mainly on the prompt and available context, Business OS adds a structured way of working…',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(BusinessOs().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
