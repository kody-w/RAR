---
name: "rar-cat-agent-skills-prior-auth-assist"
description: "A cited prior authorization packet before the request goes to the payer: find the governing coverage policy, check the chart against each criterion, cite the notes that satisfy it, draft the medical necessity narrative and list what is still missing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/prior_auth_assist", "rar_sha256": "ed4d636aba1daf43909e5bef29ce3f49ae779abc2d7d6f949a75f2ca32e73a7d", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.3", "author": "Microsoft", "tags": ["healthcare", "prior_authorization", "payer", "utilization_management", "medical_necessity", "revenue_cycle"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#prior-auth-assist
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prior_auth_assist_agent.py` and embedded as the fenced Python below (sha256 ed4d636aba1daf43…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prior_auth_assist_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#prior-auth-assist
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/prior_auth_assist',
    "version": '3.0.3',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#prior-auth-assist',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '9e3083e1e7e3e1c2',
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
