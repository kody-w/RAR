---
name: "rar-cat-agent-skills-power-platform-solution-compare"
description: "Points to \"Power Platform Solution Compare\" in \"CAT Agent Skills\" and doesn't do it itself: Compare two Power Platform solution exports and get a release-style change report across all component collections, with breaking-change flags and a deployment checklist."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/power_platform_solution_compare", "rar_sha256": "f7a8f4e95ffe51f5fe9fbcd6a12a835437ffb3a2d86e024cd40436c259d3da8f", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Arindam Choudhury", "tags": ["power_platform", "dataverse", "alm", "solutions", "change_review", "python", "scripts"]}
---

Power Platform Solution Compare — Points to "Power Platform Solution Compare" in "CAT Agent Skills" and doesn't do it itself: Compare two Power Platform solution exports and get a release-style change report across all component collections, with breaking-change flags and a deployment checklist.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-platform-solution-compare/
  Upstream author: Arindam Choudhury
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
      "description": "The process to automate.",
      "type": "string"
    },
    "trigger": {
      "description": "Optional. What starts it \u2014 schedule, event or manual.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_platform_solution_compare_agent.py` and embedded as the fenced Python below (sha256 f7a8f4e95ffe51f5…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_platform_solution_compare_agent.py` first:

```bash
python3 power_platform_solution_compare_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 power_platform_solution_compare_agent.py   # or on stdin
python3 power_platform_solution_compare_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/power_platform_solution_compare_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/power_platform_solution_compare_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/power_platform_solution_compare/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Power Platform Solution Compare — Points to "Power Platform Solution Compare" in "CAT Agent Skills" and doesn't do it itself: Compare two Power Platform solution exports and get a release-style change report across all component collections, with breaking-change flags and a deployment checklist.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/power-platform-solution-compare/
  Upstream author: Arindam Choudhury
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/power_platform_solution_compare',
    "version": '3.0.2',
    "display_name": 'Power Platform Solution Compare',
    "description": 'Points to "Power Platform Solution Compare" in "CAT Agent Skills" and doesn\'t do it itself: Compare two Power Platform solution exports and get a release-style change report across all component collections, with breaking-change flags and a deployment checklist.',
    "author": 'Arindam Choudhury',
    "tags": ['power_platform', 'dataverse', 'alm', 'solutions', 'change_review', 'python', 'scripts'],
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
        "upstream_slug": 'power-platform-solution-compare',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/power-platform-solution-compare/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '254dbcdbe5882364',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Scout'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 0.667, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:scripts'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class PowerPlatformSolutionCompare(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PowerPlatformSolutionCompare'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The process to automate.', 'type': 'string'}, 'trigger': {'description': 'Optional. What starts it — schedule, event or manual.', 'type': 'string'}},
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
    print(PowerPlatformSolutionCompare().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WZOjWJbmX1H7S0Y2kcGOINrKbACJTSwCBEjKSAtjB7FvQpBW/72v3D0iMiurpnrG5nHkbiaWc8/6neXa1e8v/jRmTf/y+YXt8zryqw2fNVOUTf3y8vElioewz9sxb2pAcWzyehw2Y7P5Aq7nuN8cS39Mmr7a2E05Pak2fFO1fh9/ednkNSDj2dOGTeN63NhFXpYDeO7X0SZq4qH+aQTfm3wE/0NcJp+/rd2Mc7P5B/7DN/7xo216oMSTSxqPG3/Tx2XsD/Evw7iU8SbM/DqNwcMn2cYP+2YAxGW5CQHzpn5qEjZlGYdPbsPHzZyP2SboY7/I6/SX99VJ6advIvxNFLdls1SvC7M4LMp8GD8B18QPv2rLeHj5/OtvH19ycP3y+feXsPSH4dVVQP1v2n9zzrt9YHEJxACqdgG+r8F9G/dPQvAoipPN+92Hp1c+bv7zP4vZ79Ph589f6s3758vL88+a6s2YAX81/jDG0Sb0Wz/Iy3xcPm3YcvaXAfhhnPoa2LIZRhDf9NPbyh+cmnbzt+e7D29CPgGffvjy0gAV/KfKX15+3jQ9kNdPz+tPTy7th58/lU/7Pvz8g88wBTfg1CczoPWnr+/372wB4Q/SPNl8tY97/l1WH4d5CwDzR/uenzfV39m9u+TrG/GHpv24+eecn/b8Dej7htwA8P3nbIEPwMqXTzeA6Q/vMvrmHtd+HcYffv5XbL9D4P+A75CnddsM44efN9Dm17dnWexHwIHvXvr542tEfwPv315/F/OvNWkBhv5vlXi3F3D4psF3d/4rca/x/wdpZV7Hw4+I/w8l/DMe0N82v/5LD/zvFnzcJF9ednGZ3wFggzL+vPn9FVu//hT9ePjTb38HrP8tG7uZ+vCVw9fKr/MkHsavX3/9aXh9/NNvv/40tQD+sV99nfryn/H8Z95/lfMnp75TffjzWiDfqYu6mevN9+Tb/N60/9H//dPG9cs8+vF8+Lz5Ywo/P9DmacQ3oW8u+EMag7r72x/8+PPL30HJqoE101sd/Fax/nVB33yZMAQlNv+/B3zrAc+YsqJo7UX2tN9t9vrJunzanEA9Dpt6fNK+tVZQjjdAf1Cp8+EPJXoD7p7F+xuovtRlHvR+v/zXG2WSA0vead4CNfWgxlus9crfB7jqX/nm46eNDBTz+z4HkPa/1N/Q+xGoDlJgePqsbMICLAdx+ybw+fabppk/ZM/7HyUQeC9s+ujpgC81eDEFZR5ukjiOAj8sgFaARfQNFDVw6qZJNnOWh9mfrNoA7v3y5L8BSoAgbwDCX113+m7kH4DwXHprgleD2u9Iez4FzErAIv74GpLh2duGBqzvB4AdwC4Ghi7g3QAg82mjN8CHdbpJ+qb6oUv+7IfAxGgKgSuyuAfJ/ubeuB2eIPSjCDgQIBcAALj3TeLwI3pD5rdvhjZ9sfkA4ttU/hiD8l2Bcv4m7cmwikc/8kd/M4MQ1lH8+PRWAN4qzOY90BuA9n9Ijc2HKn/CtUnG13R1/uzGz5tsHNvhMwx/J/uUAvBOwae8gUN//MV/MvtleGUGv3+1zzT6pX1Po1++pdEv4VuqwX8S9IbZz5u/TIN/onpH1ecN+gn5hDxfqXkYP2Hz/vm8mWpAlCc58PSHP1y/I+bVK3H0cfMauGdYngAbsjh6rZVW/BaA51Tz7uU8BBm8bIJl8zaSDvA3kq9+mvZx+iT++mr/8KldABbjN94gIF/q7xh4h/VbkoPcH5o/pNsTWk+MvpV8kFJ13YybAbyqRyA7ejaUNH5Of+XT3CF++VxPZfnxpfar+N9PfeAL0I3Ad89REQARlOcxj1/vvpfq582fx24v88dnGkTN5w1owx83z7b68Ucl+rj5Nuy8zqX1BObIX58N+ykSkIKv77TfZ/ogfgFj67i0T73fZsNnU3hv1n9V4lnXgMZhPLym5DfoPyX+hQm4SNO4/ysT4/XCLz9tXm0aRv9ZxkHivaNiAHpGUwmSHEQOJAXIO1DLJrDgr2KAnD7uphwUxae5P/z3w6zmzZa/v7phfBuwf3/5lpzvMbi9tQFADnLylyFsphEGqAYCwf0bnsC7//WX5HrNqq/fGH/9llVfw+/hfq4HFQMjKcAg2fp0QsQMmSQxiSZkEjNJEEaUj2I+jZMEvk2SAPexiKZiBCPCiEAInAoxkonwCCwF/N5Q+RRQ5U+dGARLtjTqhwkRIQlC4wmG+URIkEi8JSmKBgU6xIMo+rEU9Lfo3dA3w55ebPt4iPv7042/v7zb+/tLQBGAUiIGmX378DDk+jCpBmMmQWcE4rSakf3ciwnKUixqG5y5ecs4q48fb+H11pxvZmcVmhlaJ5aNA7WKWwSyFGg+McpdWDjBGU8R5qF11dVSgabFwO6wB/CCes8tyAhhuKFgYsDJx8Vpiinzhci7XVr9MjitrSQcTDmBPIbdoYr4676f9Ed3X1FaiRWs6IpmSc7Tot5CkvCmVDgmGU4rAnG3lO3Z6qwDpj3OUdsLkXZyvNzys0ptlVSuYrS9X8Xp0aCComqK6qLDTVB5Ie9wjbhtDc5KxLYsYpV1m8c5PtlsVUzlPhDPyDY+X3Wk9O71UN2LafEMeDhJDxwKEaIV0CHPD0l9xR+EjGGPeF0VkoET9WppOYLJY3DIi/mMyXV0cLSevkKNfqgu/bSW+rom5sCjt3tyOgeZkRcYueN05lrZ8QkrJa3AXCM5wvyEirDgDG2Esuiom/CeODtrf+e0QW7WnWjqqId3eWWclKaN8mZ+VBJaFiKLm/4dSgy8XWDjbKzrlpKvO6lMEPja3S8Dut4auWDKIVKqactS6mXcX4lRDnC9RWVZyuAyPqlnAkMropeuyLXA91eUCKV7KUj53a7j/bi2VRsRnqz3sulhzoi3x8jyqizP1f2wZ3jaSSA2hDU3ut4fcsXi6IOO4dKrVbHBZpZfeVWhe1m+5rI8rzwR01dKt9sjA51Q+jCz7pCh19JlD1vMxALWbId5H/WT63mrYMtd5PX9WAeAJXql65DzTx4k2sYUaQ/zjB23A+sZ9P2BG4MaSdZ4h0mG4fasvePRQz4duYOgRHEeHwSHUgkQNli2ScSsxT3PDrHIUXO8nYlkuRuLq+ZFjrgs98ittF9K4bY7wNK5q020Y8I2KlskE0JRiNuoTxHMFFSPFTUlQBZ3FNsuXzFewimvj0pBc1Z5EXN1NrmUTs1U211s3+E0S1cHy1hTr1LaUn0Ywx2EGaXKcMK8gj+IA3RnwHZhciU7UrIrp59uMDQNuLqloQS+L0CfZYfBCbyrC1t+IO7IyZ6pVidXHdjTTTRdrQi3pebUnXh+WOLVI1RVnaOWLdnZWJLR1Q67UGS1vD2wW1sitzrRsI5jYrKFGzIa5Z5umzwdNjxroxfW8k0+vBwvco1kC1+eZ2Hrhncbw6ZQXPYdHFL63eX9Nd+ZZ986nggzIs759qRwct/Gh/J2IMjbsgsKXi9KbYvwdTHlJ3+k50zW68m+XS3pkblUiQhlAN1Pevg47nHYtFdSOd8nz3xUV2egwoEXB1wYCTa+BDwBK1za1Phx1PZEA/tGOnnE5CLRfWf1bCxpUjPJS5oSyJJyfu1WrB5fKS11uXky97TLVXh9wy+rSBbblGrXk2f2/Iq42bU7icXiVsSj6CM3uzxK08mlPjx3kkP0e44vU+fAROaZnh6aeuktfdlLaJdlN5iDA+g2pZcd1rEXS+L1dD9XhZDpWhd0F3S/C7zQJag9FIoVHdyFxxg92ru9VabdnT/qJtfF2R6eyXYonMls4IHRSq4WlcOwP2QECheoMQ+tWR62ylk0tTDPt04iEJqU32r9ou6Ofne68lYhdF6M7W8FdJKz0TFbFUMdb/C3u0Pa+guFLWktupcLKga4Oi28eBKmyDaWRallhcLW3U0uNcsHpbPiWk8vlK3uyeYxv4BcvlTdY6/BwvbCGZKQsrN7tZ3q5M3jQKZ4x+fnKVl8nMcgYdtSVSZAHHq6yVAa+Yk7wLeHqE5JuR9p0I9QxnAQ6nKGLGhPGww8Z1nsh5HA2nV1YKlONt39Jdy5g4jBhGNqh3hVznILLYqduGaMMpo+XjHJOfkKxvC7et/sJMOik/WOLCEXo2h1PcZE7Z58AfW7YYSF7LBkmCqXIoLOu0sBizB8nm5JPp9CVRSWimw6+OgzFUdrpuwdLoeYQyFzJSnOyWOLp07sDkbls25dZc6CabvM93YsN7F85zkinKGTCDnEaVtixDHW04xjiIt7l9MK9Q8hEsoZ0Z8O0bCTc8+O20IdhuJml/2DZa1WKEBrWFpMndUjFiNiis/wAWnR+DSvDZooR6vDWJwjEok9tB2VjMQqGA5/O8/3i0gdurONDWJFKkVxnKXzHWfh64M3VhNiqN3plEs6G5aCvAyHBWLhE74TMme77pbSeYwISo6nRbdOOEz6waIR3ZkifQZiEvsEmgnKTnRnLV7nWjjP1PsjKjus0Jqnnkin00F3vCYUjuQ13Z0P10PXpAc0isrmYgs9a5y1/WJRu/wxHG5OYBfLbaAlliKcq2bsE64/9G6co7bnBacH3ads4kursneryV4Phi7lOxa6WNdFWZD81iotQU72ta6GM8FmIY5FsVMikNTeEqeo+FN2EkyhPns4VytjwDtCHZS0JYgPRhgD4rLoj4qXLUKfLS4ijhwrKdVRWdpbCK07fzaX6+UBOSP1UPeLY9B5aSU5s3DXzpT1mDqrqkS2OzkVbPxAHZHlgl78I+o0gyOylX0gbktGzbyjPJzRaGlvP8D+PpMvKKt0ASwF0BBHt9VLLwaZLCWiyzay3mZaLgiapedbzoRDXPLXWBRFlBlz/JhJp0o0WC5myy2YZrbWdiEKBFQ02DoU13wU64NSONesWKw9rqT9tnCz8Nw/6NDyCNC9aTF++MF56TSGtUb68jiTpLXe8Gp5cFcNC6ox8+7RZT3v3YFQLaU8HyXfEeaO9NIBe/C9tUvFAau0Hk4ZCzEJgkNOggV6BpxOTF/4ciX3/jQvUrmLdkOtn2+KAgwnzxbbTzLdFyoHzRCu3nQymFyZGFBRyBkR1COUDwuW41Q4WZRpj6WXCx9FnAZGOdPbtdvB7HXSvB7NLtGqC0cic7DX3P3R4qQwVhReVq+pqbjXrVWTtm+O23SZSccAscQmxfCKBwb6bBdGIRaJVEhVtsAhhCV71pDXHSvVPmLbPVY0dpJdwaBwqh9cG5ozdc6LEdfsWhfvVarcNLCxYOwyu+3cZUvYhoG5JdQeeRbivXjtGGQ/9SuLPtOYalAqllfYvWVaDW3J6ILTVEtkKV3I4sOgLgNlLh2Cqlu5anfM8dDG6k6ucVkFGwQpahfINAjRwo5p1CrKGo932TrTXZxfInrRSbc9qGB4hWxMGqPa3WsmtvhwzaZzEqRGoquj8Vhj8/J42GUzMMtJufC7k9qFu2i+mSMoaD60jzjTgGNXXyCqjpuHpkmM5RDXHRR1t/xgW1jl8qiG6kfd6TiKSK1qIN0LRSLrKO3I1Gic5qqAQTQjtpSoPE6KP9AnWK97zbitjswZ0WQ6lU8xJhhL1gw9m7oD1Nz5ANSo41qTPfNQWATMPZjFM78/QwI/ECTXy1CRg600u10vs69IrBHkVw5m/P2gXsBuziVsNuj7esZ2UZbEGc3Z/G2+p821G9k6qFCltcmwIsigMg+JihdQN8WUouV86qbq3VEbb39eJSmkoHU4WAp3n6+mNh9s4eGVBLlFCmJ5mDWuTJUNN612vwWk55kuG+zYcNipqdOKYG7E2syUZ5LHQD/gDYfERvWKY4aimPssUuycYUGRCc85JEvGcci98ljoJs4tl8GwxDKew+jYmKCILl15XCiFyBqVtFJx73dX8rQ/h0FJdFN398EUUkZ1g2gUcys81CNKAEzGviKzZDkpcUibiIjGzJ07BgsQK73erxOcJdch2BXbktFH79HBh63Qz+0Ro5xlxm246plhJCPM788TqQXq2q+VprlsJmBL61H32FEPJYZga3iRZJqtrmLL2ZPbD0y6k25+pbfDrdwpyZyht+OCz8Xjcl/wbMqVjuV93L2WZBIwsoofthdC0/Q0bo5oY8ARDwdiwcJNYie9GehgwBKw460Gmx5JQ8/iRPj0Kq7qtDPJy+WYdZJqMfh9jDD0LrF7PIPdbWYdXBSDldMkc4219fHJSHp0N3huACbWIbR6mcO7FpXSB3Wg+Wh1kQuYCFBbpwPGFPYulzFJsqhm4co7yypIIjf2t5xbTvFFTyVFZmhGJHQbvU7XapUf2u5aTKcpiHfroHmuiDk3UTCjhYJpOqhECW0vEKEH3sWFuaaF9ODBpKS2QrBsJrIzxtY9nSiqo3j/oaTMnTje6K29JRufECQSd0aduIYcVxNTH19hDOwIs05I5xo/u1ZoxMdHjN4uBGpBQ+35NTSBNv6Ys/LUYe3+ZO4c3zxKNXG+qRMVQkawa6qwxsYgkjRtP+77ZKXT6h7uBuQS5MPUwe0gnioL7ZVBvmLU7g4x+zUYgrvYRKBPhJNRszNk9LfxDjqWXl3yw5G/dXkYKEHAYlCEZbHhwXlLI9XeIvGwWGe3c1sSIl2hI83GuOftTe2wGbuZd7G07x4YJFvvjI8n04WsPNCwHHlMI75L6ktzJIimE/EAR0FPCZg8CEtna9cTn+Jp8pgvt9DCg2PX1w9EKh6lk5GQo4vTtrf6gEEpfOGX+bQ/8Eyo6vXsrrRZLiObCxMRigNLu/HCq1X6OJ7UJctAt6cHirvvtFHdFvJFoHo0bA3lCovmrV2NuyQVJkmPqWBWxwpw4JPsMFN17h4lw6Gco2mVgjubI2zndc0kx7peGLG4ZBORkNpWzfaDX+2g+zpckcbQ1lN70x0bYkuF3qMHaiftnXi7pZWG8wLKUXaCX3Oxc2IO/baLZOyQTdj0ENbQKrdHx9RtPMxSvFYPUzlCluQk7ANDJ/zCw+yeFnUU4e63SdUpfUsUFXTXCXmcrhPbxhJP3SGHRNzyPiDsuWP9u9WYrn3CMsSKWuDPW4Xo7eiT0unUGdYS13U3nZvnxKFTtH1q2MOto6orgZzmWWukQUtSbbp5Q0YcpTR1ZNJlojaKTwo9ZWeKPraNd78vEXo9Tg/YFGGjW5jHZNbSMcYVjlkj+CKwuAZXWNZOF+SmTC6TXAxKU+GelyeqNZetZ9qIxetLVcw6Tc3bfpch4llWuaOhHilpyi6dbncEiURtjO+zSQmgtmt9kd6pUGkMV/wMbddB3AvdNJINvZeDYbuNt501bctDREbNPeXQFOyo4613hXit6kUxd0e+FfHWQOJKhJZt3plndmEouqLwZmjgNSEIN56dXRWcSftOXM02QvHjfC3Dh0McLidSIbPdg1xhoRGbwxxTecwbskRLXhxXlGnQRGFSYNoczrsH7Rwo6oR521sIUglPfYEmjKjqNPIOoS4s4dsUsqlTTBPTnDXFqrPxbRLuE1nBVr6tBSrsjvRqUmXDcPB41ObaIx6sdwYbDaoWIQY3auaIr5rJBIue66em9Wmv5q73LdlB7dmYyGA5jzU2dLUHr9uH5aXbfqb1++0+95dd1O+8jlqlWziuLBFHO0D5CFRotAlWXBvTJ3U32UGtdih3YJt+XYp5RiacD3gSDF/b0lMFGM34Lm9JMDZxAt1tFRGOzo5Odoqq2+NhxcDmyIkeEd1UWaDo5HHfQ0yej3W2lxC1HTrWW+D0Yt+GhibPW7lESw0G/ZFIYoNS5QcMBUZ3p/IlcsjGRPOja5EFpxkcbl4sXzh33JAkN7qD2K3fwyeL5JD7mVYPQO+sOd0ua3x2JrrAQ2JYdickDQ8M2P3yIegwRxreE9BITRfKgcikQNuSyUQhETBFqmdOVvctlDVOcGr8oXBnfbcgPCzeMG+KXEGVtpfr0Z3ykAnQ0vdGejJ4Bz7dhS0ymF7fCPw1vBooCICnwD29xHvUK7S4OPGNytJWztmBxB245GQ9FrkVxtN1cmmON24ecawe2CFIzjt2yFHBQJftJJKqcR8u67jVJ+zo8FBe24g3k+gOU5n56HJoQDBLP0CEd0872hCgXDr0FtnBFAubHV9WsrVYQykRawk2LMmAXvfzrpxtJIDTPHqAFsxSdnycwF4sanHLOluMbwtTlBAry9wZ278qiZQbhjiutXdFqYcLidyq7ZYRV5dtyCxRGBFVssqeQGJGnB9xmkRCRGVznpoCGFKN1FGW2oB7Hxdqji6d5WzHKDZoe1PHDy0uBiTfpGkXUzzbnqa7NbSqLeV9z8EXd1Gh8yoGlm5zoxMdd0QrLby181cw0BFgE9tk6kKVNMyi0bQNLse4Cc9gA0wctTOuIXcSwcV6YpRsW65VFI/kEdLqfDgm+xQeQRky0vBM3TO1p3w/Mlwk1Ek6FJBYsxmYBk0FaW63G4PQCa3x+0gbCo/HGAnur2RkMPgeMua5vVJlHE7LEO+SWUh1drqou4Zl2b/97eXjy/Ng6v146d8cObwdVnxqnz/c+n937vB2RPDtWPj1ZCn2o8+vsj7/jzX67eNLH+ZAn7ejlaGc0veDiH88WPnl3xxXPlcvwxhXX18Prx/jtzO40U+fP8b6By89D7z80X8eWD6X+mX1ehzyxnN4PRp7ngR+7eN7Hs/PE7Nvv8l6P2Z8qv5+3Ak0xj8hn7CXv/83Nys9QjcnAAA= -->
