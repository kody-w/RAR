---
name: "rar-cat-agent-skills-exam-prep-learning-plan-builder"
description: "Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/exam_prep_learning_plan_builder", "rar_sha256": "f8eb6a903f23e4573ab5540262b731e4355c05df45980fc01dee4f5b3196a9d5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "4.0.4", "author": "Michael Heath", "tags": ["planning", "productivity", "learning"]}
---

Exam Prep Learning Plan Builder — Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/exam-prep-learning-plan-builder/
  Upstream author: Michael Heath
  Upstream version: 2.0.1
  Licence        : unverified (unverified — indexed, never republished)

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `exam_prep_learning_plan_builder_agent.py` and embedded as the fenced Python below (sha256 f8eb6a903f23e457…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `exam_prep_learning_plan_builder_agent.py` first:

```bash
python3 exam_prep_learning_plan_builder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 exam_prep_learning_plan_builder_agent.py   # or on stdin
python3 exam_prep_learning_plan_builder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/exam_prep_learning_plan_builder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/exam_prep_learning_plan_builder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/exam_prep_learning_plan_builder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Exam Prep Learning Plan Builder — Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/exam-prep-learning-plan-builder/
  Upstream author: Michael Heath
  Upstream version: 2.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/exam_prep_learning_plan_builder',
    "version": '4.0.4',
    "display_name": 'Exam Prep Learning Plan Builder',
    "description": 'Build a personalized study plan app for an exam or certification: overview timeline, day-by-day schedule with a calendar picker, domain breakdown, one-click .ics download, and a notes tab to track confidence over time.',
    "author": 'Michael Heath',
    "tags": ['planning', 'productivity', 'learning'],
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
        "upstream_slug": 'exam-prep-learning-plan-builder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/exam-prep-learning-plan-builder/',
        "upstream_version": '2.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '95d74accd9a2e34a',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 0.75, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['tag:planning', 'word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class ExamPrepLearningPlanBuilder(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ExamPrepLearningPlanBuilder'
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
    print(ExamPrepLearningPlanBuilder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/916147j2JLtr2jypauHVUlvVIMDXIqiRFGiE63U1SjQG9F7qtH/PlvKLNMzfebMBe7TVQIlUgzGXuFWBLnrjxd36JOqffn8IqV+4ob5SgjdPnn5+BKEnd+mdZ9WJbi6GdI8WLmrOmy7qnTz9B4Gq64fgmVV5265cut6FVXtChyGs1uswKEftn0apb77UPF5VY1hO6bhtOrTIszTMvy4Ctzlk7d8Al+rzk/CYMjD1ZT2CVjHd/OwDNx2Vaf+LWyBbFW4abny2tC9BdVUflxVZfjJz8Hl1Wvqd6vHj3nlBh8BhgfSsurDbtW73qqvVn3rAjm/KqM0CEs/fKJ5InkFpj4Q13nYvXz+7fePLyk4fvn8x4ufux346YUHV9U2rE+h25ZpGavA3qc7whbcC05iIFQvwI0lOAcOAn4owE9BGK3ezz50YR59XP37v98mt427Xz9/KVfvny8vj7/zUK76JARQ3a4HnvXd2vXSPO2X1xWbT+7SrdqwH9qyA5Z1fQtgvL7d+UNTVa/+8bj24W2R1zjsP3x5qQCEZwS+vPz6iMqXl3Z4HL8+tNQffn3NqylsP/z6Q083eFno9w9lAPXr1/fzd7VA8IdoGq2+6irPva/Vhn5ah0D5T/Y9Pm/Q39W9u+Trm/CHqv64+nvND3v+AfC+JaIH9P69WuADcOfLa1al5Yf3NVoQ39IFgf7w6z9TCxLOv+Vp1/+v9P72pjgJXRD2D+8u+fXjM3y/r6B3277r/OfLPqrl/8YSIP5tue+O+me6n5H9L6ofldZ9j+Xfqvu7G6B/rH77p7b9Tzd8XEVfXragwEGBuV4efl798UyR334Jfvz4y+9/AtX/Uo1eDa3/1PC1cMs0Crv+69fffumeP//y+2+/DDXI4tAtvg5t/nc6/86vz3X+4sF3qQ9/vResb5a3ErDK6nsNrf6o6n9r/3xdWYABgx+/d59XP1fi4wOtHkZ8W/TNBT9VYwew/uTHX1/+BMRTAmsG/3n5nXdWD+JZfWOe1YN6Vu/cs/oyYAhKrP7/ZeZHjNj9/szvWYPfrnjZOF9eVwagSSDeh2W/emtegCWfFvZJ2v3EnCtw9uDUb0nypcxTr3Xb5T/eJKMUGPUu8+b4oQWuO7Pnp35gEwDy0Jv2r6tDDzS3bQqAu1/Kb9kILFoBuN0jNfIKuCN4mPRtwcfVb0gTt0se5z+YCaSdX7XBwydfSnBh8IDHVlEYBt7DI30CVATfglwCl66qaDUloEv/xaoV0N4uD/3A7QAq+JrKp+vkCpgJkiZqq+KHeProJABFMPgAbRK24evKTtx+BcijW3khaAcPGeCFX56qVkUIfAwgfvdwl7j1G5iqvX0D6K4ATadx+bP/3y/FYflIerDaE8kDPNDpBm4PPDmBEJRBOL/F9TvK90gBqI/ceovRX4P9bunq56L5jy/lE6EbP1z+TIY8f/DNT65Z9WFbdM9MBKl+61ZJVYTv6QPy4Ektr2/s8EY/37F8XnGssWKfuvVbmufd6kOR+m3VVVH/rGXzrzH5vEr6vu4+w/B3sdcYFNHgvaYVDKrv0xPop+6pDH7/ehTppxrE6FP+XvafHnX8yXsre/gvC7355PPqL8PbXyTe0/PzCntFXtHHpVPqPwvt/fN5NZRACPABiNCHn47fw/cMTwiKtwwflQmAPTK1A6TwJNFz+CO+AA3ggj59uH1ZeQ/ueEyQHfxN5Ksbx20YP4S/Pm3vXusFJHX4phtE4Ev5PQfe6wMYVsZh9xHE5qe6fcTvEdG3gIFAl4BVVh24VPZg7eDRaeLncJc/zO3Cl8/lkOcfX0q3CP/lUFe7LRADmdI9BkFQLfWDMcPnGahoABBkZf88/euYrDwP3Px1JbgP7D9kv7nTGwIwLH18cHP/mIMAf4I6f2NdvwKjZ/oghwfwfqkfSN+mvUd/+N48/vu6zwoG1BNUnx+F/FQP/v3esx+rvE1Rz3m3HMCA+ttjXngYC0TB13fZ77O/F778/jcw3seHfwIifZDIg3be+CAM/sYUoKQNmyEFdPuA8cOuH8tVb2v8+YTXv03Uf7x84433qDxE3pYGBfqp86uhh9FXBCwIzt8SDFz7P/+t0h4l9vVRYl+/ldhzMPrqfU+Ax/2A5zCSAgoiJvQod43gEYaHBEnjrkeSBIJRmEfjaEjgJOkjZBAR5JpBIh9BgzAkItLD0TW4LSCBvrc0/QoCXKQPTFhAkAy9xgI0Cn3KYxgECRDaw5EApXywEua5AeaF/o9bb6AO3w19M+zhRWBDB3r3w41/vLzb+8eLRxFAUiC6A/v24WDIcmH85C2iAAkIMycwtr3yIrcuroZNCWpAjSho6gFpn608UZ3cF9Ok22glG/PdVmFdkVQsvDio+31InuhhfwFK+XahG7MZHKU+sc2FCstaQNew6qvqLMMQlERMKkTlbg5TVN3Lx6EXSPPqdYFb82Pc41pCtp64nEZRSgOkmKnxLjOnkNpqljIo5Q7ulxvmM6foyAkjIqqJPKLFMbKQi7nkiZTD170Ynfn8lB988nZwTGp3V10Ez9JxRlD+dJLqk4UO2e7E5U0z+URCC1UxZoF2FYr7LjyguEmk4tWoLHsuYV8oMauIrHmO0pih9GgflUSn5hiS83ZxP3Z1GpWREBs2fYKukTqWM9Tn/HIy/HS5mpZtkRxP90aSe2mE73Iz23kYM+CqvOYmHgvpfUhTu8YpsMqioru0HI+Xm3lZjKtJMiSTDrMAi5ane+m2ZZCEKUn/jg2MuUxpJkkei++8sGkvtJSnOX7MtsItskPtsmUygzxLeFh6DO3TqjpWda6EqirBbqNaUkQ61+t+Z3bmYsl1q7bXq3D0TkUjcxhCSrtzdw7vjnrHbU9vZKO5i8NlfZogFeZEdReWGLOh6btsCGanefal6bvEG5cQSrtss9vbwqVdTnMIE9ubVVSenIomsSeGKEuYFiEu6A4/aPql9qljE9/LQ7Wkx9MMT46784YirBLqvPMPp/OVvO4C8dhiGnas7FpKQDAoXOLTcW8Od3NpchwuvIWGDvTWhtBqvqWtBiv6bmbh6JbdxwRRyXnTL0GBwbBaLqw0QSyacfFw4Y0ZTfqzI3EHoujLs7rHR/huRZrnKwFwucqUNym1Le/gXAVuc+NdfW9y7EFca6bkHHOh6QlDCa5TtrExa+iDamO0foOei0kkBRqzK3ha1glBoMdjYczbjBaUODnnuqlP5il27yyGL2IyS1UVavLEtsTGwoI57f0UaXlrLW+SjXJQ+XhziI+W3sZxpy/SfOqoe2+S5i4d7SSzxXjYMgMEh2NED7CKtx5jtDiNwuuZOV9nf58TMXLQe7ZfC3k5RoK/UU9aQyJ6B087ytpbQawXBba1OGW+R+SuR+4azy4V0R6WDrS+wrcybc1xMwewnrtbdz/vNay7Hg4lsr9xAq6llVvsuLhouQhbSqeiQ7Ssh1j0kADbT0CfLlbY0ScVTdUOTItepjyP29y9H/Y7zTN54TCcC6sRFhlrnMywfZitT3JZGFtcZvURv1wN1aUFtd+Wx1keM0Sab8T5rF/VJkkorz5vuqgHdLa5dftjjpSzcKG3a17rOK/bY3rAXtCCvBGGId41rBVvdtqeaAXL3JKc2M3V1sWrFe+QpOSunHjah0u1S42mguWsIlF8a+k3XRAVymgdGmE0SVTuF8GgD8VW3gsmD91JmdTqQQ2SbS7V3eniB8TY7tMbBlkG6RJCwDq3ORE7LY+wySwuvUNC8E4xB+i6nQyCwhTAHffAKDeQvMZHZ8vO2NXklqPanfjdzVC4ZXeTb4Z6xHa37c1F0XJbFkQbHlgq1xkP00n3sp4OUSrwDmlHmu+t6aZQVREmh9Oxky71FmEkjFyLNTSbs2b5pnPdkGYlcogezQeeXhub2mK3mEa7G2sc50urTWHMyd4hjAuR8AIN3TpXFLGOPW5j5m1a7hsC96KzGGvrAu1ylahI2yO36lKVko6acCqd3bFLxJNIJVcyaZUDGUt511FHMjgx1snfeEZ2EzftkcpNqQ6SwKfCMwNzjTNEi4tz2JovdxR03kGb3siOUCzbcCMyJVaciCi/jQybSvJaMTvq4kAO42BKJw8UV4yOxw0lGSzFcMpRP8NS8uoZmnWYgrT2iJ0sb6P+Iu+5O3Mq0MgZgsKwN6Hl6vg0I5VucOiptTOLZzmLsSMYb+LoOOFUvzOuJx1j3M20vd1cT2PtmIR2zm63KS8STwU5H0LNPppAo1/4KDVogjttFBl0WTiRkn0tjpy7P0KCccaHiOOkyZppwuoP2iAibn4ha06x9zwWz1G2J1JbKc1FMWNxs5FvipIWy2QphyUb/U65jkhuqcJ6PGbmehTULCfrMItaUjKq0D4ElHD3haQ6JQiTqFq3YIVcFzrZ2+hi1Px5Ckq1N3IhTj0WGlDicNwMGVaJOqiOE7ltY0bab64jox48zGowmG7OSSNCHTbeFgi+CXsf5q9QW9JoEmkcDfVsrVXSaPbsIl8UUxsQv/ePEIdBqO/ai9DXjl6uO0ssDNK2i5agrF1oVXbFjTy3t0tNEk4GgZ0FWRdNNWR1ML0ZQeBqKSlHpuAh58ZdllBRc9+HiWO6Rrg+hTdKWzviPWEjRZVw/kpCKVfXxCXUT6VSzl1sjcud7xulJbad1W2uQ3q4cLbMdCD1OoivZ00MwFNg0hm7PbneZR5yydvW5bVtsEF4VnKk8B4ZAsqwtsWm65MjGmkD17wbHKstvW9S0MhxhbvMHOHBUqOjhBcTJ/VW3+vtrBZZwBj9+XoCAXYTG5jvNXud5ESEuC6GRmbUmZFTO+ab1FgrJXk1GJ1N2ssu1gZHqkPblrgNY6JewK47ghsdoa0l22uTwGG6e2WrxGSkseC7iSxeR91zIlO/8ZeM3Pnt1armoNDrU4X6Fur54iXW9bz2nRZdB4lNEoMQb/q1e7zDB8k67ulzDadh5h4Oe/3IEWCW473UTHPBWd/GRrjM1l4eMv2GHiA/zqaTHTeZoG+q2G9vI8omIsXFC6oXe9foF9+UOqs8nCt268fhJQ29wver07mqSd+8KyNo+gxGxHxpSdjkcSmumOmVdlmRVTIRDUxOgczDGkup5pgRetkpi2TI/ui4007STudzW4GwhRO19vasd9cPlqGG7jY+m9xBC3vbzqFdwd7npMK0zfWGj0t+0FMi1mA5SU1omO92dM5pKLzFO/1SNPyu0FWGUaBGpmXbkscUK+4FoVImfd2N0u2shPSdMagi83F7szO4tbFmt8SSORFnM9UxzY/6nVtvMUm8sV4WKWzI92dqWhCPs4gMsZAu7u/ezestPW+jO7t0FcL369Ol5ft6PuZOboqIoLoad692YgXS4pRGbE9LSBiDwQKFMpkx+CMprlXzFvBhecQPo+pfrolRsViGujcm25onnSkmSTOE2Lvw8z3ob67pY+QN150xYRMmWGuSTmJ7qr1HgiA359v6QjZF51pT5ioiyrM4ZvgFWg5+YLpZM+DBrZzJa9NzA7XQcs/7d6MGNHF3paa6o2blOkkUe2jHh3vLDzRTk5iyAaMWZyYHunIMvUswKbmn6nrXos3hdivmJc13p2m/SXZYpTlGep/ifIrxniiskzOeA29+1Pu1pvYwd2wh9k5FoMdLpJAIaDbwyS1U7OVc29stWYw3TbKRjSuiSLqPbNRbkylGYwebxdPauBBHqjJIoShwLBoX/cpzHq6BWSI/xn4ALI8s8hxiowIocawnpMl85yiXXT2ZozJ5NUdRGxrWNLV1XP/Casoao7jjgQrk0gkuZy0OZXZ77hZpz20hJi9KxTKHlLo712250eLmGOH4PdPq/ak5JjBqrDUIDRBDNiEomKuoaQ5jYMeHUts4IVCKOie02NBOf4qEkDsNohad3GaQ+ttYUawgn7t9PZSt03g1ul+3h9K5RmuyFYOmp1EHPI1KcLcWlXXqojjsFFIIBjzXGNfaqIRpMqDGvaTl6xRmyFbZBfrRb0fzzFC0aY8zjCK31h+GZq1IRYxPWzBf+/xgHWrY0M/pGEeQ5982p8E+sUTFjxjCtMIkHYVgA9kisllvGC3YruMggCCxX1J5HIeB9lEGJrQqsffZEpxFKAlkwdsGs0hYAz7i20tTR4oYUe4d3rnHEF0TZLncNSbIbCpXVGW9p91cz0wJ3mWoAIaGuC7PnKaDeQU5jPzBX/clAp4k6pi9EZ4C8eekYhL/dixlmydSP41mJ9ML13O8wWMWydrnV0fE5SFe09zWMTcVewvxE7Um9Xuxv+QnadR3OTrs4WtbED62UMm6OIVTpYlifYRTvGvpTqGQQsKJnt5sr+qAMe2s4vVMKvacdlt/zHWHw/atwpBjKmeEfQrl2ZdDONflLUH1ydK3tHyEHXxN0Jdz7OjVaVNupWSzWw/bZA3tb969w8fCLLRaH9DJlc7BVuiHk+QJ9370JkJuKs+iR3aZehfD+WyA+7mBJ30hNJM4wj4tFAR/YkwL6rV0O3YpKOwErsMZPOJIZ4zf6pqeswS36dxJFRAwpHRpY1FDOR4Cke8Epjx6SuQm026yEc4Ne1DtZcQmnafyTYj4LBSAqWgQdozGjMfUiaglVKORYcDjG86GoMGNcsAmkxOc6YoJ9IRVueZQZPG6MLizhwa7DNEIB/WWwHQclYIlXR2nVh0MOKUW0MNOVyZYTJtIaSyoSO8YXvdJ1e+UJfUODJKdinOa7ELHBsjnzpoH9hoU6xklK9y1Dhftit+9PcSpiLoZkEy2cWKn1vdmnYbjhIb8kjLMFsgK2xJZ54BjEcbtfYiktKYL6KZmJAlP4CPani9ughY3Y1rvLHHNefkkJ04sa9CBHNZQXBCnTXZmt/kFNkpnH2XnLrnx2aIfpbAIB2nIrokzzM7As8yB9hVR2l4h+YjSgXEd69ZWrwkEGjO0Sy2SGZRIMOHBTXBDpDCKoeV9L1kMHVtKc3IYOrGpGN8WZ4gSdygEJ3f6vsnUdokadozXG39oENOvnUhqLvF+ZMEAJSR670SORu5RY5fKgt4H4bT3MyJSyr0n34JhFqham/y85+yJuuuqn8mwXu/BQ3US1Pt6L+fcbVPs1w4utBqgszWVB8EVPh5Veg4PPC6J7GWMYvA0UXO3kKypLX8oqFHT9b2kMrwZDjRjX/TkciERtVvKDTyvu+Zi3890wuvRsUTDOTjfmRvWGtrieZ5zZNQLl/tu1iFtu7mqtOX4VuTOdF9ZDIvD+6MP7w6HUAtDDh4qFqbmBaylk4JXa7BHRQsPF6MiTdE56BXSCvdLpeB9BdGjmvHYVtLIgKF4ujEMXrxcGZuG8GtHatY9PEM5fk7bkETga0/U5WWLUqCnVXB8VPyJitdVIpE36aRNihBTO3lUTX05hsKRUgcOV2cRTwasG7pAu/T2vNxGChv2kAOJlVELkXba0Yhxl1ltQVVbFxisxhHEvXWRZ2k5jjZg5iDEgZGUS62K1DTkNpJlKHwlSY+y1c2GzI6jXjSzyAQadlOu3nrCQ9TEZhSWmXZDG7Oxg2QYZJZd36fCUGy+P5SoqVxZ4x67SGHb19MytEIPw8o4s86cxieSPpdhF9S7RbaTo9Kv0TAtqEVzbJvcNJTskNPgWIRXMEzuC1mBuWRZ60IO6RkPdzx4cKnnCz1cddOujWw7NQh4DnQ0awHsUapQhWN236T3VAIh6r22rBbGsq068sbbbZyQCYJFPh/4TdIYihYEFgNaNkZUZb0BRggVp9lbZDxcYj+dCP1mIDy+MevgBPUnYpqurFb6+xNB7/pBLeJid83Yjkpw34Hu2FoE079twP0mFtY7Ja+EO49cZz3aNI3aqtu7MjRC4sJbbyKd+hIOHY7CUJXBenW0/aQ82YsZ3UMTRncw3BAFy0Gckin8zoBOhTltDWOm8ZAeJUfnsWTtpacUhmZ/g0ckVxsxrd7sIGh7dbi2+GZLqNvZFnK426MQemVjp8iho0926pW5b5TZge9penB3hwgUenNiKKlzb0aiBrg4jueoWvdyIMLbnbVgHHvMQCc+Dzw6CWd1a8r87lwMcAV6h2hYiEffG+R2KLOruF0grXVFV+uPoCmOehodRKGnsqmiEzAR1Ac82m69s5dtoQCfLrEEZgcjjPaeryxImAsF1WynmLJ1VaZThzjudeis8/Z9qio7T4fE0XpTyWZnFzG0QUEEtDGmfc6iwQwllzvM2x4q5wt1xff43AUqrl3VKm+SfWyHYQ6mgROzJaTGMU1Knlj25ePLY+fmff/lX7yCf3t5/1ovjxfg/8/ew7+9Mv+2AfvcAQnd4PNzrc//a0S/f3xp/RTgedtq6PIhfn8x/183Gj79i728x91L14fF1+c28dx/26Tq3fjxn5GeWzOPu16euIPHNueY9g+nfNP3QPO+xQdAEK/IK/Hy538CzwiSUtYlAAA= -->
