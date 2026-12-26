---
name: "rar-cat-agent-skills-reg-submission-authoring"
description: "A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/reg_submission_authoring", "rar_sha256": "3f1035fa4ea92afb5522cd8350e6813a05460780ef32aae8ccf4690a7393bd7b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["healthcare", "life_sciences", "regulatory", "clinical_study_report", "510k", "medical_writing"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/reg_submission_authoring`. The original RAPP
agent is preserved byte-for-byte in `reg_submission_authoring_agent.py` and in the RCI capsule.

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

Reg Submission Authoring — A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `reg_submission_authoring_agent.py` and embedded as the fenced Python below (sha256 3f1035fa4ea92afb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `reg_submission_authoring_agent.py` first:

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
Reg Submission Authoring — A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.4',
    "display_name": 'Reg Submission Authoring',
    "description": 'A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(RegSubmissionAuthoring().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
