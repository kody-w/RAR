---
name: "rar-cat-agent-skills-education-for-cowork"
description: "Helps education teams with teaching, governance, and institution workflows."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/education_for_cowork", "rar_sha256": "c421d72cc3f68fed8b7ca7574fc1d0ad3122f2a5fa5d69720b308df97937b892", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Microsoft", "tags": ["education", "teaching", "governance"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/education_for_cowork`. The original RAPP
agent is preserved byte-for-byte in `education_for_cowork_agent.py` and in the RCI capsule.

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
