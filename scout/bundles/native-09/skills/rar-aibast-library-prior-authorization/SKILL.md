---
name: "rar-aibast-library-prior-authorization"
description: "Assembles synthetic payer and clinical evidence for human utilization review: the patient request, payer-criteria match, a ready-to-submit packet, documentation strengths and appeal strategy, a proposed tracking plan, the authorization portfolio and denial reviews; it never predicts, grants, denies, submits, or changes an authorization and never sends a notification."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/prior_authorization", "rar_sha256": "1c52bf6355210c692602f1a4eb913f418eb7999db23d7b4525ae2579cf5d749c", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["prior_auth", "evidence_packet", "payer_criteria", "healthcare", "human_review"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/prior_authorization`. The original RAPP
agent is preserved byte-for-byte in `prior_authorization_agent.py` and in the RCI capsule.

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
