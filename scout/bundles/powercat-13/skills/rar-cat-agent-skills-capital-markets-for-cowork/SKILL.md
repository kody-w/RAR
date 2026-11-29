---
name: "rar-cat-agent-skills-capital-markets-for-cowork"
description: "Analyst work for banking, research and private equity."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/capital_markets_for_cowork", "rar_sha256": "74cfd0ce1966b7b384102942ed587e375a3aa25e119acabf3133092fab0f0b77", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.7", "author": "Microsoft", "tags": ["financial_services", "capital_markets", "investment_research", "due_diligence"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/capital_markets_for_cowork`. The original RAPP
agent is preserved byte-for-byte in `capital_markets_for_cowork_agent.py` and in the RCI capsule.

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

Capital Markets — Analyst work for banking, research and private equity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#capital-markets-for-cowork
  Upstream author: Microsoft
  Upstream version: 1.0.7
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `capital_markets_for_cowork_agent.py` and embedded as the fenced Python below (sha256 74cfd0ce1966b7b3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `capital_markets_for_cowork_agent.py` first:

```bash
python3 capital_markets_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 capital_markets_for_cowork_agent.py   # or on stdin
python3 capital_markets_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/capital_markets_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/capital_markets_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/capital_markets_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Capital Markets — Analyst work for banking, research and private equity.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#capital-markets-for-cowork
  Upstream author: Microsoft
  Upstream version: 1.0.7
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/capital_markets_for_cowork',
    "version": '3.0.7',
    "display_name": 'Capital Markets',
    "description": 'Analyst work for banking, research and private equity.',
    "author": 'Microsoft',
    "tags": ['financial_services', 'capital_markets', 'investment_research', 'due_diligence'],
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
        "upstream_slug": 'capital-markets-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#capital-markets-for-cowork',
        "upstream_version": '1.0.7',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'eba48b3bfbefeb78',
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 1.0, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['word:research'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class CapitalMarketsForCowork(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CapitalMarketsForCowork'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(CapitalMarketsForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/61aebOb1pL/Kpr7/ogzss2OJL9K1SAhECABAgFCccph3/ddmXz3OejK18685M2bqZFdtoA+fXr9dTdHv71YXRsW9cunl1Pk1EVT+O3L+xfXa5w6KtuoyMETKrfSqWkXQ1EnC7+oF7aVJ1EevF/UXuNZtRMurNxdlHXUW6238KouaqePgI03WlmZes3Lp59/ef8Sge8vn357cVKrAbdedlYZtVZ6surEaxumqHfFvANYl1p5AAjKCYiWg+vSq8G2Gbjlev7iefWu8VL//eLf/z0ZrDpofvz0OV88P59f5j9Kly/a0Fu0hdW0nrtwrNKyo3SWbUGlgzU1QP62q/NmYS2atgYafXxd+Y1TUS5+mp+9e93kY+C17z6/FEAEazbO55cfF8Aen1/qbv7+ceZSvvvxY1oMXv3ux298ms6OPaedmQGpP355Xj/ZAsJvpJG/+KLK+91zr9pzotIDzL/Tb/68iv5k9zTJl1fid0X5fvHnnGd9fgLyvjrYBnz/nC2wAVj58jEuovzdc4+66L3cyh3v3Y9/xdYJPSdJo6b9l/j+/Mo49CwXWOtpkh/fP9z3y2L51O2N519vW4KA+d9oAsi/bvdmqL/i/fDsf2OdRrnXvPnyT9n92YLlT4uf/1K3f7bg/cL//EJ7adSDuLNT79Pit0eI/PyD++3mD7/8Dlj/j2zUoqudB4cvmZVHvte0X778/EPzuP3DLz//0JUgij0r+9LV6Z/x/DO7Pvb5gwWfVO/+uBbsr+VJXgz54i2HFr8V5b/Vv39c6FYaud/uN58W32fi/FkuZiW+bvpqgu+ysQGyfmfHH19+B6CTA2065/EY4Mff/rZ4w7mF6hRduwAObqPMm4W/hFGzAH9n1Kg9YNcmAoZ90oH4nz08S1z4i1//w7HaD1bg5e2HJonStIGcVzwDZn0A2heQkV+cB6T9+nFxASyLOgoigKULhZLlz/lj8bxdOcNo3QOIsqfW+wDWfZi/LKJ88etfM/3yWP+xnH59oG/0CnbKjpuBrulS7+OskhF6+VMBx8oX3ug5HWCdFg6Qw48AOD9QvEh7AJSz+g9lFm4EoKQt6unBG5jo08zs119/ta0m/Jy/IjO2eK0SDQQI3sRZfPgAFPLTKAjbz7nnhMXih99+/2Hxn4t/turBfN5DBsXh6QAgIa9K4gIkVJcBMuAb4E2AFg8H/Pb706yATe7VC+CuyI+818UgIBPP/Wpj9UB9QAlyYXvAfMCuWVnULYD7RdR+XHD+4k1esOn8aC4IYQEqnuuVXu56uTMBrhZQ582SedEuGhB1jT+9X3SN99j1V7u2HiJmILOt9tfFaSeD8lOk4J9ZzAcRWFzkETD/WwS83gdM6h+axfYri48LcQ7BRWnVVhnW1nMP33r1Cyg7X5cD5tYi94bP+VxivdlUj3x4NQ8gApZxni79MPt84RQZSH63+br3g8aai+TlUSzrz3nzjHWrnl3hAOwHmwZd5M4V4O/PkGrCokvdh/2ApDOnpxfcp1ceMfgs9ItnpV987lAYwRf/t7ZiZkixrLJnqcueXuzFi2K+KuoUeTsb5LWjAbQPpo+g/lb6v6b3V5T7nKcR8Fo9/f2V8mGeJ80rcnQ10EahlAd/4Bug6Mz3ETpzKNT1HHTW5/wrnL4H3nhgB7AeyDMQh7P7v244P/0qaQiSab7+Vlofpq7dWXEQHouys1PgOt/zXNtyEiBVPYf/04Agjrw5FYYwArb6XqsF4A7cBfgvgBARsDmA3IfpxAKoCSLfr4vsG3k0t0JACrdzgLShV3sfFwaI4NmLDUgb0M/MNMAKPzxYLTIP2BiI+GbhJrTKV2Fmbz4FtIAewMd373sHPJ99C7mHKLP0gKnlWi0w5TCDn+uNr459E/PpKiBrNifJY9Efvf1UdfE97P/9c/4Q8Q1vQe6lc8X8zjYLEPNZ84i3GToakP6Z94wfEAiP4vjxtb69FtA3WT4tdtRlQb3izKMQLN5lX0vMoxppf3TKp0XYtmXzCYLeyD4GURt29seogP6hqvztWQE+PCvAozy8VoA/MH+1w6dv5e0PT5/x+GmBfIQ/ruZHx8jx5oB7fj4tuvwtd9999/3proc7PPc9wJkZlEC0zKHZhJ77KPuK982fQJIiAwA0m3kCJe0N77+SANAPai+YiV/xv5nLxgAq1YM3sPjn/M3nz4QAeJoHc7Fqiu8S9VH4gAdfHfSGy+BR3oK93bk3Crx5FElndRvv5VPepen7l9zKvH86gsyoC+IRmG0eWUBqgCajjbzH1RyjX163fFz+YViSHl+sdE4gkEeP+PH6yH0YG+AuwIo54GeZ2qmchXgdPeZm5a2T+Ue2j2wEMOIWn+akfL+Yu873i7cG8v3ia0v/GLzyDkxLP8/N66wLIAX/vdG+DXi29/LLn4jx7GX/UYg5GasOQNwMbXPVyRsw5wCftK+On+vm1+d/oiBgXc8oDgB1Fu6btt+EKF53/v0hdPs69P328hUYnq54tmGAHGTgh2auRBCIa7AhuH6NKPDsf9OgPZcCEANtAli7wh3fhR0P2ZCkvbKxNY7A6AZHPZdYrzxsRViYBUg9BNlYjmX7GIJh8Ab1LRv2YXu1Avxe4+PLXGmjWZyV5a48BLct37E8C8M3mO0SiGVvNoB+s8LBbjbm2utvS0EtdJ86vuo0G/CtV5xt8VT1txebxAHlAW846vWzg5a6RWLHuA2vyzvpUt1lnZSKoKuor8JXy5aOnY3QIo9vKrusslhT92oThheeks5IVXUShnJyxvqluCaoXaYW+f12YW2VNIn8eJOpwWEJX3JWAU/yEHRfXaFAISY3v5ECN6CtrnNLwTXueyEhtYHdlMo6qFPFvCeWLtiic7uWqLPLTy6PZ5yGEWQb9Ybh1Bcq8otBgfrsErqRjhhWua/ty9bNskaHFVG57Y78bXeJzGhMukpGwjRB7EjZZSZRkobQpoqQacfsdnaHQ+CHp+keMwEOm3W/7WiaDS+nW8Stpf5I3vwxy4lNneNiQsY222Z42x2PsLO17H0X5QOa+8fANSwBdfzeh+5bV0ASrRqZdJfEcDVRPAgkUcD20JpXeVSYTqHrr/OBplz31vJtE5AdbvD+kTuRmdHZREirqmodYeQAC3emXp+nKTU02QjxA35GbifruImPOwkewkB0xpYoiLpTWVY3Kwz1xsEkx+Q08cciulVuTozyyruXJblv+H4khhSEKEJnJ0VxbUFhLT5mhFY6nsQ2W+b1Fsf5NT9Zt6XkwAZjCxcOljy7O0LqKYfGg1pLt745tlqvIvuOtxh0F8ZrnlwftYKmxvM2zGEtYiGcXitx3fJLBIeZors2JN5gZlNFdg5zMNfgd6ff5UMC7agjtIpTWyObNaqzDUcQa5ReyVolro0uSy+Ux8CsVg3ZdE+MNBmZnVDrpbXRCEkhltwRPeLVNqf3bOqolB3RUi0fcnqbkAMU6pV8EUDUjZC8wbC+tA1/eaqtC3TPr9Da4Mn05Fbm+bY3kgi20dJ1Ry82Mp8R1RDtEndSpoMLcecgR8wxuXZr+n6pVzje3xFmcvtrvVZrCMKJfloF3Am+i9yODqVpKxFlzKpKLrRDnt7Z3QWjr6MS3gxcqL0Lq6JCErb4xkZPDe2w1CkaBdoPae24xQmeVo/b23iESWWPHGt2HySyo0Q9xQvUtmdoh+uUdgihIFlTykF3ehWF85NYCSzkEJhbMWrGOfomkzJO7LDQs9MTnu6alKuMUz1mJnVdJx2jDr3bbL2dbFpy5gfnhBwxXglQKu0j5GKwk4za5hUrUj2u7RXlxiUcILmmpzsau6qVqPr7lgip892sMtXet3Ejw9sdfCSHlaXoY2/UrN6J6v6aZIWKNlLtI65YbE5HnpdVhxUTV92lnIawTUl7aUnBWrZsObRHcnYZ4Lh9jpYe3HsNKlCxPTHdAKaErjEqpzcFNwd+2dlQR6ucUF48Npg6HkabGGlTtrvutviwdwvzqITHOIhXWnSCDhPBwbjpJNeYaqOOS+n8lja6OQxQ2aEsZOIaALjzCd6O8XjnaHHkaGmrhKfjKcFuSHC+r3UNVIZcHV38FPr+Bmel9fLCSYxjGMu7c7mZxbhWK5bHLfG+PMduIURJ5Q85K9Bmu2v0y2XqDxLiTow20abKUwaKmXl6KcPzeM8FNdb2iqcI1dQA0O34whfgq9rUrGGjVuytKsqjSsQXYvYAKTEgX4c1EqWaS8YVuxqF3TS4lNcjzG1kWOnUMqlmHUM7Cu0YsU7ecuc6HLcrxquc3nI1P+E41C4RpWNEXMqDI0nd/Wt26zIfPrM1QRwaJ7l0eqs1cT/ow+aC5FtpPDZbM7qexuDKV6oUe+mVE/DTNcVF/bIPLia8LPqLw9FWEG1LZANXJzMxZgNMYyVa2YiwJROy6rIoIyveYni2x12A8AcLablpV+o9OabUeRtNvFHylUzsIaLBut5SRNO0Diq74Ydr2rDK7rgTiu3V6whIbUg7KCGmMOECG5AN3xDVlsL22Ditz0mz16A9pmzZSG3EZDyllsbmMcCbA28cTzu3pZhCGPTzCpZ7dRwydRdQVc/pNRvdDOIonRKu2PHJHg0U2u4kVg17DqFJ8kQefXodqyvdkyEpTqH9hq3PsXPd4g5FtnFlIvRJw3iRlYNMzDKuyibkpKXEbWPioe4tYRfJIVSRr5ZwibY4ohH7PR9Y29BawmGN+lSRV4fkBh1H+uLCA97sK8NYxx50vZLwdYfpagRDUAVfPMZneEW7F3tqO168rIanuFzFu3twHD1rFE/n5GIZo76sGc1LXCZaVbIQC9dStYJt5LLTxQwaZYqXYqpOGqlFKLTX0ZHrMlQMT8s+snd+lKiGZYfoug4J75anzpnf92osCKfVnqHWJmhnIq4ZqfvJk250qN6YVrQ5ZjVsFL7qO1nWUktI03O9qjSjzpaIRN5MDl3bk6VbWuh0hxuvbboj7hTV+R7eCSzxymaDM/SJ0xHTinZ0dLmtynM+svE9iAFDVD8kYR8cGVVRQIVyb5lm9a1mb2773CDkhm82tZ/oFb+1qwt71BOLUacg6s6OJFmteUfNZeLT57TYUoUMXcq1oWH7gK8JjwdlfhIuYVDXeayKLD7wW/92QUGtQG/no4RMKz0BPcnWg/bOeYtkwvmU9W1UbdHA3LCcaF0riSmmlc+dI/Z4bvxjktUgZPdb1eyOzcbpjxi8wvg1FN6belTdW9TV9rUSj/sRDc89NV5MMECPZ9qxWO1m0g2DXe6crsR+UZSM1ac4ha+RQqiW5k5IdiXaKUWwVO4iIfOMww4sA8qfOqlyoSPnu0Cex31YEPlSM2gzN0WOU1RnHwwhR51Qodm32cpR76CurPdpN1jyZbOi9gzo4o5H5JRtHWglxBbbMibmOOdkN3XqajptexK9ERPdWrWwM/d3YUcbeyIn6fWtUoECacVLRTScN5TDud66VlNFI80dcWh1Jx0Pt+KIqlSC1Ol0M4zEqqRzFw83lNMC/cpdilXUbINVjo/11XHAEKix5t2UqLWGCoQkxDKzLM65Vua6ad8vOLodFPti4lKgk1GtiBbiUafwdmLK2D1u9V7gXcvOYmllUjuL3dd7FEuspQmdqoN3vicxMt6YDIfORXHJEQ0lIArwR5NWH2R+JduH1HGSQoMQOYwd0+YNYLigPDXu3fU4WTBJvl7tyNxc7U6bQg9PHlx2Mu1Frk8Spii11+MwTSyYgFWq3+OiyvXTtthFl5IfxHUjNiYQMK5W6yAU4njfbhQz2zTXHSNBfc1TB2rlCRqllgXJRWzMLvEjetmjq2C10QanO/mhoV52QswQZ39d70F7A/y/1MKEa9P9NUWYk8niG9R2+yM77hwh186SsbkP++mkbklsxFjpDMVsGYhHn0/bdS0UXBbQiiFo8ZENRkHQHB/2h/N5R3NWei+xOqgoyVS9qRft7nI3MbdBOd6ljydsUAkuEJemrhxPaFEXB1uNC64303KzPFtxJl019Q6PzO0AB/KG2Oq44/IUnXd7I9OU1egtr9XJJ6KC2wuieOQOZ/VwJml7N5qVeKcsqQxZAczfURWsQYe4ocnwSNJRf6JHMqZQA8xrwfUq5JNn6Q0TQk1FaIXshTiGjjbt6AgLcGlPiTrcwKcN1ZGghrROQeKItamDiCnoFRIpHYrqg1CLVWZIKLleHXTpntpt0xMjdltZVgVwb6wBsO3NJNSD8WgSXk+6wnlCjmOyQkbciYeTRIUFKKB2hbtxWxxlQsuFrsp36DFmcGQt2zyRnuyA3Wl3D8R+Mq33EHR16MFglOju8YaRkf7WxTc7bxqWmuSWqDjEULU6oBWhx2DkqAVMcY02Jlp4Ke6b0wEnd3pF2wI7HVZOeE9F4HVh1M+Fz0Fwc+g5FHZDYtrIIE8wmxZFwZ5AtqDhwaKvMMaEV66F/cm8F2ghk3uZZMSdDEvE+cqmwVl0xPq8C9aDT0UKd6/rDYQoZ3l1CknZaA9helvj0hXsp3m11vcaSSMt3upmIIt1O6G5p3GrMR3Vuw1Ht9Rfr1LuZqtosjrTKFQM262jy8oKwrou6qCsUTnZ3tCdLMEdedth22kpG2XZA/xahn7ktETuax581K4TsZK6zojBqOdFm5YNCSPeSKBG3peN3+EIReRn9IQrKcfVzeDIPcQcrmACXQ/wtD+haL9RgprS0tjAmAypCfRa4j7bGlKF3APikIkrN1JWPmbqV1K8XQdhzbvoppn8CFkeJ0Lrxx2CjnsiErIbcz/CMbzegKHnqFlnbSsbonnNh2vEdFECE0AdcyXcTEmWbp69DHeBnuTFHlnDYjC4jXDIN6Y6rm73HT9sSqNP8xH0+ALv+cxyCUHk4TDctia9Pt92m9illBMPiZWN35OhWyu3XDhrNC0UQ2K4B9V0YYnZGOtMZwy+K+/72IbgC8xXq1vio4M14HZ7PCkeVtjiHd0Ho7QR/DvRbg1l7R96yj+owhot7rvcq0V6LevWpk/aWO9h4TyEdExna5xyMZJxSUlq7ELy6TtDaqOzVCEsvR+d9LSp4iVqW1Ocu6QpbpYqkbd0oYlNtYLRuwyNlUEwYXU4aAO2hdFzDS8zXc4YhyJ46CIquut2IxZTUeBT4/LMroeaM05Ki9PRlS+qVFyxjuDcBWKIsBDAw0a+rg5jgOatQG5vsoUQTF73vVSSCnaJhjsO5WKtY4Jvq3l3MQeyk6GEvN1OudXIvmbtbMbtGNTssbaFNjkWXEDtTX0N8elqR7hSkxG0sDK1cStK2zIMybYPS9jFdhvtanAsrbsWMW6C20VeFuQGjEEEgzFRFwR7/nxWAACNh0zP+6RT6jHkdOtcKe3tUh7KsNfbsYL3nNB3pXHV/GkKl559p1gl5PpTJqOpc4lqVeapzdZgIFIPyhDashl8OOSXiTuJVylpxmG5ksCQ6BqIJXNUfA9VqJyE+CLfXLIUN0TadOvV4AZLA62E6eI1VgKlV2/UsTsWDSGKb2XJ0W9LYXtO4oNe0+7RV7Zgmjw0pp9OHDGFG0LzAx7TQZuwZxE71TelEEASGq26pp/4xnLCqUYRvr7kMacOSFFh7hozp/yYrSNCQO+MsbnUfrnGy9rcIqTHagUUT5IzWgFRhKexRo7nQVr1HiP2srabBO8g4HJHoSJkocsDc07TsIrDBJXgds1uUPhyxdD9Rras0UyX4iBrCCjKjH+XV2wC+V6n9FlhMAhSGTqD8936JJmlzA+TK94tZSQxMOp0m622BL2zktw0UIG74KzGTbFel8sekdITNOpHYFoXVpRYXjpi1UtBQZp3qqz3UkZPBes0YOi5q5NgM3tr49NLHSIxV94KGLmLduuNrR4TR9ydHbvuiPRQ1JFXNBOtw7dr3ztRD43MsBIK+YBA+nRQc+y4BjPK0lTiGG5H3uwUVTPKS0wPBRycNwZ3BLUfMey1Akl7WyfSven4qXA3ZKUEAH88LzN7y/vpGLZLhb9Y6iqmTzEndUfPGE+uc73AUY2PMRxx/Na6ZtyZVUyICHhyXyZ7xTkuu3qAzjfqXDvsfYAYsZOzmGVu9OFEeisPI0N0o8RSbVz81gsOG1ZKi0N80G6jIlMb7aCDxDj4182Q+ssKwhDCXtW2SJRyt4OCapca3GVSmuTgQLmMuL4lRHxArYK0wKBtsYoJ9rSFE9x3sYjcXKqEqIJlOxqoAcEgKLGloSr3Np9kkBdTjjowGSzXhyUkb6YWpS2sQWwU4qDMkeot7Dvwpel9R7L4uNfWkCzL/cCO0lbaZ6iTeQ6zjKRBx/M1q195k6MqsSdA43+xKXe/Zs7YWWNV28tRXGTEqyL3Rq2eI08qUkggdm2RlRRckTEKsmYdJg5WYbu+Y3drMhFd6CS2bCdjxNXfRDLofTKRWN/agTh6pO7ZU4Ht5NLioGs3+n1fHgmWU21s6kI7O1qMS7uCg8tLoj4g7sbfxgSRUoQzernd+dTVvvASM/S5KJMS0dPmygcDlLgLr92OubuSskEgTjQgW6Y1iqJ++unl/ct8GvI80/gXfjEwv2P+f3vV/fpW+usB5uPUwbPcT4+9Pv0rwvzy/qV2IiDK6zv8Ju2C52vv//4G/8Nfn4XNC6fXk/f5cHVsv570tFYw//4MWGiWLwKyzO/PI8dr5iORP4r3Mv9epPeadj5C//L1FHo+Lum8L26URsF8ijML/DxPA3Ji84Hay+//BWKr5N1JJwAA -->
