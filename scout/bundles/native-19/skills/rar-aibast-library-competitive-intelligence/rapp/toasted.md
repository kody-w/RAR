---
name: "rar-aibast-library-competitive-intelligence"
description: "Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/competitive_intelligence", "rar_sha256": "a6848a4151ab3d83233cc0141189729dff2c2f0822386c17ce70d18e0dacb0ab", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["b2b", "sales", "competitive_intelligence", "battlecards", "win_loss"]}
---

Competitive Intelligence — Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `competitive_intelligence_agent.py` and embedded as the fenced Python below (sha256 a6848a4151ab3d83…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `competitive_intelligence_agent.py` first:

```bash
python3 competitive_intelligence_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 competitive_intelligence_agent.py   # or on stdin
python3 competitive_intelligence_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/competitive_intelligence_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/competitive_intelligence_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/competitive_intelligence/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Competitive Intelligence — Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a general capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/competitive_intelligence',
    "version": '3.0.0',
    "display_name": 'Competitive Intelligence',
    "description": 'Analyzes competitive landscapes, win/loss patterns, and generates battlecards for enterprise deals.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'competitive_intelligence', 'battlecards', 'win_loss'],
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
        "upstream_slug": 'competitive-intelligence',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'c025b5a91d3496f6',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/account_intelligence_stack/competitive_intelligence_agent.py'},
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


class CompetitiveIntelligence(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CompetitiveIntelligence'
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
    print(CompetitiveIntelligence().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/716WZOjSJbuX9HES1UN2cm+KMfa7CIWCSEQQiCWyrY0dhD7Lijr/z6uiMitrWp6rtm1SzxEOH78nO+sfnCPP168cUjr7uXTCyvt2Kvx8uEljPqgy5ohq6vn68orljXqN0FdNtGQDdkUbQqvCvvAa6L+w2bOKrio+37TeMMQdRV4BWY3SVRFnTeAhT54X0SB14X9Jq67TVQBsqbL+mgTRl7RfwQyo4dXNkXUv3z6/R8fXjLw98unP16CwuvBqxfuu2gJLC6KDHAPIrAOAEkAQbMAJSowbqIOiCjBqzCKN++jX/uoiD9s/vM/89nrkv63T5+rzfvz+eX5o4/VZkijzVB7/RCFG6CZ52dFNiwfN2wxe0u/6aJhBLptvE0/dFmVfHxb+Z1T3Wz+/pz79U3IxyQafv38UjdPIwBLfn75bQN0//zSjc+/Pz65NL/+9rGo56j79bfvfPrRv0fB8GQGUH/88j5+ZwsIv5Nm8ebLVRO4d1ldFGRNBJj/oN/zeYP+zu7dJF/eiH+tmw+bP+f81OfvAO9bNPiA75+zBTYAK18+3uus+vVdRldPUeUBD/3621+xDdIoyIusH/5XfH9/Y5xGXgis9W6S3z68uu8fG+hdt288/1psAwLm/0YTQP5V3DdD/RXvV8/+C+siq0AGfPXln7L7swXQ3ze//6Vu/9OCD5v48wsfFSBTOs8vok+bP15D5Pdfwu8vf/nHPwHrf8vmWo9d8MrhS+lVWRz1w5cvv//Sv77+5R+//zI2IIojr/wydsWf8fwzu77K+cmC71S//rwWyDervKrnavMthzZ/1M1/dP/8uLl5RRZ+f99/2vyYic8H2jyV+Cr0zQQ/ZGMPsP5gx99e/gmKTgW0GYPX6Z9rzubHorP5PGIISmz+P9TFp5XY/V4X9qwh8BtBNXTn48YAhSqoAW01bN6KN6hTrwyGNOt/qF0bMHpWta9u+lwVmd953fJfb5RxVkRfad5UHztQ/HRWf+XvAU91r3yz4eNGGgDnrssAbu9z9TUegEobEFT90zlFHeRg+VB/E/ic/Yo09fr0Of5eG4Djg7oLn0b5XIGJ0S+yYBNHUeh7QQ5QARbhV2tXdRVt6ngzp1mQ/qTV02zd8uS/ASCyAfyaq1fTqTVQs0o2cVeX38mzZy0HKMIxAGjTqIs+bqzUGzYgfYFPIlCQnzTACr+8stqUEbAxgPjNwn0KHPwKpu7yrwC9d8cWPzrgfe6ry8M3KE/0gKkXegMw5Qx8UIXR482x32C+uwpgLYEj3pz0s7ffVd38GLf/9bl6heglT5u/RkNRPFP+B9tsQJSV/WssgmTM+01al9F7/IBAeM3uj28J+lYBvmH5tHnrETbsk32/Ob2//7XMgq7u63h4zSnzZ8982qTD0PSfYDjJhnT0P4KEgb+tgL3MB5vu314R9397FwX7Re3DT83htwn4//wFHeZ/6T3QOHzpBxA1PewFQT1Ww5fsh5R9m4N/SNSfp195fmyWn8C/Gfuryj9NvUf8pw36EfmIPKdOWfBaG96fTxtFMp4m1KPvvgcM6xJUn6dLlo2/bN66rB7+SgJwJF2UPInfIPUAE4h4MA0kPr3zufoWH+/JE6SgAXpWm77+Iamfvn16+82ZIAiqqh42PZiqBiA7fG4ESfTsu4on8D56+VSNRfHhpfLK6H/stxqvAyQggvpnfwbSCFTUIYteR9+q63PwcxP5mmCgMoT1p2eefdg8d8IPm2+b2ofN1zbjtRmsRtDB/f7cUJ8iASn49Y32W4fqRy+gVxyW5gn5rSt71vH3/fWvQXhNA4zwr8VyqJ+i/4UbYNdF7ZiBuvgE9F3D74LrN2n/fAU6vDWff7x8ze93Kz1J3kCAqP1bD0J0gEHwAIFg/OZsMPc1xr8G918F7PsyUIcwkgLrPIohGI9ASdTz8ZDBMRwPAlB4UJTZ0tg2jGMswGKEwTCcoQKUDiIaCVEmQkIv8BHPB/zeIuULkFhmTyi05yF0HONEQG4Zj6QinIkRj6FijIl8hg4oKqa8bYB+X5qDKvau35s+T+M1XdRH3fS03h8v72r+8eJTBKA8EL3Evj0cDN082j7dh9TedlTIljp0tZrKw2P93o4YFhi+j/Jn/7FXpxIqiX1jZtIlR3VDYkexuwFFNOQa9zlsBBzJZnLQYHmZV1VEEmjqHG1xDe64pu3iqw6pAQwTQhzYNyi6ln1WQkWn0+7dOGbNTWoYflgkSkbX80Mhj7k5Itj5BgX2PCytujNbgorsiJ6OCklYUb7X4GSGhDTo+mB7Ol3ahvfcA1k45VYwHFvWyYJNi+NykredEckyvL+bZuDqqoeVFFIoR8dyE/fBI9rDCygzzSNfudWpHRiZVN5DTsbMeL1t4+uw9LV2YmxbzqelcstjR8HxPdeuTqkOijuco5gtVdzHMiyCI54OFy5D9+QhR+qkH7a8QMvXsojT2D43ZiXjyvY2Rv7CJ2oOYy49zF20lLbktBXU1rJCSvWSqo1LUxMir4LNGAuT9tJ5EOUDZWOr5tGzceI45KH3WnCsauAXWnJ2Fp07wZav8ZVn/dyLpUH1e2oiWwoLVU1KbmEtHT0qv08NvodOnn67dZjNUXOLoHrqcLOt8US/HaVexKE47Qc59ypdsbZoYN9z12DaBaoYfppkkg06Ikfzx83xEjjOXVTwfBXb7zX3IR9o7fDgjmmwUpXh6NlRO3UUHWfX8jQmfXLZa03dGTuD1dM96+OnbXm2Ur+pWinIdYOlciva69Xl2kJ3f5+Jp7uy2/qhXqTJI+v186lBKfIR33HirvWeam0FOWcCwcnysdbwSYAECIMel1Yz9g1838K7XLjwIhF3XDDuB8eA4e6gMTdSbG16WmRtvzqWbOfYPWmaYylXSn69Kp4sdUeTUuYLkzms0F7Pp8zsGQMzA8oxrsZlELrtVbxNO5Jt5pmwdjM8VdUNYyANh3Hyrj3IfsBvOKOcvfV+4JS1FoLjXTVkusopcrWte+O0jRUTOi+6Yu+2ews5aJkbDdPeScsduw+HK7vUup7N0fkaoBlilRk75KZ3RZPhpLPqvrvlrOkLEaNTbKtzIGpq1gpEadAxptOMiD3GTUBpy3bl5KU+uo8uVZaF5bUFs1qn21+VotgzV4xXZM7rjg/9FKS2vJNavDOwC+RfI1JWo0QYGGu0Z0uPySGNh9TpKovRElo0jnJ8zld5X6VjY94sqOkf/LWXDKVHcZX1/QMtJSzr9uX8aGeyViel9UittW7OyMjbc4lEhUhGB4Eyd/IFbU2ddzyaTVEBrnZn/2itcL8/l8SRttMzRg9QQshzfprFlhxtFvXUwIRmZqsgVi9PO0KRUtWwgjNXyF2POo06NRfGPu/IREB6x3DSDu5Uy2VdCZouQXmIx6UXfRhfkJt/OBs+tTjISsVhb+/w+zJKhlmqjtGklH+QVls43RQGssxwwIZDiD5OpHMSKPt6EnmFKPr1HknEadX8LjkwdJIXdbune/yMEpHjH7bIiki7ijDOTAR2sbWCYX/xoPGQ4HtxPSZMkJ7U7Z7gt/PjBnKQOQlWajs3wxTkdkFtVU0aAkupLvYJ3rIkilGo9j5fHQnkKHI0zTVaRHSRjcqFXFbePwQ5QSP3EUrHbUvbDIfsMIt7tKcj1uvc9FAxFmW3yiTsGfOC3s3+0Bqng+2cT5G7FS1ixOf2diuoc0iO24N5Z4oFjVWhvMrqth5kOiuYLghP7opMFA2xo2rLp8wlTIeSqa5U0cTVfMKTHqMo8HyeUA5sHNMD/2g7RLjV41WZUhysqsOeQvHBW3NVHkICd83r3Hc7ub87bCGtUDeQHWRizYW/WEo1aFGPdgtxOB9Fls0FXEsQWJpRlTADc6RZCd5y6sPyVJDVdC/Zo345oHeYeFwuUKZnl0SwJr5LJqVIF4JDLpN/SX0Fz+oH1LCxdT70vCjYOHJEGlGqArRsVe5wuXa6l7gZSZyvRDpJo3VEfWpYdwweUcVR489rCNXR/dbvQi7to3uL3PudP0aMxe/U08KNeufv82t/oDEPtK7GKX94XV4EEn4/R5PcaF55nxMm9OwJR1hOImeMJQShcbxH2s27MNrSF/90u8bG/lIrc9ZyaZ0Ot7qWpeAyZIX0KOIbKH9aw/quKxIsSyBulCi9vCMi+ECtbmz76ypZfdwx2wUKJctXjkR7ctsxFnE7vOjT2ECS6xIXnTg228rKUkWj09of4P2pAjX10UO2VhcMZKw0RF238DS1JE7vY3HP60J9wjiSJuf4FHm5wlG8h4wxVF4gpiM4ds+uC34B7qUitfT4zhaS2xkW3cbbWVVuiyZ5HK7UHXmIVqPJUOoUGedw/u1M7PP9dKF47kBiD1W9UhdBYmVekk4kLiZ7uOnoke2tZD3LasHEIR2NjMlVLdGZg0BaJ1kn5sQdZY+8s7tU0048YoRloGOsFB9KPTIHLD8094eZexZ/P1u560OEchrKoJZ1NyFb5METo6zqtO3ZxUMcz6vFX4lbqk07h2UfyoNWt+reSFkX4WhzCEpcbOCrBAydaMx16c/SiVEHM0kOsDiSKl4mqt2fr9U51wTMRXXOXY66Pw+stO53pduN7DU5yzk/4g/num7rRUjvF06tRfhwgsAX88FKJue84x6RL61rSrLqvbobtTLer0eKelT+8ShiFLHthGqtbxqVGJl5YMz9qVyjwQpDrjfvl11Qs3LX6RmpnkKrxW7HZi8re2mfP2K7KLcBnuh9tIow17l25pKGXRkWpTnHCplTjk6FBDkEx9rPLGQQYVALJCbN2sA+c/LtdpoRIeKL5ESUPg9KBYdV+K4XTYPNWBE1kbVR2NRajoyznNZYfVxEe8nihIhlH+XKyh2NU1EItcXqvjEiosImFKtCmekxErUuzbURjYlTi3bv7Gk1CHL/soOWW7uLnQY9eE7KNp58624G51p1mZxFolAy0+KiwZDbWEFFnsiPziU+HLZZ+Djub1fVdGYi0Ct1rJLzrscvLC4W0c04nTvUOkdMfczSGzZr4eGAiGp5Q11XZnWVR+vGIUV5QXMrrxdcHfXRC6bc3t+ma8EPu5q1r0Lsd+ogYcd5ti8Lvktz3i/w0auRQYOdhzevcr+jcPaxWj16uok3NaYbX9rlcsu4ExtvfWdRQ+NSLDuW5kP7znOyUYPEBd0NT0S7UKLI+qowfcrCiXf03QvYAUQpa+XMvtOG6JI0VRpTpKA9JRNXsy0wex/HLaTcVN2tQjdJ9qJMXjtKdpwjB1pLfzxbx2Rt0yTx4GPPotXgyDnWWmkca0cCErYeNpz4eNQ5644e9W2eHOr2WlLXeLSpg07RDqnN/oA64QlfAoVOqxFl020wHk4ILmIZ65od1Lt78ujtTXgySC4TOercJr0qUio/ashFyLSISuPgqKSMbOw7JlAG7Z41O8wrYMm/BdPMO+xwKUFLobT8JaoQzRpTH70NqH+qTnocku3k5iGB4ARJM6ALs/Zh5qA4bpeBx6SQf6v7qSI1QYhVl6EibgHbO8IK+Tm2VEPEU8qo4D3S48GaHo+wXgeU0LIV1FFiImV1QoiZYfnVNhx2uuTLfCB4Aktcg9s5QBrtKk1n6JFY8EMo6buXDMg9xJzIZqRyd+J16DyLNjGqQ7dTdyTRjOrk8w4Iba2GKfNO5N4SeVtCrc40O/fo3bvc+VMu9rVY3xMJFu/zHLAxJWDdkvn+YmOcFoS79HKG7oN8FdIQFKQqk4jrWTqoqnrROeUCHytFb/GmLW/lmtNBt7d20jrSHr/2kpklZ0HgK5tmmhov9lotMXawR4+lGM/twlihsybh/bjGJsGasnnHO0Ibx3ZMyt4gzv72kGlnBKJcbsoC0rVKBmmTQ4eyDkStU+QG3RKIDOgwbN6e0Otwgc6dE3QetJgTWcHRGROusmEau0PPPoTcQAnogMz00J3vFuRkPlfQvhk5lJ2I5dyt/eqhW/rEYOf7WO1vHL0woDOg/VKnNYy6VRjnJuyJGdx+y0F+doSAHpf0kT4wsl/FJdeVx4FcnLitVovziiLlLwrhF208XPCd0DDV6ZbuIcTi6xl8CsCLFHDBAr6J8XuE8TtsziJ/TeVqqBSl4hHR1W+BOR3wuqC3rb1itGKdFHYNgQqteFS1+nDTaQfVbfaynfNlV5T7gmiUo1i5SHkI+TS+TcdCv8V+o8wOBHMBeacmg+B7G2VnPMadjBylcVtF6j7rSn2214hXOgo7Q1IRJQ4RWiMDE4hfEUFXnzEjIj2GcFUn30sK3sX7iG3kkFLPjN+eJ755yMoa6KB5L/SIHsRyCILzpHsmt3YGCPSoIemLd5g8Od0qwZoY3m3UHS99sP1uDlVF3mpNYZCpzQo6U2htYlnaIWN5+QGz0xg0+8HlH5G2k+p08aleigPQ84XXKZB04oLVAW9iK+OJHX0sU8vA+shaCaKjW1FwcSJQIK3BHZSH7iXS4JfyeqYedlCgUjNC9mJ3ORoQUDnS4QDxNF11t9Up4gDYzmLJQVIrKbPGaGgEFiXKVtu2FHOEbTTw0UsoIa6KPpqD5PFyT5NGLhTgq1xiSo4QL5dS3dleSBZgl66ChklNvnUa8xGkVFZcpu4QdP7dlC6RDXmFHzarLB8exMSwzl4ooVMO+7eUOw0C1dwF1cETV+X2B4iTbSOAfES6MEhABct5zvDSX7TbEN17QScf9fQgRR18SqhQo97RvB+Q8rHteWvfHpaMGjxkLW0IvcFHO0F0itrFYIslQcsw1yBsBHboRl4bkxxaeWzcLaQZE0qhNBolw4NLQJnvTcsVwYv5NvkPFI1iZXJAS1Pga22Mo/K4FGn18CfaLddiZ6vkgbKHPWjTKmNb4Fk5JJrdEK51h9iaWMWWLzNhPUzBwLNEtJVMjNnqndQ84w4iTgEsVD7h3jILwD/vDZO+4rOP+7oax84J2TadmMHkuGuzhrzm3e4IUQJyoVzvMrVZ5Teuc0uteFkb9g7ZBidzgyrgFbPcKZxk49nVWuiCkp7XHQ4PlPcuLmhLtZBzDZ9v8IbETsg9K0+MhpUrNa1VqpRBz3q61tbBwhYVu+2UefROSH8/bGlGnlr3FMY1JoYYj5sHefXZlLDv/urZeUpk9VofgwseKfxC4VxPq50XLNHh4Z+2kc5M3DU+6Fk18g63DFgoBpZzA03UsgYcfzR521y3YNskZlg16RtZmGYQF9xiTWFOcujpAo3+zo3z5lFABuk7TBpKq7TwXYYXrXGwRWQrtVvF2UpX7mIV5F3Y5diZM7komWPv0CcducAndper3DDH6r0PMGK0dEdsz5zRG6FrDYcOPihe6KojSrIaYlJlHihbvRKHWbvpqE/EKY7OzBF800eHMy3y6LZk5MMkxKSXPK50Rp0w5dDjhQankz4YPT7f5iviwwnom5ilZKlrpI0dFo6oc916e3RUxtMBqwg62eptc+IDSHdLqEdGtJgYRUucA+mM9jDTFtlyzLISFVzOarcqJizE03qXHl1JU7uenm+UrNCG7V9wPJmQ5qLjVbCzzaMpse1uJLdnwrDZUFBEA79cRc+n7hihVCp+U6f9pF8y70ygtEwuQ12SLNae7wll2uROKvrbGEaBB/oCd8/AteaqvRSuI0yJ0JDWXoyQd+2+lsWjY1YDfB3srteQnlRqy++ItjS3u1EreWGsy6ZAdrbRI9UOxlUT6qaVUeJdczlX7K2h4GguIOTqmoM4kA2s4jLiVTR1EJ3aPG9nbrQbSNtN88GosIkOeZNl2b///eXDy/Py4P0K4N9eljxPfv+fHUC/nRV/vRl8PfuPvPDTq6xP/x7KPz68dEEGgLydqffFmHw9iv7pRP1vP7D627+cqPdLP0Tll9f7ysfw9UJk8JLn/6S8+NjrKfnzpul5F/HXB/M/XOqC0ZxVX553wE+E77dGABj+vDZ6+ed/A2u7iX98IwAA -->
