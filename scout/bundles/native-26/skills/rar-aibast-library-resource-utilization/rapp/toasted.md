---
name: "rar-aibast-library-resource-utilization"
description: "Points to \"Resource Utilization Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/resource_utilization", "rar_sha256": "7e6b776882363762723d45f6d4511de0d1eaa0323187f54b66723bc855cc8eb8", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["utilization", "staffing", "capacity", "bench", "professional_services"]}
---

Resource Utilization Agent — Points to "Resource Utilization Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `resource_utilization_agent.py` and embedded as the fenced Python below (sha256 7e6b776882363762…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `resource_utilization_agent.py` first:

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
Resource Utilization Agent — Points to "Resource Utilization Agent" in "AIBAST Agents Library" and doesn't do it itself: Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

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
    "version": '3.1.1',
    "display_name": 'Resource Utilization Agent',
    "description": 'Points to "Resource Utilization Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Provide intelligent resource analysis and recommendations to maximize billable utilization and reduce costs.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ResourceUtilization().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/916aZOjyLLlX9Hkl65+VBf7Vs+u2QACJAECIbFIXdfK2PdFLGJp6/8+ocysqu77uu+bGZtPQ6ZlJkSE+3GP4wuK/O3FG4e06V4+v3B7njtfXj6+hFEfdFk7ZE0NHhtNVg/9Zmg2X17MqG/GLog21pCV2eo9p2y4JKqHLy+brAYz3oS8Pes3auZ3XreAQa8ON2ET9fVPA/i9yQbw3Udl/HljdM0jCyOwfIjKMnsu3HTf9Hi1Vy591r+u76KgqaqoDl/1vkKqvDmrsjXa+FlZen4ZbcY/IHtbFI5AUND0Q/8JGBfNXtWWUf/y+dd/fnzJwN8vn397CUqvB4++G/gH+8Ca0qsTMNguwFPP+zbq4qarwKMwijfvdx+e5nzc/Md/FJPXJf3Pn7/Um/fry8vzyxzrzZBGALbXD1G4CbzWA7CzYfm04crJW3oAdhg7YJm36Ycuq5NPbyt/SGrazT+eYx/elHxKouHDl5cGQHjF+uXl503TAX3d+Pz701NK++HnT2UzRd2Hn3/I6Uc/j4LhKQyg/vT1/f5dLJj4Y2oWb76eDVF41wU2IWsjIPwP9j2vN+jv4t5d8vVt8oem/bj5a8lPe/4B8L5Rzgdy/1os8AFY+fIpB2T88K4D8CaqvTqIPvz8d2KDNAqKMuuH/wO5fZbULWDLh5830ObXt2dp5IXAge9e+vnj647+E4y/DX9X8/dIWsCh/1sQ7/YCCd8QfHfn36l73f9/0VZmddT/2PH/TQ1/JQP6x+bXv/XAv1vwcRN/edlGZfYAhAXR+nnz2yu3fv0p/PHwp3/+DkT/t2LOr4H6lPC18uosjvrh69dff3qL35/++etPYwvoH3nV17Er/0rmX3n/Vc+fnPo+68Of1wL9Vl3UzVRvvgff5rem/R/d7582tldm4Y/n/efNH0P4eUGbpxHflL654A9h3AOsf/Djzy+/g0xVA2vG4HX4D4nqv2bizZcRQ1Bi8/9T3n5uCCfLpihzF3G7EY8X8/ppc0mf40A90PxWxUAu3YDEA9IsUP0jv27A3TPzfmPEl7p8M/A/32bGGQDwPufNyyNQvzE581W+B0jRvcrNhk+b/QAkd10G+Oh9qb9R7yPI2YC//RN+2QQFWA7M/KbwOfoNaer16fP+R/56dVAXPs3+UoOB0S+zYBNHUeh7QQFQARHht22tmzraNPFmSrMg/ZNVGyC9W57yNwAE2KYNoOer6y7fjfzDVj6X5o3/alD7nSvPp0BYCUREH183on8Wpr4B67se7D4QFwFDFzDWg6LyaXNsgA/rZBN3TfUDS/YsZsDE5yaGmzTqQKS+uTdq+yeNvDAEDuyiLzVgDuD9q8b+x+71qde+Gdp0xebD+ySQeiuQit+UPeVV0eABXnmb6cnEMJo/vQXvW3bYvO/z5vPmLwm++VBlQdf0TTy8xpv1Z1d+3qTD0PafYTjJhnT0PwEew99XwF7mg0r+i/cq8pd3VbBfNj5cAc7AbwPw//zrecA5gDhPwnjl1z7qHlkQ9V/7AWx5D38LpK9/CIu3sb8eepX9qV3+ZMRbTHwz/U9D71T9vEE/oZ+Q55AK1D+5+H593mj7y9OVZvTm+mfHAgQ2FVAYeGW5bPxl89Yn9vC3KQBH0kXJc/IbpB5gAlSNXjnz3LAv9XeKvLM+SEF3FfUfnxz7EY1P5j0p/J5PAq+um2HTg6F6ALrDZ7FIomdDVz6B99HL53osy48vtVdFf9vItV4Hhgdg/LPpAzsAMu6QRa9337Pv8+bPLbCTesMzOMLm8wZU1o+bZ6X8uPle9D5uvvUvrx1mPYLW8NdnDX6qBFPBr+9zv/fXfvQCGtBhaZ9w39q9Z55/r79/D8JrW+CAf81wQ/NU/S/SgLguuo8ZSGZPQD8s/KG4edP2+yvQ4a2r/e3lW1S9e+k55Q0EYO4vfdCMAwxoAxSC+7eNBmPfeP6N4H9F1PclILgxkgJr6IjyaZpiGAyncJrCaAwPCTKmwA8UDSMkRCPPQ3AMRxk6JgmfosAMP2BIMgiYyGeAvHclzxKTPWGwCBbTDOoFMREiMcLgMYZ5RECQSESTFMWAXBrgfhj+WFqAxPFu25stT8e1AD4Iyqfnfnt5N/G3F58iwMwd0e+5t0uAIduDcTWf2x1UI8zMwyyv3XecG/fnmq5w3Xm4Hgnd0e6mFKNOFWWhCdwq9RbH1WnRl+yuVRLIPDDLhdTHiDtlXKOYqNo6RH+3vSzgtQsCw5DRdbJLFPBDrQ1I2rmHJaqnsSPKob0jIdZd5+vdPinwng4yPZVv9bViikWhL93uzmrr1SHtKrnbTGistY3XssWoD4/fxdM1znzdxnSnlBrX4gctD5b+EmWHXh32zLk5L+IslTraPkopzudM0fukGIAHvXMl96o2aURL7YjW0e39dSevkgccL17HfVNf06O0Y2ndxbr+obICLLNLe2A8zM8gZsQJUkAcafBX5XbZdaue31AWGtcLyepoLim0VBRjHqSLgOCaXbVeFsNSa9HSErTBY3RJPjmMDGbifYICbJi7oNvSmhF7PpWtpDgtKhmwjeUOUcOSlh+6xWgIyYBCbDY8erqogoDMZm8EB1BUK4jeX3mHLh89u23wdcv5hRcrfFVigVusIa3XdXHdj5YoDqFn4haWcB1jLpZ9t+85K9uje0v6SJ4tKiB1FW5HebGqwz3UVt/VpzjyC2OpZcqtRLhy54fpL3p3TPdXWIhgYVCSBfdFTYOEwMZhTjQdLetxtLgkcULAsL+ci/mGSgjHufe0vyvIZE3i1UyAQ+FrXDYOdaUyeRatkxZkKzFpnuK61sVDTm10ywzjeOib8x7xTEy7lxYEI74xx0TWS916zqVMOW6Zw6kWDRY7H+WYVNgW3dbZtUY6uFiF/SEJdHE40LTvIFRgNefDA17bFdozNnkKl8MjgbSMI6AtQh+tNhljiwyPPkkWnHJjJ7g8BodtmYlbVm7v400/xqRO2pPTN4jtzxVppVrGKuH+tJViAWmr6uwwitKv2Y3qVv+eo/ue81RTHOowULG4PJxOkqBDl0tyrXc0igaO3yHUA6+nFK/nNYxFeO+Eei0f544f7USCBpojuYZHi1kSzdMlYaclUMCWT3Y/NBrMpyy1P7KXk8gx3bUsE3/cwTzR7s5Wd7weFI04UQfZyXrumptcck/siWtOakikEpKiB8FOdfV2Va3woay4e9qulKvxmNaMi6Me5lA8+LuRJ0drtlXpdj70ffOobMacrcTGbtbtsbepBlJQCmcFMXd0UjlaxWUU4wJLmGqkBgTdicklZhb3cdCzPKF2Qikpg7MKZB6ba5JdrjSBMbsCK455upYRZ+2Wy4T7t9zO21g9urze8w5u6nXxEJ2q5ZKL1vV7KTsgd04BpnHIWUVlgu3h6OZYkYRh59Fn3P12bi+spSSM3RR+dhxSKcmu+0OVuYuxntqZOquGjsaaKbNixkryfGlwKLjrWlTRQ4Lji26lAiHS3TnUDGciQwU2PbKuFqiQg3A/HEh01rglS719cU5jjqyDe1l5vJPG8S4rbFinTGVQrwkzCt5oHI8rQd0wbr8yxzoyNMdDDQRymZWJ3Rt64huimEfiguyXNbwKqyXPjkKKi+/c++14z6QTYfmqPINWditZOzXsHtptIZWU35kJtEiS2KdDe0jNK8QueaDoDRsKPFaEwQTx9q2TkKS+5z522Ufb8Koq995ZVvGMi/jesLYiBZeH+36Z8WWL3sqsZXbiI4CyPLj4hK0pK7s1mIuXezeY83qoI4liMc1ukFpXIxjeW8mtHpa0By9aA8OcYUb2PV7o0ZMHHYfuJMhkWl0ShsNe7RNxQb3ERRqVObSVzh0NjDXFbKSucHTha/0RJte9G12mibwi4lEcooNxs877B80rfU5x+X6FuoHsIFtvr3tKWo+UeXsY3gnYKdyuu/5orMROV5qlzMzAGkdOg1lBx3rNGC1j5Tm4zxLPOcJXPfGtMvT0OD0UGS3tcl44HR6RI/qLuIcG7m7iVZDaeUKenHU3zFx4Dy8H93C9X055J1Koc90nIx/mknWkynR31GpPIuK7rephBTOE/KCOziTRgpxSelfp0HEh6bnRReTBqbZcFH6ucrFCjouSauNF6qJCTe51weg9fWUb32DUyb1EcHxOBE0G9T8pj9uglyOOWNGHp968u08QZ4nXRDuxdO14Pxq8u02qdsfj5JjvHTuOA2X/KES0v4okz6WWzhjugyXbh3qcab3ztEvkkPFoHDT0etrLlzsMy7f4EWs9buGiVkD7SyD249replFiT8wRyweximHjRj3KGiZphh0M4gjD8+LEh2WEr5fpPnlcyY+Ta8QyS/q0lWZMNnquAQtaHNkLL5C8bc97lfLFKa4QbRcLOt9HB3VfcXVgNjceRHMZ8Wmq4ZaCBlOfzfzZ1O5yuPU1fczYnuD8SNDtXTNxadJozVIHZzVBWbOvmwJRGhlyUwrH7vB6ujvNfIiwi3Qa2zrnHvJ0V0ctuESuGKA7ow5xXlB97jBXtxI18dXtx8ftbLY33T5cs8QAZTlartH5IFWXrLsUakrQpgxeUWJXEmgkDMLjHEmQxqfcup93Glojg3LiCeQA2sfZZ65NpLnTkTSGq1TemG3oeefH1lNhbTmzZLM9+1LRri07H6vQOVVBZjmUytmjlu2XjA24RghQQYTwBirj9VS0vJioj0vHyE4oL2wnh5klzJG/R9aU3KG5Nkv0mHgC29XdcA97pLH8rsb7zDbSYh15/XjKeE8dOolGNRa9m2eNk5FRZERPc9XWv7MOaHWSyELgqbDToO5YMjYxggh2DB/OoDyTAhThri7P3K0wvW3anzJl9kWZcO6Fzw+mMFrIVsMzdXdHrql0CM9j73HxNbWv1bLFZl3r5qa6NOk08c0lmGdZbl2bTu7y2Lb75HA4PS72VsiVRUf2oWTpFEMqisJzc3hLlbuZnwfpmC8Fno68KbGpzyo7TsXunN9MkvsQw0tb3nrhxLbyVZVlgkzxhKcwvpdmXsSj21kW5LYpsKAzw7OI7ibH6PXcVHwxc8rSemDWtuqVw7YSJfPc0UJ/NtF9ZQcjsrb6YViNlpBnraZ0mWi6275zTpcxYhojy2xsMtyLwp+WWzV49vmk3U/DWXFG8tyH5q71xONKN17lGkRzRUYvLqAxoSNz7Ph4QDBcj0SodKNJ2Z5skIyPSCw019Br/Iq7oZWhH/g9P1lt6FQm97CZ+/EkIEvVyzC6q1XpuB1USwwcBR5Pimy5Z1C1BzbDEeKhnLbY1gmNmyJBXGHh59TiiItlZUpzV5zjoNl1/bhLAiasjXXUz0qhc9hFPkw7Yj6jRhWilcBdrRFVHk2bJMXUVO1IENdqq99lge+Yato6EZrcL+DNTmIZctfCOdp5SH+ESPHgGVa5I3UOvLoLXHuACL+Zd91QFjA/4naiRt32sRyxVXVyJD8NO5pBJCzRb0XN9jeZPCiiKMU+yWU8d9bZrJfbWY5XkPOpemeuJlbp7ikq1bwWj1NULiYmUsetWqQ052b8g8NObnxtGHIKuIWn0Y5wDec0+PMBwp1adVbsHsZDCRvjKt1o7FBfo2MUzmsld8eomuOuYydzQHm1plUpCfJEuHE70rfxS0CHRtjT/jyoR1BKF9lEThcigwiD8bjMy7hE0LVbZVcTtM25+2HnnlZxXFKCSqiZkgsTMtl8QpkzmU4YGvqN/OjnfqXjQLDkLeGBFHYK6J25vfvzpGppzDhImVVhHUPntQv8LPJYIq0N2rxp6OV0zrttLjWJrOWNAkvpNAfb0BTXxtkLjRozUpoWu93NR9SiVc/llfCjs5jOCZT0yey6ojhdkiKevTxwRs/pqls/aa6HVBx1JHQ9YX2BU4lLxJ+GBXpElkam+XxeVSS92T4fYx457rT+vtePDN4rhbCXtJgNEQnFJft8kbdxzU7pXNd+bGs5rjJBn9uBF0ZcKVRKzF4QPKAsotIgirwfUhWFFKyIduXdQG3bVx4UC+Pbm3Db7hXylDnJOVv4CYK3zC3EaNA8XzlRQ/jY6x6nHO6m9gJBUo/nFFrnoE09eA8W5L7I1YcQzbcYPoVFPAYLLZQUPnSJArpPkYB26TmeQ48o0x7nTyZnhUiY33a2uaV1xPCkCQHvodX5lEQh1nKB4JoR7TyY7GBs9RrrHYD+YYYLKjBFVUG3oBPIqu+k2DTDcUHPYQGyv7R1sf0Q6qEgbY2eGmLCkGGiwtqDjgx0kR3tUHU4XOaKrjb8G+wy2r4ORqErH+rM7/E1XHY+M5Y2lDuWwHUX139c+2o/xBk02HvtFO7bdNhvC8UJTCaQL9QYkHl1M721USDtPBv4NZzUYu1IrznI5L1soNuir/lyD5joJBSXde79uaCJ+IjeiCHFtslQbgnpykehyHRLU66QtZIkC+/EazoSxgG8A1TTQjyoHJtLhxbXo14J9cm8k1bMm6dxkpZiV/XxfOQU2jfT6/VuEcalUlv4AaTFNrwN2TBTRzLzoYjgvHK8bfkH79isulu504ERdq5DhKnKiJfp+oh6jVGQHd4g8SL4FIufM+xWEUJJPyrzFmMBes8hlKZSapJHlMbcVmhodLjTE77GVNDJqKTm49FaxNFgo+GksDHbmKTtCg1L8VDI+lftrHBMvmNEP2HujaPNxHEnju7JlmOIO1wSBMRmygY7hO3wojtSWK9zeJu6+MnGBKKl8VJTxxYm4a6H5PHQCRfinCVrHtbuMRv8E/MILWg/KbeusBFTuSECoiixgHfgxY/BdqfDKQlEhhrgwmzXPU43znV3s8ebtZtVl6Bm/+JO4mNPhT7yWBLCbBW/yyNtcWTDCdE9dr/Cyp1jhQt9488Y1/f6ROT4dY0n+nCf08b2T3dzIC/Drk0f/UjcC3GvPUK3wC22tHcQA0uCj3EJQ10Jr2RBc7mH5ssk3lwk1IVKhKzoemKiMJ51/r7td/oQlcH+QVL4EfUvLZlKQaBcw2gOrjPdQ3f7BN189aEz7tWoh3vZE3oo3w3Sxns7JmpGOVQQwdt1Pksl1Deavwt2cUTUj1tKOwc6UHasfhmthpWYe3Sb9YHMOBT0dA/VZnHdlXjGi9J75vrWubiy4hG3nBWK6LGiZVtiVxU6p8OM5jYFU6fIixBu8OoUjXQieySa3B9BldWi44Jr25R8ppFV6h8U6ieiH6U8XV9QRr+T0r5D6O3BunQBoR2G/X0xCp2PQJoxDYbhjqHF3Bo3KS892Q7HEmq8si+xu2NL1OGhafrtAJqHZUHyszlTcB8gI8RjUOVDu6L1rLx8iGm5u53I5IGbjndbY6F1UxKjiSyTDZbG7hMFr0OmZVF/8iZDScJlGiru2OkTdDoMFGTQ7uTGCBlM1HagQimk+KV2J8ITJwzBS1J97Ol2cG58R21paopsZ/Iqkg2ZaNYNPwJvKeU+cklFW5npsqvLam7jhyXsh3Mt71KzFVLvnndETO05HvJaqluVpidghS+GiDYXaXTS4YoLC324rAaTZ8t8crLEupUzojqlsXUraNwfPNcKEpI8aUIybGd5v+X7QJuksMkWyw23h7XX5JOo4HzPGPPFz8l2Tp3rpIwJOkvwPnwE17VFC5x2Gx4289bjCRKVA2c3AXTUOg24e91OQ8zbcE8jKu46+Zo8TiYM2hipG/cNHixRfnZjCIJNW1/jOeZUs2aFmZZWL+DalmGox42i89ZED4FDZMQDLvBtSEOG1bp9vRgGVi41FqJUAjE7HjbYZcBUAY/8FcdcSLMBmAQim/ra4SR60gwG9owBvh0kRaQvqovcsLriH12ede3RmxlNPB1xvcVln9w2SXKPKOHUXWJxxE2EHankahyZO1tqrItsr6lvb80p1FUmFc+Yt+qPSNEZb58z432NOW/EO8M/jvmQw6D8QUzaFuwNGyH9Qjb0jVnYZZ4ehslUsJyumPrIJ0tH2aw+6Tv2dBpwdhDHmgL9LcPoMiVXEkQyW4zzLBNdIer2KAJBGqzKUdM4yGOixFEjkNJaup6sZoAVW6Ufu6RjyGuGm57OcdzLx5fn4cj7Ece/PQh6frr9/+xD9rfPw78dV76ebURe+PlV1+d/D+OfH1+6IAMg3s4L+nJMvn3U/qfTgl++ifnlz6cF/dIPUfX19fB0Hr4d8gxe8vwHnpd/mTt4cfw8+Pj48jwZCbLh6QY/qoP05dWA/3re9sT3fhYGYOGf0E/oy+//C11Wl0kUJQAA -->
