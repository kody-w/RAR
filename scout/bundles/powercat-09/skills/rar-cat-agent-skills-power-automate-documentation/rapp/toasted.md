---
name: "rar-cat-agent-skills-power-automate-documentation"
description: "Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_automate_documentation", "rar_sha256": "0ebd4585afc321f16c2b575616611f89f309ca9c326f6c57621b0058de42b3e4", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Mathias Salomonsen", "tags": ["power_automate", "documentation", "audit", "governance"]}
---

Power Automate Documentation — Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-automate-documentation/
  Upstream author: Mathias Salomonsen
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_automate_documentation_agent.py` and embedded as the fenced Python below (sha256 0ebd4585afc321f1…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_automate_documentation_agent.py` first:

```bash
python3 power_automate_documentation_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 power_automate_documentation_agent.py   # or on stdin
python3 power_automate_documentation_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/power_automate_documentation_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/power_automate_documentation_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/power_automate_documentation/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Power Automate Documentation — Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-automate-documentation/
  Upstream author: Mathias Salomonsen
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/power_automate_documentation',
    "version": '3.0.3',
    "display_name": 'Power Automate Documentation',
    "description": 'Turns a Power Automate solution .zip into a clean markdown reference for every flow inside it: trigger, plain-English process, connection references, and a read/write/delete table for everything it touches. Maps which flows call each other and unresolved connections automatically.',
    "author": 'Mathias Salomonsen',
    "tags": ['power_automate', 'documentation', 'audit', 'governance'],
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
        "upstream_slug": 'power-automate-documentation',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/power-automate-documentation/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '409d6c26962f4e0f',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:audit', 'tag:governance'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PowerAutomateDocumentation(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PowerAutomateDocumentation'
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
    print(PowerAutomateDocumentation().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16aZOj2JLlX9HEl6pqspIdQbY9swGBQIhdYpEqy9LYQaxiF2Xvv89VRORS71V195jNx1GYZQjw6358O9eJm3+8+OOQNd3LpxfVH7Lc7zcnv2yqpu7j+uXDSxT3YZe3Q97UQOQ8dnW/8TdGM8fdhh2HpvKHeNM35fiU2Hxc83aT10MDZMIy9utN5XdF1Mz1pouTuIvrMN4kTbeJp7h7bJKymYF4n0fxJh8+bYYuT9O4+7BpSz+vfxXqtMz7bNN2TRj3/YdN2NR1HL5a+qYO3PbrCNjrYj+C5y4fYjiKyxjAGvyg/MEc8K5OgZ3N0IxhFvcfN6rf9ps5y8PsFUq/Cf2y3MQ+uG6GDHj41DzWXQwcnOLoB/sgCG/O588lj48gUvHiV20Z9y+ffvv9w0sOvr98+uMlLP0e3Hp5jdjXgPFNOFZxPfivYf3wUvp1CmRaAPH1uo07gLoCt6I42bxf/dzHZfJh8x//Ucx+l/a/fPpcb94/n1+eP9ZYbwBq4J7fD0+0fusHeZkPj48btpz9Rw9iNLxnsAexrtOPbyu/a2razT+ez35+M/IxjYefP780AMIr1s8vv2xAOD+/dOPz+8enlvbnXz6WT+9+/uW7nn4MbiBST2UA9ccv79fvaoHgd9E82Xw5GcLu3VYXh3kbA+U/+Pf8vEF/V/ceki9vwj837YfNX2t++vMPgPetjAOg96/VghiAlS8fb01e//xuo2umuPZBif38y9+pBWUUFqBGh/+R3t/eFGegUEG03kPyy4fX9P2+gd59+6bz782C9qj/bzwB4l/NfQvU3+l+zey/qC7zOu6/5fIv1f3VAugfm9/+1rf/asGHTfL5hY/LHLTts4c/bf54LZHffoq+3/zp938C1f+tmlMzduGrhi+VX+dJ3A9fvvz2U/96+6fff/tpbEEVx371ZezKv9L5V3F9tfOnCL5L/fzntcC+XRf1k/++9dDmj6b9X90/P24cv8yj7/f7T5sfO/H5gTZPJ74afQvBD93YA6w/xPGXl38C3qmBN+MbR32lne9E/Sfi2XweMQQlNv+f1P+G1J/5ZUXREkT2LPAbQTtbl4+bM6BYsGYAYdy87Z2AYV8BASz9D6y7AVdPPv5aYJ/rMg86v3v855tkkgNH3mXekjZ2AI/FWq/6QbAA2KfefPi4OQxAc9floLz9z/XXSgZh2oAo9M/glU1YgOUgTV8NPp9+RZr5ffa8/s5qILZh00XPcHyuwYMxKPNwk8RxFPhhAVA9Y/+1RuqmjjdN8h7XH73aAO0g60D/BoDIB/Brrl9DpzVvyUm6pvounj93IYAiGkOAFuQj/rhxM3/YAOLpN0H8Wj39Mwo/varaVDGIMYD4LcJ95rdvYJqu+ArwWSpTHs8/xv/9URrXz4YB1l6RPMEDnX7kDyCSM0hBHcXLW16/oXzPFFBagTy85ejPyX73dPNjw/3n5/oVoZ8+Q56/ld5rvX4PzWaIu6p/LULAIkW/yZoqfi+fZ9M9aenjG7O8Udc3LJ82O/a8YV91n4q8LPvNz1Uedk3fJMMrD9h/zsmnTTYMbf8Jhr+JfUzzIRuDj3kDh/7w6yvQX/tXZfD7r/ZJA7++d0L8a/QjZcB/svIWkE+bfx8c/yT2XqCfNuhH5CPyfKTk4StpvH8+gXYEQnmSgxz9/MP39wS+JiiOPmzqZ8s/y+dZq30WR68UbMXfM/ynBt4Ej83b9NrDX0W++GnaxelT+Mur9/3H9gHKOn7TDXLwuf5WBe8dEmZgPntyUt/80LnPDD5z+pYykOq6boZNDx7VA7AdPfepNH5OhuXT3T5++VSPZfnhpfar+L+bCFu/A1KgVPrnEAnaBXD+kMevV+GTDrvcf37/83iuv37xy7di7gcA0e9eKeG9Ofz0Wc2ANsCGXwM6eWX8Abj3Wnxg2PTHcnhCHh7tE+PblPjcV75tOv9u9bV7gY2o+fRs4leiB/9+2+s/bL5OX69jcj2Cwfa355zx9BOIgl/fZL+9cQTxy+9/AeN97PgbEPmTQJ6U8+bu9wry31LWgkL9sLEtBUB6D/hznO0fYF6u/sJtYLCL72MOaPkJ+XsMvkNr3vD889WV4W1q/+PlK7+8J+/2tr8AcdDIv/ZhMw4waAZgEFy/lSF49r//rSNfW/HL11b8Ev1LkTwXAzLESAqsRuIgIkia9JMQx9AEpUIsILckhVIUiiY0k+AIE/oMeEglVEhuKQwNEISko5jAAjwmgL63Sv4SNlWVPwFhT4VbBovQJA6pgKYRJEK2AY5EQDuD4FjgR1gQh9+XFqBV37188+oZwhZstXE3PWP4x8u7s3+8BBQBJCWiP7Bvnx0MoT6MK7ellaAaoRcOZjj1LrHMuasdJcf1cNz6JHTXuuvR7SO0DXaXw5m1l/nAxezFXCK1LS/JQYCuMl17BstarK0pfkndC6UcgnE5zAhjnI3tFgIMkOQKDJEhTBwfpL7SzL7x1cBxTkbeudjlbp/lZAdHO6MY7LtShdlJDoKOPzL6SpwYxC5yYM5Y8WSvFwPpjuneSEqcPhSES5SRk92tI6YuXtQE+0g9266ZP1yzj3jBUgfciu96L95Ct7DnepBOi1Y0skvdwjXnRwTlaN+3dNplb1Y+0hXCqbKsy5h6azB6amMScyMKFpj1rvUUFuUxPeEEwyOVHO2NstdHj6Po2e1RCIYMt0a27ukUCG7o+/1JUXfVkA9qZ55gojwWRH4uA5ReYXXgtKWgY7IQ0W13KZHRJFENIFoFRj7ITfGwYebsa0me0M4JuznFZK77BPP2uxjF08oVbCu7XUSiC1DvLJ2q3r6vTtIwPLU+eNYpTgllVXsq9Ow12kIFCOBiQNDlxPj3iMwaZLzuS2C7aqzrsidNf7r64hqpwm3G5/p8U5YWq4hOO13dzFiyLNlaOLW/0uWK1TDLlxrqEFmjmONiR0FueGVYclfxKBxU6DHbOCxMuVqGbYKP1ZwJq1Hh5QILpeBF3MKl+1unPR7HS35i1Rnis70z2Xd+vdrBfGtT5WLQzOk+yz51QdWMsOfr6Z4Him757ro/He6De+vQcw+L8KOC0Ik7qwSRIdN95lWbRGWaIS6+waisnd+Q9ZGQMJwhgnlmCXkejzbGcHRwbc1E8gyY2Se7TDtlvCe6+drq5kIkcIOLbrTfi7lwEALfpVhpV+yud1c95fp+5bUdfrqvAtUXGHYk0EBUVlVpKGwo5Vw2Chapt4zSWTtjCkltv9Mbmc1bzQnNDo0P/exgKnN5nGjP6qKjCBLX2OiuK9Sq6Dl0OXRbQW+UoyqIUAbJuKrE3NXCBnc5yTWrcUdiClXBLS9hW+STYhT7W771FkYM5cnTRNvjU7/2cIah422HzPCENy2O4w8C0iETWQ7rrsxN606vlHK9RVaeHdpaae1tI3rUrd61q4uxXoWIOWtGFUO1keumB661LNtqmnS1UjoAbb5zl4dkLVx2MpfqlnbLnEKwecTY9LxzbmwxiibtmA/iKN91rw2ooBBnTZlUoxpOuUs+qLRRV/F6afiaPCtW4aTt/sSUkWqUnOBKl1wv72D7mHgsgBbR5EWG13IwUKkWjC1mBT2uq1JW10BRk5uM7DxhdstFQjIuMqUtXZPsrnCVvS3xujvcmMI0WRrjLzF68FGfLLbns7zOVGuF2gKKCfdrmeCNq8WxaqRz0eE6V2a/W+uLPVUH9IqvF9D30YwIQZrPsb0NRo+E91rSK4e768yGe9P3R5+LakletjGR7aoLXubCgMSVsdeHvpEemH3xXXkvztWy82B31z8EjNENIjuX9Sqbu0wUF+y6in53adYF37pMzyZuXJq8OzPscKkGeXGxuj7NQyAeetpW7xc7miHRU0EZOtx0IvM0ufHGfFuSbLddyO5hiNzE1Nl95UUFP9Eq1tBnjbxFWH435LNb6rO95/3h0kkpLe6x24iWvpyPlgqor5UCHxObAxmLuKOlKCoPzuk2YFMpq8acMt1ipKg5M3LHZligBcfzJFyhSKRypJiKBZIdt+JbUfd0T9UYTjnyi68cH7Szm7gAZ5l2ubB7WURKp0wL877q+/hylGMSPt5CJSDCxJl8MdmaqM7eKP5xhsBLc+Kz1YDnSEddFjet73ooBRidMK5wWN2sbyNld1aciyPbl7klg7OUgwEEI2s2zzIUzu9Cf0Fxk2cS1lfV1LguW91M9eiKXSUfr5rboy2nfClZi86RQ2fnF5Y8enSPMxN6gMqlu7jHDgCOfXSkBe9Cpo52cWMOZcxUILnF84o+D2ZzpS0S96471U4SG70uXCPb8GxVF0VVg9qyFCZgQqlE80k3+Bu/YwZ2f1uv92Zf1Qx5IWJTMJphPOy7+wI4tLzd5Z1zvR1Y/9LR/XAu+maLK1rsO3pyXuGL0KBYwKzEEvteim2h84WW9ll5XmI5Jvx89XeWRHjc+Sw6q3XBjj4jI5VxwPkJcPxtrnedOaIpHy23e0Wop7lelWzob4kKsVZi64ctBFoWpe4ZepP11lNw4pwsFAMbMw6ILoTtO+NKFcej7sG+2VLJndj0gA/No27kI+0cG4k4ZUNQCyd5OBI9jKY7lU2hux73aW1dxXurUIcje+Kuw46IOzlNuaspFa5Gj547KEiJ8gorQ+cT7ld2VlT2tVMIiKMLzKVmc08qMnuvohyUv3oF76Jq35l5gdCmVJ4olrj0rA0Jds60SlfjsiG018PeTJyTODrGgXnEO5NueX2Rr1Zz2lMoAw9n7NJkj0fGskPiFjI1J00k8Rd+x5JcoVykoNxhM68R55iUi3aREyQ3tKrRiby0kjzCODg3DzC8azoEBmOLz9qKWpKXlcmcJtp1+2ueOlenoe56J7QuzSmnsDys47SHFAPLDidRM9mqgmcycTJ1aUR/nxKi0uyO5zK/iXXJ6WI1nxxdVdCtT637iiDCAN/Gsg1pO/1gbtOW3nv1Sb1vB2pvLXdO26c5er7mg+BWu7JKtR1FLg1hae0OGfkFZqDLPVR1HjoNxFgqtCxMnMm0XcRViEyOhxMWmIKektEuHUtP6SsDyQsjM29+sW3Lk1BDKiQprLuIo4ikuzhHsTHrM2Wh2dbK8nV75XbUFekgl0Pk3bKr/QBsB2cRcwZvRvVsW1k2fSzsreWUjmlNd0OxDmZiweHRMq53Uh1ki3UzHaq6dJcpx+0uGDW1deOUa+aGz0snZVUvmrPZKvH9EXP31q7JRN06PdoLfuhNa89p9InBkqJj09vpioNaN/HjlSxshM+ldHUs4zHgUjpirozhXZdf07EwsdoS00442RexT13sER3dFpMVzWvO8HlyEtk2k513O9zusTMGmfYYb/Z9KymSkYXV1VD1I65qnQO1jO5MueGSLHpxXTAN7RfNOhNlFp+167naa5YQMlntq1JzPAtZF5AyVx37WXPmO1704y1azdoYMguMOr5QBJDsXxtkCS+zN7WBgOAyT8kFGtOodLH01FEznZwwe1Smys4NOZx7v69OmGfQXCvLIMwCzhxcONKZEk/oOQ7b3ZQnt5GYUME5uMqtm/pbsY3mUeIz8cAPhTr12rIsqgyVbWKhDO9tLVIInMtZNe6lFR7msqFmT1wCou0E5zJVRombuUgf4iTb32oravykuivxnd737ILcEX5x7oo3l0ngTNcMOba73c1IbZbC590t4Q3wijE6xLV2vBPhDbYdp64HBqJol/WmV9f51jcfxonimupoH9atST5Oh2Wu0gNNrPtdWOEHTy5ue9TcCzd+jRvj4Ur3C29Hsb0Siv2wtJA4wywo9umq7eA8iZAHEp7X+XQXWdM96xN+lYbipDYljdP3wtG3SHruMY/p5gs13/YPbbqDttyfj8tp8squxYuMXYihCJL0hBDqYy/v1FUoV/BaeL7R2bxED8GvK1fiCKUhjx2xNQ6FqlmRGDinvr4SpBTeibM8E87i0FJ1mkdfdhN7qkUccJBOmSZ5KT3UJF21PKvOpCDWzmPOhFccdWjvo0h2C6NUNQeN4mYqRclLsDUqxM7Lxz2zj1DO9pOA72XPFRA0m6/huIts1AEtXlHT8w0giOXGI1HmYXtejIrlcD+Y9/u9JmZv9kN8r2NmTx58ctjO+KOu1pKFjON6CaXdNDEUnntbzx+iTIZwt75iFEajyVDCxrjuA8C99SXW4mhB8iPL6xgaGvaWqkW7GL3eGflHLByKvSpc9b0/cpcYn+ngCNMJgWsOtKDXyyEfcqROkHTN3d1Nv9Znf1kRGL6jCi/zwX5J3Y7gUgmNT3F29lGSgyKP1M9xeaV9SdKD7Xrrqm2X4vbtoojrIWJkObwY2V3qIms2o1GnJ4kdZg9a6+MgdC0FuTG1Fws29WKfhAvc3Vr9kAqHRWjBTEBRfSmlC6EMXEzkPqJISgQSbdNN6UgmZSKh1kEVAvuWsJA5xKb5Ap3jA5dLpMrQmkhq5rqdV63iclSITq1ODYShz0uw6662wBoDE4dI8Ljt0wJTRv5UrbuJuK3hiSFgIgJv3bB9YOcbnA3IHsX3zuks6ueap1O2ngLTOaTBVhlvZX/pWHS7dctVg6h10hdF4g4G2Yn9KE4BNfgZE4kp6ZZQ3SbdFuqj4TCfa7anr/P5YFpJkBImzI1iv9W2ZCY3x3gYIuomu6ynHAed1zoP76d1hjSqvzrKxD+4Bh9GWRrgIAPvpGWZNlwgXwlmBwV5Ccn3vZkttwUjBZR7FJa6SMvjmhTbupP27Z49IzdxT0K5YDOIRU/OzBDXISxLylplweDiQEr5YPFdg3eEWzNpy5UAcx7fiGvLHIe01nMZ3drUCtkKStEJV4lNMnJ5359adUHveIVqtCghiGj08j2SkHHujwY/cf29k+i18bscFe0lmRYn5DpLNG/JFJTuGIvb4yp4DCniIWMd1HP4qFQIBLpKloyY5UzNJq0RFg46rSnMR9EOe3hoh3e8HLPZYnVxxAbkOgfDsqBZxK1UInh21TUHHCJ7xuiwC2ptgxqR2dFn1yCwplHv5ZtF0V2ixJrR84tyccTLxV8wW7XQeDCPTMI0FsnZPMc5KIpM+CXp4wOrAk/YCLn4mv8A0328ky2+QFFyBHwgYdt9TFj8fBtgV8A00N2dhxn6caw1E3IlEvU8Ezue6wdBEtF5JBsp0o1BmeB+tmxqoKvA2AsB3N2lKnfw+2hDDlZvjSS/otsycwARMEKhrb7buQ/Rw07obXc/cGeqlDsd8mAbbJWoGR2Kq4YudynT+bnfbtfZLhlTSJHKpc6mWQ5sPFPr3QhXmTmRu160M7fNWwndH8vY1RkXFxsz7TsGPT6oFbNtGM/pmesvJ2WVb0znCYc7smKEYUZZyNnE8ZLMVjtwC0nTOc87a6uoltF16RaW7m59fnBg47Anis4bnKdIxq4WYsU8PyJiJFYOKH+9Jq52CtYEQh1Y8IbZoigu2e0c8iHLc5Mxl2rGzzhi+sY124oSGeYa3YW8I5E7eItLW6FCAseBrj7IhzhtR3V63AjwcodKUHfWM32hy0xy3ElimqX0XZVMcDu6673feZBt3OvocHRlOvZuFdg6eL7j3UY8K4Dx4R2hc5yHpet5ixREX2dQcw768hxW1JA57rFV3e5C7m5M4PGJNgmohWRTh1Y0JTNVKre+1Gk7+ghYdVpL2YPS+6UfB39uDFnDs2zdt4vudpXvP3QNbH9Vua0PIApLAWhqYKbUPN36hmaujOjjJ9GjupJIIp06NMsExdp91DOCuqxs2Ql6xT8aMQx5P11Pj2Ow3/tMcobAboczR4RPLo5U0gFeSAc0EFICl67r0bPrPG76B+8g2wRvwvuUohpJHBtD0mDnIZ0qQ6FLSYYv19sN6Rb5Mpa57bbnGz83SGoynukgeuLfDKj16ka7Q49cVY1TGXRSg9FXF0w0wZQW00zPEHwQslHgsvtZNKPIpVvw7k9Mdcu5yyo1ounyyHQw0zCf57NwRnQ8N7NQgcYbFJpq2oB9DPRMXuH7de04dY8IrGpEpVnEEx0uLVpgW69gYet29615RcXQk9K4OR/hB32b2oXwp3SbULtoYFCtYoYa5hIz4k7KTibv0Ok8JuuWKqZDnuYEK25lag/PRxG8DK08Q+5FfECGya7uOlVoXXiFSxgL0pGBFUtNtiSdr9oQtVFnxIQxcbP3gMMpSbEa52cptogWrmatW1UbFpJJVNilFR3sVPoPwTAeiLy41aON6UPNJY05R3gd8uAdGOxAd24kGZ04e2wkqPszbp72OwePNKHzbQSNBIjxB3knE9vco6fiiOV+wZ8aKpZIyygOecW4pMPMi1ebaQcz6dCgIA36Fu4dytXTZUpqdZQ0H99Na7zfk5amWNKdwRXCkE7jdRXELXQ/nKjcLT1TC3U+jqUkxFdqpGHuRmhHDiPyQZXwhPUC51jnhIOLNfzQ665Y6jl0Us7qYMlv45ag+aiK4cWKzynLsv/4x8uHl+dJxvsR0n91PvB2rPCxfTz/Ov//7JDg7e/5X4+QX89xYj/69Grr0/8Mzu8fXrowB2DeTkD6ckzfjwz+9fzj1//qKPK59PXc5svrEfcyfD1eG/z0+X+w/iU4z4Olf1nuj1H+PHBKgTvdmz8A2/tpJYCEf0Q+4i///D+lfUiEIicAAA== -->
