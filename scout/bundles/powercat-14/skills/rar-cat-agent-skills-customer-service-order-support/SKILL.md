---
name: "rar-cat-agent-skills-customer-service-order-support"
description: "A grounded first response, and a clean escalation packet when it cannot resolve: classify intent against the taxonomy, assemble customer, order, loyalty and delivery context while detecting contradictions, retrieve the approved answer, and draft the resolution in channel and tone."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/customer_service_order_support", "rar_sha256": "06fd9eabe0b4b9432fbe66a8cec05b1467a328353dd568d61478a3c8e67babf0", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.5", "author": "Microsoft", "tags": ["retailer", "customer_service", "contact_centre", "wismo", "intent", "escalation"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/customer-service-order-support/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `customer_service_order_support_agent.py` and embedded as the fenced Python below (sha256 06fd9eabe0b4b943…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `customer_service_order_support_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/customer-service-order-support/
  Upstream author: Microsoft
  Upstream version: 1.0.4
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/customer_service_order_support',
    "version": '3.0.5',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/customer-service-order-support/',
        "upstream_version": '1.0.4',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f352203770a8574e',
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
