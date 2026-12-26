---
name: "rar-cat-agent-skills-agent-evaluation-designer"
description: "Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agent_evaluation_designer", "rar_sha256": "764a5bcaec3ad6ea85183b446b5d86163504a790b97a08be294e7088979eb32e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "James Papadimitriou", "tags": ["evaluation", "testing", "quality_assurance", "go_live", "decision_making"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/agent_evaluation_designer`. The original RAPP
agent is preserved byte-for-byte in `agent_evaluation_designer_agent.py` and in the RCI capsule.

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

Agent Evaluation Designer — Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-evaluation-designer/
  Upstream author: James Papadimitriou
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_evaluation_designer_agent.py` and embedded as the fenced Python below (sha256 764a5bcaec3ad6ea…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_evaluation_designer_agent.py` first:

```bash
python3 agent_evaluation_designer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_evaluation_designer_agent.py   # or on stdin
python3 agent_evaluation_designer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agent_evaluation_designer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_evaluation_designer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agent_evaluation_designer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent Evaluation Designer — Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agent-evaluation-designer/
  Upstream author: James Papadimitriou
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agent_evaluation_designer',
    "version": '3.0.3',
    "display_name": 'Agent Evaluation Designer',
    "description": 'Design a rigorous, platform-aware evaluation for an AI agent - define what good looks like, pick the right grading method, build a test set, and turn results into a defensible go/no-go decision.',
    "author": 'James Papadimitriou',
    "tags": ['evaluation', 'testing', 'quality_assurance', 'go_live', 'decision_making'],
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
        "upstream_slug": 'agent-evaluation-designer',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agent-evaluation-designer/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '3720321381209d5d',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.308, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:quality_assurance', 'tag:testing'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class AgentEvaluationDesigner(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgentEvaluationDesigner'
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
    print(AgentEvaluationDesigner().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V6V5Pb2JLmX+HWPLR6IBU8CGriRixIgiAMSRjCsdWhhjeEIwxhevu/7wFZKqnndt+ZidiXpSJKMHnS55d5ePj7i9O1cVm/fH4RnDxoFrJTOX6SJ22dlN3Lxxc/aLw6qdqkLADNNmiSqFg4izqJyrrsmo+LKnPasKzzT07v1MEiuDtZ58zkC/B04RQLhl84UVC0i08LPwiTIlj0sdMuorL0F1lZXptFllwDwCjxros2DmbeMXhfAz2KaJEHQD//48LtkswHktugaRdN0H4EvP1F29XFog6aLmubRVK0JaAAUoKiSdwsAELgovwUleCZlzRAqVdgUjA4eZUFzcvnX379+JKA65fPv794mdOARy/MrCv7bsXT4qAG6zKniABBNQKFCnBfBfVsOHgEJC7e7j40QRZ+XPz7v1+BO6Lm589fisXb58vL/E/tioeVbek0beAvPOBwN8mSdnxdMFnvjA2wZzarAaY0IAxF9Ppc+Z1TWS3+Mb/78BTyGgXthy8vJVDhofOXl58XwPdfXupuvn6duVQffn7Nyj6oP/z8nU/TuWngtTMzoPXr17f7N7aA8DtpEi6+ajK7eZNVA39WAWD+g33z56n6G7s3l3x9En8oq4+Lv+Y82/MPoO8z2VzA96/ZAh+AlS+vaZkUH95k1OU9KJzCCz78/HdsvTjwrlnStP8tvr88GceB4wNvvbnk54+P8P26gN5se+f592JBZRT/E0sA+Tdx7476O96PyP4n1hmoreY9ln/J7q8WQP9Y/PK3tv2rBR8X4ReACFlyB3kHqu3z4vdHivzyk//94U+//gFY/5dstLKrvQeHr7lTJCEo8q9ff/mpeTz+6ddffuoqkMWBk3/t6uyveP6VXx9y/uTBN6oPf14L5OvFtSj7YvFeQ4vfy+p/1X+8LgwnS/zvz5vPix8rcf5Ai9mIb0KfLvihGhug6w9+/PnlDwA6BbCm8x6vAX78278tDolXl00ZtgvNK7t2AQLcJnkwK3+OE4BtzRMbA+DXJ7Y96UD+zxGeNS7DxW//23PaTw+4/dRckyxr4MfN1++w/NV/Q7TfXhdnwLEEcJsUTrZQGVn+UjyhGkirAKoG9R0glDu2wSdQyJ/mCwCyi9/+lufXx5vXavztgc7JE+rUDT/DHADp4HU2yIyD4k19DzSIYAi8DnDOSg+oESYAmj/OmF5mdwCTs/EPUxZ+AoCkLevxwRs46PPM7LfffnOdJv5SPHEZXzz7VQMDgnd1Fp8+AXvCbO4sX4rAi8vFT7//8dPi/yz+1aoH81mGDFrDm/uBhoJ2Oi5AOXU5IJu7DsBxx3+4//c/3rwK2AB3LECwkjAJnotBOl4D/5uLtT3zCSOphRsA1wK35lVZt3PDS9rXBR8u3vUFQudXczuIS9D7/KAKCj8ovBFwdYA5754sStAZQUCacPy46JrgIfU3t3YeKuagrp32t8VhI4PmU2bgz6zmgwgsLosEuP89AZ7PAZP6p2ax/sbidXGcE3BRObVTxbXzJiN0nnGZG/7b8kcnLoL+SzE32GB21SNVnu4BRMAz3ltIP80xX3hlDkrfb77JftA4c4s8P1pl/aVo3jJ9HjTAQoD8QGjUJf6M///xllJNXHZgUpj9BzSdOb1FwX+LyiMHH21+8b3PL741+sWXDkNQYvH//6jzMJPjVJZjzux2wR7Pqv10v1cW7azmc/YDo8fDgEepfR9HvkHON+T9UmQJyKV6/I8n5SNobzRPNOtq4GOVUR/8QcYAZ858Hwk9J2hdz6XgfCm+QTwwbPHAM+BCUP2gOuak/CZwfvtN0xiU+Hz/vd0/EqD2Z9eApF1UnZuBhAqDwHedh3fruSjfggmyO5gLtI8TL/6TVQvAHSQR4L8ASiTAtaANPFx3LIGZICphXebfyZN5PANa+J0HtI2DOnhdmHOQQW41oJjBjDXTAC/89GD1FtQvxbuHm9ipnsqU9fWbgs6M7EnQ/+j/t1ff6+Chyaw84On4Tgs82c+A7AfDM67vWr5FCjDN58p9LPpzsN8sXfzYif7jS/HQ8L0HAEDI5ib+g2tAUtZ580jIGc8agEl58JY+IA8e/fr12XKfPf1dl8+LDXNePOtOe/SmxYf8W9d7NEj9zzH5vIjbtmo+w/A72WuUtHHnviYl/E+N7sd+9+l7bX761pvgP4l4euPz4i92PX+ie0vPzwv0FXlF5ldS4gVz/r19Pi+64h1gPvxw/Ra+R3gCUNXFAzlB8syZ2sSB/5hM1OB7fIFOZQ6Unt0+grb73pS+kYDOFNVBNBM/m1Qz97YetNMHbxCBL8V7DrzVBwD9Ipo7alP+ULeP7gwi+gzYe/MAr4oWyPbn8S0K5t1SNpvbBC+fiy7LPr4UwF//cpc0twaQn8Bt864KVAqYg9okeNwBc8CLxJmv/7yxPD0unOyZx00L9HPqBxq81YUTPVrQx3kILgCSzFuZuf89ewXAQQfg4qxvO1azgs+d0zxrvQ9i/yz1UbhAhl9+nuv3gfDg7/v8+3HxbUfy2DcWHdjs/TLP3rOdgBT89077vld2g5df/0KNt1H8b5RIZuyY0eZp7vf0cZ7xqpwW4J+uSkCl0ntMHnO3bcZHV/5ns4HAOrh1oL36s8rfffBdtfKpzx8PU9rnTvb3l2/Q8ha8t9kSkIMa/tTMDRYGlQAEgvtnDoJ3/4Op820lAEEw/IClS4pwSNdzAg93fCpwaBKlcZcgKJf0aQqlcBIhnOUKcVdLB6HdAFsRwRKh6dVyFbg4FgB+zxz+Os8PyawN5hMkvVxhPhoGHuXSNIL4yNLFER+lvBWCY67jY27gfV96BUX6ZuLTpNl/7wPw7Io3S39/cSkCUO6Jhmeenw0MGc7SktKhslYTFZaxBSlnNu7lpM5i6TQ5eJYv2eFmX1cCsYy1TdlWzBUbJHXDdP1OlVjDDeyIti/kdVriPsOwyp4rmrNheBR5GwVxu1x1+NILKBIP4wMsH8KQ9mDPWmJwjZT+XmuTrlIbf2fWezNZ70nxiAjBzdXsZBwMuw4F+lQ3tbu1TtecPd+LCsKxYTTEYFdU6y1MuOHGBQWrQyKB85nL2VKHoUmXA9GietnyZldFfB6Q1d3YmanaSZpon826tjnRZCVD7chhix/XasjdsrN8TEREre9CzJxHU0naVKJWuYSdb2G2VO7DXV+mLhcWxL2TfOiktMdIV89UOFlpL9TyDthXFBPkuxf1kJQYf8CMXR5bynCi9PJiEXcqQpJL0i09fVnkdExsb9JqdfQD0ZTO7lX0z/Z0aKCiEnYHNjdyuA4VtzmHA1s7W1NZbWjr3mCCCJFoxJmsPsSJjdGli1rqfnNrdA63bGLFUBO2ZrJGC2/HgsTC4jBdyBXrZclYr2TMuZt3I7lxZK437frSlaOBGkF1uLYQC12WBw9nYXraGI4lTcKN95cNLctSsh/cfCVTzN2xbm28VdX4ktyoaRfAIipuMMwiFHuV9joOs2FyuHhViJ3yPmXHe3uXJorn7I7ajFtG2ptOhuj9DmHtuNmvNksn0618rJB4f2TMPhSozIhMBEm6yzZq4zFTWcyya2SViFdVWbaWdCtcxIeXIWE2x+2kJJx2araH+HwvwyXNKD6ddGiBnG5qF1owvaKjDS+tuUsm38XiKKDkkiYyGL4jIRzBUd7urNzLxNOwI/myRS/15dxdjlxiy/HV0LmTDkf9RKj6wNWtaStgPPIuxvUQHPKu1lPk6DD5mqCo8ihY3LLHD61b7RT+gvGpblU6lbi7MQp700i5cXD48qyXlTU6O1+7do5qGmaNbpBslTWT5lq5Qezyq1R50po4TXVNw2G4xzHCQ2s6cNwt5MPbNJvKpG81NrvYaZ4mE1ZPMKOOxtj5rCTTa78yTw52YKtuTWRcV9WrZHIbZGAO4uZYrhGVqySBILfWQeNENT3xLZvpTtlzJ69kWMRsm63QaEc62h1iSLveGc+kbma5DIwi7qI9jPk5NHDVWTyK6zydDuo1i7ggo1pWxcTWkEbN3cV8cgQ1eDE9l0FwikvPWAkxF+lQYFosIWse9nNtdCep2S5JO8eGJcePPn9fHXeVp66OfRlBEiq7V9M04Z2WWJe0uUQQcjDJHULeGLQ+TgKe5+c8z4ytLV7d2roc89VxGnh6bBpmrBmp2nLsmJW6t2RS18atGt7FNYki28hoNoawPPu3ZViMG0IwwzUlu7toa0yM10HnQRCultavR0lxN+jeooRzfKJzbCxDKWSWxGbQGuGq7OChrr3Yu2/rJb8bIOu8NhOAZeroTJhb2jY84K5Ge41IB6i9gfnVUPctjFx568zAPWoUGy7nG1g7KgLPYSfreL/1XdK4zHIqz9H+aEWa3HCuP1Xajquh+/Ja6sSkOj0up+sbfKVhW7RvYtMI0ybWRc1tVdqK+tPO22eIeHEZMBH5l2XjlxI35H4JC4aCbsGecKTKhuvILL+VUnf0KiFeXfetX9GsuJWqTOFpzBnVHFIm+iZMbGtwRKKb9YrfaHRQqpAtTskh2m9GyzDsLoPErFvflTQ6uK66VgzGueRLhjqQUZFLKS5qo9jSR1lkh628Mtwcs+F4iYUGvUpdhRshTM+gRGXR4aQ3FGOtmma/NKtUyofqDMDM7JEbKVi76+Ee20a4TdRE22SbY3jHhoxXGg3LWkeJKCrYGe11ikL4hpqxt/ZY9LzLiNESq6g/IxXB8dNNdVp1fXGuFrG2N3WGw+iyxInm6Dq0cboeRTcoLUV3dsmp0JmwDEJmF/v6Ad9d9lJrb2UY+MSlOCjb0qgfAE69SjZGyPoQ75MH92yNWBxcOx4l+3uype4gCJcNq5iFJe0FXhORsdjIVsndxOxcDQcSIVnN7uk1tUM4by+sT4Yfp/EeVXKJHFaHm+bsfWxJ6+2pts++FDfe9rbc3ss8lHV5jXH3TOiOV10HEOJc5DFJNF89yoF5XmWQ4scdHmTrTOmPW8DcPqvZFcWUkxYw3v221y+QoMruascuuzhR5QLGSDmfKnoFQ/D5cl3Buzt1ZfEsXGuuiSux5apjrWQ7pOKlkNDi1j2LBxbz/JLmTtUkkDdJMu6GlXTa9YiuOWS34S+7Pb1ZJwV9UIhiVGwiQkjn2q1IbS2PTlBROF/tMi7HaJl1Lgaad2y/hVRjz53iwyRz2/ygHizddoNLx1dXx+/rLNzv6oQ819i1Kw9LXboZ10hHofG+0dvQ7ibknO9A++WyjIt5y7WmHJVB4+WqWqXWkzxEB55zTyVZENCptiImiFsw62zubCYHEsKJqaudzB20OfGmIzC4uxTHFGR934vyFQyh6eqQH31o3SeSoJar9MLjTVJd+tHi79fs2DbOvgmVcKtk1fpUpvA5hkwdZyPh1m8Vu7P46mDeanhNEbijMiuaZ+7WUS68/FzFme/XU3SWSzJNGJlzjLVwgU3RKHz1ytoRmfl8IyL28rI5K7Fd7p1OO+TUgeO5KwkGqyNFd8zk0aY0MuZ431XoVby266BE2k5WViy7FclYX8suchzKi5LWXW+xpqca3NFMtauxg7xo2wfN+sKdyrPKEKYY3kZOQ4RdKmbsYbIuvBceuGBVnuFCzlJLXe8VnTgdLwREltP2lEdubug0l50I5Xbb7KiYiSOKT5jcSqNcTWVLTXlLaFDB6hFFCR0b9jSfaGNxS63FROgvVsxIPCq06LZSWYMH+/QDQ24NMXPuhIhVubZFS3U1XdgNmpMULWz1JCTU60anc5Fjt+meWZrDoWtw+c7i2A7F6zqRoyBXsPS8UWROA9DdRA42+iJaVZV4jE5ycBfcust0XMHj7a4Y6y1vrybmUqgeuqqu9YFCDlrpeIbtuKYLW5hRh+d60x+xXXZY+i6VCx6tq5xgW9elqZPrs4typx5dsSmyW28U9E5cr1MKKeHQVlaEd2d11HC5i4uEXx832vHOtMjUXTqR2MPXNnXc2F2tMf1+EqaKLxQHUvKmgPcG0E1U2qwrNcM8H926oBgMiW4tBjl5GgZdEUwujdlCp43KEQZzd77c6EbfaTqv3CdHVtFL7Mngmb5nvQvR+dU0HQQoq/y1rJ8uhI9tSxpdmmqyugmRs7ws5SgbbZuAPRlOMSyH7cGGifi64S3ozONbnbIQgtFZCt4tNzdV7spSdRljxVgx6Z4ZXRSz5lIw0Mbb4py6OV97xLGONIcYwo1Kj7wR9HAQB4K84RjVV4rd5nQrvBNpM8Z2L7JaWqqDyJKRUrKdd0lakR2JVLimOxTkYyoAvD6N1v5GbPVzoNMm21z4PPEO92irs0Q2aDjYIhEj4ilTv7nZkXI7c1Fh79ureMih3qb4EAyfqseFmTZUUGpZ16jTjZ0CrdRMMEGsnRY++QojyccuhRrFKIRckYhLTSDdgSm0FL6uCxrhstzcbm3XJsUlQRD87SCKNeruzK64IOReGIlMoEljfYEdjhu7284KEe3K7qm8NkftfPGKwjgLJp1uvPpklTHSwsWg8kZLj0Zab/OelIjKdnVWRrN67E+g/A8VW4Px52Cg3PpiCl2o3e3qLmwZeumzY93XcTXxZwrxd8b+OFW6Y6wo5HILjD7vxD11E7uaYNTB0SH6xPQdeYOQliawEU+mqh+OzlYJCuc++Em/0yeLab2VAOFm1uQ9jl/Ce1am3YQGO0xI3cAPvCHfiEjK4agIG0uxPuv33GoQbj3KjIDsxJ3d7Z127WV4T7siTHuKpbLMMET2JWgppPYQYorMpD6QhXcZegKGUVTniBMKSrG1epGUb0i52sRgnJBoSqaCZiUOBA6BHQtm7XG2sNZdxSmmnMMap2l9H6be0bTqJHL1kAxOjMtYcNyirIAbS/p6I0wuScHG3hXgu346X6q2ZHYqgnVoNZHNTk6Gcj+uu75zEI6VfMuiOaK67vaKs+ZDUYKuSHjS2HiIoKiJhu7s8UOyJw8DdDRXJ2U7DVPYqQnK6JR8EvGIXm539dBmzBmBCpSc1Lt4MLSz3RFg5jic4FQ+DgJaM9ubfa+TguFYjjZWa38FvMCiSbCDPb4/EliBnnmTqlxk5XA3+jCeUMlzi7JZkndt6C/btQs2DlmJHTqrvLtqExhleMFMKoPr/TI4slwvbTmPHRFGx+zTHgduqjvcg3jnstnXjtU1gxEJ0Oi6ySQOq6WL0aetc+PQgOwPjXuU3FStXZxAXfJ4sQWmo6xAtmmTj8OEblH+oPh+o57KxBUSNDqAct/fe04QeWwTCcQgsXAYQ+JJFCHrNvo059WaiJckfdsz0zpVhIrAjtdxF7MUUmjGyQ08oGVzw88VcabPbILXZAZLwhUL5T5dI3d0PZjmlRop0zw6MCbco+YIRapxl0e9v5p+odo+e9qtTDo3dqbXxWcuXdKHKeGpzYlbHnzvfsQHXFTdRLoLWBqXFXm1uQTRJ/HUndHxRF02ImuQHQMxsjpYHLFtS6wz70dusi/bcX+iRHvqZa8JtmHHife6P3gTCAjrh9ubJ8ucOqQTlp/2ZR+VO1zLU4X0/QmLETvBjTNlk8X6ikl20qPbNOKnmJJ4g5ItqUg3d2YTERXV8l3DUst1pCry1YbLLeSgisTZ9H47nsXGKYIubrqqJYF5d5ZBpKW33xxTsJNyVvA0BW01WfI1pana7VasMC09GjpVlodsu2qHobiMUfzN5SC1LW5RGw7V1r3wS6wQwlA6r/b36UCtnF6EVi6U3HZkKxm3agM2Pfaw9jmmWikBeg9g+CaiR+p2Yp1T7hDYWSm2RODTMeEokKBpzlkCUwOvYcze8cls15FXuqJjHWR8pQ9eTCWZcq/3Xu2moFcFBrDR9YdJFMNpFRAMchCOy1yA0HrDWs56me55ru+YMdgdZILVoYSgMU+Nq5JEbld+j9b9gA2odCmhfnM8ZVvobncHFhpDoyqhiyuFAi3bDJia4+Z6r7lKJlUcDPLIatnyfsecp2IXhEmkC3yoCY3f+yuESzE7GIaTJabwWl9nF1gJCXoIh3VrkkbIaaWMtyW0rCWaxWRZEVSYQqYyvUaCfUGMJUS5zcXKppOxyqRLWp8qFK4EqloqG/QW7A1imYgQ0zs9eosbgG2S15/2qbJb1Qd9hPhgLxJyt8GktYGThWBnRnxL1yV20jOYW4342ZqOG19yncG+QzfvUoqOWVG9Eop5xOMQPR5pgroJkqQ14gRpPq+HA2VrGURec/qeGCHAFYyc5APpX0xjI8lnikOipXjfO+HOaZG0hm+kucfTJBFpC8ompwbN+ZB7NO+o8q30EqYoGLQ80E1ikhdTdifYD5lV6PuMRRfqEeySql1/4gbx1K5QT2tRsUwryYtQ39+vkM4y+suNXmXBXraoOjtlPHRPlLDw4/1JvrS8dUEybRzEg37Z5QTLAVi6xxNlCPdpT6PbFjENVR0gXRKcFXa+1nolUasmy6DznrNIOWuj5Hjc2NO2KLGMDzj8uKJtDTmV6DodIzsT3P2G1Tgw0lwikbCzZWUjcVjvJ49h6xIN9mzTxld8OeQmpZQ8c3IgNUhLMPouJ7eq0P5ezt9j0UQSyzeZOO7WK5s3QxTdwZYcUcEeI8oJRQoPk7A+pI1hg+wOLY8nKWlvlvAtrMxG4zdSuXYP99KS+dxNe5DeeKEvA1yjSM0p4Vox2yGDLNqGTqR8aPcDcQbz6gFF8xZrjnAcexJD1Md+1e3t8ADmykpOd/tdvJQ7R8DEFeTr5y21pxp/g1/p0MvKcyz5d2WIwsMmDPCojmXCvfWaomz1pdU7LZgXmFEgblUXHUSuzpGLEFBJ5UCCnwz26KkTrqdkqPgd27K73Zqg72Pi8xcJwAZRLge7A5rq4STZ6rJYQ+hyZW/7ZlWdg5Cz/FOCt1mRELc9uUOaJqxx7x7ZozUdlASHxITtyqwykK21jRBrwPEjAdX3e+9BWy3yO74+C6uwByimVXSX+UMF42lJ+QZ4n7TIbe0TVCggshyH8JgmwFE4wzD/ePn4Mh9PvB0K/dc/C5m/cv9/9s3/80v6b+fBj5OZwPE/P2R9/m/o8uvHl9pLgCbPA40m66K3Q4D/fJzx6W8PFed14/PHFfNJ9dB+OydrnWj+geHL9zXzIU3QzD/xAFe3zpnPeL86TdPVD/U/vkTl1/lnU4+DpOcR/tfcuc70QNO3c0igIP6KvOIvf/xf0O2AbLopAAA= -->
