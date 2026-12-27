---
name: "rar-aibast-library-engineering-standards-advisor"
description: "Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/engineering_standards_advisor", "rar_sha256": "168ad6aa8e94fcfd6eddce8b31ac3efdce9366aaa64f4a7890b3bc61b88c3a55", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["energy", "utilities", "engineering_standards", "distribution_design", "knowledge_management", "field_operations"]}
---

Engineering Standards Agent — Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `engineering_standards_advisor_agent.py` and embedded as the fenced Python below (sha256 168ad6aa8e94fcfd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `engineering_standards_advisor_agent.py` first:

```bash
python3 engineering_standards_advisor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 engineering_standards_advisor_agent.py   # or on stdin
python3 engineering_standards_advisor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/engineering_standards_advisor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/engineering_standards_advisor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/engineering_standards_advisor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Engineering Standards Agent — Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/engineering_standards_advisor',
    "version": '3.0.0',
    "display_name": 'Engineering Standards Agent',
    "description": 'Give designers and field crews cited answers from engineering standards in seconds: vetted values first, clearly labeled interpretations when no vetted value exists, an engineer review loop that turns good interpretations into vetted guidance, and standards-based job scoping.',
    "author": 'AIBAST',
    "tags": ['energy', 'utilities', 'engineering_standards', 'distribution_design', 'knowledge_management', 'field_operations'],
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
        "upstream_slug": 'engineering-standards-advisor',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '8d68eee5e213a614',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/engineering_standards_advisor_stack/engineering_standards_advisor_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EngineeringStandardsAdvisor(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EngineeringStandardsAdvisor'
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
    print(EngineeringStandardsAdvisor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WZOjSJbuX9HES1WNshIQiCXH2uwKJAQCsQkBoqosjX3fd8r6v48rInKbrp7ua3Yfr+IhBO5+/Dvb58ft6M8XZ+jjqn359HLg6cNNf/nw4ged1yZ1n1QleH1OxmADXiVRGbTdxin9TZgEub/x2mDqNl7SBz54203P0bCtik1QRkkZBG1SRpuuBwuc1u82SbnpAq8q/e7TZgz656rRyYcALErarv+w8fLAafNlkztukIPRpOyDtm6D3nki6TZTHJSbsvph8SaYk67vPgAAX7fdtMGYBNMmr6p608dOv+mHFqyPquofhYLnrxKjIfGd0gs+vCr5FfmvrtOB0bRyN51X1UCrj8BIwewUdR50L59+++PDSwK+v3z688XLnQ68ejl9M8Hti5yDPyYdsPSHl9wpIzCpXoDlS/BcB21YtQV45Qfh5v3p5y7Iww+b//zPbHLaqPvl0+/l5v3z+8vzTxtKoF6w6Sune8L3nNpxkzzpl4+bQz45Swcs8aa6A7R5Yvn4tvKbJGChvz3Hfn7b5GMU9D///lIBCK/2+f3ll03Vgv3a4fn941NK/fMvH/MKePvnX77J6QY3Dbz+KQyg/vj5/fldLJj4bWoSbj7flBPzvlcbeEkdAOHf6ff8vEF/F/duks9vk3+u6g+bv5b81OdvAO9bCLtA7l+LBTYAK18+plVS/vy+R1uNQfn0/8+//DOxXhx4WQ4i7t+S+9ub4DhwfGCtd5P88uHVfX9stu+6fZX5z7etQcD832gCpn/Z7quh/pnsV8/+D9E5iN3uqy//UtxfLdj+bfPbP9Xtf1vwYRP+/nIMcsA0rePmwafNn68h8ttP/reXP/3xdyD6X4q5VUPrvUr4XDhlEgZd//nzbz91r69/+uO3n4YaRHHgFJ+HNv8rmX9l19d9frDg+6yff1wL9r+XWVlN5eZrDm3+rOr/aP/+cWM4eeJ/ew9o8PtMfH62m6cSXzZ9M8F32dgBrN/Z8ZeXvwPiKYE2g/c6/CPvbL4Sz+YQBWW/+X3YwQi2+f98/o98/vTs4XzWTueDfjpuTpKuPT5udECuQMH+aby3UxJw6wYQEUCRdN/x7QY8PZn4S2j9XuaJ2zrt8l9vM8MkD77MeXPX0AIE2kF7le8ANdtXuUn/ccP3QHLbJsCQzu/llxgGOgC12u4ZUHnlZWA5UPTLhs/RL0hjp4ufz9/4DBjQq9qnU/3fSzAwuHnibcIg8F3HywAqIML/Eh5lVQabKgTeSbz4B62AQ/p2ecrfABBJD/5N5avppAqoCYLjNVq+Tk+e5w9A4Q8eQBsHbfBxYz7dByin24CYqKbnHGCFn15FbYoA2BhA/GrhLnbqNzBVm30B6HyJh+/s/z4EwvyZKmC3VyRP8ECm4zs9sOQEXFD6wfzm168o3z0FhBbAD28++tHZ75puvk+1//q9fEXovGbWazDk+ZOlvjPNBkRm8ZZggD+ybhNXRfAePiAOXgnp4xunvJHWVyyfNm+12Fvidhvx/f3PReK1VVeF/SsN3H90zKdN3Pd19wmCoqSPB/ejVxXQ1xWQk4C47399Rdz9+r4V5OaVCz01h94GoP/z1/Oelo2WzyCJvKyDvmOEz1/z6rPzVuC8TfoXc17Ff6yXH/R4s/sX7X8Yeo/9TxvkI/wRfg6JiRc8g/v982lz5fWnNbXgWxgAgVUBmOHpnWXjLpu3wraDvkwBOKI2iJ6T3yB1ANMrMwVgx6ejfi+/hsp7GnkxKN8CwFFd9V16P938dPybX0E8lGXVbzowVPZgb/95jEXBs3LMn8C74OVTOeT5h5fSKYJ/WTHWTgumgYDqnlUmSCpwJvRJ8PoEVAIDifP8/mPpLr9+cfK3kP/ihCdxvKeQEz1jHpALKAhKQDrPsu5JsW+FJShGnSHvn5j7pX6CfKsin+fO10PpH3d9zXGwh199eqb6h82zgADHwZda4MPmS3X2WkeXAyh8f3vWIU89wVTw7+vcr7cRN3j54y9gvJcl/wRE8qSZJzG9qRv43zjk1We10wOqvGsigFR5Q/HMZZCe3QLq6eIv1AYbtkEzJIC8n5C/2eAbtOoNz99fVenfqvo/X76w0LvznlPeYILc+hUcQkMPgbgGG4LntzgEY18y8VsK/i8J9b4WMOZuj4PFCE46Pu44ZEBhoRf6eOD7XkC6KOJ4aBCC7xSKg3EHx0LMIUgKdlHXwxGXJD3U2e+BvLdI/gxYpEieeAjHgYkwRDFvT5HOHg9QMoQdEg93ZOCShIfjIe5QHvJtaQYI913JN6WeFgSHdRe049OEf7686/rni4tjYCaHdfzh7cNAW8R1LSXVSnG75uQc6Vt1FJSDpY/ovZ+7R1n0HnJD+ty6bfOp5h4dSvNuYjKHwzoxicnXN2pRBpbCxsW/Uof5cFDvebtf2vLWOruR5ieYUkbIUhWIL7EdAoizhRJy1BM1VvEhN1jKiR/O0ptyfmIguEHVHq/6S3IRWSMZSGLCR83bsYN/OQklpGiJgS9rLgZs2TNrOAVhosjG7mzmJzdb2H7IR+M+KxrLXurLdc5467RwOmfD6NLUyGPmLv7pwrG7Ic1Fhl0G+LpncQ6LutR/VNx5ZR3Mh082I9j6VTtrPRXoPtT24gzxBGE59twT95kMIWPL0byF4yJvU9daRPZlX6cU0VujlUHWLXFZs7vZXSJKTEknPdmqt3AqhQxO9Nzd4Sk69gs9FaRJZDsEq7AeGdQZkdL7ssJbnt9n2ZKtlI6zfgKR99uutCrFqAUFowR4z6NRIZ/udpw+znjrzrpuyRl8amaj7OyYsm06GpaLsufXZK+IuD9QkLY23kk0JVrkSWRoet4tb3Xuc816YKhaPCEduwpbeH2sDIXd92k/Z1UJFZUrJvVQSxonDlQEkVFApsIxhaJrpksGxTsCIgI7mY8RtTlWM5MkZkSu6xCanAnocEFlg6r7kR8OM0tRQajR+mW8qxFP2/hRHZPdoYjSwzUCCdGy55QsNA6K8JBpjpByGnpmSDJ/5X22E+7NI1lW1fHM9Xx7NIOZtqhOQmcocUiYkHT4sWdgNEGOnsrtbHL7wIJrdz0YoYgtM7TvIRo+qccrsRNizcrVlhXCwtlKfQgNTccmQ+sil8fRPfk8Od9P1cg3AmxkN1xNkPXEE/trH5+kCksdQVYXI7vbyvlaELlGD9t9dk8awSxkbcQvp5uqoLdBu12sRJTZRyHhjQoiPOQdhYlmDl09hEHN3jVP9ZZyuQlOh77v4spUMSuCPKP2uG2xTMTl2l6mXCYF697BcCyZV6DpLGGcRGwzZsemLu/dK/M4BbllIbsgtCwcC2bRC10pJkeIOWYBb+zpoL7mcLtqs4pdZiK9s9fcE0uDWaGDSxuyvSP5atByzEYJXUwKmD6MAiOtaaBEUAaH54iPT2xyGtaY28JxJIleRU8ZPrJCflMTLeVvTO47lXESeTzt92Yo4JoZlCh61lAhsezKnarrTlcD/ljudVHLjKhmb1TuX3uElswzygi5B06JB333W2NcJpphdxrb58d5SqztTjB0sNrdY7TY8ZCR3Pime7QCll6PpRln93mALs41yo3uoHfJro/C+HiptCtNoecIaWYfOHCG88KtM8S08oO6DWGOwfuU0cTrNJ6uWHoxaXvpBBM/OT1hk4Ej70jnJM1qMzwoN5DwrarmXsqbgW+6B0s5b41mIrQrJnkLjmDB4bzbexJzx0fXSEpzd6dm98Hds+XeM/aJDckHifJHoYQTRMnwXLJgiSD2uCyl2Vx0yH2eG3fcNe6jRsxQ35/TGjLPjbet28g1Gsu07WtX3/xdH9YIUks3lzOtEFecPdM5opW3+bngsdwIFomiMGVP0jAxCdaWk4IZrslCgezF2SojOZ3ZpRlDlhalLoKuWSMTnMc7jbQmbNSrKiD3GFGxzpf2TiML9zAOFF7lFUe1Fqy6Jrk01fvl7EgC47ZZu/NlJ9ud1mYJLndTPtZnO72j16OcYx6b3D1rfCRckFQe3WnQwzmgVrWKV4Yv7eIumg9ZDGpUSEnOxe4PY8aPPrH3ue0KxxQSSo/dumgDbLAQn93uJqXp1RCgCmmlnpzcnVKQdale3Hyl3EWVZltpMW+oqod+vU3ikhM8MWpiC5c17c3GWYS7xC3Y+1pRY7ZbRUNbKjKZsWPkSrX36JKTOfHKOdFlL5geSaDMkl26p6Ia2FoW+xm53M757sBuH94lG+v9tqHu+tY8g1SofJ7ICjYYJiOyseUQH1ZYURIP5SJhH6T8bLhRjmKJOFQJy1fQdmqQ5GgxzRitK49iUQTDFxcxe+ukba+2bcZBsDs48ENmTU23iAt/0PUMU83+1N9Ogy9fWvHeSWzmaGmFeAeYwRjZSumR73mb5HE1OO5pRG6WEPdNAlKpc/soVoGL8aG9yb1EpGgLu6FKJk2PEAV5sFOiQ00dBBoT31HhvIgWKTL6eAvQDLYJGwsUC6H3IKvLTKNDaeYTEW4qQJq7U1YL6zw6rcZ6io5pPGodFi+5xL3R5AceocWTGBPnbTuCCUyyDtkhShIUvhmZQGMtut9C8thmOLk3c09BHnlsjBzHxOGp5g87ZPVzJT2n8drVA29rD13j1Z1fWlF8VTgaXLgC5hqHMwRRoy80/rbSEQq6lBCxBdQ6c3s9OkkiYO0+kH1qckUj6ea8u7kxVPvdFklz9nBZhfOdjSTrTDXcXW14piIZUUEOlPzIbo6x229b9m5nQZSaD8kwbDuvjo5xIPmrMcDNfg6ly902GU1TUi+WEFpAx0y4TJet7qB7Wa2N4m63OkaKiz7c4+mGYQKI0v3uImjYlF92QrPER2Yl5rM0ovQZn2iaxU61ht9Gc3r4ZCpe7p1zFBBQ4OwF+6YXxqGQ7Y5qDO24FwREB4fe2EaPa7BU9GzchRnjoonjVy5CkB2mZHFtW0EslXXOhKezIl86CeF2GZldyKNzCwVFZUJwqktHbKXbRBb00iDW8OoMwRW5AzenraGeHmmz5w2dv5CyU1ChOIc3lKpu96g9CEpVkrLlWwmJWt4hwtg1X4RjTYr8dmvH8BB5B9qDfEK+CE4PY7ZtjYkvxw9oPMuaWqQafsJDpMmglk0oJ/KWWTsC3ricxa0gDPudgjFMBK4HhIzmMOeW2RRO8mpUS3jnY3Qd4t2NwOeIlpZ+ujFjTgqzbdzaWEoGLMKSKb7eL8NZNAxwDmDBsY7EqbFfnZggqHz2ZvqC8abFcn2mrMXxKPbNeeU0fjpw4G5f6Yo8blWehzRExGVGw8hMmJkbI+GxRw+OfS5lA7NEZxZAahZ7vsMv1h5mRJa5lWKiVTiK3ZXTpF2nazsl3X3vFwhTaycAvioyA2vrswOPTVpllHcKpUI4bRMMVfCLiJ0Bocynud7lUUHrqfwwaYmUUKFUIVI0jeBUgxQzM0DGu+NVWAzyUJ+O1k2vb70ExMNU0pJH9YTmxkFU2eJMcbHTPHoXq+ZzMcF15PuyUJq3cxMY4Pwxb2vt41YXYVlD557jtZJ6l8nbMThVwuLxiMoAx3Tl4aRmUesgF6Y4q4tKQ42RmBbd7CsdVtR1OW13/eVQruKWJYu2KgYyvUrcuuA5uJVpi820M2MnCtxTiHzTsNN9P/O43e27IZxoLZEb5YCq0qGPYHenhU6oIDbTrHeN9KEcXFD27qln8sJx/bvXJHIWbA/+Li6Rcdid5VjBXDm+GDnWaJxyVVeC7LLLlczLG3Vkaa0eIPt4vm0tbxbno3l3wvqUKmxQ7YM1N2IzsE1d1bjRqjhXrbAJ3cIsawShiIgd6aV2KJBHH9ZHbEcngUER0T5mCpgZHjKtlYJ5KyBGvWv7XbrEMnfKcz3lROyAtjqtYKjqNDw5LYZNCshU6JdCbM2GZtHzfLOyHrlFcoN3Mbd0K38q02wgD+Mi+XfJxxLUvffsCYNkYU+x+AlqvLNP2acR3Nc64rrHOs8Oe3y2tylnZaHM+4aaUOqgGZWLev1DBiXSOWjda38WJVlXI+GWEwkzQ51/DWd1504pjK0TpmuBSi+C7j1UzHfuHOo3bEQoJaADseSLNdZZfW2vMz2giDY4lsvm6zKMpi7kiHU1wttUinp+5R3RGyAiOWWQ0sRYnBr+VMWunTExQg/LVE7hZRqHcM7nwIEOV4vzkZhvjbNUTY5BqLnl5f589hESpXBPvj/Q3d5PrR1z4MWmfxiDdjTcHFYP9Lk1hvTYq0LgtZpJki7l9vaA+Yp3fHgcM1ZHHFmsCeGdttGpYZQb4bqPxXwY9zPqE4+Cq3dSaoV+aE8EZornvmyFbYoAqm9R+7w+HpyAgVDUxbzA8rYxIm17Tm0FildpMQLYV2QmM+tAGZvr3g3kSL6AwoPzGZleofYxChqr5hdL11NLXL27WcU4SyFBXO63/j2zMZ1Dhyu2eICkSMKJDGR0mJlEuXG5mWZK2rGwOh5MOFR4XKdGokLNoQw19ZsR18U2exTkyV0XZb9LMOIqpTyD+bTbO3LhzDrWezQauUNYSkcvZSsMikr2GgFGehzFtYBqsbCyhPcfSiRernaGMtdHvNOvYWqM7umwBbcyO3r0Nw5u9IFwjmsHLjVIViW0NewV2ZP2aZyfdspw1M8rM2L56t2OKjT46HEPXQ5+fFHOoxqGnmHQPZaqUAirJ1J0uUsmbw19C1J4WlTxMs6hSerQsKVR7iHuU2UYmsQ2oTDp63O8b1ISNZym3Y7ARw/eOFjZFeOL6FTDkTeG03q2/N2eUmHkHtS1iSOcqWbNaTsIPCHvejdcIJap3RzJDxk1wvSRa81VxGBiLz2wy6HA5UDxuoLvw2TbG/xVPV7OfHq/h9nNmziNeBz3E33NTw6tXkmnbrxQhdgDLIU6osnb6hw2rDd5geFHMb/eLzmG0oLNqK3n6bHCzcf8Wh53hhsb3ul0nGtwf2usFcF7SZlWGlYQejZVwRxCDG53t3RG+JPiaU3IYd105eUjJA/NeoTWB9Mk+dWaxxRBSLbW2Ksy5jmyWtzR7/1EjLGk3QbVybwMts6E0n63lBUWqsxDn1zUOVxVpQ0CjkjrCt/e4t6EHtpxuXt3Gy1Vc+uTZ8K7+7alyluOZhGpwRkf6glzv7fWcyMSgSc/GKJy6bE3tzOu4krrtjJpkMhW6VOTb4J4Tm9XmGKRheLafEUGKzEj7MIP3VAIXkLOCn9MroDjQz+pLikPKlXskp8kowxHWyTZ0Sf5I3Q4D6NLWZF84HZUZc2ihJuoPEHb2xbPbNNX1qOiQ95uuJOVTNqofHS4coqmB7pcMghbunpZt2thyuBkFV0/2lN7U6N2uIWIFtxqVts8WFSwUYuVIz2MBNe8UL53hOpmi+CdfIUfEjLXqWoeMdOnTh4rKPQhK2DCYyL+tlNlDE8bxVtr6gYuYKd7bNZMzSGsUAa9hPeDdE/ki0U0BmBErKqgkZ0iw5uu46lQ8DpUkSJTHJjSr2Ihl/RduIJ4Uivfg4C/2UOq7RuZVBhGIeTOobjLdU2TmwIO06N7RvRtLaW7vBtgfKJ6qkvVQSCGqS2vC0Rdt7O/XTgyVcUHY4Xy5aqwV765b09ETByOcyuN8UyYPOEJJRmq8r2kWGhdL4TUN6jQgnOJxqmeQH0bqs9bGz4KI3pvfFrSlpaWk2mr6D4keJ27oNnoKrmLyCUljAbrHIfxOK0SB8XmVBB3UzKQQpEx4kxHJM5J/dzkFn1cbcsmZ3PvCDR6pdpT1Un3h1RqCztOaLebnO0+SivCMMULhOosSx+XneQw4l7FLuDAk63RLS0tth9GfAZZn+QcaekMXBjXK6RgGYp0TTh4+30jtsxSzRoW1v1FzsfyFobMAMf5tsG2HJoO2XINoTJt2jmTOEN2eOlxhNXAOOjHyM+OjMjnw91I4RFaWqxsMaoyyQ6/E9jBuA3xBAvxjkdTRESz5ihH2Xw0tpTCtZ6gD7s+Xi9YyHYhgnMLdTmRcnsar/K8510bdpd5FpTMPhYYdnaa8xgT+B3Qn0ju4h2xCHz5gK5s4QeUvuaNmZPbHXODRJEVyVQ31+hcxFd7mGH3Vo2Um21D+PLgPIoWl+jBXhzu/Iju53nWDz5ciuVtrpSthRUZywu0m2wDzr70Ww9wR+HgTHY9evHk+WP3WGckQwmu0kHxoMLaNCNHWUhhQDv7dSLXtqmxYowSCDUIkWhbaQ+4+gqptSB69yQrfUGJRzGE1PAoWRW65lMCu1B0D9d91t3qniTx0d4JFjyDSlIOi6jnWpEsp7mj4MDGuRTiOM6c01Zy+0cbiiRWyJRCRPiAGp4Y0l0dpqejg0GcQh8JxCHlB536gAqGWF/JAtRbNVmYILYno6GVMzUjh36rGDe1Olh3oiTtPhqGg3BEDd1gHrBkSBWuUgilIiQCi2x6mTjFZ5SconcYAx/ud05cIEGD6axbWzRLh3MyERWlUsVuzgeFgFoFn7hYI9JiF55LMwf+Q1MtuF9umU+M7N6ms62xXvxsUAqdlauizmHa0ju4pKGddAPXYYh8bM38gHm0UR6JY0wg/O0CD2y/r6BDueBCRpAo+7AfKZ6BSsrogiM0OQEkp9ldrw6Hw9/+9vLh5dlgeW9t/XudwGfb4P9Z9+Kt0fClAf7aXwoc/9PrXp/+TTx/fHhpveSJ5rU10+VD9KWZ8UNj5tfv5P367VcG3xozb/2kz68N+rn/0vfrnej547GXt84qmDb0z2b2s6n34a9N9myGJc9elDs820ef337EAd4+f3GSB34UPH/yAvA/G1mvLghy//O3n488NXrvowJF0Gcj9eXv/w1kQ/DWASgAAA== -->
