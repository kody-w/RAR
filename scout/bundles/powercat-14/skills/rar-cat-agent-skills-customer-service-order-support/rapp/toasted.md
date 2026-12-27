---
name: "rar-cat-agent-skills-customer-service-order-support"
description: "A grounded first response, and a clean escalation packet when it cannot resolve: classify intent against the taxonomy, assemble customer, order, loyalty and delivery context while detecting contradictions, retrieve the approved answer, and draft the resolution in channel and tone."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/customer_service_order_support", "rar_sha256": "06fd9eabe0b4b9432fbe66a8cec05b1467a328353dd568d61478a3c8e67babf0", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.5", "author": "Microsoft", "tags": ["retailer", "customer_service", "contact_centre", "wismo", "intent", "escalation"]}
---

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

<!-- rci-capsule:v1:H4sIAAAAAAAC/+1615Ljxpbtr3DqYdQatAogYdkTJ+LCkiABEoYgAKoVHfCG8B5Q6N8nyao2OiOdmRtxHy/rgTCZO9d2a++s5O8vTt/FZfPy6UVOvKZsy7B7+fjiB63XJFWXlAV4Q6+ipuwLP/BXYdK03aoJ2qos2uDjyin8lbPyssApVmCOkzmPOavK8e5BtxrjoFgl3cpziqJ8TiuzIfgExjttm4TzKim6oOhWTuQkBZDbxcGqc6ayKPMZyG7bIHezYOX1bVfmQfNxVTb+4ysrZyfr5ufqfpAlQ9DMK68EwqbHogmY4wdd4HVJET2fN46feA9k7UeAomuSYAieqzlV1ZQDUMwp2vEh+imyccI3ME/E/VOlpFh5MdAjyJ5jurIIXoGlgsnJqyxoXz79+tvHlwRcv3z6/eWpILAc+45cD5oh8YLzA77eV1XZPKycOUUEBlUz8EAB7qugCcsmB4/8IFy9331ogyz8uPqP/7iPThO1P3/6XKzeP59fHn9aX7wZrnTaDmjiOZXjJlnSza8rOhuduX2o3DdFCzzVAt2L6PVt5ndJZbX6x+Pdh7dFXqOg+/D5pQQQnv78/PIzMD1Yr+kf168PKdWHn1+zEtjsw8/f5bS9mwKzP4QB1K9f3u/fxYKB34cm4eqLrvDs+1pN4CVVAIT/oN/j8wb9Xdy7Sb68Df5QVh9Xfy35oc8/AN63OHaB3L8WC2wAZr68pmVSfHhf4xEPhVN4wYef/06sFwfePUva7n8l99c3wXHgAO9/eDfJzx+f7vttBb3r9k3m3y9bgYD5v9EEDP+63DdD/Z3sp2f/SXSWFEH7zZd/Ke6vJkD/WP36t7r9qwkfV+HnF+4tnx2Q+J9Wvz9D5Nef/O8Pf/rtDyD6fxSjl33jPSV8yZ0iCYO2+/Ll15/a5+Offvv1p74CURw4+Ze+yf5K5l/Z9bnOnyz4PurDn+eC9Y3iXpRjsfqWQ6vfy+rfmj9eV1cnS/zvz9tPqx8z8fGBVg8lvi76ZoIfsrEFWH+w488vfwDiAfTZ9G8U9wPvrN6JZ/Xvqyf3rN7JZ/W53yBrbPX/mf1vmP3hY3q30/gdfeG5FX+6aPbr6gImPsE8NHvWTcCyK0BJQGTS/sC8K3D3WOVrkH0ussRtnGb+z7eR4UOR9zFvjusbAFWjtad8YDPgq4fcpHtdiQ8zN0AzQOCfi6/RDBRaAeu0Dw2yEjjlgfzbgo+3X5HGThs/7r8zG9DeAwZ/qPu5AC96N0u8VRgEvgvcC1ABEf7XGCmAPVZl+LC+F/9JqxWQDtwD5K8eZuzA11g8TXcqgZrAQ2FT5t+HJ49KBFD4vQfQxkETvK7M2AHh04Pi5AagnDzGACv89BS1ygNgYwDxm4Xb2KnewJTN/StAB0gdkmD80f7vr6KgeCTNI7wfSB7ggUzHdzpgyRG4AIT+9ObXbyjfPQWE5o/YfQumPzn7XdPVj0n3n5+LJ0Inepj8GQxZ9uCrH0yz6oImb59BBpjk3q5iEPvv4QPi4ElNr2/s8kZf37B8WrH0ZUU/Zev3JMva1Yf8a7/25ALjzz75tIq7rmo/wfC3Ya9R0sW9+5qUsOd0vzyB/tI+hcHvX1/T8Zf2jTZ+eWblL+0bacB/WufNJJ9W39rGP719j8xPq/Ur8oo9XklA3iP03j+fVn0BBiVhApzz4Yfrd889PRP4H1cFSOjmETePIG3jwH/yrxZ8dy1AUuaAnR4Wn1fuvHrrXVv465AvThQ1QfQY/OWpdvtazU8Ke8oGxv9cfHP/e2o8GCEKAKm05Q8p+3Ddw5lvvvrKfi14VXRgbf/BV9GzL8we6rbBy6eiz7KPL4WTB/9jP1g5DRgGgqR99JAgUQDjd0nwvAMqgReJ87j+c3d+fl442VsYtx3A6DRPMnhPi3cO/vgo9wUgkkfTBnRy3tpG0Go6fdY9MHdz9QD51iM+qsq3kvPfV33mLVjDLz890vfj6tEefFx9q/QfV197r2eXXPSgrf310WU89ARDwde3sd82HG7w8ttfwHhvOv4GRPKgjgfZvKn7PYScN59VTgfoz9AkAKn0+vyRQyDl2hl0y/lfqA0WbIK6TwAhPyB/t8F3aOUbnj+eqnRvPfvvL1+Z5d15jyFvMEEK/9J6Zd/BIBvAguD+LQ7Bu//z33LxaxJ+eU/CL88k/NJ+C5PHdECEG5wA8xEi9LeB4waIi7lbDN2EbkAQDuUFHoK7a4wgHXRDoTjq+zhB+cQaIykH9aiAIF3HDR9w3oL5i1fmefKAtPExnCK3G38dBh7hUhSC+Ajpooi/Jrwtgm5cx9+4gfd96h1k67ueb3o9jFiBEgs0eFjx95d3dX9/cQkMjNxjrUi/fVgYWjvwhky1SoIsBNamkS6ca5AfKvmE1yze2+2SB6q87Gw5ICVm1LvS3FwkooqS3CT1tucWW9smBcqGuETUbibeNT8PcMa1Jx+ld3J399HrGg7Tut7g28NAEtkCp9p69ooKktS7h9Z1FAhm101GWeg9i/qscu+MWsq9WD+4bsMdt+cF07eIcU98uVIWNBTO9w43+0hQwvsC8bPXeGp/xFAxc3e21G9OSZ8fjtxRu3Gi2VeRCBCVw1UwU62X9KN9MZvK3hEmL121/jZxaKAn0Ck7FoFEa+VkBRedzu9txru7C4JZEmHVYYaaw1QiZOruugJrQ2kLndVOiCztQriXohjPjSKQJ1O64ltljZT5dG343BWTRa1KuwmPCN9Q0lydxDtubgdxu5Ce6h0UocdPXXDcSL57l/2LvZbbraKz59tBrmTYCdWmvcKJYyIOFRM7u4FnsbxseoqfxySVZZdGBTeoa5s0siQzj8N2X4ZmoNpcm1wgTUb6SwLl7uAiNRKZB3jBY2ldV2uhSjZzushi7RFt2nmxfNlD1+BG3OxWSEd0LC6pNKHb02jqd6TT3UTS4U0Kj86CX0p/oLUeWa6Wvks6feG1LAf20NbGtbTLKJpIsVNhmYFFFl+y0CE9VlRPgRdKKXQ82j3BzRwt7XUnQ4yRR3g7bvecQzq1YeVzicd7i7ZG9UZk18hEkKy/cVEXz5nGb0w7RbbJ8a5pbmdd6uJGnOD1mqqgXXNLJq5SzHhnV0vNbckxNkNSNKrrvsvrAQ1h5s6rFwYjNkgpVchpukASt9EEL8jbo0ISOAmJBip0bXo8RRescc0xPg7UBWo1etRjjeXwjL/2M7JnBim+L92m44sEK0/0PZLZteT2+/p42JtEZ57vsX3WbtV8LthICMVeJ5UT1xy7663NjKabT+K1uUiQ7tJhuQn3dWuUqrVz9oR4Hs/r2sBYxozt8lhcycWbT+n+JuR+JHZsLV9tzNN13rmg5iHlmsWLczG9YqYS5LFHVba6xdLiJBiHdM5pAhIiT2l8fwqHIR1AyGIuFZBkOoXwzjrMbVIjzXTE3EVFLH2v7Y5tknt9dumjG1yL67kbTa0tTuJpRzPuiUQdbDrRKjfXUcmFGi83DLajp0Bs9qKPCrtT6tpCwgwRsxhHgr6fklO0MwZHhKAqoOmkhqzSdaxilzFSSMqdUWW7TpHFqXY6bmApi7UJPukzLDGoGTME3PYTkbCIrEZFotsRnUYxs0VLN7qd9xsa2xD2uAm92zYK4IafNxsV3l0ifjqUg8Tu6z4zdhl82I80xSTTVcw2N0AQSscJ0cWONmiqmmu7xx0cmdXlRMxOLGtu495O+fa02GI0tzVTHuKreBuTS6svd5vvhYNwQ5cSWvsdtualJNb3Zoygxx7FoejM3grDmbf7hsk5oWbDG3W/RwfCHbfaUTpPe2F3uORQa7KKGroXmkQ4OZEPcsIPkMm2M7/ZKgpWXbJiOXhsvNtNm9uycxq7XCaF1LetGFpBpnK2CkWdfR4PEx5flhS+5DXv6kvacPxlIGD+tIaJ42FmomYUQ8xDyXknl+0C59h9nrRkixTcsVZ2N1S2IEO4UHdX35WlniAOflUYTJa6S5Cv6XgzMvAsj2Trj4fdlPslGZvqmtk1wPJVu+vLrAS0oukSczf3WzXYwoJytKAuYsqNQ6gZqB8eoUyX8TYINXmhkZRnkNSitCgiTXauY2FsJ6abFIL2meXmiLhTzpy4twszl3lq9ILtpb8K2BlejDYNEYpED7qnWrJSW+vwZG+WGfCQkcHEnTXk7WWpqgAfICtm5ax0j9Y8evP1hmhrp2OtrKd6pkpMtRCWPZ3E2WagUoWFnNjWDhcO3ukNqTspR+HH7S4bsH7vSRirGn5w2/j7Whqci9NvQh25Yz2bIGJvsOKOOxbwmixRrD+5DmaAwkRckgFVKX2nnwrDlMogpK9xgBh7Yb2XKo9VYHXxrrh1v3LUfAtszZk1rTVDnkXFAy67F3emrjruTc2mF1tV2iC0qZzUOjGdcCukMU7rlXBa0ydxqW4sLhWezrepMDL7i33TxuKIa+guSKgrLbNFQSHVrWlRsphYZDPEHdLuGezccOeapsatuhVgRI6VqNfzXK5yUPGNNbEEJcL5Z9i0CIWl2o4lLfqs9HSEMPPV4PTRdTF4q6iyub70MizYedfnnV/NWn0yLIvEKSg4SldiG8x7GKc6a8iYEDMAFwtWTNuAIXpS2C70tcObK5tqXMi3R1/mD1M5bD06m8u7cOLMyKrbVDNamz5ENCVp57M6eZBp8nMSSlGKSmpGqLivyexQWx7JY/cW2aQdbvEwtLiSrx7tgV2O5s5PksiXXcJN5LZRSwSEESxSyA2BbLqjrAND6JZB9n1w0mdDOje4rdcKZdiWKy+8wkYaaVT5buKvTYGc14OWwAUn8ucR4kaVu9yW+WjezKEZNzS/b7i9Z1lbMbrcjlwvVoaFDX4U2ndWgmdTb0vSRui7eRAXyCLZRrmhjXBLIuN2LYnk3PCV6dHW7K7FpQ8FSFI2qajvTipt5hbmDTV2tw1JYUaPFfSbcNDHKb3MasFp9qEadldnXflRsnje+Uz6jaYoBZ4mtHJ0Qsa4QZtji/rTnbejNWDjrY3Y7m2nqqDQGEbfnzcKzyRqJ7VwCNqFI6owERw3fcOo8HwFrZpiO1bgtrrusCl+X5h90+9F8djzNWa7kHgW+2iXnTaXYy4qkY+ed3SXnGy5UvmzQHYedxOotMgWXj+N3f18zFDfywSesROS7Wtmw6hq6OAT6KMj7ijLvh4Tob4VAsPYChRjr8cTrTHbPTUW/DZv7vM9aTHHIAmnpPdt67aHHqPm7EbQ/JrF5Wa8gz2kbDnpNcqx6GgaLRvjGn/zy+tWr5BLrV7aBC9t7AQsHahkRcNSuqHR+na4GwiX7KPFmJS5Q5V+B0rtBl3uOtuIqFrFsp4eTJHN1ZMAJ9eqrkDDcDqMs6JYauzH7bwMUo4pYG8OysI0T3Np4vll4ZJu4Zx1WIeXDASjLWTDKFeJYLTLHF+V8j4LuLzOzraxpnRps/PLISgb/rLphvt9t2vYbhprC2xzL/pMo6degxPROwAbNTRDOLJc8CfBna2pO4wiVLsyAiOH+3G4HwoR1tcXz8sKwHMFn97yxZxxmM7OIlF4O7OpWbRo0DaHiM3ZucstKwWIIkBUIUhwFke0iJgd6p9Lk4upXGD6cX+tGdzGUmFwlkGcobjB+y2V7IOzvcYFdE5uhnTrZwGauLAM+1OvRxo6KQYlth7kZixFTbHb7ujCw0GrVWxaY9fFR0hpYN+vkYEUjhstRXP6pFGEuMUX8bCV0l64CSpxHg4V20BcakiT1Jp39njkMfI2GW66lcajbeNqJG4540AXNPBXunDstcCaeMrKucKwu5O4PnPV77gUmfcmaQtel1FNVjE5pPf0oT3GWX+fQUfDA55AiJ4Vmjtch2efvPFdco1Bc+vNx5tB3nr6vGheG7KXfrn3UBPWu2MvHtKsu12uLH2DupalzFaeznPUgX7nvFkKg6RDqqG3F49Y1FFiyuFkeKF/NO58fScE3zklpN/ezsV6qi/+1CQNhsl+5AEHQJV9lofoqJ6Q2NEnaagTvamOe8xUO23GvXwYIm0tEetG0Xc+jiTMDkVF5lhfwnsc3iFDcw7Wsebtpj+yd97PJ4H0jnaijnKPMnINtqv5Nd/E5Fjjh1D1MTMOU3SjabeONHRzKeOkJuprShdMfXFlcs8Od67J0ZLzjoF0wrgJ1lwuwq7dfjBhE3JqvOlvyoZACAXdLVGzLQd8u7k1OoGD2VOT9sqoyfEtnxuFKEJjnWd+sk6n0bmMEx8VanoYm2shqQm0X24mnEE7/Nh4Z5Ska6GxUrCV3LnBZBxA67ZjBjVSPXjrXxmT65yxlq4UO16IDnRaoOFGHPjcQHmq6C104tL9aXudtiO+Ht1auwsp3srQ/d7KewzlrjmBlbv1HrLSiHAJuBbmJj7jDlzte5WpROyA5nWInoR6Y7s6zfI+72q2L9jxBWt1BovcHs87+sbC1x6mC0GOSoK0GQ5ffKTl8Hm8y/Ie2d/z0+gyoKbBh1yZ6nU100FwvnSjHFScc5VQv2PwjXjEuptISxI1NGjGne1ba7TzVjSv5uhCee7GqC9BHBnKezZmcn6gTP/k+4xv3OOhwOnlSFcLggjhobjJXptevd1VcU79oUFNn0JFm6SY8HRbr0eElBHXCIcS2R+RAaTH1g3X6bbbsSdbqFLQ2erskZT33B47TGv01ofySWa4ddfAhn0cd+FN6KZb50DbjAiAd6+p03nY2TjtwNZe3A6k5wyU0LY8bfl7Zd+ai3wdJt+o+bMYnDdiYRjDXfPGvUY4HI4xcsbfGFWm7Kz2QtCyKetTKK21M9TnViV4iAddmQhkY8njFHoC3BnzpFjo5tkNPPW8b2tUL7EDJiWai+I2XCST11u2lhDcWvOyqjzbRMYsTr9FTLmKYjw+XSg4y5lYw3z8tNZseHNjr55Z6RuFgo5DdDqC/RaJ5952PY2ob4G61YsbuKgPQuLm6lgsAdemeKU4jHy4H7BOBXVwZP095jblbnOBtg5l35SJPx9lN2258AyxPnQ+t255DjksJe6Tx5gwmqExZXO7RnFtOBCZWTVDxzlt0/UkO67lu7i7rsB+h3P1duY48zxqoG/IasZq4JYN5WMkilLfmfcdud+mMc9kIhxfoJTTGlOlrHTUjqKX942M3qIJtuwGZeWAPzVktKlaeMc4EFWN1/u22cd3+FxDBD3pPrTnFI7wNycVLr2u87fbnNughz7jfLxMXSrT8DrbTkw2dJDeDcMIpPTqhqRSUvU3cSl1KCiehezG2YWn15ier5PwZrXkZiJLqASdZE2s08hixCDcasjh0pfLqBbhTbsjNUbf7JM/7ftrDldiYi07tb7H1/Q4F7pisUETJtdSVq9n/NJCJZSt9xQMuml3Q0eUbsNOtuWOJxFqUoS3Lfl6ZnOeMgJbbQN/wMpxLc/a5R5ilHiEYyG0ykouAlnXqN6/uofJggnJ2R7SQ9e3sgv7kaONdU/qvXzL4O4aThkp7gMoMke6CzzdCY7ixThQh812S+9T0w6nmDDFJTxaY6xCarG9Ll1+IQ5dDYuNClmMuR321u0G2/14S5TDUKiFf9ejuJGUBDbkpWuOXu/OClI48tVFz/u1MmSCS0PDZZwz0BppU94Y+9OdyRVosnfMCBNq1eFEYmiXkbQO29msAimw6E3D33tQb+Rcg7IhgvtN4lC4WlTkEhwEeBG59eky54zJNtMVAbsgh0q92fd3WRabwg2WzvejgvmypLvGeAnC5ag0oQFa7yIv+1Y6psI+3rKO6mdDIYTx2q24PXydKaXfX3kDQ7dSvrb2KuLLeKmuE0VjcAMwIKDuWwzYI0m6oGjgGmL2UIxxYbA7S6UyiMG13hyYsT+judFXZ7673u67oTwPg4ZfXaZ20elKO4oLNdk5EwMLPyqXflz2+85M2LW/49tWL3a7WOuYuK7jBrOhtelSGqyo7hXPeNsLs+NiKlqFz1tJhwqXOYQZHncQaJdskbuouTwSRFddiimbQoXddWkOdj9juasCI6YrIY42cl7SgxDrmLnlUXICe4F4h52KGDq6nns6e/JsqQYznkaUSysiNf1zuyGdrSoRsi9pyu5YLnMEcVc9NM97y/d1hV1TAgotw03x/Rt8TrZRAQuq2k36Ue+QEsq9Dq4lkjQZnhEoutuFiLRvrRM+snmxLPW2cKuL0YAd2bqUAmKBD5QcKt4+D2IMniZ83dvEYpLmDh3h8yEdrhAWWFI/SCHTVUqyP7vcJpTHS+vDFF6yO7CLvhHXRhw30CU+i8jGP1gMPlqE1J7ItGZIyqt5VaNRDzSVtyE6JyxbkeWBjc9En+dGdwycPnGDzoxinvInCbIWwdVOOtMZvsJRZTHzGuc0HgFhNrmUqkDCI6hyWOgWPrwB9YhTbbRZcmtfdFJs4cMuocrkXi7rgFxjuxS3ZHzmPFjgD76mXJqS7fdac+bg3sG3VjiMW2qX0QQgWdDscpxFaocC+AvNC8r3QQlHwxwjGTbZ19ppxq0JU2Da3GLZphrONE2/fHx5nGm8nyb965OCtyOG12p+/J/+/9lxwdt/9r8eJD/PdALH//Rc69P/FtBvH18aLwFw3s5D2qyP3o8P/vk05Jd/fST5mPw8x/ny/huBr+dtnRO1b+A6BxiseRw3/RO4x6PHWbvXffEeh6aPB2PS5uXL4+cUj5Pzx8HVt18+PEC/n2oCrOgr8oq//PFfG2GjjD8nAAA= -->
