---
name: "rar-aibast-library-production-line-optimization"
description: "Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/production_line_optimization", "rar_sha256": "d3071847fb9018b8afd3539759e65348c3b69dd3fe4b8859eb90df980507de9d", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["production", "oee", "bottleneck", "throughput", "manufacturing"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@aibast-library/production_line_optimization`. The original RAPP
agent is preserved byte-for-byte in `production_line_optimization_agent.py` and in the RCI capsule.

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

Product Line Optimization Agent — Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/production_line_optimization_stack/production_line_optimization_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `production_line_optimization_agent.py` and embedded as the fenced Python below (sha256 d3071847fb9018b8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `production_line_optimization_agent.py` first:

```bash
python3 production_line_optimization_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 production_line_optimization_agent.py   # or on stdin
python3 production_line_optimization_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/production_line_optimization_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/production_line_optimization_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/production_line_optimization/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Product Line Optimization Agent — Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/production_line_optimization_stack/production_line_optimization_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/production_line_optimization',
    "version": '3.2.0',
    "display_name": 'Product Line Optimization Agent',
    "description": 'Provide intelligent production capacity analysis and optimization planning to boost throughput and efficiency while maintaining quality.',
    "author": 'AIBAST',
    "tags": ['production', 'oee', 'bottleneck', 'throughput', 'manufacturing'],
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
        "upstream_slug": 'production-line-optimization',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/production_line_optimization_stack/production_line_optimization_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '70e75e91af89c462',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/manufacturing_stacks/production_line_optimization_stack/production_line_optimization_agent.py'},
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


class ProductionLineOptimization(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProductionLineOptimization'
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
    print(ProductionLineOptimization().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/816abObSLbtX9E790NVXVxmFuCOjriAkBAISSAGoXKHixnEKEZBvfrvL5HkY1e/qr59I96HJ/scC9i5c+21p0zSv705XRuX9dunN3bLsSf97cObHzRenVRtUhbg9rEu+8QPFknRBlmWREHRLqq69DtvFlh4TuV4STsunMLJxiZpwBd/UYLReTI5D5Eqc4oiKaJFWy7csmzaRRvXZRfFVdc+pIMwTLwkKLxxMcRJFixyB8wGfuZBt87JgP6PAFhwd/IqC5q3T7/848NbAr6/ffrtzcucpnkCfYHaJUVw+A4BGAogRECmGoGx83UV1GFZ5+CWH4SL19WPTZCFHxb/+Z/p4NRR89Onz8Xi9fn8Nv/RugJgD4AhTtMG/sN4N3nAW7DZ4IzNog7ari4AC4umrQH+j8+R3zSV1eLv87Mfn5N8jIL2x89vJYDwwPr57adFWYP56m7+/nHWUv3408esHIL6x5++6Wk69xp47awMoP745XX9UgsEv4km4eLL6Sjwr7nqwEuqACj/zr7584T+Uvei5MtT+Mey+rD4c82zPX8HeJ9R4wK9f64WcABGvn28lknx42sOEFpB4RRe8ONPf6XWiwMvzZKm/bf0/vJUHAeOD9h6UfLTh4f7/rGAXra96/zraeeY/Z9YAsS/TvdO1F/pfnj2n1RnIGSbd1/+qbo/GwD9ffHLX9r2rwZ8WISf31ZBlvQg7tws+LT47REiv/zgf7v5wz9+B6r/WzWnsqu9h4YvuVMkYdC0X7788kPzuP3DP375oatAFAdO/qWrsz/T+We8Pub5A4MvqR//OBbMbxRpUQ7F4j2HFr+V1f+qf/+4MEHp8L/dbz4tvs/E+QMtZiO+Tvqk4LtsbADW73j86e13UHcKYM2z0Mxl5z/+Y6EkXl02ZdguTl4JahpwMCg+wQxej0FFBH/nqlEHgNcmAcS+5ED8zx6eEZfh4tf/chIX1JWfs8StnXqEv1XZLzMbX74vqr9+XOhAZVknUQIK70Jjj8fPhfOozmC6qg6aoO5BiXLHNvgZZPLP8xdQxBe//iu1Xx4aPlbjr4/CnDzLncZv51LXdFnwcTbKioPiZYLnFIvgHngdUJ6VHkASggLefADGNmXWg1I5E9CkSZYt/AQUk7asx4duQNKnWdmvv/4KrI4/F8/ajC+ezaeBgcA7nMXPPwOTQtB+4vZzEXhxufjht99/WPzvxb8a9VA+z3EEHeLlAoBQOh32C5BSXQ7EgHeAP0G9eLjgt99fxAI1RVAvgMOSMAmegwFbaeB/Zfkksj9j5HLhBoBdwGxelXU7N6yk/bjYhot3vGDS+dHcEuK5+flBFRT+o9u1sQPMeWeyKNtFA/zQhOOHRdcEj1l/BcHwgJiD3HbaXxcKfwQNqMzmdlq/GhIYXBYJoP89Bp73gZL6h2bBfVXxcbGfg3BRObVTxbXzmiN0nn4BjefrcKDcWRTB8LmY+2wwU/WIkCc9QAgw471c+vPs84VX5iD9/ebr3A8ZZ26T+qNd1p+L5hXtTj27wgPVH0wadYk/94C/vUKqicsu8x/8AaSzppcX/JdXHjH46vaLudcvvm/2C/ZhwecOQ1Bi8f/L6mWGzG42mrBhdWG1EPa6Zj+p9EoADaB6rsNmLCCenmnzbXnxtYR8raSfi1eR+NtT8uGAl8yzOnU14EtjtYd+AAZQOet9BOccbHU9h7Xzufhasj8Afz/qE7AZZDKI9NnirxPOT78ijUG6ztff2vfDmbU/0wECcFF1bgaCIwwC33W8dCZsTrCXS0CkBnOyAbK8+A9WLYB2EBBA/wKASEDKgLL+oG5fAjMBnWFd5t/Ek3m59fQmQBsHdfBxYYEcmeOkAYkJ1kyzDGDhh4eqRR4AjgHEd4ab2KmeYMo6/QrQeYVu9r0DXs++BfUDyoweKHV8pwVUDnOc+cH96dh3mC9XAaxzZDyd9Edvv0xdfN9a/va5eEB8r+kgu7O5K3/HzQJkVf6M2bk4NaDA5MErfkAgPBrwx2cPfTbpdyyfFs/l/jNbGpBGz/s/5l972aPtGX/0zKdF3LZV8wmGo6SNO/cjyHn4fQT86l8PxM17G3Oz0oVny+HnA/i//lwOBGI3F6JuXjZ/aVoQOc2/7IFPGfjf6md/MOZJ/lcK/vDolQGfFuhH7CMyP9olXjCH+OvzaaFs9ZlSLfgWC0BhmYMJZxeNoOW+d6OvIgBHVAfRLPyE1MxNbQB99FGOgbc+F+/x8komUO2LaG6lTfldkj/aMnDY07nvXQM8Klowtz+v3aJg3i1lM/AmePtUdFn24a1w8uC/2yXNbQGEM+Bg3lgBYsE6qE2Cx9X7mmi++OMW8ZFzoFj45ac59T48auaHxftS9MPi6+bgsYsrOrDv+mVeBs9TAlHwz7vs+/7TDd7AJq8dqxn1cy81r75eq+K/BuFUVTb+X/WzLeep/0kbUFcHtw70MH8G9M3CbxOXz9l+fwBtn1vG396+pvyLpdciDoiDQP65mbsYjH5EwITg+ulv8Ox/srx7DQXlCSwx5k0qjlAoTVChyyAo7dJO6OMkzlAkEyxJnKA93F0yvo+HAeHSNLgL5PyQoRESofyA8YG+Z8B8mbt0MsOhHAehwhAnPJKhHXIZ4HSIOPQyxOjApSlvuQyXDuOh34amoLi9bHzaNBP4vtKcuXiZ+tubuySApEg0W/b54WHIdNzz8XqvROia0XcOp6PcXEVU567XGIVNvbQklvHNdbpUN+9nvmy46CSQgnplc2U9bi5YRyfHkYf3O7rQj4RkRdXOqNdu252oi2DLTlHBfVVRbQFtC+LOwHAcM3f/TJKyPcruzarEKm+RXG6FpBgOlHodSlSZzHt603TKtS9n8u7z+LJMhVOdVaQnNjR6KmKbUG0YCiRom1AGcdkYsZdlpc7CaG1PVaLzl9NuO6ybStEuUeDs0LtZYm7Cx0pFnRBMu5z4HE1BWVeZaVCLexCf+nUk0Ze6l1pe59TcoIRdiUHdBWNMqyAJ2SVN5zK1jHmnAxjFhIq1LOw4Qta0iajgsu/3xwLHl+HOMW1LxrbNMl3nWV5ui2AExBAFo1knPXFlrMdhiV6pG9w6DwQ2eO7FdTM5W11q9jrB2wHhq72wvh5xc8njRAGv5VZzR7HUkj1TkOWEHWhjLCvWNuiVdyiGHoPIra1ZU+YhgcZUSy46jNKR3E4OdagxYEE3ToYgnG8yZ2lm5F2KXLtbZmpKdieQZ/lysd3W3MOrMJWmoRij6bq7H+F9lFnZJAxnwWJwTL+PdEWnE1RDq77dkap3LXO0vAvk7RqGqYuub7nCCpujs1OPI3cceK0zRrHQPXNQ+mzPhP19e1/jYaoa/N3Mq3BTDA3MszsYTs5uQ3Kkl/AIiwpQLTHF7WJDdagudcHfrDfGrcxHnGf2doILJVNIGap3cH4ccWi9404YYqhLDSvZSZD8U3iEZOFK7eDVpmQUbwWFMEn0HUNljMOzkdDfda+liWyKqn6OSWh3XeW9XZJ1fjrJIhVY3NIe6f02Vw/JMR0OeRMNV+Psrk/Scbhq5tJ2S6cyuMDQtpZbXEAy0NaNOsvZdryqVKTbdSyeditiBTnMGrlIFRsGe4rMUCbow2KE95i7o09uzTA+bMCsrXGZwQ7L+GQR7YnboyWL0INYtdkWyTFut+HJyVXLC3UFUXDxffHmxZst32aqUa5r7kr7nLBOBis9GZ0gmrFxSoZzEHGUVe6laAcnvcfuO+QsGLZw9VFrZET31NDtcjtAA+H2F+2WC4ZpZZxxz73disZl8yYkTWXfz/ZZ35EsJktokGbCYdxraYUVLrYdefIgccBtWZmYMLXmXerQHCFb0dA0wJzBj6qoyhh+heFNymJQZSfr06a5G2WOXaiNfWyu6+jERxZ6rSenwUuHRE9q7WY5arCs3USJ3rZiFZ/RpmGpWhWqlRUnotTrWCxXdljzh3pvTn25OcTssc4cEsdVe01bfhw5cRjcBlA4tYgcfanbSuGGULZbovO5U7QlUGfnuo6+SsjhqERVeuUdYR/SlyW+FTkdg/SUoNsxT92wg85JUSY7HfMrRTmkx7NJI/7hQqz2A3EbQ0WU/MvyRlfuxUxv96LtKmYKOoXt8K0vpFOMn4wT4JA6HalIMRhFcTDG2rVnLk9gz0rCkrwTgj6tcsq7paWWMxjd9XVFkHh2blKBjTcGVQtWd7CvphokpbHKMEvFOL5qeTdPBtS46FyL9rRW79JLQG8So3MkLkZK3DCopF97fWoX8pI5pZmWVMp+vcy4tBdPgrvmaiIX+pM1jjc5Q/r7qb2T1W7ZlyM+aFOuJve9dYFtOjhcjlTYILiQ0+IZVcz4RnYeie2PyPmyw2+BMyDjUR7qjQqDlEb3m3S/NHTI4kB1bpgkWZ0mWb4FOc5f6VDLUT7C87LSpOTMWPl5M6yRsbuZxymskZt6hBFvJyUE7+qm7Tn8WdRa86TfrMy4bE1WCzJGDNG+WoWZWqKTKecUkmeahV5MAaRzlGMVFEKX4QS2dmO3LVsVH3Am5g6ZFGosvM/vsC5vIPdMKigrZZxNMquzrx+0AZYkbdUMS1vvt+wtojAnK9UorQsJ4cq90Gpb79bo0rkyqoSoO8LY9EbEuaLISire7Zzgph6U6Q6bpDZi9TgRZCCfS2SDWT5y3JU8xXPHVXkXCQNfyYTTOO7apAdEP6OtdfHkTG/KfWK1gy84sT/ZatBi0lE3ISdVmU72rHa6957aHE9lkuzPjUyupiHOnbrVal6zx2blsFoquKYj8TeRE6+YVGcgNEtzTaZWnILCeV3dDqwyRm5Ceed6j4KijAuea93d1DrnlYOsZMFUidTtMwy/KRHYGUekTq85RdJCxVsmK+l+9dtJb+7xvaXbfQF+wtGn6RUTwtClLzOKgQhQzqU+s9vtKRpIqQivPN0yNzWwEqzdZXBFHHsZl2M2yht3zTfUUVOXth8E/EHb0efeZIW2HHUjaxNYxsx7KcjbrnPkc3ZR18xlIw0es1+XvRTXNCWnii6rV/nCC9voQGYZRcBS7Uxsp4HccdwLQrt1FV6oTE43Tq9rea0r0xAd+lXuJgelPukGGhBdunPFah3xOMh7vZJ8H/bWe6LeaOXSRvN1fNYL+ewezV2qEb12uWjlaY0hPs2cMSLRV5Y7dd0pq3CxC7hpPYkNbt6chrR6tUN56sgnClQhvuKQFC0ohZfIcNQjoFAfSd+8ufd8KbG5dzrVh9zlQ8Up3bWXjObSIUzeXt6zprzsVGnSN91NvyQTU44CdzU4U62hw5mx7/TtVt2u+HFozDTiOw/n9BRBbfTa1bXCtMXEJOlp6mhvH+kkvV0H6v0+rgWZcyE0aM80s1Psq8oxNbuKC+3qNqsgN+TupKwQTku4KjjjJNlbe5cIqYT0B2d5JjaeSboECvGQLPs2r1p3FhQ9dLuVl1m7R9YQaDmWqpvdMeQyubraFSuKectVPlHuJG49ndbF5tbtuKuY4HIlctw4SgHrGg7MVnfGNAzerA7mjr9BbFWh9TlYEgK7jyLfZqz4Mgi1xh0Qe4UXa2Opb+92ynga3aiUhdgZNXDtKnVjX1JcsBbkVc5wpEPmIGbGywW5E5ONRq2V2zbJMqNAvalajtqGECRbh9srJG2XqS53ED86XtdEuei4irC/h62mneMIPt8kMy3cg6cIhx7jyFLo0gq1E7TSdup9m6BlWiGSWdRHfuJFDyM3UDYymnfZ+LKxQbCB87Ya0/X48mRf9Ti4qjcpUeNgOLS8x8aUKa2hGpTNVdCycijWwilD3HJXB7uloaVrPdvbOGwETSMgeMGdLFk6Oq5uELam+nq/t3BsC8rjqgpwfydts3xbICut8GVnu7NOLGf4a/u0HqwggEoDbFJU0LtlITuUiCpf6PWWC3H5YCwtRFZ4XsvU8xgXOqos7WCzEoYLmUzD3k8xyZkOCV/5NxD3+BBh9b1wLxvVXtEjq4X3UFjydKZpnnREZKaBaD9ickLDHTpIbhd3r9gV06ah1O/Wg78nwQ4bsviwEGPpVvtsBUPFsE44nrKSG12vFZ/RxXafu14jn67Hq5bmGxAu60rPebMIssmsXRxZ4+x1Tyf3nUG2NAT24Wv7St11ES8Mu9uUnEOJOtW1wZ7xOwWDlrt7yOQXbFNfgzvjEPB1VA7ielXqNRr2I2i4BIHZMEwikKLJrKdSnoMdcH+/FBWjJS+dhsveFBSpo1QtgepGvGLNtYYMRK451HV5UPkqaFP90O9ZdTTAsjU+7iLlSrFaR1zAujO+QZi6h+36UuAri5NXHHOMIoLf6c7Sliqibsk7imRu7vMkJMDVtCtNlybq+gYWPI5ioQ5GbEeHBHkc49xEucl4U304UNKpkra8bMLEbm/pKQPdIgZbn4xm4h1LqY/KalAM7bA81jwzehykK6E+1Tq6rw8FB5GdxAlX2GlRvLe3mqx66ihiBUJOZi8r6uZk9/Zedo9YSLY50VDWQcfy837Q1eNWqEIfhkIURXECTcwM8VRoS1M61aZyZ0zzG7PhlnJmsNWRg+Uz5nmy7xDRkjg6INTeqI2wLzFRRvq02kEOjF4ZdBMJ8QaLp5USc2umW8UMvEzdqaH63MiJyunQwVG0MwKKcXltYAel4V2CyTF2Phi8RDO16wUH6kCJYIM37Q6KPqxhFzvv4e2Z6NzWgQQxtAW9k/Ru9JKtidvX22gm+rWpWFVZ8RvSKSh1f9ecQE9vSRY21BrxVizObhSRc5YR2M4lgdWvMDYNM7TaFYBH5SwcJOmEhkiaRdwRXaZw1mBef440zj7CEZJKd169YdOtYxS72YUIb0+tQNRrE1Eani+i5e6YaTaMX1jTz4vzOBK0HkKBoTNiBhuYvIxIt3EbjcNTdz+hbHk/MFK429+imqW31+GmbyOZnt/QF37TXjvx5lvoiJIp7sSedV9drwyFcPV1te6Q4miJiHis8WEpoB60hNxJ6XysnjBrv7+reg62Lbjnr2o0XrsTglqkYqCT0srott2ry/vILoMkZ2F9SaorRR7kJK1Oy/Kc1XeEZe/WcciQMSPQens5bBkhuYpVXQ0ayhjkvjSpkhXVHeiXzXlzXV7QmuxzxtUxInBW9PJWi764inEUOu6svjPgcwm7nh5DpoUPnDrg1TWF+OWJ2rQVjHWD5vdwA9OHsl8qPRXXVK+KxypPIeFG37F9yq6K/FKyXUedxLDaE8nNpp1ypM5WpMYyGRaq5SXIMRrjQxV3YiacnOjYHTJUxC5FKNHZeW0kZiXfZJfnpJUvLY/Q3ooG9gahHrWclmjZX++oej4Mm1VyPlOnPrLup2PgLatESO59eEo2hyMqVMx+IqPhtukKOU2njrdoLcycakL89Op7J4k5+IbL4UbowB4jrSSmbRT33o07fqgxiu8Olwz2Tf/OEBcxgKJi4NvAOxHBydYRV9VtKqKWpaR4RHu9+htN7C579XSFOAijWHi9wShLgyyTW3r7C9Yp/XiltYA1xa7Wrfh4Uq9xbVr9ru3tsd91lwtoC2hSHyoUrtRlhavskt6tZCMk6DjLC2PdjsKQq0N35fpALBUUXV4Ns4ims8aMVhXIXcdlpnyxnZK87PXKgWv/hltwZElEHaiuQiA+fGRFswq8Uoa7EBMl8QDIcT26Rk50d4sPYVKcMpHucsFM3du+PxCZiTajCpUplO3W66y6KVYgrvfVFbOgZs04WZB6BVRndhgEsrIjekbK0bA48pc9QILyUBJPW95pVlY0nUilPY1IiMOwA5NOh0NpbeGq60detV8erPiwb1syOInI9uZf3HRTV2Qo8mR7hjoXRaqIDnDmvGVkle5HA0wb5Yde5xJ98vOtZmfFRozXTaLufX0/bs9OsYIQnTEsU1PvsMylbUBKpIzKetDXkhOm1b2AVMm1Wa0q9YOtdLelUWFSxwv09sYoHrM9Caq1JieBS60jZPBBvA2dQklr4gi7LCfseX+w22tj4d55tW0TfH2IoR021laBYlq3DzoRP/FxMZZLLPUURivWd1K8bceebrYU6PjrGib6/HKbqkPbny82TEx3Hs03htFXYVxSIq3BPpO49bIdVt3IxQHNa/2xNAY80O49FUwZ0iXHWrV8tIDEwaQZ2huMsziJomjV57ODO8MUrI72eVJrZoA6CmyIrkW2gTfqoV4jDBmBnTWMNzf2PqEol9NcyQiHUDpe7yU5nJdOKTN6x7k3oRQEk4dprPClNjokh6RyS5mX9r1OeRs9p0oMx8+ymhCeRChZQXcRbsuIaVdLHYFlEINbvwAWi8Ftd72d9vgwYJhFkP29C3YbTu5PBl7cc3zVtGKlkYdbSm8PWXqdAmINQXF2TI04a2hZXnd2XV6Q3WVV0ub9DB8Q+NhfCT44DuVmOohYuIaXie5USHfWDgTGxNcYIrILIawN0XCocQQLkDscFQS6o5P1ymZZ9u9/f/vwNp83vE4N/q0zlvlN8f+zF9bPd8tfDxgf5wWB4396zPXp34Pzjw9vtZcAMM938U3WRV9fX//hTfzP39T9PKv7+Z/exDfj8/R9Pv68t1/PU1onmv8j2nfUANEyCMBvt2xbQF3gpfOZw/tpMbj4wxnXDPB13gRw4fOB09vv/wd6G6XOkScAAA== -->
