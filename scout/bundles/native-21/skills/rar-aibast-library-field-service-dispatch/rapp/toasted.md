---
name: "rar-aibast-library-field-service-dispatch"
description: "Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/field_service_dispatch", "rar_sha256": "1feab4b29e5847490c557846095bb0ac107ee64c3058cd089090992a0c81b1cd", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["field_service", "dispatch", "routing", "technicians", "emergency", "energy"]}
---

Field Service Dispatch Agent — Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `field_service_dispatch_agent.py` and embedded as the fenced Python below (sha256 1feab4b29e584749…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `field_service_dispatch_agent.py` first:

```bash
python3 field_service_dispatch_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 field_service_dispatch_agent.py   # or on stdin
python3 field_service_dispatch_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/field_service_dispatch_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/field_service_dispatch_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/field_service_dispatch/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Field Service Dispatch Agent — Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/field_service_dispatch',
    "version": '3.2.0',
    "display_name": 'Field Service Dispatch Agent',
    "description": "Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,…",
    "author": 'AIBAST',
    "tags": ['field_service', 'dispatch', 'routing', 'technicians', 'emergency', 'energy'],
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
        "upstream_slug": 'field-service-dispatch',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '2b7c977dcb2573f4',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/field_service_dispatch_stack/field_service_dispatch_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class FieldServiceDispatch(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FieldServiceDispatch'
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
    print(FieldServiceDispatch().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WZOjRtfmX9HUje2PdrOItb94IwYECMQqkEDgdnSwL2ITiwQ4/N+/VFX14hl73pmIuZiLUV2UIDNPPmd78mQc/fESTGPe9i+fXliZY+3Ty4eXOBmivujGom3Aa7Nv70WcbPokiH9tm2rZpEVSxb8OSX8vomQTJ1ExgKmbYeq6th83ad/Wm2AzLM2YJ2MRbepk7Ntfp7GoinHZDE3QDXk7ftqMbd32ffv4adiUbbiJgyEP26CPP2yGKE/iqUo2LUBRF2vwxLJ5FGO+GfvgnlSbIbgXTTaAqdeiqn6tg/G5ZBP1yWPTt9OYgKGg2SR10mdJEy0b8C7InloMXdsMAHYfpOOHTVXck69jwxiM0/C2TTQNAF7Sb4q6CyIwEeiy6dph/LVoImCOZgSi7kXyeG4TbzrwAN69omz766bt46R/F/VcWbfAGMB0bZf0r8oMYPnTWh83JzAMdgcCGyCj38TF0L1qMwApYNabNsCgT90+fJ4wBCOBk5I5qLsqGV4+/fb7hxeAsnr59MdLVAUDePUiPl1kv3mIfxcIFlVBk4HRbgEub8AzQJO2fQ1exUm6eX/6eUiq9MPmP/7j+gj6bPjl0+dm8/75/PL8s6bmVamxDYbxafSgC8JX537csNUjWJ7KjVPfPFEPYw8c9fFt5XdJbbf513Ps57dNPmbJ+PPnl2/m+fzyy1P7zy/99Pz+8Sml+/mXj1X7SPqff/kuZ5jCMonGpzCA+uOX9+d3sWDi96lFuvlim8Lufa8exG2XAOE/6Pf8vEF/F/duki9vk39uuw+bv5f81OdfAO9b7oRA7t+LBTYAK18+lm3R/Py+B0iwpAmaKPn5l38SC8IhulbFMP5vyf3tTXAOMhZY690kv3x4dd/vG+hdt28y/3nbDgTM/4kmYPrX7b4Z6p9kv3r2fxBdFQ0I9a++/Ftxf7cA+tfmt3/U7X+14MMm/fzCJ08S6IOwSj5t/ngNkd9+ir+//On3P4HofyvGbqc+epXwpQ6aIk2G8cuX334aXl//9PtvP00diOIkqL9MffV3Mv/Orq/7/MWC77N+/utasP+5uTbto/lOMZs/2u6/9X9+3DhBVcQ/UM+nzY+Z+PxAm6cSXzd9M8EP2TgArD/Y8ZeXPwHjNECbKXod/ko4m3fG2XylnA37SmxP0kLxzf8/Sf7fO0meocXu95awZ08CvxH0k+W9SYrARk9Zb/XB096ACQGEYviB8Dfg6Ynqa2x/bqoi7IN++c+3mWkBTP8+5y1eph4Y12KtV/kBCO/+VW4B8MsjkNz3xRPj5+ZrEgGzbIA2r4FRtdEVLB/bbxs+R78izYHbn8/fCRUoHQEDPg37uQEDU1iBKEqTJA6D6ApQPUPxa3g2bQMcmG4eeRHlf9FqA6T3y1P+BoAoRvDv0Xx8mk5vgZpN9hap36YXrz7p23iKANo86ZOPGzcPgKMn4K4wAafYcw6wwk+vop5xnbcA4jcLD3nQvYF5xsA7wOA9UH60//sQ8PozHMBur0heAyUZgzgYgSUfwAVNnMxvfv2G8t1TQGgN/PDmo786+13TzY+5/p+fm1eEb4H2GgxV9aTJH0yzGZO+Hl7DGRDYddjkIAHewwfEwSsjfnwjtTfW/Ibl0+atCn0jjmGjvr//uS6ivh3adHzlofNfHfNpk49jN3yC4QykyRR+jNoa/rYCDooQFCq/viIefn3fCg6rNoSfmsNvA/B///t5T8tmyxeQ0tF1gF8Z68s7Y335mmFvo/80+CrwY7f8Bfmbpb/q+5eh92j/tEE/Yh+R55AK5D3D+f3zaaPJp6f9rOS744HAFpBX8fTHsgkBPb4W8QP8dQrAkfVJ9pz8BmkAmEC0J29sAVzzufkWHO+JE+WgYnwy4ND+kNBPxz5d/eZJEAFN046bAQw1I9g7fp6cWfLxWXA+gQ/Jy6dmqqoPL01QJ/9cnXZBD8ZB7AzPUhbkD6C4sUhen4AuYKAInt//ej8xXr8E1Vt0A0c0MWD+J0e8Z0uQPcMb8AgoPprgeUy8ahu8FbGg8A2manyCHZfuie6tYn2ecd849n/e9TWdwR5x++mZ1R82z2Llw+Zb3fFh87USfEpOmgkU2b89a56nnmAq+Pdt7rcrV5i8/P43MN5LoH8AUTwZ5clBb+om8Xe6eHUWsC5gxbOlAkhtNNXPtAWZOCygdq//Rm2wYZ/cpgLw9BPydxt8h9a+4fnzVZXx7Qbxx8tXwnl33nPKG0yQRr8OETh8YPQjAjYEz28BCMa+Jt3XbPv7FHpfBFgRI0iwCk2TIMRDjEkIGqdwBokIgqJxEmGIMESCCEWoJCHxaIsQdBQjNIOAPwYLkIhGQzSKgby32P0CmKIunkCoIECoNN3iEcHQAUEmWzpFAppMMToJaSoiyZQMmAj9vvQKSPVduzdtnqYDx/cT/NN2f7y8K/nHS0jiYKaEDzL79tnBEBpSF7WcuwtTkmn74Bn5kB9xiakD90rUHo1plJLfQmW6Rs4c7tqBy4LQE7OS3Xpsa417V1pUc2Dh+sBUa7jGQOyxws4k1gi3uisfNiJhFLQlowQiRogz5wcDQTPKzGkzY4esdS7RBKxtDxUnqtW54FJEo+R+sYOT4Lh2L/rdJUfTfafp0c32LAVKGn+s8ko502qjcBK8vaWFblTYPqjEvjlzo85HC1omhaKcdpa/Z0enFFwvrGvGcwJ9j1/bk5YgsSrZ56w7LfqsyQlByDp1OysOPnAhf4hJXbY95UqJXs6IF5HQTKVA7xd8vDtc1+xXzdmiM71nXaRAHYvQzUPOJnet0rXLilLMZVmutWj3gh3Ztmn3Gmesgn9z2wa2FMeYdcm+SGsGHb1d3+t4Qh0PfWXPSp5wS+GRq6mVWLX3DuLB3AoQ53o1XFyd1ul4VM45eJHb0phob3lko3b2+a0d0NczunY6pwy+QmkPUhuPj70vNLS8jbG0eUBDqDUN7ikJLbiooEhJOfpK1wjRYqKl119N0at5fGz1JLWOIQ6UavAGqR831Zu1U19kNLEtifVqLScfvlBC7RwIF89b0fIL1dtyCaXMCosZl+PRY0r5eIG1O60dou6O7PePO77o1UWcYTEXLjFk7TJi6fWFVtJdScvsHYb0ZDwu6+pf25QvtnNraowtb9GAdDCPz275gloCdmnjrhesB8oNhHaYKDhHGOk+T96hqjtcvUYe4RW8MZjbTsY7uB3wBtPZ0wOqUpqEG4iitvukMi5iGRdpbMSQ4t2FlabNbTofGiOsLM3J4LJdFpFwmthCqFjuAkvLOkzfu4lPtUebwEb2QtQ1rSwPIcb9YL+21OFY2DfscbPysPL8RpVktGtc7Bjk0B7DBF7cJd1e3Hfi0HauZtMWCOH41qe4LfYnlqvxbNdu5VNRQM6lq+bcV0omQIKESzvD2ZPKY+h20kPYyqN+xu3w6CZn1zpTRVdINs5d2Ypot4NE7nLFI5KD3ZqjbW/PRkaX/O4krbMwsMpRJltuGdXZiq6mOu9USd2W+4leEd2VD1fjICDRjHK1w8ZeBq9eNIvC5egMrLXye91QKS7rLhRbRtbV6QME2eWxGs48A8M9FMUpTBFQ1DTzzJjbdjqpK5TAVOQItaALueEuuyRwVExgtZBVtJXPnTOc3jS9Cq+dp+9RAlPb+DRuEYvVFMUoUJHtHy0lsuT+cZxl1ef2zfGAHgPEpeiZBzecBslPuFAOQsJ6dt6xp7b3g3JkzpBDsVvYp/iHewy6XPQPuFrbipY0XaJyOrlW/CHJdQE9gDTVU/VQmYd6vFo7J97fYgvnlkunDp0YDuc7PSBXfoWH5QE3tgJNEePyoj9y/kUIPQLpbr7B3XfKlfXO3uAfDmPALoaJcRyh3XrV9G+z3zm1PsVX3ekCUloLMjTI03U4KaGk9Q8xzjo/lwDP6OReqI5DSCIxySAEgvBZXcn8il1DlEDNsyFnHiGW99THfSaoMNM/CAXegsBnCkG9ja4knRyLDKOj0k8kzV08Sb9GtpGbRdZAg77KYtbTjNW2+Ng1a7YdoIsyyv7ih2Kha1APDvQcC4w5l4KuPAuLZyz11rjNInN1bXXnY2SNeRSOFJ3DDIRcJqTZZTOUYCUZ2nMU3K9kf9J1mlw7klNV/NAkpsY9hnzd+lAHGSrSQkm8EBgh2w/e3NXLA/UGVt5ZTlkbDrvlxBuJ3BWVi8tkn2iH+mAjyWNnJZQlT8cDpyPLtDMOGop34WBbAcYVR/uonVRcdALPuHpnNnrwXInd05ouxpK4qA8rnolxu6TZxUvOFFHR9MWrV1xv4LGATrSBzvqdQ1b18dDQxb0ZBxWp7uhFCyr8FCb2BW2d+bwSopuiQQJD8MCwd/XUuQ3GZcWNadvbtEjDnNF3a0Eue+8htkaM4hlXeOc9GcU76zaerWMrcibgMnyG8ZRN18M67HgRqZLr2Lu3UiFrFw5wbQmp9XhtElF/gKiAegbtIGe5telCnfYMuDtL3lbbe60uKG4LpVA3Hz1hLeCiXhCoptoDvZzDnazOByaurtogizvVpLVRCAUSxW/sQLhzKCww0eYSzHd5QGcLvvVdtBy9x7GTrJXjY3ZrtefbsApuJwjsIyJXRxjXdC5PPHvy7x4zBx3uRaYJtfYKqvbQLAm8S/hLl8cUC09Zn2+zk6XNhChm2P18NWJ+7qL7DM81Jd/EiNDPFTk7/jSnjM21aXBeMx9CQhDID1Y/S9uEFc9JJXKuVj+OhGIk+mqFXnxOaDrODinb0F3M6VZHWCyeUdpsDwV940+ithfPGVEsAavbj9bMH9BEXRd8OFWEp7irU7upFND5qhRXSztrROOsZ13ITqlHSbJXK+eztmBlJ2aRDnveaULIA3sXb1ABb1dUaXFXhakSje5VyGCHrX1Mi4f8YC6hoWG0albTCJKNtLyUSimzTo9nj1MIOWNdD2V6BImzgtMDjsdLs9ICty2OSNX7jIPcmIPjSxePVrTcqyYp15zTte3Pgr8mOw6cbsUoV8hDNlmHPOooIVtmD9XVsO9sTV5KxzekMta3tUvYV7ZU23ZxutrDWam5yjVesLwNYt2KxAjBOO9SDiwDSO5w64d0Wg6FHBk7evAKVFfRB7T4hRfYCVGXdnm+qlVL6Modnc+14J772AhEITIYQhosLQktnen8k27vQqTw5yxMkUKRQM2UWCt7n61zcJCiy85Ha38uUhlmOmUAJ97JL10qL9XOL00n6NhO9veH6+Rxexbv7yg5cqOaYrl83JnsNBUp7MfoUV396lgkPoNVi7ELrd3lRtZqpOy2rFpCqOlrh9vWmnLs3iTQwZvkwpCPBGGRIj44t/uuryb/JlsPuRUDTQz4PaaJuOMWxAF/ZBnEXpu1oIxTTCSQlFDmZTAGNPLGAzbdERtrLsaZO0DWsssO8dFy2R3SS+dD/pidWugvQpwvlcNEsSE1Bb0jlSVD2VKbw7DhJVUoxGJHPKbV42kisxr5dvPm4jicu5APxL5keFTa6/vV3bJ92Kq2ezRkWqdzBRsLD2+tW8/J4qBaxxsJBUaCXIizjR/loay3K4KeqKspZEftoaktONES6Rx1jbxThKOQivxF1iBXD7DWVPyxTeNz6NY3iyvxhT7wbgZnmIZ3g+U+nFXptJ0RzbknxMMWjz0RboNH1eLTFCp7cuIDVOF5cKyBq3vBhf0BsSNwKncIs0NJKBVq7cTJHOod105rSrsWHNN/YOujmRLx2FXckbhZx62WkAM4/0PN8jHlNiP+lVHjEFTNctF2bEkk/LhbKp93zoTJHsUuPDMgunSpzwb3eoVO+dpFCLFQrAXCWrRkDi6UBfceAyiImOtYClJ/O1FFYIZzceCuKmDeQbjfG7ZYr4fCEZMsG2ma0KY0c/3C6LY8d0R3VNauwzphHusjvKLtzZlJa0m7VI/J9uTsDgWqJ7jEKVz4KTO4hCuWFVfhkxTqSatAlNtYyEk4Q6keC+VUi919rvbHWtsqjLuNpmAJix19COBcLDMulhtobebRn3YIf5zNqpHNm0VHw2ViyL3jTCpqNozAjfdJYR9Qwpr5EGeMqeyxpT+CmnFnaRJenMT6WOe5YeMDqhCKI+x0+vzIVyhzhT7LXIO1/LlZeLRcc4+0Ef9MXAN9EYfy7p+GKjvYDuHqmc7ZwprWi8bej/tVkSTP8pnJLYbASMUIKiA2RR+SCQ2ZW2nxDILloQTOaDZCTvDyJW0BjUvbQkrO8ng+DU60ZzA15OueZVc09Ll8WJ0rIu9a+U7HgWgw2DY9jB2smPZJ1TORCzI3VrG14lrRt3J0PbhxRxNMYoECA91a1tbII81hYm+L6lSxW2KiILJZNcH53leK1AansVjVQZSmlKNncIXVUZ/IT8fBj6JBsw/O7QRKAyo5XJv2qNYnXo0qkvOdnVDkCHkmAnBtS7Fd4sz11iYUaBewlWN6agnqY5KBegK+ZO58MJJOu10qVuXqS3pAXDFkYZ9PHJ2QtxGGmEkZIgNLVdrp7hY1RN6kMzukIyhqa1vVzYipICO5G6Hq7I1cCymqX/e7be7oN6QYTqTpOjbZO9dQ6OA7T+9STjeAd4LJc4kYN/dLwzS8gi935Szwio4+pjysWyHY0Re/4m60B6kJtIdiq+UNtb0KY18d+4aJsKnxkR1hMnu4ISBbb/LLPcHX0s2HeVyYG3dxmZaX1nRKDwfPMy1E6BVlPY09ShN8XVMLtQPUkGMUCnf3actlR7xdr1hKoZzoegFAE9FoN91iNoBqfDAO6J0C3IgaRjG0KHxsbhos4KJnSjjvYA9e2T5YzZAE/lrQ4Nag7DiKGHQrmMH90o0NBlm0UuRvqEqhRsaEmBrY8pm/NNF9vKsCwdVNUEsoX6MNeUeGNXIjP81S3YfTyLEvEy0yUAzOiAuCFt4BjuXHAccadD2SeGaSVnfXD1mPwQIRzCZEUtOwX80GwSjydshDhpRBqU3VNxN1nF5JyZmheGFH7+ZHvQgIi+6v/ExAFA6RU2+We6wtyH0V9ufY3x2zK4m35UAF6AAfhgtZYZf9eXegmV7SEiM8wFJ/l0PVMKkLx8+UcoUFirYqZEwLfooKGRUcnz1pqWac2GRlL0g7ejbblMJwYhAJbym574x+vi8zK0z3AtyyQUG8etddmOg4ru3O9pQVc13mSCNtQU1UITYMaYp8PTGJbxKh3qgoLhxdDm4Ne2G5/aq7VdJ4SJLT6l1wvJW+apzYnDDNmMjdBMF7h3OiqV/ENYWQEjJuusmhJIbJe8qjKlWbxe2V4R7ocVgMZp+sXWW6VIIz/e1YTmISZmo2Mfs1vYQYdpqIgH74+nw1ZI1aO17ind1I6sbQ3/Z3viuVbI2SGsbQbR21TOFW44Bid5a4r8Zo7KdewRt914+g3tjexgbl9DEA5HKLNdYrCyIsKxKmJGndtTwdUX3cVXdt6zU5a9nmI0zauxygV12Sk8U6MpWDkuWNntX7uGvSB0eVGHWTWY6BQrTH0WYMT3W2pTgodioqKEDJjkEpdaYGgoGGkhtvqb6totOFu91pxJ4gh+R3xSmcqENqqZeRusPaHl4yBaJBlXZTifEw3o/ZBTui5a5/cCfy+uh5uoukdHt3SLScM/TiTgg7SHm3ReOHJMVcYQcnjj5mnBxMV5ZZFXNYD5BN7Ib9uXC7opPQg1IlrsHU2317bLQeQrWFPGHn832dE5w7ageRajjY7XfnSyDFHSPoweXeObu9BLHK5aRBoSYfaSS6WfCOOvbQopqGdU5MWs54MmLGId4X8LUmSHvvhI7nbyeKPVfjeazF2FtVGEEpceuV9ybYh6zGEDO4MR040W6OZbx1BVjhT5QmebAUVxaVkSxyhTPzvvfN9ob10eOuB2epw7ZNjDaQvEXNI2GB7HHahNwJgxioMQxqWrpbiLtq2MwAOeOZTJFbfHZag6RVPvQoesGibfBAb9Mwt6gaPQy1TAmm184LJCeqAqpwBVM5Zws1h2PnZLeSa0njnMN7ZtmeLivKxmp4m70GukVdqwRuTp2yO3Hx5C0cLQzN3siDqtqDskJ2LJ/jJabVI3d+nJJ4VdQ+vIYRGa9S5YqVVZRwkI+ytlDQtmFKJcb7mEySgpHxjoY5qBvIlokFrnKqgrcNpuIHW0CPQuxXxJVmVHmmIZhRobxEmvaBTCRHkXyljdyRVqHBH9Ulno43jYxOgnahWHoaYdtcQ7fUmpy+2PDlmqqP6/ggtTP9oPbXXG+si7Q/WHSpDVuJXXwWRY3LLtcnJ62v2Na1HJGSKM9XL9MxYsJKDl19qxvLmTnBBw8ZPL9v+Z0/jAbanVaHgHt654roXjaSK8+2qhlZBXcCZC9zW1synNO+gQmz9I7nrBUn3geXjnpLrHPPadVKs5o5zUc3Tluyid1TOiSZxAhG1Y55eZMG12QZR3LuOSGmF/7RpRDEIBWlULdQpzTgRzi77apaSPPy+EjL5AxPAzis7/5dCrOq3cJcRpWEqHHIFU9jrCCZ0+2K37q7ixeUmpJOPq3QvvDacLuMhoEujRshZJ7Qe4gy42Xc7scUtbOETucToz+YftbOqZDet71pdfsKMyrVlrbmwh5mab+0AS323KWNHj7VROzFI84ye+MmIjbwU8g6giaeLsejuHO2sS6qgYc4sQAxwXjYHXCyuND9VcOK4Mrb/c08IZ207Kw1WSMFwo8qczuhDOSFthn1DXy5o5m5WzEkhHA/pnrxfpLNA3GWDhw20JfexEvsrHXQLlI16RBb4okfeKw5tJo+3QOCdNMt7UOGZRkS63YLjHo2TXZC30RYhMA3H8ekUTWz9hYoRXWnRM64qxA/6zhzMmUjY9mXDy/PDs570+zfNBeffYn/a+2Rt07G1y76a+cqCeJPr3t9+ndAfv/w0kfFE8Zrt2eopuxrm+QvvZ5f//Lrj19/6PW89aa+vPb15/Fr83AMsuev3f5qiGfv7IcmUTuNzyYWmJxEeVNERdAMz/7b1x9vvPbinv3cJ8r3PisAt302Wl/+/C/8aWrdDSkAAA== -->
