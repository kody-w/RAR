---
name: "rar-aibast-library-deal-competitor-intel"
description: "Points to \"Deal Competitor Intelligence\" in \"AIBAST Agents Library\" and doesn't do it itself: Competitive snapshots, threat scoring, counter-strategies, and win/loss pattern analysis per deal."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_competitor_intel", "rar_sha256": "3d8051a0ff9a743e6b813a0823fa94424077aedb926e427ab93ef12aa45c695b", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "competitive_intelligence", "deal_progression", "strategy"]}
---

Deal Competitor Intelligence — Points to "Deal Competitor Intelligence" in "AIBAST Agents Library" and doesn't do it itself: Competitive snapshots, threat scoring, counter-strategies, and win/loss pattern analysis per deal.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/competitor_intelligence_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_competitor_intel_agent.py` and embedded as the fenced Python below (sha256 3d8051a0ff9a743e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_competitor_intel_agent.py` first:

```bash
python3 deal_competitor_intel_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_competitor_intel_agent.py   # or on stdin
python3 deal_competitor_intel_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_competitor_intel_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_competitor_intel_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_competitor_intel/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Deal Competitor Intelligence — Points to "Deal Competitor Intelligence" in "AIBAST Agents Library" and doesn't do it itself: Competitive snapshots, threat scoring, counter-strategies, and win/loss pattern analysis per deal.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (design), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/competitor_intelligence_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_competitor_intel',
    "version": '3.0.1',
    "display_name": 'Deal Competitor Intelligence',
    "description": 'Points to "Deal Competitor Intelligence" in "AIBAST Agents Library" and doesn\'t do it itself: Competitive snapshots, threat scoring, counter-strategies, and win/loss pattern analysis per deal.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'competitive_intelligence', 'deal_progression', 'strategy'],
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
        "upstream_slug": 'deal-competitor-intel',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/competitor_intelligence_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '4a3e6e8e3a325504',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/competitor_intelligence_agent.py'},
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:strategy'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class DealCompetitorIntel(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealCompetitorIntel'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(DealCompetitorIntel().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/916aZObWJfmX1Hnl3I1LotNLJ54IwaBWIVAIECiXOFg3xexo4r6732VmbaruqumZybm08gOp7jL2e45z3nwzd9fvHFIm+7l8wsj7Rnz8vLxJYz6oMvaIWtqMKw3WT30m6HZfHnhIq/csE3VRkM2NN1GqoeoLLMkqoPoy8smq8GaNzEbBgyCbcfM77xuBZNeHW7CJurrnwbwc5MN4G8flfHn7wKzKdr0tdf2aTP0HzdD2kXesOmDpsvq5OMmaEagrvulHzpviJIsAmueQues3pZN329abwDzNRj0yrXPwEDUbUJg8ifgVLR4VVtG/cvnX3/7+JKB7y+ff38JSq8HQ6+O/fDr1S2wp/TqBEy2K4hQDZ6BvLjpKjAURvHm/enD04mPm3//92L2uqT/+fOXevP++fLy/GOMNfAlAhH0+iEKN4HXen5WZsP6acOUs7f2my4axq7uN94GOAec/fS284ekpt386zn34U3JpyQaPnx5aYAJ3vOYvrz8vAHH8eWlG5/fPz2ltB9+/lQ2c9R9+PmHnH708ygYnsKA1Z++vj+/iwULfyzN4s1XUz+w77q6KMhacMh/9u/5eTP9Xdx7SL6+Lf7QtB83fy/56c+/gL1vqeYDuX8vFsQA7Hz5lIMk/PCuo2umqPZAxn34+Z/EBmkUFGXWD/8HcvssqdumHz78vIE2v76NpZEXggC+R+nnj68n+huYf5v+ruafLWlBDv3fGvHuL5DwzYLv4fwnda/n/5+0lVkd9T9O/H9Tw9/JgP61+fUfI/C/2vBxEz/BowQV3nl+GX3e/P6aW7/+FP4Y/Om3P4Do/1aM2Yxd8Crha+XVWRz1w9evv/7Uvw7/9NuvP40tSP/Iq76OXfl3Mv8u+q96/hLU91Uf/roX6Lfqom7mevO9+Da/N+2/dX982themYU/xvvPmz+X8PMDbZ5OfFP6FoI/lXEPbP1THH9++QMgVQ28GYPX6Xeg+icE3nwZURjBN/8/IPbzKBhBMA4Cczlwm8PpYtw+bS4ARoMGyKyHzVvfAii6AZADVIPdP5B1A56emPstF77U5Ztb/+NtZZyV0bc1b/EdOwDNBmO8yvdAOnSvcrPh00YagOSuA+ZvvC/1t6QDrmxA5vbPDCiboADbQcS/KXzOfrM09fr0+fwDuUB2gRiFz2B8qcHE6JdZsImjKPS9oHiLY/jtOOumjjZNvJnTLEj/4tUGSO/Wp/wNMAIczgYk5mvoLt+d/NMBPrfmjf/qUPs9R56j3TNLgJq34+mfLalvwP6uB2cOxEXA0RXM9aCdfNqcGhDDOtnEXVP9sCV7tjHgYjgGIBRp1IEafQtv1PbP5PHCEASwi77UINFAxr9q7H+cXp967ZujTVdsPoDWAKAKYG4FMPhN11NcFQ1e6A3eZgYHWIfR8umtat9gYfN+zJvPm7/N6s2HKgu6pm/i4bXQrL9G8vMmHYa2/7zdJtmQjv6noKm233dsvcwHLfwX71XkL++qtn7Z+NsKpMz2bWL7P/9hHep/7T1AQb72AzjlfvtM9Gc7S7qof6bR2/g2+F6tX7M/VevXV3Gf2vUvdr9VwTdv/zL1npyfN8gn+BP8nDpmwStOvH8+b1Tp8oyeEb2dyJOdAIFNBdAo8Mpy3fjr5o0L9ttvS4AdwODkufjNpB7YBJIzes2S5xl9qb8nxXueBylgUs/q75s/1d8z155J+wbdoMbqugHoAabqAegOn40hiZ7krXwa3kcvn+uxLD++1F4V/SNpa70OTANY6Z8ED4QXYMqQRa9PoCKfWPRM/efjX4mu9voFYM9G9J42/1j7rRL9MQRk6OMGNMzhyXM+PrEqfPaOJ9YBSpk9i/tp8LC2Twvf2NwTxr9j/H/V66QAM0Ehhs3nDejfr+LBv99b61PLG0t65bH1CAjor89O/3QWLAU/vq/9zt796OW3vzHjvcv/gxHgYPzoWdlvtReFf+MKENJF9zEDcPk044dfP9Q1bzr+eDVveGPMv798K9z3U3kueVMNiuMX0DLGYQsSFSgEz2+JBea+ldK3Gnotmf9cIO97AH6gOwJswkIK3iEeHMe0R+JYRPgUgnkwhWKxR+M4isMk6QGopVEiwlHS82ksihHU8/BdQNA7H8h7S8mnpip72kHDaExSiBfEeAjHMIXFKOrhAb6DI3JHEBRIgwDzw/DH1gKA07tzb848I9eCSo+66Rm631/effz9xSdwsFLEe4l5+7BbyPbJq+QvuyudE3EjxhRTSAznWA3qICzswXdHtH35VAxWU3SGopwXeOUE8bDqLTYcGiMdd6a4pmJl6nGIPtZAkDWrGGFiMCvHUGkU82lID6jtINZUtZ386wSxUyQORJzt+kMJd84DXVHKlC6udE+uUCmswmQLt+u5ChVMmJFri0bsVQtbpZTUekdMXejXsQDDzEBQ2rZRMQE9XIeQz+RrGvCw5+3sywE6IObRVlNPrs+VSzoVnXmkcLGsol+Kwfcj3urlW+n2/CLCEXiJ4C+cRKFSLe9HujrsdTlkXVSduvE24dUa3PUHdSVlaUJyu5LoJZzajG9730Kv1KPWxazLbYza9eWkt/RUWo/B7g1PcPmWhTE1N9tGjvFLaVn3S+5XeILpp2U/d5FOrxaCl2E6jGf8opt0UbfQ2cjlk30RMR23K2WL98gg91I0tIpI1OS5HkLcLQ3lMLcNu8vjNUFHUrrtHdIO4Gih3N0+OcFCDWVuResYRYakXlzV5jBaLO/y5PH2QPU+Wq7t1dv1t9pZ5r65X2MxUU/Q8bBiULQQo7JiVdukeE1MVWGE1LSyNXmZeoVX4+6WoXBzD9XEn9ZAy06nDOYuYu+YKfQgqWRfazbnD52cMumOpsNpf3rwteWfGXao3AB1pCThVD0h89Lv+f1uvMe4kcx8L0ajSqisM1b2Q3UdXrCqRnc1tzsYh7UckdO9DbEG3ZrbJTwr20FTHamB9Rlhg/MW4xnU3dbqtYa1yBjjy5aCqIaVjkb5YMOId/xLuxpEKB1U49ZSfrTd8k5A4Ia5V4sLxgUoLjC4fh12WZIQoVMjS1fUZ80XOUa1xCMvSJoyWVFZWdaYVxzrPlTEcR6n3D0oVHVIrub1hpwfpu0oPa763tkuYcA3lxtxQE3ptp4OfgVHDKU+BJM4zelpkb2kZ1KxobVpwkgSGqdLSEBbXoG2cRyj+XqoL945Vc/qvQy4SOp4sjlwKcUq5mjPtQKs9pfL4t4IuwzXU6yeaRKSKC4QGLWTS+acCsVRxltOg6WjKJ0xQRBlm2dClBfZA1Yk6Jkd+rO4YwQ2lhjIShiuGK4rLfpmTw24tIMe80SfHcfEeLVB2aA642CEX2vTPKNmb3eCDZMHyu/nZrnnJyKB2IsxdGrMBDVfV2bOtfwlPZLy7ShjdLTz/Lsm61CCkKs5NRSgE4nEZY+sFo4FNle5epxnqr7BVtjlGLWHFP9h9yWCyhePx3JTvnHk3iSOmXqTtEFpGPZxX5n9rbkJ55PqKryQsYg96raKP7RH6dd+yxLjYhqO3NVKW5q72+g4UlWQrmP1R+tg8tJkG9BiZ8zIHIJHG5u9c8tZdXHMqyFZaFRpdaVfyC4p/IcuJ/tL5iGLXokdE/SnCB8sEom6HVfpxtG8bgN4e1VW3nR5p/VDDe4YYkH2sVmioqjvMFiij7VbSquDZuR4J1EU26b4VWLOOlPFuIr6siDhlEg5eDs+QkI3HMiibtFhYk8qyZregejmK/GA1wFOV19JPCZ1EmKxTuHQ3JTGwhzyIQSj6VsGrOj3xVB9qTNrM3foUmAsd/Hah25pmeSkGbVmq5Mnh2JxLUUIB+GOOLZLjHbE8qNBGNBNUQa0qO6eNU+ODO/otFMxfVDJ9BLlKW27gQsVeeA9rr3QY0ik36hLQYTrRNwPWBOltPEoH1pcbi3VgPRpy8zZSI82m3d+MShr5GBlSenGmnNJ/KDM23mHQNm+s7WEP5Hbpp33WuhP0wIXo0bwwYlB96d8mewmh5wi3UOuofNKcsjV6b6LSqgRqf7Ql8Edgjnl6Ex1cjjyMCM5jRbv+cXgAxigZlefuelxflDGLg+dFJJVkSodVTdyUsbPj7mbJBaKg1OWkXsx14jzAYucA7kKAG+YVoejc2Lnye7sGCKyMENBX+SrHMpCqqEL7KyMUcJswO4YyA7PeR4jeiXvIEixetQLUZJS7vwVh4WDkEJal8iQyjLi0pwe8JZRDGdqQAJsb9d9vxKtOnJyG1nXTDm0WtXONGATfQi709alliyB7hglxemIoY18mVGSwZLTzPloivZFJcR7KL9lyk3hcwFxAJdOm4vK1QplIaVIdAnaclki+jcO2TOtpVDadUKgYTwiC8l0nqo6w1R3iXvZmpyZhq52fVilU8VtnPmOlvnCXp16Yj7LCxYMAOt3hjtR5XWttiVGp1hT1Q+Mpj0o3qrdhB4opRcS+Rz39mO7NJEDIdKZBznZBdudNJHrvZcOhGJW4t4T3SpTzPROIuZdnjIFkm0ZOdwZ/36YOchp+BCAT3eP1xF25DCpcsHes2lZHRZjRm+MMu2Ze/6oJC249I1du+sxQegzVDelVZYVTMcKHl+JkloNfvTR2XWXRg0Cri2HR3ATV4ArbrvLokM3cVy17i9rsB6Jckz3ozIdvLIJNfMUZ6G+lEu0uoRB8eUl6y7FMW0IXOiHNLxyBFmFxul0ivbjad/uH5IsqnMNY4rGI9nR3fn3Gc8s+taevfsNMtY7hu+rM2x7bHclRHjxoCNTm7J8qS+nRXXCCyd42cmhxDM750JKJfcrw4R1aBt6RYpwinuHE3PsUx3fxXxVz/jg7XO/nHv7brBegOnnTqX5We3Y+Yg8troQXbrhMc99FGl7C6pRTTpTpTzLUIh4PdrakOUx5vmWoNmwqJcSEh2+rwhZaVbZ67aVnYb1kYZCo8LxQFy1cPGU645VIuyqaXPHF4bCAaqQKTPJQvhemchJS/Qrw+6rbgdkxZS+3Gwzn9gHR/JKKiAzgouLbWwPrCFojqBlKXpyG4nz4oBsdmUjAb5l2QF6u42r/WjSopclq+MAZ5UOkKMx1W2xW+sSXS53eeX98gC4wB5my1Js54SUYKdKiuiQKjRXoSAm96LeW1UWH/pdVve7WT49pDryJVNVOKntlsIkzBhRb0F82HFxVK/GrInMuWfvyjWiuGOIe6yHmaPPUnl/TE6dqRRD5QxFlbmlr0Z0nbSWWZluIl214DT0WdjJieHDrTvZlTAitS+1zX3hC3KMOT9Y7gVZRvDFEQKOFGDTxY3HvU5YvyUlIXNlKqGNKW5VZl7mStYUyvbX6pqGD6M+DYuJXL21jvqjlLWQjBbGXS8t9H5FUEttZMz2uDnn07FmLQs0m8pTlVM+l9UY4+zRjFKSLRTc9ZCGo3aOe4JJju2tdY8T9daJjNQrW/KJnO7oQByTLS4tgw5Mae6VXPj82HZ+VR8PfVg0pY9MROISncftcPOsoIDOudOxDRmSx5XhfloCy/LI7jge0hki1AOOx1q2c2y5UrGsIC4I20phURKapak2YqoJY1iMj7P7e8YFB3W9IJiT1C43URU+nooZaRK5PvWJcjQPwnwT9sqOgI9HxZg5O856YDM8dmJN12R1aSOau6Y8UVUF+qBTvQVNNecDihPxYBDysVdqyg6kaNYTlrI7vcvnoXZ0L+5HUH5MSbd3hA/qB+CoJ3qk05VSuDrLC6hDLLxB0gzfdman9ZolXvvBccmRh3vL1sqaiwLuWGe86/vHhZ3hIpZtt9aPMJnc1Kxm7TjxTSjJ0gBpGYHzi0TdizR7t71lD3j+5PtcdDfPh/teOI3eHjTk0CTGIqG9QcuCJiA8514e8X3zoJGDvePr0EQetttE9haR8jnisVOh88PgBA58RSaBMUbd6M2WRIl6jzg8c3S2ThwiHUn3ItfGYUlN0ONAXLDddIuGKF5ItiqksYIpziYBdMJhJbg5JfSUaqwcz9zrK+0tVOBT0bDE0HLjC9suI1kw0s7f015lCHbW8BEsW2yHi1ukSXXzUVHuVmQKGq3tW7JPjZYREbdmNEbcn+CTc0JjmTIot+SmEdpGSL+ScmEcOZlWZ5iYRzTv05GGAfNCJ/wR3NvL6OiE3RW8d48QGgevAfQZI0T6pASOvCJoq5dOYUJHsTkzMnZ7OPltte+VntQ0ixiwpkcianiH/MF4hlrr6mVmLUMjzKZnlVsKXbT4wk2XokH98ZLOgcf3jnMZSS/HeunkngXjLB+pqcPKo3ZzI6tfacmx0NmhHkcHDwdol9K6ojGJKbfjccvpXec38v0w6giVEPtHqI9o0u2MKbu1sXAHwaAkk7ieaR/LT9ulc9gdIY/HtENwwGhi0b5rSAGt1gQAPdLQw00u7uwazZx0NmI/wa/xfhAo8kTiYaHm+HU/+ceH15j8djfOpDGNw21gyG7ULXfKr2kGyHKU8inIoRVXt11Zw/zxMfgYY4h+hc2Uznm7znssxzS8Z1mWtLuG1GbnnoloNYDuAmPUIKJK2kf0PdUoC8qbEYkgOO8U4xhbvqNb4cPh2d4+lhGgOXekB7TNnG0mz44oKsC8yEUVlOyT5BoyBjdPJNTZ0JX0qYvhFBVhcasllHmtcYWfa767tVdKLYJRu5e6vhp3bA5NjQQp6ECm47Dn/HztajdDGcBZivGEH84DniZDI2aKcDZWWjAIkyu8vcygRryH95lT0isPqJtKQFalPm6wCUflztIE0KppOtkrVZxRgyP2oI1UNetofhTNFrM7lwUyX/qHmWHdEsd1sYZafTMyQlyzAJnry9VvkbvuCjlqTW47zx6AlIshhfvQAP4uhThO4LBAlm3NtAk6C5cN/9oRaBgE8jGkw+zu4Lm/hs3iFWMr7vtUs2gXY5kopDnxYuFhe6SYeL7pSnqi2PgE6SEt73rAk/WW9OjMnRL7qhogUciMbvOHVZ8YPj1V4AU6Ko5domhdUGnebjIRD7YA2UYfBsCzcocwHUJpqVgCZFQw1/KvpDQ5eXrYl9I25SiuNE2k0FKYLthMbPPuIUPFoUYJXvJnqDp59GKTFgzhoAw9ikjvuyvCBRTOe7AOhfrOa7jlsbs0vS7c7RRT8HHnUIofl6Sck7uUr8bUnvPDtuWl8xVC0it4icdVKDH3N0rZIS59uUwFhSPsIyGVsOL3lLHQBurhXlngsK9AIwdfXel2tMIjgrDM0B0lX7uiMcKYC6Jj5yzZ+YwjcG5gkIM74VZRBgustI19W6hGAIy6XuPAdriDcBnbh99F2Zpv9Xo5V3Qi6eqoo12clGwZPVyIVTvejdjioN3i2xmnw+0u3CvHUdQyNDlAR+igH8fcC3WV6fLW4Dr02AUjUyNeR15E74Fccz8R4hQe6v2lwQAbojHAlYy5ORVQhk6jmEmKrrorTwbnFiJRk6vE9lafqC6eSmbHTnBtMtsLccYvFuPYLEoPIhYQW+pyU1bubhiBQfh7wliotdfLkaTvS3vVx911tcJK64na2T7I5aIlYgdTagcMsAM5RcArGefmDXhbygJ9nyh+5A08ZnWUxPmwpAd8G+f30TAVWltX+0Bg2pG9mnIgsuI+Qf2lqSGPce73KJiV2RqwvhhrSj+XfnUk7aOW0YdHJVwlq4YJd2G7i5ES276nBvoi1gk02scMDntr1hvfFNUSIi70zh76/QS4/BzBlLXEyRZGffseUkbxKNOjI9MWV50PFC4McgWYxAh35+0ULxrVrjROSCdtbIRt6l6OgTWxuO/7JlHpQRvVXuGMzZnyyRIZD7vV87ZQqxi7GKEmpD2tW3kPhZUV4HS/KgJ5L0sks/BkPg64pNqmthO5UNzrWRm7HtEdFWmeacUe+yj3F8RzUrqHFHPL5RxJFaa2xauHOePEsTXFdHict8Jh4O7a+QZSTzaddE4PaYJq1W0/pqUnX0NRfkywcD7I2D4DHNr38127pI61rGNNLzUGep7cjLXg08O+P9CCVjQYVlgy7cb7e6N3HIvRYYqtNHXAHi4m3bCrk5PZNO+3SMXy3ajsmKAUqUepb3O9dzqUnBVcQk/47Gk4ZOQMLav11sanAIkF2nP48XTdTct1xgy6qPrLKYAMt4RGeESGiRLcuRcWhyzpYBTow6hR5vYhXfmW0CPziGYIFcBHJmk4laFX7DB7gOxf0pMP5ccoCvhxRFAErkIcPbCNSNYw2Z6CFD7Pth7uJaed7qLfwAEWejopQPZ+HYPOk6PzcM8bQud56JzJPh/X56soRqeDEcW2q4P3EPxUDvzW9CSSTOlzJBGOBl5FJ8Dl/EiI9UTtw+ODCGSdbgJu3OEhDw3xeYaPI2RbYrDFwmML3fOF6pg0Kh/pti4YFM/XTO23W4uSApYf1L50FIgWt4lMqdPFXjizlxTL2fZSSWMXWIfDo7feD1rCMC8fX543Ve/3TX97+fD9Wu75X///z24g3i4Lvl0Xv973RF74+VXX5//Gjt8+vnRBBqx4u07pyzH5dhHxl8uUX55yfvkh55dvlyn92g9R9fX1+noZvl26DV7y/OWpFx99vSB5XmQ+b55+/CbAX24rXy+i/nq9+dz19osArza+X08+o/UJ/oS8/PEf5JnRHosmAAA= -->
