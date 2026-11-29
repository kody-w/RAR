---
name: "rar-aibast-library-resource-utilization"
description: "Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/resource_utilization", "rar_sha256": "8c63b8f0c99102ca425666d25738122e767ba59098598e666dc7225ba0b9e055", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.1.0", "author": "AIBAST", "tags": ["utilization", "staffing", "capacity", "bench", "professional_services"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/resource_utilization`. The original RAPP
agent is preserved byte-for-byte in `resource_utilization_agent.py` and in the RCI capsule.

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

Resource Utilization Agent — Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/resource_utilization_stack/resource_utilization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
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
      "description": "What to apply this capability to.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `resource_utilization_agent.py` and embedded as the fenced Python below (sha256 8c63b8f0c99102ca…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `resource_utilization_agent.py` first:

```bash
python3 resource_utilization_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 resource_utilization_agent.py   # or on stdin
python3 resource_utilization_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/resource_utilization_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/resource_utilization_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/resource_utilization/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Resource Utilization Agent — Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/resource_utilization_stack/resource_utilization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/resource_utilization',
    "version": '3.1.0',
    "display_name": 'Resource Utilization Agent',
    "description": 'Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs.',
    "author": 'AIBAST',
    "tags": ['utilization', 'staffing', 'capacity', 'bench', 'professional_services'],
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
        "upstream_slug": 'resource-utilization',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/professional_services_stacks/resource_utilization_stack/resource_utilization_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '59f194d67c5839df',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/professional_services_stacks/resource_utilization_stack/resource_utilization_agent.py'},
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
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class ResourceUtilization(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ResourceUtilization'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to apply this capability to.', 'type': 'string'}},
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
    print(ResourceUtilization().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/716adOb1pbuX1G//SFJ4xgkIQafOlUNAgQSEvMg4pTDDBKTmASk8997I+m1k9NJbt+qW1d2lSXYe61nTc9aG/zrm9u1SVm/fXqjBJrS9LcPb0HY+HVatWlZgMtyXfZpEC7Sog2zLI3Dol3UYVN2tR8u3MLNxiZtwJcAXPXLPA+LwJ23Nou2XOTukObpFC68NMtcLwsXXZtm6fRY8doUdECQXzZt8xEoDwc3r7Kwefv0088f3lLw/e3Tr29+5jbg0pv6Umx8kwL2ZG4Rg5vVCCyZf1dhHZV1Di4FYbR4/fq+CbPow+I//uN6d+u4+eHT52Lx+nx+m/+oXbFokxDAdps2DBa+W7kAdtqOHxdUdnfHBoBtuxpY5i6atk6L+ONz5zdJZbX453zv+6eSj3HYfv/5rQQQHlg/v/2wKGugr+7m7x9nKdX3P3zMyntYf//DNzlN511Cv52FAdQfv7x+v8SChd+WptHiiyaz25cuEIS0CoHw39k3f57QX+JeLvnyXPx9WX1Y/Lnk2Z5/ArzPlPCA3D8XC3wAdr59vJRp8f1LB8ibsHALP/z+h78S6yehf83Spv1fyf3pKTgJ3QB46+WSHz48wvfzAnrZ9lXmX6utQML831gClr+r++qov5L9iOy/iM7SImy+xvJPxf3ZBuifi5/+0ra/2/BhEX1+Y8Is7UHegaL7tPj1kSI/fRd8u/jdz78B0f9HMdqj3mYJX3K3SKOwab98+em7Zxl+9/NP33UVyOLQzb90dfZnMv/Mrw89f/Dga9X3f9wL9BvFtSjvxeJrDS1+Lat/q3/7uDDdLA2+XW8+LX5fifMHWsxGvCt9uuB31dgArL/z4w9vvwHCKYA1nf+4Dfjj3/99cUz9umzKqF1oftkB7uuKNs3DGbyeAOYDf2fWqEPg1yadKe65DuT/HOEZcRktfvlPN/UAr/yYpV7t1iP8TqFffkeIv3xc6EBUWadxCoh1oVKy/LlwH5QL1FRgT1j3gJq8sQ1/BBX84/wFMPPilz8T9+Wx82M1/vJg2vRJb+pWmKmt6bLw42yElYTFC7LvFotwCP0OCM1KHyCIUkDFHx58n/WAGmeDmyvg8kWQAvJoy3p8snhXfJqF/fLLL8DK5HPx5OL14tlJGhgs+Apn8eOPwJQI9JKk/VyEflIuvvv1t+8W/7X4u10P4bMOGbSCl8sBwr0mnRaghDrQeFoQDRA/wA8Pl//628uhQEwR1gsQoDRKw+dmkILXMHj3rsZTP6422MILgVeBR/OqrFtA8Iu0/bgQosVXvEDpfGtuAQloWYsgrEDDCwt/BFJdYM5XTxZlu2hAHJpo/LDomvCh9RcQ/AfEHNSy2/6yOG5l0HDKbG6W9asBgc1lkQL3f4398zoQUn/XLOh3ER8XpznpFpVbu1VSuy8dkfuMC2g079uBcHdRhPfPxdxQw9lVjwx5ugcsAp7xXyH9cY75Yu7kILDNu+7HGndui/qjPdafi+aV3W4dPlo/gDIu4i4NZs7/xyulmqTssuDhP4B0lvSKQvCKyiMH39v64nd9fUE9wH/uVsgSXfz/nEJmRNRup7I7SmeZBXvS1fPTU34J1APNz5kJTAYLkC7Pqvg2Lbwzwjsxfi5eNf+P58qHf19rnmTTAfWg2NWHfBBc4KlZ7iP35lyq6zlr3c/FOwN/AOF80A2ADwoVJPJs5rvC+e470gRU4/z7Wzd+OKgOZrNBfi2qzstA7KMwDDzXvwJU9Vw/L7eDRAznWronqZ/8waoFkA7iDeQvAIgUVARg6YfrTiUwE5ROVJf5t+XpPD0BFLOfg0US1uHHhQVKYE6DBtQdGIHmNcAL3z1ELfIQ+BhA/OrhJnGrJ5iyvr4DdF+Zmf0+AK9733L2AWVGD4S6IDGAK+9zLgXh8AzsV5ivUAGs+Vxlj01/jPbL1MXvO8U/PhcPiF+pGhTvM9G++WYBiiZ/pujMPQ3gjzx85Q9IhEcmf3y2xGfP/Yrl0+I5mj8rolmIr+vf5++t6dHFjD9G5tMiaduq+QTDcdomnfcRlAX8dQf8akcPxM3XruRlpQfPlsPPG/B//vk6EEiQh3P+udmXuSmlfth8aVqQQc2ftrbnPfhv29QfjHg6/d30P9x6Zf6nxfLj8iMy3xKB+jm1X59Pi6OgP3nlWw4AgWUOFM6hGUEH/dpk3pcAHHEdxvPiJ6Rm7lV30B4fLAui9Ln4mievIgIkXsRzh2zK3xX3o9uCQL3o6b0ZgFtFC3QH8wgWh/NpJ5uBN+Hbp6LLsg9vhZuHf3nKmWke5C8wfj4RgQiAOaZNw8evrzPN/OOP57dHkQF2CMpPc619WMzz54fF11Hyw+J9uH8cv4oOnJt+msfYWSVYCv75uvbr4dAL38DprB2rGe7zLDRPT6+p9q9BuFWVjf+DMNtyVv0v0oC4Orx1oCcFM6BvFn5TXD61/fYA2j6PfL++vdf4y0uvIQwsB5n7YzN3JRikDVAIfj8DDe79b8az1xbAQ2BUAHsIH1t7RIT4JLlEVr6LgssYFqw2+JpYrlYhjuGeuyERktiQRDjf8vHVauO5iEeGyGYD5L2UzB0rnWHgrovgUbRGfbDF3WDhGsh3CSxaEaFH4D6GRZhL+stvW6+AxV62PW2ZHfd1Upx98DLx1zcPQ8FKHm0E6vnZwpDpwmvxMlQ8VCDEEEdEnJtMXBer/UROzRDtMRRLbp7bXQPzXiW+Rd33lL+963Huc+POWWrhOSbODn7tO9SJKUrQ6n3Qnfu6zZR6W10qLLxG9pog73eYlWF4COBRuMGyqK04M9q2LeknXUazdWbc6PWG9Vh3mTm5n06YfvbsAyHVhLLJ3OxmUo6Mr/0VsgoJT1e26xpx4C3dcek+Mjc3w0jaI4OM7XRI9oSYC83qom5jnDV3qwo2d6FudqIklDnJaMFNyrijd7g39xgvrqXcSurY0/EBOdf9vqV0esxYfHdCb1BfrUjDrDew4G1MyxH7iR2IEF7m/F6wdqtOXNn6IZ7CTeNJcrEG8RJvqmGVa6HJM9bMuvJcOJqB1IQHocvDFbU2RX2apkg50m3RTXLQce7KWG0YzoCWJqcWe25nONVBjqxIqY8qPK6sa5BRyzJMIPbUTasUZsf7pT0qZ8aWPGy/bLpUYsxw2PH9GT0d0Wm33xajAhs4cJ7bVbk+QSeO1+htfqsEfBUp8QndO66I3CoD1q3x0BCWzJwbshMabg15SdMeUrdQjxY5+fblutHRcoAKjOv7/YZvavS6vA7m2Y3h6GovWdc75bud7KgHEU/kYUsn/oQVuqGmAizWGBylaS52cRMrW+DLSlnlwjVmjnIMx7anE026Nk+IgApbjLtcc4el60i5jaVjYYyg+x4eqGDkG7axJuEZglXL6MITRZ8xd+1yugmBiArUxO0DLZItEdmTGb4trDBnL7C8JnaKSh3resoGxudHNJvSCzNMOAwry+kG75cHiTeveVpBdnL1VuqYhcgxzkYT1RLMtnwhZSheORW3vu1uvZHe6eDEarsguV82kJHRlCHcnZNEp34E89wybPqphSA4Gwm4q9ulQ24vHYoO0P58Gkv6ataO7OzNDtekcjxsff6268cYGYn9WXTl9i5Eu3Q6+8hAHQ+7k3fOlzExWKJKVvvJOqhHSdiOqlrVCu0iCk3X3JnijtsyFAJ0H1iqJGjTandY8uKqJU93KgsvPVW7uuXo3LVcXViyHqkjLDpulTaOMFqGN4jW8X7d18fCZKuRC0tWA2dx+XwRuKLXdO9AezpbL5Hddb0yz2vYsW4D0l+Q43DF1HIqC2x0UgGAG+vQiI/JUdicx8n2EbptoiZlYjofPWZXM/l1aUjscoz87qYqopRN1SFH3IKDsGHQbw01Xk+uyqcCXTcHXtCgAN00mSdD9zPmxWBeY3GvW2NM3G2VnjUS0hKpG0iEre1CF+zGKGfNDLs+PZq2U6s7D3AL2R2ZgRfP9zxhbLEUatVyqKqBJcpeF3VyIwif5K3BrteSUkuEe/XIGyQdtkYy+te7qIVH2VA2zpZQb1WWp1DRSm2Hhekxho9KoKqt4ZUUU5N6oyviUrRR8qo6KB/KpjDt+GokbyiyXsNxWaDsSaagCPURr2aXKi7Dp2Hv2949oC6lXICwRed0OYK0a0hCZK3EPtu6wR5u49I+neIKXSVKffFQxrIEiDhi3eU+ng/bq7vKcp9uL+o9X24Ok6xoyZTs+iOfmpY2BqXolSd7OK4Y5ywe6sbWJlZbs2tBNhh2RSjBUtdyrrtLmdyc9ilKLnMks2M8Ym/qLio36/yMgFQdrd4gDNcRSniVXour63WNg7SFpMF9REv0gVZ9txVL8dLdNpfgvNNX0E5UJEHQ9n2rCAJi+dtkSBx9D9npvjxFYXzadLyfoojKhS1oixl9mXgzbSGbDfnjPa33UEwnx77y+yAaoaVI81Tn9Jp82tSGqthHTaSIYwVFdAXpt0MwVuckgGMVxijHR2lSSiCh5wnW2GpDj3MI713rWkmzbZL4fqdl5J3ZHtPeo1pny12tyeT5QeAOmzEQoim10FQypeoqXjtzX6ppap5rljnbVTikBwlKl5c811OBiLBWlPScIPBdhZ2sO7eUdgMm1Y00cP0GH85HA+mPB3LX3V36gERTdRsPybHTuVunmXdzWkV8GlghwhXQ5n7Ae7uthKM30bl4L/cKtcTpghIN0lulK+uWQxKbKOHAnTnmwrgXJTZidK/T0wSJwshVO3a9TcUNfcR3tKQop7hbAx4K+7VJWp3cnZwBvoxrcXlf7oltQZTtTuRge1BRupDQ4lxdC3U/xFmxCkSJv/c3LpGIoLziMOTINnGFSSHqTwMs9TAspbojmWt863OWqLGlvNo6OLbuxci9sub1hGsb+N7z68yPlV7ZKTuSPnlufsHTRDCX4vkwoX0gKuIVvaArBgfxvckWO7Uual62g9gcIXaV9qUXUPLRZWIH8a9iZYQXitql8XSBVqVK7PobrG3YXWVS9gjJEknaoctp3LGtrfF845ZH4syf11wQDJdk06N5XlRE0RXU3kMFiZvY7paTMeOZ+GE87elhEjUkIW8dg+g4theOq9B0jcTvZVYwyU5077WN1iVddfu7PMRHYeftyk3mhZ2nxPwuaa9WV0fpkb9wBBPquEU7VkQVY47UCkrCheO4xDKprslobJCByCepFnQJtMwTcz+0IAkdvtqmKK2w+I2liWhoBXiXiNqWp0SosImmwU7ZPZBkOkV9kd3cE1WSW6bSzicxRk4kVtXRwWkR9OzU/LpPbfly1VNKao2Uri9dbWJLsV3W6vbI7Nh0R3CaZOOtc2u1e1U1oQAo1bU5CIoKQ+8knoYp27fSDFL7IrBc2VP49HbRmCsdC9tIadQ0byrbgqko4fb89bjEs/u9Cqu1dLwwlNXSyQ45u6YqdiNx7vNqpPYVfQqU48FmhCy+RPk+hngkMwYHRsvjaa/dIKWqEM9YoeKAEqVVBKUk0BxCeSeOWqLjEpzbWu3AW6wvGqd7C7nohlrFmnmtSyE5b8AcIoD61h2s5U7syehPDkSNMltdNc61TC0yJykmQFHHipkxRBMt9zybOyaH6DpzGXIDwXQ6TjqmvR0O2JkyRQZd69IWLZ2wsVcK4JNi252attIOFp2OXKl25nBY1vMIomWSHTDGiMFXnM10LzvRXBnz1g72qqD1if14aLNY7ZhxnNYnJNqWZ80tlzV1xCauOKexWJHaUjV1G8LskXK2t37n3fnJgo4Xk1WNThEi1zsg5Vl1A64/GeuVEDEKU1/WJ9DjslwoEEatFXErYJrFXjnuYmNXMcLzmwPh5QRNlQ0Gl0OGhU42CCgZrXe5sbJWuzNL0QfYuKXxdXdTkhSr0Avducdt4qGg1jyfO9faoQp2bbkukDJc19KqBUnDb3LKzODxoATl7SBe911m13GRNnqz2oawdTFMUaQgXpBwh2lVFPdFNVwf6TEldaKETtMW2VeRVvQYoQil1jHxrS5uunot7xIhxQMDI4ZzubJFq5835tbhs4htOXmtdDgTNrsl5TongV6vbszRL1jR7AYvN29LT7RgLWrX1VDVLWqs8Y13xxvSMgPtvFoXduGf0QTDzeoYFZhssF7gCptwHM+8QFCUQUMWGQlreqUVkbRqbGUKNidCTX2SxYQrJEK7WMhLSqAv+s7LyDKg1dJmmbp0tgqu+OYhQJaMJsAHaLi70GR0aAaOlQhjrs6QRwoWfWBo6HRfemUXJCVNnlCUzqWesJ1xr0nVmpRUIj2p8ikktCkP4mjlquVeJZNhiyjMXb1zUTqhNkRJ0BgZWHIKNgYZX2xeOet4X9ba1RFs4MQN6GDsJaUnXTQE5cLKozOxbou5VeY0G2l9GLJYE/BuFRP4lhMEJqKpzRKCD+5po17Grcyt6VZzEps4NT1XWMcVb43+eilR3LYQyILg1rZpK7oFppgTdBmYwo2CU2IPst/UWngwVXqJpYLsOGv42JrojYHcoRaTekXcrDKy1UYyq8hxbWIJ17ynndj97aRccspJt3uckBkcDMzLQu2jI31KNLKtZd853LXibFaj07oQmUERrxb25ZAEaHiWd0E7AVy4f6jh7TFmOWjbrMPBOw4uzE5aqaAxip/TSG2cxj6qkJ/zWEUs47xyzgrCSLuNW+CAVsDcsx+XZ7XvljF23McVTKQ8VRxzZd+i6za+B43IF0dUq3BnYvZ3krYM0+bAiI7tQ7jOCLKbGIY43gMaOuvbOC8MkB1t6ZV4LISl5lC39VZrjIIdpwZjmD6J63qNjOWtrxDrLETRIPkDqSeEbx2w+9Ht60b116wdTj1/UdVJQOVNT+cGGfARq8nqEVhshxGZBhMhcXfec3q/Dc+nnNC27C5C6otMGcsdsVuHx6Vtxwia8Q4k3ELeKvvT6E3WTebtsjnQAVKViNQbCEhrvmvBeTSXnDvXHlZCc1JK+FRIYlXRdk02aXQ83KlUvNbkhI3DGVGojSWjtouNhra8yjRKXNMLX9X1PVlOrNcihwCN+UT2EoRWPHlTW32CuctAcoeNL0+3rnNYpZDbaUKxLJgUCZsKpQC3Ba/nua1nxdaEXyq9MZbrLXaAV6s1KkUhZ9hBZ5K6SeClmCFgZE+dcIPtDIUpOqeEoBuurMn9cmjNAU1UBLd3rJKWxG3qyd1J49eEwmCup2T09oxyQbXOjRzOLmkxccqhTE19NxapaG6hPkgz4IRsu9GJ1Q1aqjsihPktPtKxr3voTSVPLidAK/22E/SlHm6v7NGNzlQZBDB6vWfUpE63ulxvRUhtD4GGYCGqgn6SwHZj75BglG9XRM6tcT1G/AqMKG7p7UVsuOmQGeCcTQyhqPFevCPQxCzQittqJyKMpXVXUgQ26thR1ja8VykwhOkjC99w+JRf3FN3g7m9HkaMRRY7m5uIO3lRWciLpETanC80OFBEfNcnYI7xOX99DSpwDrrZXSTndnA4rGgyLC7ZQUS3TC1b5c4TLseA3KISA6g3mfRpmZdxkUDNxWuayXcDIMraV75bnh1JJ8WIjoKeNTdE3HvLnHD3cEFxN7coDtuGK/BOU/QkqrTVdAhuWaaGO6dn5KvGYMHxWB0QRAl7XJTF6BrK+xyC91s7y+qG0HdGkDG5DweB4RQnggtJWZpC1jAG+AYhlm1DoOde9SxlNJo0mU5jG5DJTs5PqlVcUbiN6ADWBr0ih3Pd9RAabyzvfOW3BB46GlEsWXMX0PWNxYc4tK27XWxaR9/pI1Q7Ua3xGarpKHY0yDsuGKaEl5cUp8pBvVperDi30sV2UQVyiY0mU1qGYMrg+Y3SZPXakZRWQ+Q6v1v25uA70RWyVlsBQfaXoyRdXKNCXX+9HhJRwS4GJx/o1MgaX1CF80mvcoppWXtM8dIlYnl3p/ZrtSTkwfMu+1ZMcmM4dDGy5lZj0CvutBnytafXdKTq1eG0GbhtZET3u8Evr4kDW4YOxiDaJKI6FqW1BuquG1V4KLZm3QglHo7hRbVl7AKvHHaKNgElBldyS6LsJYyoKoGI28Vb4UW959jIKju8l1Mu6WBodzBukj7wRW1t9FrySOUMMxSeJxsLp8moS2qPkrctdIojqyjJjdB7oj3g6pGHYYdv+ul6GooOS/uIC8stcemkhu0L7KbSFBXoXTTkqy2GUkLRlfmBnSY+QEJZzCsX2gfpcB59dVobl02kBB3bshxHI0Q/poHgiEeMREtwMOukjWxEk3hW8YKGljh5Zu4NWYFK2dmBlK7brEhB00JibBXKSzy378YxI7aNeOI3qnKa+HbbXdwy5InuQG6sfk2S4ExFuQZjrnmMT3FCdVowX4lJ4XtRPUzLtSHJ93vpuB3b22dMomGCcW94uCyVJUVR/3z78Da/PHi9AvjbFyXz09//Zw+hn8+L398OPp79h27w6aHr09/D+PnDW+2nAMTzeXqTdfH7o+g/PE3/8V3Mj398mt6Mzzfh87vKoX1/CdK68fy/v97+ZW3rRtH8YuDD2/zmwE/b2Q1eWPjJ28OA//k+asb3elcEYK3nl0Vvv/038vCA8/EmAAA= -->
