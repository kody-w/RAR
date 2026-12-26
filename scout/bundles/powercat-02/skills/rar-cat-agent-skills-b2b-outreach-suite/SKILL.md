---
name: "rar-cat-agent-skills-b2b-outreach-suite"
description: "A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/b2b_outreach_suite", "rar_sha256": "f26cb266230c0b8c3aac7ce72fa27549367a6d9b98b4b09cf692b44f62e3f53f", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Marcel", "tags": ["sales_enablement", "email", "linkedin", "writing", "marketing", "content"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/b2b_outreach_suite`. The original RAPP
agent is preserved byte-for-byte in `b2b_outreach_suite_agent.py` and in the RCI capsule.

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

B2B Outreach Suite — A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/b2b-outreach-suite/
  Upstream author: Marcel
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
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `b2b_outreach_suite_agent.py` and embedded as the fenced Python below (sha256 f26cb266230c0b8c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `b2b_outreach_suite_agent.py` first:

```bash
python3 b2b_outreach_suite_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 b2b_outreach_suite_agent.py   # or on stdin
python3 b2b_outreach_suite_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/b2b_outreach_suite_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/b2b_outreach_suite_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/b2b_outreach_suite/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
B2B Outreach Suite — A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/b2b-outreach-suite/
  Upstream author: Marcel
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/b2b_outreach_suite',
    "version": '3.0.3',
    "display_name": 'B2B Outreach Suite',
    "description": 'A six-playbook toolkit for agentic B2B sales outreach: prospect research briefings, cold emails, LinkedIn/social DMs, follow-up cadences, ad copywriting, and objection handling. Configurable via a company profile template, works for any industry, market, and language.',
    "author": 'Marcel',
    "tags": ['sales_enablement', 'email', 'linkedin', 'writing', 'marketing', 'content'],
    "category": 'productivity',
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
        "upstream_slug": 'b2b-outreach-suite',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/b2b-outreach-suite/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '09ebf86743178819',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.857, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:content', 'tag:email', 'tag:writing'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class B2bOutreachSuite(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'B2bOutreachSuite'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(B2bOutreachSuite().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16abOb1pruX9Hd/SFOY29GMfhUqhoESEIgkJCY4pTDDGIUg0Ck8997Ie1tJ32Sc/tW3Y8tu2yGtd71js/zLi399uL2XVI1L59fFLfxw/zl40sQtn6T1l1aleAxu2jT8VOdu3evqrJFV1V5lnaLqGoWbhyWXeovOIxbtG4etouq75rQ9ZPPi7qp2jr0u0UTtiGQnCy8Jg2jtIzbjwu/yoNFWLhpDm7ktMzCYFvCbeWnbr7gFfAwqvK8Gj719cJ3g7D0Q/DMDcDE+j40aQfEgPsyWFTeBSwCNF0k4DYHz18Xq6qM0rhvXC8PF7fUXbhgXlG75X3WKkrB0y4sgEVd+HExVE3WPq0B79My6NuuuX9cFG6Thd1zkdwt4x4Y+wqcE44umBq2L59//uXjSwquXz7/9uLnbgsevXCYp765QO/TLgQT5sngTX0Hbi7BfR02YLUCPArCaPF296EN8+jj4t//PRvcJm5//PylXLx9vrzMf459uegSoHjltl0IHOHWrpfmaXd/XbD54N5b4Oiub8oWWAssmB3xnPldUlUvfprffXgu8hqH3YcvLxVQwZ09+OXlxwVww5eXpp+vX2cp9YcfX0EcwubDj9/ltP3D6bMwoPXr17f7N7Fg4PehabT4qmvC6m2tJvTTOgTC/2Df/Hmq/ibuzSVfn4M/VPXHxV9Lnu35Cej7zFcPyP1rscAHYObL66VKyw9vazTVLSxdkFcffvw7sX4S+lmett3/SO7PT8FJCNK1+fDmkh8/PsL3ywJ6s+2bzL9fFuRl+f9iCRj+vtw3R/2d7Edk/5toUDOgcN9j+Zfi/moC9NPi57+17V9NALX95YUP8/QWPir08+K3R4r8/EPw/eEPv/wORP9fxehVDzBrlvC1cMs0Ctvu69eff2gfj3/45ecf+rqdq7H42jf5X8n8K78+1vmTB99GffjzXLD+uczKaigX32po8VtV/5/m99eF4eZp8P15+3nxx0qcP9BiNuJ90acL/lCNLdD1D3788eV3gDYlsKZ/wN0MNv/2bwsl9QHOVlG30H2AvQsQ4C4twln5U5K2C/B3Ro0mBH5t0xkPn+NA/r/jZhUtfv0P3+0+PdD8U5uled7CHuZ9fQdzUOAAyn59XZyAqKpJ47QEMH1kNe1L+Zg0L1PPON/cADR59y78BCr403wBEHXx6z8L+/qY91rff30AbPoEt+NqOwNb2+fh62yCmYTlm8K+Wy7CMfR7IDKvfLD+jOOAFMCyVX4DwDib+1B+EaQAOrqquT9kA5d8noX9+uuvntsmX8onEuOLJ8m1MBjwTZ3Fp0/AkChP46T7UoZ+Ui1++O33Hxb/ufhXsx7C5zU0wAJvDgcaSrq6X4AC6gswDMQCRA+gw8Phv/3+5k4gpgybBQhPGqXhc3L+IMR33+ob9hO2JBdeCHwK/FnUVTPz3yLtXhfbaPFNX7Do/GomgKRqu0UQ1mE5c+cdSHWBOd88WVYd4OsubSNAdH0bPlb91Wvch4oFqGS3+3WhrLQH24N/ZjUfg8DkqkyB+79F/vkcCGl+aBfcu4jXxX5OuUXtNm6dNO7bGpH7jMt77wCmA+HuogyHL+XMpeHsqkf+P90DBgHP+G8h/fTgbsDloNiD9n3txxh3JsXTgxybL2X7lttuM4fCB1gPFo37NJgR/x9vKdUmVQ/akNl/QNNZ0lsUgreoPHJw7m3eKX3x4PTFlx5DUGLxv43R98Zo9hS7Xh+FNXsS+IWwPx3tZwT9quzmSD/bTNCvPEQ+qvV7D/OOU+9w/aXMU5COzf0fz5EP1d7GPCGwb0CYjuzxIR8kHYjgLPdRE3OON81cTe6X8p0XgMKLBwgCjwAAAY6d8/p9wY8PVzw1TQBKzPffe4RHDjXBbDLI+0XdezkIbhSGgef6IPJJM9f1W1qAAgnnGh+SFMT2j1YtgHSQh0D+AiiRgkoF3PFw3b4CZoKSjpqq+D48nXs6oEXQ+0DbJGzC14UJSnNOzxbgAciDeQzwwg8PUYsiBD4GKn7zcJu49VMZEMx3Bd23WPzR/2+vvpfSQ5NZeSDTDdwOeHKYwTwIx2dcv2n5FimgajEX/2PSn4P9Zunij/T1jy/lQ8Nv/AEwJX/k5XfXgGRsivaZaKAUWgBrRfiWPiAPHiT/+uTpZyPwTZfPixV7WrBP/HwQ2uJD8U6VD1Y9/zkmnxdJ19XtZxj+Nuw1Truk917TCv4ndvxOkp/eC/vTg9fgP8l+uuHz4rmz+tOrt1T8vEBfkVdkfiWn/lzO74T/edGX3/Dowx+u30L1CEUYfATYOQMtSJQ5K9skDB6tyzH8HkugRlUAUJ1dfAf0/I3D3ocAIoubMJ4HPzmtnalwAOz7kA28/aX8Fu+3WgAcUcYz+LTVH2r0QeYges/gfOMa8KrswNrB3N8991H5bG4bvnwu+zz/+FK6RfjX+6eZQkASAn/NGy1QDqBD6tLwcef2QTo7bb7+865VfVy4+Vwx1UzHM1907857KBw0QJu5xOJ0Zo2PC6Bk3CUPG4a5zOaewwM2tS1g8GBWurvXs5bP/dXckX1r1/5Zg0elAogJqs9zwX5czK01QPj3Lvnj4n3f8thWlj3YEv48d+izzWAo+O/b2G+bci98+eUv1Hhr2P9eiTcUeaK26830N5v4FzYBaU147QHfBrM+3w38vu6TWuZ1Z6p4bmZ/e3kHircovbEPGA4q8lM7My4Mch0sCO6fWQbe/U8az7cpAMtAGwTmRBjpexhJYjjiIx7t467rU35IYZGLUUuCwUnKJQPGY2iP8BDGj0gG8wgiIrEQj5Z4BOQ90/Pr3EmksxpYQCxpisECNAp90qNpBAkQysORACV9BsExzw0wL/S/T81A/b3Z9rRldty3HviRm08Tf3vxSAKM3BDtln1+VjCEupQje2OzYS5kaK9gOi4sjtM9Utqo1RUlWw0im13XuIie32vebrk4FO9tyrLTwMuOiWC5HW0FyJH8pi5pIR8CzLSuyx15drNMqC81GRYaQgYlJJXEyMBw0sDpAJVOoSfnYGXKZL4ez2e3NfStCMdwl2qcXreG7+yyc49ga4OMbomc67oune8ZrDHtudDx3CXYAwPtI+okj16Ko6Zbi7J3Ypm96N/rNEzvgq4nnngYDV0gHcpcY5HRb4vtUB53+uh7snseEn/ab9RdyPU7g8/NHYe2o9VrgbjepYpU7LxjymhLhqkY+b6sLMK6GmN32U90hC/3S5Xt9vH5eCKjyboM0kUTYa04LRGmXI9ZMZ49oTgd0ulQV3bp6AjS0NK9RrcZZS5vg1cWdEysrjJzDylC3BoFvjWu63sxTAO8tfGVJInk8kKITqpB29xNsDNvtghPW6jrIxuyNAWnSk+Cu7x4SWfeqS1hGGmFtswlvqMXxc5W1ihhDUZEJ35SyDA6FuJ4yIGK61vRlVfMvDq5bZq2d3SKfGv4bXmL8eF2usgjihbDtdbt9REf93W0394jfJPmJkLA9kmvb6tE7IZMauuTSJwYwqj99TodeF6LYYGCY5lIIYv0Vk0dy0c/8iB4p9qtm3ibQUbOV2NpRslEHAKO2EOMrXZ1oQdUWuDCZWC8JZpfa4FubgfqdNZFpLCrCsMofs876WZ7DSyxRE8ds4fzgG7C1Slox1W9EZL1Np6uPAMPqq61N1shL8P9Ei1h+GbQOByEmtXm+KWnUku9F/Blg8NEf6qM4/4eLIV+aZmWLcpKoe/Qc3ykjntxPEtFUa64TR5gFtL7NeZYgi1KLqvsz3rfSVKTG6S707dpalt+kjacSLPbWK0D9bJ3akUSblpm8sv1SvdsamdpgnefTrq6dYTVtKNvqHodpHSl1Gnm4tBFOJ8PRcg3QxFykAS8QBmOW/JiJNNmZbGWfYxPbbxpThcqMzz7fBAFDLPIe3cJCB6LG14X8UQTXH9FWPpBQuhWLwaEpuBT00wQDUcNQjAtTvQovplgehuu2pTaIfEqF0x2R1QBGXIn2T6uhbDJj6sJXu3PV0/hj3lN3s871aVwmarFuHLiA5cZ9cGBtnTtaArHuokrHznvlql6kmRrzjySuk4inI9yprVStTtXb11Bgm3xjuLSaW9rls+ubrVKj6McKIdlZXpVNm06EdEmujPYBupre7Rs6yTmh41Z49z2euZyFz30nANhzF2JzZCR9lVld8oR7sdDAd0pHu4kuQ08p0sKpTxsqYBzLSE6+foW1ZkJ4diR51PJFBgsU7oLkx58dsJ4D3Nb1T05iXcKOc5IUYQpYK+UiIt+NdctpjZsnym2KfjidY1XSHW4j7dmRCtqOV6rfnU+Ly95sKQaZuVLFehHFC9fEg1XlInJR9KQbWxT0Y4SFa6Tzkg37WXf5WZfpBw+rEXBNh1BjejWcDI5J6Mo0UtZK3z/TCqA51ZZYTV2JY83qCMrf7MP84OsxvTQEhs1u1/F0zgiXXb0VvQkdnRSFt4p6uWVF08HeuVQ8XTyr9V1MKiW8fNVub7K5kqk3W6CDlFQrTI/xcdS2a2GlmkdfhpvLHT3j7A5UXYisAGG2zfDqpPtdbzn7fG6isu0XurnfddYx/O2BDsP3eC5PdXZXTDsFLt2QkFOnWapb5bJNBab8xbNuVQe3B4Z9tuRrO1CW/E+I3nyLlYtHRZ1fHNFbIYR1sNBy89dIbuTyqveWMMOsy6IHK+I8Exza68iJgXBqc3Wg26bKtwhCntzx2yTSUvNkNxiymp42OBcNzQCk1USdLPVHRSK0BoQkyoLRndZBXdhlbe2ezoYW4a4ReeEGO7XfMKIidmve1ImiDVHdCXYRMbypDASZXYSZ1/XLXvyrDuPGVtbttt8pTORwtn3GoDLHYV3klGU7lIaEKvzRJZWLvyV43H8Rh4P5Vaor/SlSCBoHaWeSubbQ8rTS84JQeZW52iUM9PNp8aOg2DiI6cT5OkiZhdOxRJ9IjpRswJJ25rqJuPU7GidBWQ8lLIlnXfxYV+ONLvORBMg+Z0975dFbhmHMjwScL62/O5Kt5BqpTm5h+oMVZPRds5DZB3CdRX3ceZAwhVDxtzHTCnNbnqwTbCYUOFp02zaaBp0w+2VLYsn5FmQtt4+3/HYoPB5d6Yu2nA9CZO3Y1Bim4talO4BIDEQHN1hDYdJeNveyhu1Xnn3ZqjXV0U/j34ZNEkRr4umllfWYFn3vEtrpVrZSHedoPO5p+u9WzIAG++Geb3ui0Rfyc3BsLiK6CF1J/ipZcSXhjskidrtEx+6Xe09yS2HCsEul+Vmg0N8Ixv27u6L5Bl0oQLPQnZKT0J40BsI3W+y5F63FAJ1Lb8PwypDbTQ+wJKppFPVrllgcKZy/T1c+ZctFLqZUqExStX+NcTF3do0th7oa7JcM3loVU43jb5zyyne2RuvuGP+dlt5zrKOb2OaLMdLeblLtbTceoRorM46rJJNI0yXDr3yG5nNSAKQbTOoiZH243EX1MKu23C906hCXqsrBDRKJyedmEoXuMuZS+qIVi3UPikuVwTOstySl+0h04RKX4OksD1uuyGQ0jX2OWQCT2Pe6UxuxshV/ANHcieiLg1h9HDqLMSXjLUbX9K7tQodyvu2XV1RUzLMceVv11ntlQ7GRBacYL3MEOyZsdKayXZBIgYEArG4kwnWRuK5eLU5+OooF+e8w+4WovtHY7W/nsLC2OoBMVGDyXbp7q5ecUq2l/hOuMkn8UK0Z8JTnLOejOlSFdK8oIBsIhIJYZk1jgRLh2QZVvLxpqpnwcPpOOOzi2qOsXBSEIMuMHsNiaqVx9kFLnp8BzpCe8uX3dpUR4EMg022Smper05FmuuH/ZTR1VCFAiXF+i1mBR8XAxezjTOPS7Rg3fCrmlCiksry8cptTpv8gDh1XO37jevGA9zL2Gi3BzXVdnEldKVH5ke0A1mdlva5PfqtIzmnRhRvB9bjG0TRzkZaN4Y0mHdHMeKiq3ftnssHHddiPtVrAGNIWeVuIXLNUQgc+zzJCpYXR1LSs8w2u6sesm2p60wlobs+cREDUyDDNEvIzvLMAFtwaEUvB8+5eGh89ZZdyZEsddlHAkmrpVFenYqTnEQJKz3t8i5Oyv0OIXkD1tFlpiF1KHGdqEAYJDoWmXkcVcWx01gAqEa62u2E8BxtmzhLCquzlrRvtoQaocalQMO6E7HbbSuKoQyXS1HzrPN6U2+XWcgcr9Iu26cNpOvcju1E04B2cmem5+v6yFx3VaUfeKFhFVu6teczhxu7ux3XfIOleDguiSgwKFlPI32ZSSOSEfGS2mOGKig30FURemPu686CecIu9w3St1QwgoayVtkWQhyuYHQczQ57IrOrWpGjM+mBHYpHnd2B7Wm56nYHQlNkdBWRiCKs4bNIna4JO02hl1bEhbVwsbFh6XIzhC1rqRfL1/RNv8VySzc41HOc0ZI9+pIbMg04gqA02XVMfmsYU84MK9WzErhCQttgPEQtmJPlW1PWItiVv6Z7tnD6hpViZJv3GbrGQcR92riaYXPNtfRYlL6xQq204y+qDh8GLA+M9X2ZCFt0E6Jjvl1RA70G+7H6Th0qnCzaia4oo+86VXLv5N1o7E7rSfS+wlTGlam2EyPMLe1w3Hsy3kzYXsgGNkfumxtjtVd1f5IxjtLKkVRjTWXrCsT4dCVCvrs20TgR5tEQTERy9LRFLHSbDLVCYKPqoMkpLSnaxDTIEPXtBEm5WRBwc7aV3f4Yg4fopZCpWNEpVocI/CIXcCNghz0cNE6On/zUXPOgz5TwbcdsHD4MpSWdDv104AOSp+INVCpwZ5aXvlQ3DtWd1YudN8tTPrV6J9UJd6G8dHS5AA6bbKoBr5JrmBCIhFpqZ4fe6HZuH0x/33grdhiiA6QLbhXdToN8dyYACTu37hxkqeGrMU9j72rhDXNcYux64mMVx5an423n+9vTtnH25EnBblC051Q8v22walOPI3a+HQwYMykIprrrTbqIvQwRB+I0dc0VOfgE6VVLb70jkDudS768dVsKT4naoCC7I3BxQCnIkM/a5YpsdtgNyWXoppEjNlxWJbucRlAZR0lgQi0NNKj0pmp5K+wirsMeZU3laJii55ueeSud0EoGF7XJxlL5LHTxDpM2ARwkxvy9fMQ2A4p7GC5CW4u4yp0OC7LlCaerNIV6kBJHzImu9hSwTaxx7KBsvfzqdSzOyXWwkY18R1vmqYoL8ca1h1ZcXl12f1sjnblpE4WBGt1UvdA/qGyww7oK3tJNcpRx2obL7O7ty8ORt3niZO7oc7tenZsGdtYXREv4Ib1s0RQ1us2RYztSTSfQ08pkN6rX3WXJZL28tuC0FCwLitb7bE3rJnWnhEM3rqd2eQRqtfoGGl02yKNgSRy2CZJo/FWJUZyXY4IXw5u71LypGY8FUx2I6n4LB8VHfZPSfcaODj5U3hpEulIMSqMM6Fhamqkvp5DeL6Mp7Dab072zT2aHdgZkrfcKNppBuOMFtTvcd+uK6NRq7984ekezKQ+zKH5ADFRrQX2xqnGh1UCpw717X59SzWGrhHRIB4JWhTh5okkc+eHSLZvYXE+QjTY4U3TRCavCiqFBT9A4oOmj/NC/cKhMFVqHg3dt6+P8eKcCCWOmUOwu5l2icmzPHAIN72H6KN937I2acGaqtALpzsLZ55oxOQrscqmbqBelQPJIrys105XiSqKX1mHRPuBrTD5Beaq4PB/EgbxcochtEwbHoHe1XbQ1WLLYGYq15armvN1N+A4j0JUg5hplNlShOKNHhzLOrrlEutGkhqH2IcWPmnwYeVOkSAN0Z3CyKhFcK04rQduD3YqSD4wFsUES6AgZ2txms8rhU2uZWYhp1wzHC/O+gW/HfHW/o0fT9NDLuZg370Zw75aKEEKxNbAkTYgDDfbK173tdR653a/9OLnwdH/chJY67kqaU5fW6qZsEM85Qa5Z0P2qpcJtf5/okbkchd6LzERz/SzhTRPUdpOgnukvfRxsa/e0e7X6ULta+52EcUF4ueQ7eUnzjaZWG297Wjn8ilB5CFGT6TSh5TYuE6jlvbbTfbcF2ptS7buV46gXRo7EyLsJxkgnN3tf+K4El6x4dctSWd2IJkRGSUPT3Bqwa5XR3W5otKWEJEdYrhNxLe7XeObrPYVLW5wRFXEd7G+760Usk3HlHpgc79Jo2dbIpYBRuuGo03gSIYWpW6ghlsRFamTWzE5ktVFiyR00d5LlbX41jzzEwJTFaCM1Idi0JncNJubb7qjTctJ1HQDL/nBVSN0SVOsW+X0HO9rkmBelTGhDh60Ml+GsHBE7oRJsE/W8BPeZflHbDdvcRRZFQd7UwdW/UQcNPTqGWG6Ig59fcVc9dvdq35iQaUnbyIFjxjR3MgJaW6UPYxKpl54y7MejppOXeK25UnwWq3CbsA56YQr2UjfWrk71o48wY8uuAsS58fEZA7irEE6u+FSt7KlwhCOkaO+dc8OQ9XBCbFK/RD7Yh6EiYNEYahVJI8nLTaQoDJ8OFshSC/OIfeRzMHcW5daeVmBbCRVKDzc4ZRijwK1pNlj7irxprf04rIpimnoG92rj3OzPFlrJJjnBMo1EWkQpojjS47hE+zNJmZS59gaHWkFuHrUbFPYKrQ3pw23yNmJMab27xVYM5J95PpIYMuo9J5mgaqUc6za+gc15ydErhLT0aKAMP4/jVYXDBeIl+5ZDToPBB9zBkTtS82LkjAZriCY7aSURmH6gm2yHpWYm681V84hqc18fqbCidyphy9P1sMeHAUNMYnkb+1AWOLGsFW8CHXuNmDxd0VZ+6jNLR8bx5qd4EN2tQRlSvM8NFlcCZOfu+wQJQdbiuQ9HuDWsQg2p1o2qIcQ6ItOTWyO9dVSJkUEvMdMPesBxhx5dSj520KNQG4RGvZUVzdssy/7008vHl/n05u0M5l/8WmP+/vv/29fwz2/M389YH4cfoRt8fqz1+V8p8cvHl8ZPgQrP84Q27+O3r+L/+2nCp38+oZsn3J+/cpjPe8fu/QSqc+P5R30vj/P6r0Ap7/lrhPlwZj6Qf5xZzQfy6Xw083bWDq6e5+HP67cj5FnDtwM+oBj+irziL7//FwA/r7pqKQAA -->
