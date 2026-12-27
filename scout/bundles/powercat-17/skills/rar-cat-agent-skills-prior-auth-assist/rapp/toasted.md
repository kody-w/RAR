---
name: "rar-cat-agent-skills-prior-auth-assist"
description: "A cited prior authorization packet before the request goes to the payer: find the governing coverage policy, check the chart against each criterion, cite the notes that satisfy it, draft the medical necessity narrative and list what is still missing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/prior_auth_assist", "rar_sha256": "6a5dd0d3737360e3fd62ab81564412ad92f29add9ecc2786903d51df52863a18", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["healthcare", "prior_authorization", "payer", "utilization_management", "medical_necessity", "revenue_cycle"]}
---

Prior Authorization Packet — A cited prior authorization packet before the request goes to the payer: find the governing coverage policy, check the chart against each criterion, cite the notes that satisfy it, draft the medical necessity narrative and list what is still missing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/prior-auth-assist/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prior_auth_assist_agent.py` and embedded as the fenced Python below (sha256 6a5dd0d3737360e3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prior_auth_assist_agent.py` first:

```bash
python3 prior_auth_assist_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 prior_auth_assist_agent.py   # or on stdin
python3 prior_auth_assist_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/prior_auth_assist_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/prior_auth_assist_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/prior_auth_assist/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Prior Authorization Packet — A cited prior authorization packet before the request goes to the payer: find the governing coverage policy, check the chart against each criterion, cite the notes that satisfy it, draft the medical necessity narrative and list what is still missing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/prior-auth-assist/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/prior_auth_assist',
    "version": '3.0.4',
    "display_name": 'Prior Authorization Packet',
    "description": 'A cited prior authorization packet before the request goes to the payer: find the governing coverage policy, check the chart against each criterion, cite the notes that satisfy it, draft the medical necessity narrative and list what is still missing.',
    "author": 'Microsoft',
    "tags": ['healthcare', 'prior_authorization', 'payer', 'utilization_management', 'medical_necessity', 'revenue_cycle'],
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
        "upstream_slug": 'prior-auth-assist',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/prior-auth-assist/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'baa2c1cf8d5a4d56',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.667, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PriorAuthAssist(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PriorAuthAssist'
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
    print(PriorAuthAssist().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
