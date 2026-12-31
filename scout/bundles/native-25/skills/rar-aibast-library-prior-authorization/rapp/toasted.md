---
name: "rar-aibast-library-prior-authorization"
description: "Points to \"Prior Authorization Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Assembles synthetic payer and clinical evidence for human utilization review: the patient request, payer-criteria match, a ready-to-submit packet, documentation strengths and appeal strategy, a proposed tracking plan, the authorization portfolio and denial reviews; it never predicts, grants, denies, submits, or changes an authorization and never sends a notification."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/prior_authorization", "rar_sha256": "25e96be436957a5e1d9f02909ef12a70d47851643830d7c6df7d9db426a77eab", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.2.1", "author": "AIBAST", "tags": ["prior_auth", "evidence_packet", "payer_criteria", "healthcare", "human_review"]}
---

Prior Authorization Agent — Points to "Prior Authorization Agent" in "AIBAST Agents Library" and doesn't do it itself: Assembles synthetic payer and clinical evidence for human utilization review: the patient request, payer-criteria match, a ready-to-submit packet, documentation strengths and appeal strategy, a proposed tracking plan, the authorization portfolio and denial reviews; it never predicts, grants, denies, submits, or changes an authorization and never sends a notification.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prior_authorization_agent.py` and embedded as the fenced Python below (sha256 25e96be436957a5e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prior_authorization_agent.py` first:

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
Prior Authorization Agent — Points to "Prior Authorization Agent" in "AIBAST Agents Library" and doesn't do it itself: Assembles synthetic payer and clinical evidence for human utilization review: the patient request, payer-criteria match, a ready-to-submit packet, documentation strengths and appeal strategy, a proposed tracking plan, the authorization portfolio and denial reviews; it never predicts, grants, denies, submits, or changes an authorization and never sends a notification.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.2.1',
    "display_name": 'Prior Authorization Agent',
    "description": 'Points to "Prior Authorization Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Assembles synthetic payer and clinical evidence for human utilization review: the patient request, payer-criteria match, a ready-to-submit packet, documentation strengths and appeal strategy, a proposed tracking plan, the authorization portfolio and denial reviews; it never predicts, grants, denies, submits, or changes an authorization and never sends a notification.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(PriorAuthorization().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
