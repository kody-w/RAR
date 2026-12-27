---
name: "rar-aibast-library-public-correspondence-response"
description: "Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/public_correspondence_response", "rar_sha256": "dd58cc1d3f5bf8afdb7e9f8af79ea539b35ce9a47477a1ce6d4f920d342323a0", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["government", "correspondence", "constituent_services", "public_works", "drafting", "knowledge_reuse"]}
---

Public Correspondence Agent — Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `public_correspondence_response_agent.py` and embedded as the fenced Python below (sha256 dd58cc1d3f5bf8af…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `public_correspondence_response_agent.py` first:

```bash
python3 public_correspondence_response_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 public_correspondence_response_agent.py   # or on stdin
python3 public_correspondence_response_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/public_correspondence_response_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/public_correspondence_response_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/public_correspondence_response/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Public Correspondence Agent — Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a author capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/public_correspondence_response',
    "version": '3.0.0',
    "display_name": 'Public Correspondence Agent',
    "description": 'Answer every part of every resident enquiry from approved precedent: triage the correspondence queue, break multi-part letters into separate questions, cite approved past responses, route unanswered points to the owning team, and prepare a reviewable draft reply.',
    "author": 'AIBAST',
    "tags": ['government', 'correspondence', 'constituent_services', 'public_works', 'drafting', 'knowledge_reuse'],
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
        "upstream_slug": 'public-correspondence-response',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'abaf5faeced9f781',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/slg_government_stacks/public_correspondence_response_stack/public_correspondence_response_agent.py'},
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 0.5, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class PublicCorrespondenceResponse(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PublicCorrespondenceResponse'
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
    print(PublicCorrespondenceResponse().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WbOjyJLmX9Gcl6pqshIQq7Ltmg0gEBIIxC5UWZbGvohN7FBW/31C55zMrOyu2/eO2TyO8iEFEeH+ufvnHh4n9MeLN/Rp3b58emGOLGOYLx9ewqgL2qzps7p6vq66KWo30Ri1y6bx2n5Tx+9PbdRlYVT1m6h6DBl4Ebd1ufGapq3HKNw0bRREz/FPm77NvCTa9Gm0CeoWrGvqCowE0eYxREP0YeO3kXfflEPRZ7++Kimivo/abpNVfb3pIvDO619nd09c3YdNkIHn77q8rt+8ye0iMNrWAxgeKu8V/XNCDSR1GyDsCaKeqqxKNn3klR82XvWKFagAAoGQMYsmzy+iTdh68VNqUywfgV+i2SubIupePv32+4eXDHx/+fTHS1B4HXj1chn8Igu4H6zT3wGBxYVXJWBWswBvV+C5idq4bkvwKozizfvTz11UxB82//Ef98lrk+6XT5+rzfvn88vznz5Ur/j7GtgLrAq8xvOzIuuXjxummLylA3D7oa06YEkHvF4lH99WfpdUN5t/PMd+flPyMYn6nz+/1ACC93Tt55dfNnUL9LXD8/vHp5Tm518+FjVw5M+/fJfTDX4eBf1TGED98cv787tYMPH71CzefDEuPPeuC/AiayIg/C/2PT9v0N/Fvbvky9vkn+vmw+bvJT/t+QfA+0ZbH8j9e7HAB2Dly8ccMOHndx1P8gCOBNHPv/wzsUEaBfci6/p/S+5vb4LTyAuBt95d8suH1/D9voHebfsm85+rbQBh/m8sAdO/qvvmqH8m+zWy/0V0kVVR9y2Wfyvu7xZA/9j89k9t+58WfNjEn1/2UZGBSvJMtk+bP14p8ttP4feXP/3+JxD9L8UY9dAGrxK+lF6VxaBGfPny20/d6+uffv/tp6EBLAa5/mVoi7+T+Xd+fdXzgwffZ/3841qg36ruFagom285tPmjbv5X++fHje0VWfj9ffdp89dMfH6gzdOIr0rfXPCXbOwA1r/48ZeXP0HlqYA1Q/A6/K3wbH6sPBsmeRbmz8MWQfHN/6/hrzX8GUzmcND5A2Py+w2vmLr7cWO+GlT1Tye8bYagnG5A7QFasu4vJXYDnp6Kv7Lpc1Vkfuu1y3++zYwzoO99zluEhidqndFf5XuAUO2r3Kz/uDn2QHLbZoDL3ufqK22BIRsQlu7JoaIO7mA5sParwufoV6Sp16XP5+8lDBgJ4hI+XfG5AgNvtIijKPS94A5QARHhV0ZUdRU9STClWZD+YBUgQg9oAORvAIgM+Bs4+tV1Sg3MBB5/Zci36dlzywEowgEQZZOCQH3cOKkHfD6AXciPwL7xnAO88NOrqE0ZAR8DiN883KVe8wambu9fAXrvsfir/9+HALOf2QG0vSJ5ggcyvdDrgScnEAJAy/ktrt9QvkcKQC1BHN5i9GOw3y3d/DW7/vNz9YrQe02mVzIUxSutvrsGELAtu1cCgpJx7zZpXUbv9AE8eK1BH9/KyFud+obl0+at5XrL1W4jv7//ucyCtu7quH/NfOvHwHzapH3fdJ9gOMn6dPA/BnUJf1sBe5kP0ujXV8Tdr++qYL+offhpOfw2AP/vv5/XFcmXBBCqrUrw/kvXA+Z08BuVvvyY9V++ZurbrH816VXRx2b5waK3CHz1ww9D71nwaYN+RD4izyE5C16rzfvn0+Z8NJ9+1aPvhAAC6xIUzmeclo2/bN462Q7+OgXgSNooeU5+g9QBTCALwDDQ+AzZ5+obad4TKkhB7/YsSF39l0R/BvxJgbcIA2ZUVd1vOjBU9UB3+NzDkujZNxZP4KAJ/FQNRfHhpfLK6F/3i89iCVgNvPBsMkF+gR2hz6LXJ28Is+f05/cfm3X19YtXPFOw3jwTHlTfb9vAK/iwBcieOZuAPTpqP4AqXSV9+mrP9MxbYAlI2w3oaocyCp8G9EvzRPzWTz53oG/b039H8Jr6oGaF9adnBfiwebYSoNJ/7Qo+bL72aa8tdTWAFvi3Z0fytBlMBf99m/vtLOJHL7//DYz3BuWfg3gvS2/bg+eD/eTVxL+xCUhro+cGGIVPPN8N/K63flP25yvO/q15/+Pla+V5j9JzyhsGkE+/dgFQCQMGA4Xg+Y1xYOxr9n1Nu/85d94XgzK5JcjngSEk6CBAQywm/Jj24tCnot3zC7WLPALb+RgRRDsPp3CK8tAgIkM83m2REMO32BbznmDeSAsUlmX2BER5HkLFMYYHxI72CDLC6BjxaDLe0pFPUwFJxqS3C9DvS++gyr5b+WbV04VgB+6idnz6ELD0zdg/XnwSBzNFvDsybx8OhlCfcqhcb/xdS0b17Uocy+bQUMl02Nr2SNF+E8rHg1qWOWZe2ClTaqPUT49cEM6PJbsFYjubK39ReXq5EdQDyXTh4FD8pFGTR6Q9Zzuoh/o76BLk2xN8Gimop+DMxiZ8pCbLvgfYUngXinf9LpRO/Ji0mLYQ9qMMM2O23TY+nUUdOgaLYqZSamEEOfiRL6t2URsxQqhwcsYOMz8OncwbA1dfCqRf6vKEH0v8fr9TohZmp/vwiHd6cUf9ZcpKi6g9qmsKVj48+vWsqUQhyfij4anZ5fqDhM+KxnnGYundLTYhb2zUBrqGEnzYm4PS3bZ+lpI9hhMcvhUyfyVvZtWup/yE7uhIkoudqtwBdbJ9auoP48YaYdlMrZddoay75/w2aIIxuqBsog9dlcJ9Ml63JSXdvGz1DHGFjxNAXmbZo4KF00OBOGguDu7eaSARz+klQvyqchjfMvKzZLDDcbuzrRlpmsMRI6v9ob4evMnVusyE9G6CK5G8DbtYlx8BLzvKXtZSn/JsfOBnpK8fEyNjpTNnDwU9n3ZK2bIP+kTLNL7QIWwGQjmfV1uYmTASWYoQb8QJiUWYd8IzekNsxLp5nX09uKcZke/1/hwmGoLh1yyHJwFNi7Y/QayF877qL3Boi2fHNnYTfxSYISQelnLLjsdpZfHobC2ybUTUucpc22ZnO2RUaquTISfV91koDlvsXG+VA1/OFjKK2FgJkAIL/fzwvKJeDLYZS+mAs5dhPc3mnJkPN2mFaugreA13LM8Ye4Pw0khRjdpMKndWYBga43lfUR3KYY8+k8U9XnXNFU4Ti2yq+wP2RSuSmUf32DK+Ht9kk3nIqHF3k5vgbJPFXKWsb2U+J61HYgG/dne/MxDzQe/wO6LfuFWZ9yXyPJPIHY7ZlkrwOtvGe2xkAVeL6Dg5jlul58qudfa8mHqeIIboN2YTcuR4L1rOjALLOTKgv0DbnmBPCZ+Gy+2G2Sl+YSE/juMqp6i4EnsUkvvdDoYvXHyM+6SQHEfnWDkRh1R2NSbenpis1IZifaQ3OD1sCY/ozBwUZUaBBIu6K4xlcknuzLLcifdyT2QMUycdJjTBBHLNcnKm1VcGjTXp2PEpK+jZka25AK819VCioos68YFkGtgICc2fddV0EL44u2meDKYqFrY8W3cXE/eI5tKJYSVNZl2IoSYVhVyniWFGNFldTvQT5HTgjtSlOxO4GmwN6rGYSXMTmnugVSvPDvVp1mCen5gLPruPzPQRfQpiOuOTA6n55lKzTrc9V1FwO1tKt3g7+NQtDRRN7t058GvnZIdAu1MHJGi53GMPrUrGYpkP46Hl8NN1LRUHK6DxfNLKnSH0Vf6YhHVOk965hKcpvyF3JuraEHQu7Y1v1vDgy1JP9y43amcXhPTGXUVB3PaHW72/tDTJrlAw5DK2rkjoi7pzW+zbNudt2JPGjJGsSMNFGcFaFlXVmlsntOJI09+XhYWF+bWMIiP0ZCVYKkMO8fHO3POSjPYCTZO7+9xWfHKCZ4nrEN2H+ZXYa+OUBm7kBTmbXuHzfImv1ynY78k6mUvGkT3bUL2kolCXqp0T12D5Q7GsTmYG9FSX6hY/s7EYst3FzQsNffCYoE4Ed5XrEtkLt4nYnVZSJxo0k9aTFh60pRCKUcyOvnBI6mrP4p3QWJU8+1nvJzF/GdjMdCctabmK42cVVQOQ9Dht64NgeWI1u06KkWgx4zrEYqcWq8HOea6CFqofe9o4qnWx1JV+h0f4fubTmpDU85Zx9qd+2oWr1AeiSUIiW+CueXaWGM0RFilTv2vVBk9vjj9kBLqq6VGEqzXg77FPnDp0m+H5tRG1KgxUHMsNzgxtv8t0tKKRSlhxqDipbOBIW9chk7IJYDuShOMtqDtbbOT4vGspQyVOB1e/QylBc86NnLWSi3zXY87wzlRmx41C67LeZlIXWpWHdh08HeBUv+uhSvGoFjbUNhsR7To4J9/i5awcBUSVE0rJU4qZBkHZMr1inGrq3oX60ZTPkXDNBAWsO5hJWwJ6E31oM4kaxByRB26wKtdt4h1GjyMuLB4OtjZe99F5hlHO2o6JPB8o5OZhR/hi2g+bY4NSCkN+TSvFCUdpzdsEESjPjfTrwRbI/c5jplOgcKp+4gLLmKZmL6j3Wx3aZBOP5yPiqcy1y6O5cTpchMCpmUEg+rHognvjbz4kma7my4yQND7eY0IJeporhaFTYJBMtsoUN1x7m+nqVdsXV2nbNmdvKzoLu+rlOXJEXuGg3UOYIGWfdCpK+mdbHuJ2Z6QyBHfjI8N2EGnBnTBd3Z4xUtg9XbHiDjkLdrwqtSJGBHwNuosQsppZB9OtEWLfQuOurIspg7IB1EBhy6DGQ58X/c7pLV+dJUDnyUKX+XgLkUWQSUnUvKtUHy+xaDhDtl8PNp22pi0vV3CKpvesTehBdncszzenXV4IY1dMlcE8Bp+tWpNf52R/8R5+JvHHhcssCI2dKhnuNc60EWvdocbPtcConeLe+J517ySTxAUiIM6L4d0qs2x1/nKva1Sc7CYSTxZOkJkvsDojJt6eCfJzJLsyxhF7787tEKWjtXUPZSk+zwxmXT19kShiPzV0XTBmfDtY3rgg0km0z4tbQd2Bdcpt2dmlNCNScXBybZGKgj1pe91wsBGnlQB68M0xQJn93YbzJGx1rNhJjHZgtsGg1BdF60rxUMqGxHGahFHNNj2ZwlBxpgHRlFusuIns2LziJRwxZqvcSX1E8i5aTmzpGHyEuYNOY4vcOzfPavE5PZIcMsgNDUEuGSjqHjKGundkOj8tuw6JMO8io6y7aNniaruDbUoSaS0kuW3ZQL/Ngotva8Ugay/HEVrcM9filKg393D0xoBwiUr296lQm2yblhp2Za3KqtSUhSB0LXf1Y3aIQ+nwQYK125bbn6O0t1lJ1NWgv+HFIbCtos+lkV7ocrmqkEyF8jJe3CEvrGAUpL2/5WxeWDOmaPw6EcJbuAelYhHPJb/4/d7ZG5WdjT3/2N4iVoSq9lgXNjuY1aXO1cgqymydDHcYrqr0ABuULwicpHLzQx2sYvUNRcr3veOdRs31ifp2W0Vpkc/N2XGmOs7LytjqHrdqbCmy2QxXqJWL8knG+9bll4Qdoh0kUGa7K7TWQnZWWJhKvwrB/NDlZi/uS97qLL4+OYMarnx995qTVSmA0kV/ECXChhIuky+s2Vh41G9jcir23baV/MfR9fhEAjv+siK95LBOdQq8UbvlVJNN4zU/gAZgH1yiC0tRejgT3E2bzkdYRhTXTy18KllcPRWpRlTHvM1btR1JzvAGIpUEZ+BJeQgOCYSkTrPaz4x27kpxvYLjnTRl4BgiOZwwsYsVG6ZBpwi11jcpP0gldAAJIjJLMt+dWdunhaLr7LN/fBx0REHKHB1hGV9y3CVWbLZtpaSSskopyT9zoC0Fp4VRO02jGIdxN10zWuqMCOuU+/1giIV5XsVj6LSRbhwO0+2sM9bstpGZgiOg/mBKeGpazU4nb/BvfIAekeK2yxyzQbWMiC7l9NgCnqTzJTwbPInmWzUxGPQ65WzfXLa0gR9dMl1OpgelITR7xxy6nCFiAK0Ndp8Nf4wDaThvDx4mkKmo9D2dDNV+R2Uocg8ed+PcSfs1NLbGDA5h/XHiMP2YBCjYwKKwd8Zwv1LygUW54khTD2W704c8bY54IuceN/gPnjxo8dGOd6NxGPhQ8nBnxQ+HeD959yTc0VJiX8Wac2lP22HGuCttSCIvZj625QwKRS0ftpcw1OYy69qtPQp2jqr3Wrsd57JWTl2w1oLGPK4Oeps6g8IjpbrSTSbNXO0OYX48ot0lni1VqKvztsbWe9rSHKyE80VnrltTIAsiBtX2fr5oU+Be6Eo17HwECaDV0zU+4BkBP2gBEWzMha77ydFlk4WUiXCvqtp3JazguKBE8VTKzVEY7hWhhOukVHAo0U7VrxpVZIcKv2R2qmybS+LcLQgcbDjmhMlrlFKpaMvwdLpZmhUKcuoQpZWyvbbtEn2/Cjv2dMqzrGDPDHGq4KLGhEdpb6mC4nMhtY64EWJ1fVEn1nHBFnGC5W5HJGtxuJXyOdeZ9QGxMYKswYAaGAOJKzuRIuc9xngaSIgkOS8VcyieWKGjZLGpz5DbooWkzTbH0SPrX+mVaqDJDG42xsaKawsISsF2a6n5wxHV7Yig8q4bm3meUr2X7oh455cjf11w9X6Z/KRV1wg+Gh5XtL4T1bogaauc5dsVba9XegT99oGIGu108XcMnjfj7VLDPuHH7ilj9jGkAKZIBCRt8Wtic5iq8C1nkBPM34n6bC4LJO85iwsyXiNPgLEXfS+peHOIbWTnamPT3MnjKW2nE4+xAXFjHCy7RRdGZSpsRyB3M8Wqwz6lNHBqHSTdmk8KCXvxMrvj5TLBe0REkl4gHmuN690oP/yL7mYPTizPpS48dkioyOyU4BeaJJvzZaek5IMz1zClY3VMYPVoVCR0vRq2aykYuj0OVHYeCTJP3ZIozycay315EGa60BGLp7dNdWhJRV3pLYoI/mmM+jBQSu+uHs9U25sXpjmf/YPoCKgQ5zQqRWvAOrQazmHQ8tBjtbeS3LJXhb0peWuBusbpReXfxntS3pW15VAhfQgHCc9TUm4K8mInOVFcGVan63MfDM1EVWziaBfchbOrSXpJeQaHwqriLBcVQoh161PYDCk2ugyyUsihEicXcnpjd7rBznJ7xBRyvdpXz6y3x3BM2amnrscIOW0hcgd5NRHw0Pk2leTZwfGOlZoi4OloF4cXJ4KZVSbXvdxi2O7oaq13lT2rZv25MF0GxY3B9mL3MrRkQ7VR7Z6jBmlD3tSoI0RuB9GMGuggXdlQ2KmtHsjU/hHqVGlfluvRnouj4BmgroM+6nLlojzO7EZJbJUwz1ANKSQ49dGdPB45dlZGuhEnWWuE7QM+uulxbCeBT/M9pEtX04L8s5Hmzdqobq+gGM4GZ1JokN3digJOhKIZtEO7LBaaLuT7u7KD2potant/i2JHMfy1gt0BflAEyawhc8nYkFhOp+mYFoGnYSaGa4Z4SylRxINcoTt04nIojUml2GWm12cSLGUJHR0KaqDHxaSMHfMw6Qerph7KG1Neg5MXjfjGKKu3GLP7x7bzWgeyL48iPC6OSkdVXi4tvlfavdN4ppwHIXxYzof9pb+Ul4sj8XfAvSW2isc1G9sksrODwz3Ug8mT5YhjQU9guJBFBlaQc6QcYVNjUa8qwFlRuLYVepKRvQmRvhcWF1mqrxVxQlIdE7CpzFqTVQj4TEX9TgvpUifJJWjl2xX0V+ea8vZnFCJsn7iqtIRFYiWPd+7ow4td2K0Nm3V+5p3ujtwjUNGo9MZzohOmnaW36O5SXCcNtuDHFdurBbdjCautwTmji0W/JAsqMwo16Y19iDIXqg2lPMGUlbSnSPWjtlOLIMIIxTtF7i2TsXmsFlJbzuQUBJcjv78iu5CjtvUCK6f+QdMPeXtZmZt8HY2gf968bJWpU5eANuETfu9uV3rq1XPuEQrh37foNrwE0mgeLsY54YUhcmfmpORJwWQ1SuVaeOevCk7LDEOFZT7Bp35ASmQ43MxDVlAYDU9UTe+dSA1I0u8DcHyIjLz05Doi9Jh91JdW3K/kUItLBHEtDmHiPXp0VKlHiQm1Z16+uvpid0UFm8UFbrHb0HbYDI4riA+nWTjTa8mQegQSyw6NByw13mlw6pGSL1DFtC1VIzMSi4l62Y6V2qEPNBnp8750RcwflAcFGr4tfM1SSNHQtsJhQlcnbFwLacIlxqsotcPhuGFyIfIlM4JU1L0kXOXhJsR53fHOM6iE0oc2OLXJMYukh1zv96ew0ilaXbK2LrDWNzSeDmefbqvjNqGOzhacXS4VC1mm4WirOkbg1GxdxVBsfXrZ8hGljdAYt1wgXwIL2+EThUWnqHxE+yVTLRN03aMT3C6g4a9wZaKRoEF5+6xOEhmUoJCTRFulIQyv4uRZ+2ESDsH1zonjkGlqgXSjIuNNuOo1Fec4xXGZ+LiiNHGb8QvMaCf5PgpnVWOYlw8vz3uk99ugf/P27Pn39/9n1wBvf7H/en38eg0TeeGnV12f/l1Av394aYMMwHm75eiKIfl6LfDDHcevbwJ//VHgr3+54+iWro/KL68X3HP/9bas95LnD65evt9KPm+IfhDy+qLq+qwfXi8to3bMgqh7Xii9GfG8V34+vv4W4Hnd8+Hl+YONIgqTp0lD93q99H7jCNBjzyvHlz//D3WdvjIcJwAA -->
