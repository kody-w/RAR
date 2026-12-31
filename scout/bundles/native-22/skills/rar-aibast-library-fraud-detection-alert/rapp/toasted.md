---
name: "rar-aibast-library-fraud-detection-alert"
description: "Points to \"Fraud Detection and Alert Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Deploy AI-driven fraud monitoring and identification to accelerate investigations, enhance detection rates, and improve prevention."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/fraud_detection_alert", "rar_sha256": "0edd6189f640aa4f4ec9c7617e59ce18e1568369ad8141f2e4a27cd0e6eaf78b", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["fraud", "detection", "alerts", "transactions", "investigation", "financial_services"]}
---

Fraud Detection and Alert Agent — Points to "Fraud Detection and Alert Agent" in "AIBAST Agents Library" and doesn't do it itself: Deploy AI-driven fraud monitoring and identification to accelerate investigations, enhance detection rates, and improve prevention.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/fraud_detection_alert_stack/fraud_detection_alert_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fraud_detection_alert_agent.py` and embedded as the fenced Python below (sha256 0edd6189f640aa4f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fraud_detection_alert_agent.py` first:

```bash
python3 fraud_detection_alert_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 fraud_detection_alert_agent.py   # or on stdin
python3 fraud_detection_alert_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/fraud_detection_alert_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/fraud_detection_alert_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/fraud_detection_alert/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Fraud Detection and Alert Agent — Points to "Fraud Detection and Alert Agent" in "AIBAST Agents Library" and doesn't do it itself: Deploy AI-driven fraud monitoring and identification to accelerate investigations, enhance detection rates, and improve prevention.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/fraud_detection_alert_stack/fraud_detection_alert_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/fraud_detection_alert',
    "version": '3.0.1',
    "display_name": 'Fraud Detection and Alert Agent',
    "description": 'Points to "Fraud Detection and Alert Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Deploy AI-driven fraud monitoring and identification to accelerate investigations, enhance detection rates, and improve prevention.',
    "author": 'AIBAST',
    "tags": ['fraud', 'detection', 'alerts', 'transactions', 'investigation', 'financial_services'],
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
        "upstream_slug": 'fraud-detection-alert',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/fraud_detection_alert_stack/fraud_detection_alert_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '9a6eb5bad9a0b897',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/financial_services_stacks/fraud_detection_alert_stack/fraud_detection_alert_agent.py'},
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'general', 'checks': ['The outcome is independently verifiable.', 'Assumptions are written down.', 'The result was checked against the original goal.'], 'confidence': 0.0, 'deliverable': 'A completed pass with the goal, the method, the result, and the assumptions it rests on.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'What to apply this capability to.'}, 'refined_by': 'rules', 'signals': [], 'steps': ['State the goal as an outcome someone else could verify without you.', 'List what you have and what is missing before starting.', 'Do the smallest version end to end, so unknowns surface while they are cheap.', 'Check the result against the goal as stated, not against what turned out to be convenient.', 'Record what would have to be true for this to be wrong.'], 'subject_label': 'task', 'verb': 'Run'}


class FraudDetectionAlert(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FraudDetectionAlert'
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
            lines += [""] + self._checklist()
            lines += ["", f"Deliverable: {_SPEC['deliverable']}"]
            lines += ["", f"Source: {__manifest__['source']['upstream_url']}"]
            return "\n".join(lines)

        return (
            f"Unknown operation {op!r}. Valid operations: "
            + ", ".join(_SPEC["operations"])
        )


if __name__ == "__main__":
    print(FraudDetectionAlert().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+V6aZObVr/nV9H0mzgXx+ybp56qQYhNC0KAABGnXOwg9h2Uyne/R91tO3kquXdmat4N7apuzvL778vh+PcXbxzSunv5/MIpW84wXz6+hFEfdFkzZHUFhrU6q4Z+M9SbLy9i543hZhcNUfCc3XhVuOGKqBs2XBJVw5eXTVaBZW9Ib2P95pj5ndetYPK5PKyjvvppAL832QD+9VERfwaQTVGvG075JeyyKao28Sulsq6yoe6yKnndm4UAMIuzwHulDljygiAC9L0hApSnqB+y5HWu/7iJqtSrgmgTfuf2uQxMvCKVTVdP0abpoumJWVefgODR4pVNEfUvn3/97eMLWFO8fP79JSi8Hgy9Cf9d9lexwZ7CqxIw2axAixV4b6IurrsSDIVRvHl/+/CU8uPmP/4jn70u6X/+/KXavD9fXp4/+gjESSMgktcPUbgJvMbzsyIb1k9AwbO39psuGsau6jfeph+eGvn0tvMHUt1s/vWc+/BG5FMSDR++vNTNUz2A4S8vP2/qDtDrxuffn54ozYefPxX1HHUffv6B04/+Hcj4BANcf/r6/v4OCxb+WJrFm6+GJvDvtLooyJoIgP9Jvufzxvo73LtKvr4t/lA3Hzd/j/yU51+A3zd39AHu38MCHYCdL5/uwFE/vNN4Grd6mv/Dz/8EG6RRkBdZP/wf4PZZUjV1P3z4eQNtfn0bSyMvBAp819LPH18t+huYf5v+TuafOWmAD/3fMvEuL0D4xsF3df4TuVf7/xu1Iqui/ofF/zcp/B0G9K/Nr/+ogf9qw8dN/OVlFxUg/DvPL6LPm99ffevXn8Ifgz/99geA/m9hjHrsgleEr6VXZTFIDF+//vpT/zr802+//jQ2wP0jr/w6dsXfYf6d9l/p/EWp76s+/HUvoH+t8qqeq8334Nv8Xjf/o/vj08byiiz8Md5/3vw5hJ8PtHkK8Y3omwr+FMY94PVPevz55Q+QqSogzfialr4nqn/O0psvI4agxOb/l8T+tBgnSbogcaaw2wiqqd8+bUyQbYO6Gp4KeSuBINluQGYCeTjr/5SAN+DtmZq/ucyXqniT+3++rYyzIvq25s0MYwcyuM7pr/ge8JruFTcbPm2UASB3XQYc1vtSffNNwPoGOHj/lKWogxxsByr4RvA5+43T1OvT5/uPBAecMKi78Cn8lwpMjH6RBZs4ikLfC3LAFYAIv5m8qqtoU8ebOc2C9C9SAa0O3frE3wAmgPU2wH9fVWd+F/JPFn5uvdf+q0DNdz96jgKwAkBEb+bon5Wrr8H+rgdOAeCAWQAdr+pB1fm0UWugQ+AEcVeXP3jJntUOiBiOAVBFGnUglN/UGzX907u8MAQK7KIvFfBE4CWvFPsf1utTr3kTtO7yzYf3RSA3lyBXvxF74pXR4IXe4G3mp5eF0fLpLbrf0sfm3c6bz5u/9fvNhzILurqv4+E1IK9/VeXnTToMTf8ZhpNsSEf/U1CX8PcdsJf5oNT/4r1C/vJOCvaL2odL4DPw2wT8v/5+XZw9jZ95xdc+6qYsiPqv/QDs3cOv8fX1e2x89Z5R/Db5D3Ov0J+a9S8yvIXEN8n/MvXuqZ836CfkE/KcOgIGnq74/nzenBTzqUk9etP8s6MBgHUJQjjwimLd+Ovmrcfs4W9LAB9JFyXPxW8s9YAn4KnRq8s87fWl+u4h704fgEyQPEO/r/8UjK95YHj63asZA6+q6mHTg6lqALTDZzFJomfDVzwZ76OXz9VYFB9fKq+M/rHRa7wOTA9A+GdTCLwTZOQhi17fvmfn58tf22c79YZnbIT15w2ovB83z0r6cfO9KH7cfOtvXjvQagSt46/PGv0kCZaCX9/Xfu/N/egFNKjD2jzZfWsHn3XgvT7/MxNe0wAF/HuCG+on6X9DA3Bd1I4ZyGVPhn5I+INw/Ubtj1dGh7eu9/eXb0H1rqX7mxbBcuC4v/RBPQ4wcBxAELy/GRrMfXPz7/79d576vgcEN0ZSYBMShSGFMmxMEYjnETERBWxAUygdkWwQoUyEkhSDU6wXMiiBxlhEeBgdhEhERV5MMz7Ae3ORryA0y+zJB4tgYAb1gpgIkRhh8BjDPCIgSCSiSYpiQC4NcD8Mf2zNQeJ4F+5NmKfmQPV5xuVTdb+/vMv4+4tPEWClTPQK9/bwMGR5MH68q80RchBoe4Opy8APZo49QrI9kONtqnT6MJbZZcTosTkgUZFe78otX/Udt/VqeE96C5tVOB+TR3JMtvr+6t+qCB0dVMDIJb3t1W2r0i0E+2NiMnEEw/oVJsYjAouP2/7YWEPV5CiR6+2qW1wHFdIqTpbkVkoPXbED+Zh2NStAN8ywzrqrPZBYip0o8M1LBterC2/30L7fOy7ZXu10OImIZ5OWKUDC42p7K5rkYbbPh1ZD9SpH/WzOyitae/5kG0lxt2yxFLSwOYhkV9o60W+luxiSqsJ7BnXVe1czQzLW2by5xk7dTfn6OA/YrZw6ltFmcp/RNrrYM0UGcoerd5dcGQjGDcq6H1Bvkau1TvqB3Qn+3i6LOI2tc3OtDo8T6YyRv+4StWbxPTvN+07ugjQvIcs81vckvduGd7jjaExY5TEm/ePBci+sW9VxuvNztp6WU6/QJi9x6EPCy6rsI302GqyLXVreNvgpzS4NLMpe5S7RXUR7KozXxKAuipW3nhOZVugVk5BZhSuqfflIb2Yb9tJuxpTKrI5LgZVEdzRuUoovWhrTOkrPBHEIhiK+Xb0bZG+lodGvvnt5RMhcHpFyZ6q9MeOEk93heasVWd1pELFPlCiY6JB07Vvf3mmOOyJKXx6Q5PYQbnoq7VbG5YbW8i40U8LEldvSIl6UlsB1kyu7CNeEbnY8qMvoLlfv1KhZ21jaxEoPpoKO3fYcG6w4KqpKqBdcOLN2qJUaSooNy1dYLCETrFWIcNkq52mVzcy3r9RWynuzLxiiMRlTe7AdzpgkXvDX25HgXeImd9tjtadYrb7GlQ8S9cicDxG/bDk/VyrhHDKGdo2KdlsVYpmqpyq4eHgi5KR0xSLXvzl87O4CVr316dHK8zyyy1qhVOXmiM3Bf0yCdt/vfOYhUNI6BHO2t9tK2Jknc7/mpic+IklKUR3fP47qfNrdWWgcjyEKxU6H0geWZCPcWZxVlq1Gr4pxTgyER8xxPt8OQtgJxpqf+ryxY0JXRF3s3XZvBjuaTCYMKrm03HJSWBgcVaXrOkdXj0EyxCay+1nohwvF2fcDd1Vq2xbjqzgFitXU8pz6c1X0E9qe8cKlulo6sPscL4/CflCaVQ41aYun0XE45UI2FkRrn/x7LiuidjnZ0TWbFCsoLkZnTXRi2gPeiH3D95TqitNq6w4L0iKJ1GbMrM60P2dsusrS41DE5+A8B1koGL4cS3jCDznnEqLo7G/K4gekr0SmAxVMjwYCNYtsuKUcwV5nK20SIpgPLM87+V2YdaxGE03bnvCE7R/Moyc9EcOM0WccZbc0ZlqPlk1Mgu8aVu9fBCfkeiuFZtsQRs5q5+bBBif9zN4zUipX0xiDwgnrZR9jDz9Q2EEeLlyhqtQ8XHYl0nOqTwwIPpN4sNXGrKxOGGUhSl6dCoQbR8gw9rmYlyISravFnMYKyZc7vxJKWyE4jt+rShGFiUtj4oTSnUCfSRhWl11YWYS2TR3FHh4Jw596nBeDXLENk7xSN4MPRLUI1ORS40DDl9shUuvYIJ3ohBat+pAGHSIcJABpha6NBI8MDTmfL8NZH2OZVO6ILu0sshKRu5DoLFTnmjj3Ynq9+OEtE+MsznftdnW9lsBy7ZRdU9V2by28XY64Rgp+Ssdbt7Sreo+Xd8R/xLO9xlYP35et0eA80tZXiPPvqApIUnkM+62G746LhLU0Qj8ofRgx9PqgMObkpJRmm1aanpaOd8ztgzhfcNbdRbwOKwo8LMZ9S0SL6j5o3eceoavtbPEeKUiLwjlUNJyx9EqR0TdulmI0nMK4bR7KNrXamlZopFLDivcUaUYchYMvDLQ/Mn7SxUamODtFiIHkREcJkCjDWGRz+p5IdhAWCBy350W2Iy+pZjpBxpDKjs+dJpWYjB+tgTQg6C5mY1DxnF0Xo1LkVevy9HGvII0acJrV8sGxvBBYyzP8KuKmbAkEXFrHwcphhlKd1URAd3P0GW2HWLbC7prpgSdztDTRzeHUicMO2AUaTKu0eD0ojzYctMGBNMtOO5eFFDmD5MJobFzoGr/Wu0m/IyWhGpcK3u1nLaDxYtcTwj52CG4fZAuIMAm178mg10ZzrzAmR4vDquxGQ0Iu9oE7XgSzkO4CRJ9wmqbY+Byn+KPD8ijGmmAqCxlTJkq6PSQYW01aQwZUOGrn27qN+74dd3t9htSd3i9LOjDJREa0w6CUfZpIbiomGFuiEFpw0kgE68iDM1h0vskrPnY7q1BGyldhHQoo5CwqVx3NnVOfqUeJlQUYBVmeT4tbLFgIbeiHxhRO6x2ybhK6lkbbTll/BZ6Z9DupEA0eu91IifSULXbmkOtoL7yYXXIRYSj9tJ0oP2Ova973aza4sbzEoz8JqbE/k0ebcffH1iVmfhkPGXWXBadddqoDvC5sZ8snVFIhM8dy4yyKDMgaVKOzbwoGddQJe5wXvVKQAD24aa+L3szOg48Qs8lNrTAQa4JoCSNwt/LGlG1ZuA9BFQ9RUGQnbaJc+S4SO9YQjVR34uR8LvnsQbT040RUoZfg2bKXYgq+6S7tZotd5+JhugmoZAkHvZG5ag3QLQHhNVTEj0vebOXkHJsdI11DqWVbKcyuwRL5MzIsq9avHn/EaI5k6HxwpivsNlyPO/IUC1TML/jtFFxTkbczsscbC3YMU7whnJetem6GGXk4hnaD9AZ87E/W9VIRd5GMS1plo6200CcH2t8OjKUdjg9WquNirVflYUsk14joHBwK3bLsUTnuUN2ZMWsUItGy0/PeOFihxGyLrLjcfUJSJIKa1iw5ZfJxJ+k7Q75m5wUr8K0hxg9+J+ehNEqkpOchnVBMba2wGx32C6+F7vZQ63djENX7mmCPi0Epy9a3Dhh3xMr5IVc7MXrohdfbNrHnbZBLmZsOl7vbTsQvW/xaSeb6MIQrcvY1sdeb26CYAQddqfZ62BmDeWjj63SuLvvtzhYkaC1Dkcjvh4ZvZ7TKGca5lbK7qsCd+8OevPljquNBTpGzQ4rkCdl1rTHqeXYC547isjdkVbifu+Xaydd0CB+XShvTgxvAXILuEQhuKCW7iIN5oVIfVbP4JiLnITli9cW90WWrLnU/X0xQ0laaiwZOobf8gHq3yrWmsTA5lWsRWiV2UNujVtsei0tyj5fRr5jUkq/SeB6mPoBkkTQMPFTx67oKO2hbN5MgyYemue3N6wW0CIFVVVNnn/2de1X767Xt7CRoCZ/Yxg4vWZiNSC7CjwfYOuiJ4RY8s4RBEHG4dkgSG1KCE7Zrp2KvXsddhPklvaNZah2OptPrq5egbhxYnHg3L4liaK0I+h2C3rvq3A3obcVvs09CIQNhN1XAHynOegZpjNalqW6QRTaeIBTmhZxHguelJUGwMT03fCaNCaKTB82ksl1/6VPWM6UxCJJBu2e9igWlqbAgNQm7iBvmkpoXEk1r9c7LoI6NUUseHoUZttMZsfKeWlm/g4IQizCqv5+Xk0fT9/V8ihaxXPwGHAvMQRTEKj7vt6A2CQZ3zCS48xqajv3tA995tt+7Y3WCasKcU6g+wt6c3TKu5rBTeLVKAtrdlXYv+5fHNZtTgrpToB/KU0rfPRCM2VrpQ7Ri/yaNvd4/ZPh2vmJHwtuumHOCSVBJ3QU0O+m0FsDMBapMsOo7R4mQS5O5PqqhH0pgzu12SZcVuexsHRG1bAHdx3Zky9tVgbiWx+Ht7eZudcwO+djMawUQddc5P51kRM7LA3lKSi5AqtyucbGzu/16wgJZp2aL8/b0GUoYnxcUYhdLid+wUYD4613Oc/s47ozywU8EuzI2e0OE0N/PcK6crofbnYxnMwytcKveiiWACU6EwmaHYGKsFetD3RONK8hOJqRsUcXB4+xktUZ2Uj9Kk98W3l2j1O06yJRRRG0cPchRWoVMuhXr9jRwolru0gcjEBQ94FoGKrHi1vyKOlEqx9P9oNKD2LM564GuojyY2MAg5MQaS5dp/XjBz9N4Wum1IfCwyw53kFP6eDfTNBvb4/5mqksuBKIcyjfMRK8JBA/QA5RlOG36GeIXEgkEcW5QkR5aRG4yQw7du6de47gdLp3okU5pU7feP1LYNRdiNwijkjTDXPdbQVe7Wu+9uklTi4YlEq/uE186w+GM7B93I+WJTNiOp0W2eojKInn2dAmNxGof4N4xmyS2whw6Pvi0eLooO2zpsWjraIuNSyxfG0Q6R4+drtPKbbztCPKksSHZgBzcotVFJfxif2HSXRqVrHMweX30GkOrgntOMK2s7YntdX8nB3+b0ITjMT1jLLQ+l2tK8P2lO2eRTl49FjqIEAOd18cJtGsyMkfCSqyBtoBUFp+xFIuDYH9KwOGnuOoy5zudwkX6Atc45+uZhKJ1yyvoWcFqaAyi8TDRUhnix8jPtGmP3dP2QuU3iSFdEy3wlJt9Sj5nNe5fTUKAQQOVjSeGd+QqwePM8CgVfmS2WxFZQ/RY6MUnAW8RtndQDU9Uq3aYyRaWrvAt0KbY4ATpHzDRrAb12PCVTI02QUYTtCzM2qXXM7plI6rvbZXgTtYd4tU5si5H6cbI5mweaq86xxpkEup5QJTY2bKaN5DZIxq6e6JSNwtFwjAFR0uWMnm6jSHfA70ovnQXA08PeoofiNG1BM+e6IiHo/q2d33FDREv1Pd8Vs0DQ83+pKYIfwXJXhttGZW9YBUhSiy3WE6fPJm4d2R/Y4eWAEehMN5TFRmESp6q6DINpyK9o0PQlCxw56SKmyhXjWR/T2xHjnzDhxxVcXqLayndOsWHqFGvRwbFJeuC8TldwmX76MbbYy2Y4DjdpO1jP2WtjKD1taUzPFfWqaYCUVEYgplThlzg/CTULRG0B/ZIp/4iwscWl811e2CIPKHYrEYwuocP1g1y/eN0BvVTq4ZW7Ikz6F000sJ7K6Y0Zr8vIWJrVeYiFlCtqL4caLFOlJOb0uWeDg4qUzX45Qq1UKIJWGUjC+ddawcfuoiGj5mCo9qFNTo12xs2ru8sVuynaZSbEi62Ybji+eRrwAPGO5uDEW83TrsZZBY4teeSvkqqhZbamfSl/cxQsjqQLeaERjUvRynddpWDMqeWtJQGoXf7q9kFxAkck9tVy8/bqMfvusYwnBpeGbd2kiHqgyseuVMnuRhPWx2fsOBkLcknJzy46s11O+X55bD3rlCyi80C91ekOBxdZ1YaHbtG0QhJLbZKJm2tjDbKlpwTMHsqUYed1lMZMIq3aHUSrFxZcWh9mkf/iPKY1uGwFXNsfIl20wBSF+Xg4MTO+kJC4LL7OMTWFinxY1JTUteeYscmrGrf+DCK7rQjNRTQoETOsvcbzHWXR1/qlj/mkGXvTWYHesiKW1yFziO66AVwEOjbnuoO0hFPyKM15gHro7lnD0x/5q/wA+bovr9IXS3ybuCeUdJfnT3cMWskoI5winKfr48co/Pc6su701Y29n1+75N7Td+XnuNASGg75orBhh8QbnEyulrt9XCVY0TqocAdsJmaHeRGGXfMOdTRcou3VKN1Gq9ZYabxKCP6cIjXcd8OcrGFepMEvbw9Eve8cvfaMh1ieB/W3uRP8jEpalAeAWVSPu2QHIlDu2fDPTg1IvkxIBkb9vaPsMIMoPepyo4nDMUKe2DpBGLkbXxkVxY68sDkD9ywIFUPwKmZJZXJ8/HlcTnJMOzJI+xupQOC60eHRLEGAb2VLDuGh2MnTrwM8B6cqT2Sr+9Ja1D8fDdjZMT1nhipOTqLQQYXzFIi5jXxLZCJ4IPOpMIF659lTDozoI9kxibWZtXxRwzb4R0tojQL7R4i+xj2UMguDT0Zt4gMyKqqIXO660S3xRdCk4MRfdSyDLWKQUFlWZlFKO+iSN6G8kOYgoljE0kUogAeyyP5SHmsNIyj7kOyltPT4QwdH/xpnhvDA1XbkXltCzM7gb0dQMtMcBz3r5ePL88blPd7kP/6uuj5Cfz/2Zf4t4/m3+40X29AIi/8/Err83/Dx28fX7ogA1y8XSv0xZh8+yD/l0uFX15xfvmO88u3S4V+7Yeo/Pp6x7oM3y6DBi95/kegNy283ry87wN/v+7sn5cmnVf13vvN+/Mi/k9X1a/K/Pdruie37xdogEn8E/IJffnjPwFtT0NAhSUAAA== -->
