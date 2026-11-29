---
name: "rar-cat-agent-skills-education-for-cowork"
description: "Helps education teams with teaching, governance, and institution workflows."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/education_for_cowork", "rar_sha256": "09aebdc73bf5d2693b9c9cd7b755a288e81df00f2dfbefcc0404ed12c24657d7", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Microsoft", "tags": ["education", "teaching", "governance"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#education-for-cowork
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `education_for_cowork_agent.py` and embedded as the fenced Python below (sha256 09aebdc73bf5d269…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `education_for_cowork_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#education-for-cowork
  Upstream author: Microsoft
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/education_for_cowork',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#education-for-cowork',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7d278dd8b0f951e5',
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
