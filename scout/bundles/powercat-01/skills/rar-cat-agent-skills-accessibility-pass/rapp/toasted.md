---
name: "rar-cat-agent-skills-accessibility-pass"
description: "Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/accessibility_pass", "rar_sha256": "442c37619aa90a9c8cfb6967d46b57a26024e8b5b147a760b77c3456c196fdd3", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Tim Karlsson", "tags": ["accessibility", "documents", "presentations", "powerpoint", "quality", "scripts"]}
---

Accessibility Pass — Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/accessibility-pass/
  Upstream author: Tim Karlsson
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `accessibility_pass_agent.py` and embedded as the fenced Python below (sha256 442c37619aa90a9c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `accessibility_pass_agent.py` first:

```bash
python3 accessibility_pass_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 accessibility_pass_agent.py   # or on stdin
python3 accessibility_pass_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/accessibility_pass_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/accessibility_pass_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/accessibility_pass/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Accessibility Pass — Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/accessibility-pass/
  Upstream author: Tim Karlsson
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/accessibility_pass',
    "version": '3.0.3',
    "display_name": 'Accessibility Pass',
    "description": "Check a PowerPoint deck, Word document, HTML page, or Markdown file against Microsoft's Accessibility Checker rules (missing alt text, untitled slides, headerless tables, low contrast, illogical reading order) and fix what it finds.",
    "author": 'Tim Karlsson',
    "tags": ['accessibility', 'documents', 'presentations', 'powerpoint', 'quality', 'scripts'],
    "category": 'devtools',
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
        "upstream_slug": 'accessibility-pass',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/accessibility-pass/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '1eea90ad035d00d1',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio', 'Cowork'],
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.471, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['tag:documents', 'tag:powerpoint', 'tag:presentations', 'word:deck', 'word:document'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class AccessibilityPass(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AccessibilityPass'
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
    print(AccessibilityPass().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+V6Z4/jyJblX9Hml64eVietaGrwgKUoOlGGope6GgV6UvRONI333zekzHLvdc/MAvttmSiIZETcOPdcEzcY9eeLO/RJ1b58ejHSYqW4bd51Vfny8SUIO79N6z4FT59euCT0s5W7UqsxbNUqLftVAN58XNlVG6yCyh+KsOw/riTjsF/Vbhx+XFXt6uC2WVCN5SpK83Dlxm5adv3qkPpt1VVR/0u3Yn0/7LrUS/O0n1fPWcJ21Q552K0+FCloKuOVm/erPpyA+KHs0z4Pg1WXpwDgx1USukHYgt7dqne9/PEqr8aVX5V963ZgRJrnVZz6br5qQdeHNAA4bH9duWUAYE2rMXH7VdqD+zLoXoHi4eQWNZD08un3Pz6+pOD+5dOfL37uduDVy0+A1ce7jy+5W8agqZ4Bkw/q6rCNqrYAr4IwWr0/fejCPPq4+o//yEa3jbtfP30uV+/X55fHnzaUqz4JV30FgAMVfbd236Z5XbH56M4dUKEf2rIDduj6Fujy+jbyu6SqXv3j0fbhbZLXOOw/fH6pAAT3YcjPL78+zPL5pR0e968PKfWHX1/zh1U//PpdTjd4t9DvH8IA6tcv78/vYkHH713TaPVFV3nufa429NM6BMJ/0O9xvUF/F/dOyZe3zh+q+uPqryU/9PkHwPvmjB6Q+9diAQdg5MvrDXjmh/c52uoelm7phx9+/Tux/sPf8rTr/0dyf38T/OZyH94p+fXj03x/rKB33b7J/Ptpa+Aw/zeagO5fp/tG1N/Jflr2X0TnaQnC6ast/1LcXw2A/rH6/W91+68GfFxFn1+2YZ7egd+BoPy0+vPpIr//Enx/+csf/wSi/1sxejW0/lPCl8It0yjs+i9ffv+le77+5Y/ffxlq4MWhW3wZ2vyvZP4Vr895fmLwvdeHn8eC+c0yKx8Z7FsMrf6s6v/V/vN1ZbkgB31/331a/RiJjwtaPZT4OukbBT9EYwew/sDjry//BOkGJMh28J/N/5ptVo90s/o8YAhKrP5/ScgPI7GiqPEia/DbFX80tMvrygB58iESqLh6W8AeaEFOARk07X5InSvw9EiqX73kc5mnXuu283++9Xzy8N7njfmhBdporPaUD/gB2j/kpv3rSu6B5LZNARXu5/KrO34EVgA+3T18I68AXQFI4d8mfLR+RZq4XfJ4/p6aAAf+w15A988laBi8PPVXURgGngvM2ycPjr6avKzKcFVFgKDUT37SagWkt/ND/gqASHvwM5ZP6o4VUBNwHLVV8b17+lhKAIpg8AHaJGzD15X9oB1kj27lhQ+LgT6AhV+eolZFCDgGEL8x3CVu/QamarOvAN13W/zI/3tTHJYPrwezPZE8wAOZbuD2gMkRmKAMwunNrt9QvlsKQC0efvoc9LOx3zVd/Rg1//m5fCIELg8ofzpDnj888QdqgPO2Rff0OJAKsm6VVEX47j7AD5655fUtPbzln29YPq041lixT9l6Bnz5GRXv4fMMZvNnm3xaJX1fd59g+Fu31zjtk8F7TSvYd/vfnkB/657C4Pcf98co/K0GcQ//JPuNhk+rH2u2nzq8O+SnFfqKvCKPpn3qhw+Pe78+gdAFndIoBTb58MP9u8GeBgmDj6syvD8SQPj0zS4Jg2fe1MLvFgVgqgJktAfR88qbV2+FYwd/7fLFjeM2jB+dvzy17V7rGbhx+CYbcP65/Gb194jwE1BUPbJHV/0QqQ+LPWz4ZiJg2rKs+lUHmsoezB08Fpc4fFRx+UPdLnz5VA55/vGldIvwb6q32m1BI/CI7lHngagA+blPw+eTOwTpg7XH/c8F8el54+aPwKmeqax7JK139p6IgxbAeURaDFbMsAWJMCzjPnkq8UxyAD4IthWAAZJ18EDdz/UD5lt191gPvi0W/47gGbAg0wTVp0fcflw9FvaPq29r9MfV16rpWdWWAyhIf3/UBw+dQVfw863vt3rfC1/++AsY7+XC34N4TyYfn8q5XjX0TxX/QicgrQ2bIQVp9oHnu4Lf563eJvvnE2f/Vkr/+fI1X7xb6dHlDQMIzN86H0wJA2cHE4LnNzcDbf/73yLsp9D6Ur/5wGMISGnYmgRjCALzcYpEGddlEJfxaT/ySIakAoL01pSLkQhGhLS39lCCcikS8SjKx4k16aMMGQUBDuS9+ecXvyqK9AEDC4g1TTFYgEahT3o0jSABQnk4EqCkzyA45rkB5oX+96EZCMB33d50eRBXt2EXtvcHc8A331T888UjCdBTIjqZfbs4GLJcGN97806CJISeEhjbXnllg/Xovr4QEE7iNslgxNL2tm2ufWts9uJ5t/V1+TweCBb4hNLe5XPoy/Ts4MFhZDf8zsjwoGnq027G9POIMKqhUhQUVm6UejBMuTChAALKK7Q3u8hpmjHKtb6frKbUhw1Mmp6srG3LXwul3k+D345kOKtdb66NyjhCYUu0R7wUkVm+k4cCHu0oXay2o7tGPifFngx2YUPoYbqVHVcnDFDh1NmxOKHJvWS8dJeKJla7zv5mCQomyFYQr6cSiVJ3PqJJHHgHi7rhmpZe6vw0WZ5IzevCwy0b95CzhNv2eh9g+9s6vO9Qvj7YxV6+r72Duz1SWb+maAYO8bIjMN31Mk13yW5WZb3oE+9qxzmcHJ1dYpYufp/yIfC4/e2UMfjOc/R8RjA0Lc/QgZIrI4tvhespizqXs0jxDq0pWIxmkSbucMjJuRDF08LmTS25XUSi9VDDk7SiMwvKjCr6Ri7zlnUKN1J2BUXD4cIsHWaF056HCXrMKdRfZxLXt4zZlEM/9hxW9lnPSJNJ+uvTHr72YmMVu8LwF885EVHoFaouiW7UbYZDaTkgQG86JQmX/VhSRKtcumOeiEKkDXscZp3JIpMOEywjDmMiwqPp7E8XVEJk1nbrjpSbkcrkao4VCSVH5jI2SIILx0EuEwXbq/tDU++scLYnk8uPudwBJ1xnuVXN+SCYbc1Q14LO4RSikeionOxLiqjx+eafKXSNQBdYKO0yE4Mr6Wl3yItkdtkSytQfp1tk3yX8Dq+P92NTQZv2HFyJm00zy1pGZVo8N+pwKc6ASlTzxJJooyi6Qa1+i7kLGVKkvd6kFcHzx9DX5z2FW51fD3cd0txgyUNNK3l9rAlRpFGnsBy2ihO9MhBL0K6N35mxeDVKPaaEC2vsuFy0UUmxzEZF7qM9Xl1Ly9vDebvNrKmebjpncWaxHbv6wG7HHbqvthAnn4JLqXIHouIOJARBFENC8EltF0gD/whfpWACISokjo9pkm0sFqtPnQthhzi1zeQeUYQ25GfB83i372LUT6IOv2v7M4ts2FMzKOOhr2T5eufHbXs9XWoxI2JEtzfN7XL2r7IkIXYvYPU+2dyKOOOuipVtcMLSGcnDOuZIbzZQTl5g/pofqq7WbXUWoktASAWql2aHZlWujKXKD83tWHPtYa4gSGtEJBKLbqI3s32VulyMK86BBhqNu4SZKRaynWtPDxN0KM+yY+zW5iEyfEU+zEwtHraGPl4aRzamdEtdmAu/Z5U+w7ip3WDyOJS6TQ624dRUAGEnA5WItLvp87JV6u2J5y6G7bdxnrOQ6USnG4Fi+M06+2avzc6JXO4OxU/6subGC+4Rsr09imInQgZ6UIb1heGVvHCXgjZrNLApadfTtcTB46mQO8vjPH7jMJ2wK/YW5kfTJt/fC/ZQjcZYGPsNdGTwu7eVJvFqctNFpSVWFjLa3++v/Gm8H6ZzyAgRfTPsajNBOK7eb0XF2iWig0roaE/VsJ0jyJNNedHcEY1uwhDN5r3bZKZgB+g5S7vTuQV66GcZbwaGJwXhXpv5VceVuahKT5yQONw5W0TaDcu+SWOwPhVhnR7XQ747HM5jeKxw/FIxU2aNZ/VYMLmMFzv45Pnn3NZPcik05MIjcdZkVMENY3yNIXteOjU329FkRqk/7Y1pkwr85iqsObdbYrzkGgfgdHEOY4RF7w15gYWiLvJo7DcR2tGGd+lNqnbRBbDgZZfmuhzKXTQ5cQi7JEeeZtPodYU8mjSo7fHQqQhC0vLD1KRoQprdZlepanY7RdJ6i3KtHEbRMGV3E5HW0C2xaLbNr84QFBpbFaQSHWjPWG71jO5b87bh5dSi7QjGmzhSCMzK54aSddO5mdEG3ciZiFSceobgqky9ONo2GGdtSDmAdh3hoTLMl/i0s7mLS1swlOoTmtjIxdB1nIXowbLWo9yJhdPHdjdwjhFnC4QtApf65cHJwqqxTqU/WXVw4s0tv2HlzTLkRrKX1Xlf2n69rg/T/aDW+d6AjQ6PmrJG3TRSG3UbO5bLyAJy4W6yKuP0jk36lMz7vtXqwLT1bSWgvpqoduQTAUsPyFlWtaHEqp0RY62iMQNLH8TN9U6rsodZDYZS9ZQc7tXaoG/o6VpK1LqADOSolj6Hz9W45pU9zrXaRvKxVBDjgOr0WOInL3IxVc6MKsfMyoNtrlhkjIv3DXGaBStvFD1GR47qxPh02hpTTvGxZZAdb3luVhrOpWrODnq4MbybdV2b3q6RZIRcez+ydadCabtRgnTKwsMJu6SXjtDow8I4i0wvkdMVhz0uHksH8LNA+Brn211WtlBuGAoDB8NCn+VZLbF6ezmCsbia+264COfAM2+zJDV8KNMbnmdj5xRO8CLl9Nk+simzd3ZG2sA17wZidVqn1nl7HH1G35w93LPW+Wz3N1NdXzOQlqNOodPLhm99U4/cjShpk5e7VCKJRtifBD+D0QuUHbdy0myqrIQlj+x22I4dmYEbWetUuCDsjig134KeNrBzTDK+Ad3066kQRYY200VN5KXZnE6ct2mOCNPA10CjN+5ZT6PRueBEO+2DHViZZCTMLU26xrGdburQkSCot3JSdqV0CkZfwQn9Sm5OjuGQ0tE3Rl+7ddMkB9yC84mvnBxCgQdBvx3NC64cFcPM1zinsr3LFYdEFtPNOOh3M1U4OZ1ogfNPs2TxvK+dDL3DaHx37dQt1bNGmNe8ah1hWdnZzrbRrxUxDdYukXbhGdvGslnvOiFVxq6F99kuhc6TCuoY4Qocazcus6TcQWFZJPm0uSDxDhTZu41jOeP2RK63or6xTqFGJBW5Q0sX1E63+3UR7wglmW6cKVd+wmKTipQDlxSLxpwvg3Nxx5GBPHK8SM55d+UgeVD3mBV71rKDNtlF7rVwRJV15ghC79N0PpKCSzCNP7vIqKBdZY57scttJZ8vG6+Ij7jMDwzTHHHjsMv0DlWXdBbzAhApr/lY14+SUNXsqGRdene5QGt5sReC9hSDnBH1ecuIPhHTwaSNWgEh0d6zC8lQt52r2hxteqw1qLtGQ0+XsuUv0dkR8K23ScNLwGQHdah0qYTPa96VsUI7ObgET2YfV5F823L4uO+Ga1zocdQgeXSwLGNwd2Zr+6S1WFIik+RIOSimYq2xz2z7iG9CcXY5XIFdyj4f7cxgTutD7hhlVNh5xkOs72iUIYhLafeJYFdBia4bLk3Zoz6cPayMDHl3nj1dAQWUpjDt8ZYEkEUEV2WRinNpztos8J0TeMLFECU2Ml1FUdvdguE4m11gteWKO6UrW3ZXQk2yc3KhuazVeSvJ8/FsYWiOlgrc227LnDchIVgWmtRuzOs7rid9ZR/zil06yhU3aeeyjBp/b7bG+lqXHaqwglPfDn5yEgRWStaCpaOi7WSbhdt7zA3VmzyvDqriBuiQNQ0zEdLmuLuPGOKrvgL1eYfMLHGNTuc74thtLu/W0nI8bmtWTE5bpIgRskr2NZkX5cUVRdeb7/5+3VVBtHjtLS2beDgrJHJuTmIXXSvjoAVEwQme4PDBzfQlN164irCme3/C3MWbM8/t1YFE5wKzmWhPdb0QYW7pQ9PR2+PtgqmEibAjNkvE4gyN0Rv39Wlhfaki2IHYMjt3uEMFS6pY1UfyfePWKOQYaF6Ki3K2tiew7haQtpx6xTXvyw0nr6zBW4GUp/TctH092SZ7cbBRYsBG5SRc+G06EqwTqdDVl+GrqGzvVO8dEhyXrSSGykwPECnSsDNe6iG76yg6YhlQx8EMXA/q2mp2VI3HTSRh+2vnYnxNyhjluOY5cxOc6LCqPDuudiCNlBsSGAKLeJQsOBlxqpF2LGckHShcRfE2C/O5N4Fz+xrkHS7G0hrMsT2WG4gAy4x562Zm61TqabwVRhHR93Yp9qF5iZFsYgjXtC8RXIROivfSTcrju9Texjq8BXB671qqO5FIccDlTtK2iRpicTspeIlbwp5YWxvZyUDZG2zRe5jhkYj4W+leEIN4d8ZaTOjArigbRUEhk5fwIKJ817DbcuE7FhWy7URBPE+RfanebLB0uaec9PzNRRO8i1XP15sLMfkUSlrp3NwkIEJTaE/YOgsWZsgt5lZcwT59Z3vqmXaIPkr9BFH8Cx10V7UqjuTeZjWpriFPEhHBZml+K09JGFUJfw/4E9jpqaHtabvLiTu5kB9O2zjI6opHabyvxqBTJLCP1yfqunC7cbuzkYCObVeAnfnGODWpBZEmSJmabNx2MZbLTu+qnvDU6yWVNpuCA+L6C6nu8puJYIC6ybHva/QcRFLdTWcYvslZkitmJEvZ0BU2NVPCuV8kvFtPCu34s8RNLhvk/nwFBVJyuKnb5hCjsLWPie0xjN21Si3tpBVMdSaq6R7GBxrzbUr3GZAPfaiEW2TXUFsLvreKTY1rApeYCiFztqcQ2qPubXhFxEYY5vZueAfYHno3s8UquG55XzKuXGQUa5O7oCNr3puIOrUtgoX0BRRha1FFrvdQJHhDuW54OpsbscZbUJLZnuNVFjWxRy7EoSwlkMg49SHY8XpuiG3BLr1EjSCoEj+C79vsItYRveYGL8CO+Q0jNtC1rW1s01Y9rJv7Y2bcCbDQO6RaMfAux7NciPDbndTP0bGOeqmqWPzGFfLmNudTM693qo1nl6MWXOLL1kJbEKOb9gBJtx4UXFrmIjZH8o2zLZL9JbhO0nDN4Nq/OVvlPJg38ybOCdiFbsOWuqEyq1sQow9Dx+SCyhD3A+uJfErvL5SLTpwSyDQO9ggXR76euEKiedcDrEeqHI9HnzxvnWUdEgEDHT2nWrNZ6LsGHWqWt6Y6uDEuzLXdeYzi34G6YHPUUL1IjEUEt+2ggKlgDOEglsJLYXDSlBd27fZ4D84TjWTZ4RKi6QnnEjjmqXwHy7Bdx3DqucHc0If8HNw9jcHDSNx1th/PLYPuSl0qKn1cqhbfQvhlju8FfVsrwyLYzFLDy34yTrHUIvSh1WDe8usE3bTW9nqTr3YS++pmVLzQrQXkTJ+sOfKFIUydfjm59X6/tUSQvPzao3uq7/L7cJFJDUHSKWKQcTmbh/5mxSkcxKHFHHsTqsR4f7+bXeONxpG4+okeGXkSKH0vSi00LzOKbtbrgzriu2a9c6kDCBP1el4nd1xBZ2uJxN7W1hhFFKmo0rlngeQ1jVOhqbbcy1J+PqwJe2ILtLAhT5nJoWRa+qQGx81ene0byWiUvs/8Xj/7Xjsw+b4xNMm215uG5KU1MjgWcW1oJvelG4m567I2pBzSbzzcHSaKmmo4QUhTm5LK8s4Xt6nAHl/tnQJWLKbZu1VH3LZbpLXJiTzeQW3vOhi13u1p9aDe583OS9iLmy2Z5FiR4mPHQdmRZ6vzJ3KTCTGzn3lZkrsTP/HM5kqgiqNTTRoGI6ufbifiYCeY5Pnl9tCluLCpYWlYWrJEMWM4noYS17lYmg8BpZ/EdbWkCLJFU82CnCxiBnWDQgccyksjCjz3btTw6CDl2UzXt9BVs4wq6QRuQbFiaj4r+Zkh0oQg+RG7jqGuvEUF5Dh2ZEpbW0IHGdrD1HGUAjhT8hPTQdoVxQYEWhd3X8JjWhWiwYFGz6bWg++Zd0H1sW0PXePy0sIkeuaPHKI20DUvJZgi5WRXki7u2yEtzGg0BDucRVEI5VgljobIGDJ0BBl0YzIHXtPz4NgGCpYfj452v59a/ZyGxyxT92uur/KaQxqwIMLKhk6yEG9U7jaIHE1m24A+HHthUMEeKNqk7LwgxXFNX/uR2mukGXpzpXL72gVxPeyiuLvu15KseSrXJK6tkELAoWdSFS4WvNxVkCEIQWVdc2vhEpkbe1q73k3M2delf4HhzRjh1VGtksoRe/7uXK6n+E5LlJ3Mh+OIsSz7j5ePL4/jmPdDlX//ov72+f21nh/fs/+ffVZ/+wL+9ej0eZgRusGn51yf/isQf3x8af0UQHg7H+jyIX7/tP6vpwO//fvB22PA3PVh8eV5jDv1X4+Uejd+/B+hn9V/HKS8n70/z5YeH+zL/u24//H8OK2vH6f14KEZ3Pch7wdmD6DvB3cAH/6KvAKl/w+KEmLhoiUAAA== -->
