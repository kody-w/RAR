---
name: "rar-aibast-library-prior-authorization"
description: "Assembles synthetic payer and clinical evidence for human utilization review: the patient request, payer-criteria match, a ready-to-submit packet, documentation strengths and appeal strategy, a proposed tracking plan, the authorization portfolio and denial reviews; it never predicts, grants, denies, submits, or changes an authorization and never sends a notification."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/prior_authorization", "rar_sha256": "1c52bf6355210c692602f1a4eb913f418eb7999db23d7b4525ae2579cf5d749c", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["prior_auth", "evidence_packet", "payer_criteria", "healthcare", "human_review"]}
---

Prior Authorization Agent — Assembles synthetic payer and clinical evidence for human utilization review: the patient request, payer-criteria match, a ready-to-submit packet, documentation strengths and appeal strategy, a proposed tracking plan, the authorization portfolio and denial reviews; it never predicts, grants, denies, submits, or changes an authorization and never sends a notification.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/prior_authorization_stack/prior_authorization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prior_authorization_agent.py` and embedded as the fenced Python below (sha256 1c52bf6355210c69…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prior_authorization_agent.py` first:

```bash
python3 prior_authorization_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 prior_authorization_agent.py   # or on stdin
python3 prior_authorization_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/prior_authorization_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/prior_authorization_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/prior_authorization/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Prior Authorization Agent — Assembles synthetic payer and clinical evidence for human utilization review: the patient request, payer-criteria match, a ready-to-submit packet, documentation strengths and appeal strategy, a proposed tracking plan, the authorization portfolio and denial reviews; it never predicts, grants, denies, submits, or changes an authorization and never sends a notification.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/prior_authorization_stack/prior_authorization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/prior_authorization',
    "version": '3.2.0',
    "display_name": 'Prior Authorization Agent',
    "description": 'Assembles synthetic payer and clinical evidence for human utilization review: the patient request, payer-criteria match, a ready-to-submit packet, documentation strengths and appeal strategy, a proposed tracking plan, the authorization portfolio and denial reviews; it never predicts, grants, denies, submits, or changes an authorization and never sends a notification.',
    "author": 'AIBAST',
    "tags": ['prior_auth', 'evidence_packet', 'payer_criteria', 'healthcare', 'human_review'],
    "category": 'general',
    "quality_tier": 'frontier',
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    # Provenance. `content_digest` fingerprints the upstream record; when it
    # moves, this file is regenerated. `--check` fails the build on drift.
    "source": {
        "aggregated": True,
        "source_id": 'aibast-agents-library',
        "source_name": 'AIBAST Agents Library',
        "source_url": 'https://microsoft.github.io/aibast-agents-library/',
        "upstream_slug": 'prior-authorization',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/prior_authorization_stack/prior_authorization_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '0744cc5cce26f44f',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/healthcare_stacks/prior_authorization_stack/prior_authorization_agent.py'},
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['rapp-brainstem'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PriorAuthorization(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PriorAuthorization'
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
    print(PriorAuthorization().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
