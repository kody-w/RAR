---
name: "rar-cat-agent-skills-reg-submission-authoring"
description: "A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/reg_submission_authoring", "rar_sha256": "eadd7e534e5d9d03d6827c81eaae309e6653d361f6e0ec33fc8861b0e8271105", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.3", "author": "Microsoft", "tags": ["healthcare", "life_sciences", "regulatory", "clinical_study_report", "510k", "medical_writing"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#reg-submission-authoring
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `reg_submission_authoring_agent.py` and embedded as the fenced Python below (sha256 eadd7e534e5d9d03…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `reg_submission_authoring_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#reg-submission-authoring
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/reg_submission_authoring',
    "version": '3.0.3',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#reg-submission-authoring',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1642ba019502be89',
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
