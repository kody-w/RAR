---
name: "rar-cat-agent-skills-customer-service-order-support"
description: "A grounded first response, and a clean escalation packet when it cannot resolve: classify intent against the taxonomy, assemble customer, order, loyalty and delivery context while detecting contradictions, retrieve the approved answer, and draft the resolution in channel and tone."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/customer_service_order_support", "rar_sha256": "eced82c56caee9778c74c8c43d74699be5090f3ecf33aa8cc7ca64563d550bd0", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.4", "author": "Microsoft", "tags": ["retailer", "customer_service", "contact_centre", "wismo", "intent", "escalation"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/customer_service_order_support`. The original RAPP
agent is preserved byte-for-byte in `customer_service_order_support_agent.py` and in the RCI capsule.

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

Customer Service & Order Support — A grounded first response, and a clean escalation packet when it cannot resolve: classify intent against the taxonomy, assemble customer, order, loyalty and delivery context while detecting contradictions, retrieve the approved answer, and draft the resolution in channel and tone.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#customer-service-order-support
  Upstream author: Microsoft
  Upstream version: 1.0.4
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `customer_service_order_support_agent.py` and embedded as the fenced Python below (sha256 eced82c56caee977…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `customer_service_order_support_agent.py` first:

```bash
python3 customer_service_order_support_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 customer_service_order_support_agent.py   # or on stdin
python3 customer_service_order_support_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/customer_service_order_support_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/customer_service_order_support_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/customer_service_order_support/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Customer Service & Order Support — A grounded first response, and a clean escalation packet when it cannot resolve: classify intent against the taxonomy, assemble customer, order, loyalty and delivery context while detecting contradictions, retrieve the approved answer, and draft the resolution in channel and tone.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#customer-service-order-support
  Upstream author: Microsoft
  Upstream version: 1.0.4
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/customer_service_order_support',
    "version": '3.0.4',
    "display_name": 'Customer Service & Order Support',
    "description": 'A grounded first response, and a clean escalation packet when it cannot resolve: classify intent against the taxonomy, assemble customer, order, loyalty and delivery context while detecting contradictions, retrieve the approved answer, and draft the resolution in channel and tone.',
    "author": 'Microsoft',
    "tags": ['retailer', 'customer_service', 'contact_centre', 'wismo', 'intent', 'escalation'],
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
        "upstream_slug": 'customer-service-order-support',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#customer-service-order-support',
        "upstream_version": '1.0.4',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '9b017afab0ba34c1',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CustomerServiceOrderSupport(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CustomerServiceOrderSupport'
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
    print(CustomerServiceOrderSupport().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
