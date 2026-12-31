---
name: "rar-cat-agent-skills-customer-service-order-support"
description: "Points to \"Customer Service & Order Support\" in \"CAT Agent Skills\" and doesn't do it itself: A grounded first response, and a clean escalation packet when it cannot resolve: classify intent against the taxonomy, assemble customer, order, loyalty and delivery context while detecting contradictions, retrieve the approved answer, and draft the resolution in channel and tone."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/customer_service_order_support", "rar_sha256": "a5073d5e5b68d800a9b674825a7c444ca905ad9befa78b73cd0b7764a5051a5d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.6", "author": "Microsoft", "tags": ["retailer", "customer_service", "contact_centre", "wismo", "intent", "escalation"]}
---

Customer Service & Order Support — Points to "Customer Service & Order Support" in "CAT Agent Skills" and doesn't do it itself: A grounded first response, and a clean escalation packet when it cannot resolve: classify intent against the taxonomy, assemble customer, order, loyalty and delivery context while detecting contradictions, retrieve the approved answer, and draft the resolution in channel and tone.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `customer_service_order_support_agent.py` and embedded as the fenced Python below (sha256 a5073d5e5b68d800…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `customer_service_order_support_agent.py` first:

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
Customer Service & Order Support — Points to "Customer Service & Order Support" in "CAT Agent Skills" and doesn't do it itself: A grounded first response, and a clean escalation packet when it cannot resolve: classify intent against the taxonomy, assemble customer, order, loyalty and delivery context while detecting contradictions, retrieve the approved answer, and draft the resolution in channel and tone.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.6',
    "display_name": 'Customer Service & Order Support',
    "description": 'Points to "Customer Service & Order Support" in "CAT Agent Skills" and doesn\'t do it itself: A grounded first response, and a clean escalation packet when it cannot resolve: classify intent against the taxonomy, assemble customer, order, loyalty and delivery context while detecting contradictions, retrieve the approved answer, and draft the resolution in channel and tone.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(CustomerServiceOrderSupport().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
