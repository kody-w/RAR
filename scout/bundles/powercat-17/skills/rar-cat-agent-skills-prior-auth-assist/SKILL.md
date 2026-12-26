---
name: "rar-cat-agent-skills-prior-auth-assist"
description: "A cited prior authorization packet before the request goes to the payer: find the governing coverage policy, check the chart against each criterion, cite the notes that satisfy it, draft the medical necessity narrative and list what is still missing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/prior_auth_assist", "rar_sha256": "6a5dd0d3737360e3fd62ab81564412ad92f29add9ecc2786903d51df52863a18", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.4", "author": "Microsoft", "tags": ["healthcare", "prior_authorization", "payer", "utilization_management", "medical_necessity", "revenue_cycle"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/prior_auth_assist`. The original RAPP
agent is preserved byte-for-byte in `prior_auth_assist_agent.py` and in the RCI capsule.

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
