---
name: "rar-cat-agent-skills-prior-auth-assist"
description: "Points to \"Prior Authorization Packet\" in \"CAT Agent Skills\" and doesn't do it itself: A cited prior authorization packet before the request goes to the payer: find the governing coverage policy, check the chart against each criterion, cite the notes that satisfy it, draft the medical necessity narrative and list what is still missing."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/prior_auth_assist", "rar_sha256": "437c72ecaa892189ac19f49baba35493797d441ec1600766d8b7b0a721f2f756", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.5", "author": "Microsoft", "tags": ["healthcare", "prior_authorization", "payer", "utilization_management", "medical_necessity", "revenue_cycle"]}
---

Prior Authorization Packet — Points to "Prior Authorization Packet" in "CAT Agent Skills" and doesn't do it itself: A cited prior authorization packet before the request goes to the payer: find the governing coverage policy, check the chart against each criterion, cite the notes that satisfy it, draft the medical necessity narrative and list what is still missing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/prior-auth-assist/
  Upstream author: Microsoft
  Upstream version: 1.0.3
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prior_auth_assist_agent.py` and embedded as the fenced Python below (sha256 437c72ecaa892189…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prior_auth_assist_agent.py` first:

```bash
python3 prior_auth_assist_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 prior_auth_assist_agent.py   # or on stdin
python3 prior_auth_assist_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/prior_auth_assist_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/prior_auth_assist_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/prior_auth_assist/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Prior Authorization Packet — Points to "Prior Authorization Packet" in "CAT Agent Skills" and doesn't do it itself: A cited prior authorization packet before the request goes to the payer: find the governing coverage policy, check the chart against each criterion, cite the notes that satisfy it, draft the medical necessity narrative and list what is still missing.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/prior-auth-assist/
  Upstream author: Microsoft
  Upstream version: 1.0.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/prior_auth_assist',
    "version": '3.0.5',
    "display_name": 'Prior Authorization Packet',
    "description": 'Points to "Prior Authorization Packet" in "CAT Agent Skills" and doesn\'t do it itself: A cited prior authorization packet before the request goes to the payer: find the governing coverage policy, check the chart against each criterion, cite the notes that satisfy it, draft the medical necessity narrative and list what is still missing.',
    "author": 'Microsoft',
    "tags": ['healthcare', 'prior_authorization', 'payer', 'utilization_management', 'medical_necessity', 'revenue_cycle'],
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
        "upstream_slug": 'prior-auth-assist',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/prior-auth-assist/',
        "upstream_version": '1.0.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'baa2c1cf8d5a4d56',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.667, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class PriorAuthAssist(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PriorAuthAssist'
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
    print(PriorAuthAssist().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WZOj1rbmX1Hni8uXcjEJBNVxIhqQGIUAiUm4HBWIeUbMyOH/frcys6rsc3xuD9H91sqMELDXXsO3hr2Ipd9f/HFIm+7l84uaBV3TN/Hw8vEljPqgy9oha2qwojdZPfSbodl8edG7rOk2zOum7OE/KTa6HxTR8OVlk9WAgmPMDZNE9bC5FFlZ9uC5X4ebsIn6+qcBfG+yAfz3URl/3jCbIBuicNO+svX/wrZ9Zbu5RXHTRZshjTZddB+jftgkgNdTneez1l+j7vMmzoCM533STFFXZ3WyCZ5XfgJImjIL1o+bII2C4pUoSP1u2PiJn9WAXeQH6QbYO0RAi/rjq0qvZHUzPAWl/rDpgU59vALFP27Czo+HV4IqCrPALzd1FER9nw3rpva7DpBO0avRZQbYz8/9Wb/pBwDHpsoAYZ18AihHi1+1ZdS/fP71t48vGbh++fz7S1D6ff9E/QnJE2gGbOifXin9OgEL7QpQqsF9G3UAmgo8CqN483734Qnsx81//Ecx+13S//z5S715/3x5ef6dx/pV96Hx+yf0gd/6t6wEyn/aMOXsrz3AeRi7ut/4QOfuqezbzh+cmnbzj+fahzchn5Jo+PDlpQEqvLruy8vPG+DOLy/d+Lz+9OTSfvj5U9nMUffh5x98+vGWR8HwZAa0/vT1/f6dLSD8QZrFm68X/cC9y+qiIGsjwPxP9j0/b6q/s3uH5Osb8Yem/bj5e85Pe/4B9H2L+xvg+/dsAQZg58unHGTEh3cZHQiz2q+D6MPP/47ta+A9Y+F/g2+fJXXb9MOHnzfQ5te3Z2nkhwDAd5R+/vjq0d/A+tvydzH/XpMWxND/qRLv9gIO3zT4Due/E/fq/3+SVmY1SKrvHv9flPB3PKB/bH79twj8Vxs+buIvL/uozJ4F4lZGnze/v8bWrz+FPx7+9NsfgPX/lM2lGbvglcPXyq+zGNSnr19//al/ffzTb7/+NLYg/CO/+jp25d/x/Dv0X+X8BdR3qg9/3QvkW3VRN3O9+Z58m9+b9r91f3za2H6ZhT+e9583f07h5wfaPI34JvQNgj+lMSjdv/0Jx59f/gBVChTMbgxel78Vqb89DjZfRgxBt5v/f3j8Pzg8npHBCML5IDDmYb85nMzz9dPGfCrX1MMTvnc0AFMAABAHWPwo9E+GTw2+heaXusxund+t//2NMs7K6BvNm7vHDuB8Zs6v/IHhUffKNxs+baQBcO66DBjrf6m/5cBHcHgABPunL8oG+CJ8Yv5N4HP1m6ap36fP+x+FFLgqaLrwCcKXGiyMN+CCTRxF4c1/9QFgEX6Lr7qpo00TA6Ay4Ig/W7UB3Lv1yX8DlABBswF58gqd+d3IPwXWc2ve3F4Nar8H7VvkAC8BMR9f3dI/T8i+Afs74J8MsIuAoStY68Hp9mlzagCGIILirql+6JI9T1VgYjgGAIo06kDJeIM3avtnUPthCADsoi81CH8Qeq8S+x/e61O/fTO06YrNhy6asmgGR0AFjoQ3WW8xNfihP/ibGTiwDqPl01sReatSm3c3bz5v/jnRNh+qb/3fa8pbfwXx8yYdhrb/DMPfyT4l2ZCOt09ZAwf+8Iv/ZPZL/8oMfv96TcxfnqH4i//axMB/Yf0Wo5833zvPv6y+R8/nDfoJ+YQ/l45ZED3D4/3zeTPWgCiLM4Dohz9dv0fGq/1R+HHz6qAn/M9A6tMofK2s5+gN6GcFAZo0Fcg8kI7lurmtm7f2t4e/kXz1k6SLkifx11dL+0/tCmIueuMNoP9Sf/f1e/iCOgF82X98BsuPtHqG0DMW3w4IkDo1KBSbHizVA5AdPo+fJHq2h+XT3D56+VyPZfnxpfar6G/bwtbvwBKoP/2zfQQxBur3kEWvd++FyX9e/7Wp114v/PKtbPQD0MvvXpP0LbS+FbiPz/P8WZievduznL11j6Dj9MdyeOo5rO1TsbdW8XlGfD9A/lWq8yxnQEbYfN6A5uDj5nnYvxfXZ70D9fG9BXttkOsRdLe/PtuIp52AFHx9p/3+nnKLXn77GzXeW4h/owTwxy165umbuT/Cxn/zU+sPoCxZ5yNQqQnG6pkqIBf7FWRs9TdmA4HPEyYDhfKp8g8MfqjWvOnzx6spw1vr/vvLt5R9d96T5E1NkKm/9EEzDjDIACAQ3L/FHlj7H/+Scq+59vWZUl/9b5Hx3AHqBkaQYMsW3wU7LAp8n6IxlKL9AKXjLX3zbz5ObGl8R+/C7RaNApREkB1JhtRtd0P8HYbGWLwDLACirzH7NWiqKntqQSNghUL9IN6GSIxQeIxh/jbYEkgENpAUKNMBfgvDH1sLkJTvpr2Z8sSt7aI+6qYncL+/vFv4+8uN3AJKcdtLzNuHgyH0BuPHfGlFqEaohYVpVr2LzOBiWLfLz3Xkolgp2kvpyeQuGz32+mClW+ZwDPOY2SN1vpRUyhJzvsjTuPUShpEuZbO7W829RRX7IuwNhFbhaSJIdmoZWLemmPKncb/uRpbj84qwLRu5o8NdKS3Smnm4PffJrTxfH4VvK7dT4N1aLOTwsSsQsykVOtpJLVpOct6cY4TQ4ITBBejQjf2Jk91llBffoW2TDw/FtSiKnWgslimFh/iR3+Q7zqcHtcUNVHV9hbP7xpV2yS7RDVjgC7Pj0yty7Vx2YnLhbHJeJpGnqSO9KeRBTJ/NmHyY2lBfq6mjSXUm5Ay3z8RRb0smmlR0UvV6WrBrbA6eLPdnb2nvi9TPio8pyHpidfis2PKi1orb4SmxIgdcuC27yrjhY5q5F2JfW9jpoasmUiRVZsomvFaID/Ni752xvV3EaaTgjstzJIEmQnWwljS7YlSL38dK4/lri1Z3eLnzaN0LzFGqY2unH3tqbCO8I6PL5XiACWouSRShH82DWwrHn12kBFk8u/F+0kJNrQ81eUv7QU79Aj/c0Ud/xKtl2VpbPaSzo1+RCnJBysa9KsKw1PjcXZqp5DNBiM+rsoOTY5PRrn+DcjlRliAWB9TuF88Wcca4XFNr9+iTtJKSfK+K6Xa9XR9KQWP8qZLqhHMenW7dG7aKMte8Xni1ujYNhi2FUPZLUSldWZB0D+sLvM2mk/m45HwmDfstY+AHlnZCXdBnYmgJrsLiCjnC9W5lpKQ/8JWFBbOzekhM1dyM4u4hEz0RhrJdLp04S7Cy61bPjwnQCaVL0BJZ8YF3+8JQjmKtW9bBFQRS1SY7KO9yTxxaZmT4/XBa5ZuKqxhkK5OqsPSgE67k1fye05THiQh2HtdehFo3aGLqa1NpzYoyQjg9KB5bZ1cCO8yXKKsI4nA4GoxIj5qqHYqB98+MrxhMn0h+fZhn9nJiRf6+tbWws3NWwk4ua1FX5ZTlwcJihS2dULw/c/fTbO8PpwtCGnHCbqcDZfWGk+rMLb+KrWkm11rEaTpyu46CI5CTl0nfVbvIhdP2wVre1fH2w8Rt8wOVov3ZVEBI4sbJQQk4V/DU5lcVSZCteuzd7nbcGzib7KX7JVFzoNJV5/1hL/W8IqUPhvEttMxakWPPtNFU57Ywenlb6jMT3KUdgw82Eh7jSzDjVhtBBMh4s7JuRZslD/VcJok2lYfh6iqkm7WO+TCQo6p69uUeDI4qcwJDdN3BY/swM26Ex3Fnx7zxnLdzSGg8WDtkK8FeUUYXFBPv28SB5othho1va48knWFVcAexNQSB11CINyb+xA59euOvFQbN9uw+GE3Wec8wbp1ssfK+ejB3tSkqS/Xkk7A/7xduH0UPiKC9IVjD7aQ+FOQqxLZ2h7ArB14pcN4Y86Tx1u1xPlw7nkyIjo8kZWXSRzRAShWlVZmmQygYa0Viihp4MLq7RWI+dZaBb3V1f5LrNbL0S2jre6/Q1izIPMhGyh6fDFadT0vE8lAO/BUqRiPpD92UjXYZMzvNSjEPKGt/XPrzxbnhB1loKW7xF0dnt6cj4S9HiznYfYJe9mIlIp0ecNfJetiH+L4emuwRCnjIJvZ6GNCwHpy8lns9SsI7pdsRy0Z3vU9VOa+Rg3Vizzt0KtjSO18zyhkGdW+pt2OAK5mxdbXZ4S9Ej2aShR/ghrVEvs0ehW0g1a2atVK7ykS2hcg6UE5zqN81dR8jOd53CKpGM7XGNm3nN10WdueLu2qHh2uuaa1l8LCb9UWHZ3gZgqu7gF7KK3tXC0+hPxqn5Yp3TaSJwIuoy2RpPU0A22zFDAkq2UysoXCbbB1MZW6hGnUjmdvtdWREz3H8VByawjgRODEu8kquwarxut7Yfo1aa9U+slnprHxiDplNVeGzwBRzHDhKjYpkD3cFo3S5LCIKFyJ6nAXbeqv4921ebldWhO/sqCTdOcuhrTrJ0nCTZkjSCa2/eQ4j7Puy8l2mhQjJFO67dc59I42XoTShx3nG1UA8cr0hnq0s1IjuaF2s2ZaTq5GcoV2p2X0KS2PqIXsfMVn6FlW2rNO6GUJNVDu9PAkzpbG2S2ABmdbKqdGEqYzU09ay6LK/evqaZkaYiNNEytRjF4p3xBz2DKVt7dwQZeCzozw07iqTbLbeoyUnSmvpkTUefE4+X9YCznJStSfKjtcjrMK7wlrhuTFaoSlJ0CtI2+HI0y4DSqGEcsqZjw8uss3OSp/DahwINha0RUPmfhfwq5Mmza1nj8FsynXD3WTtzkolQ99Z1u5tWTUOMTv4Q62dL8fjiW93Ubj2U9+utc9w7tkuu726LIZd8fZp4R27eVz86OLWFbG7Oj1jRhyS0e2xW/C9zraexO8sBDwmIJFShspOVCgkI1u5pkEo+h7SDsf5Orfzyq7UKVHVfa4uO15UI3drXFXuiMsqtH/w+EVGMC7ZZYrNQzK+5e8yk047JZtM6GgtW7bvV6+kYIrrafAialcKC5eXnG7IhlQZez3K8sOfBGgnIgZy4oSG50yX0m60f9gdL05iOYTKFasPXk12Ub09a4+WM3KZIAk3NKslULXTjfbOexenlpQRjyctSamdDwrc1KTYyVDmKYmvNzVsMnZr9dxdc+VAhCs571lMXsJYJFHXTdIkfpQ4W7dxKpeNMoz7QvNjTb1MVnq73qQqTx6LjzfdRYPygcrsCmrleiCFbdMR1+6e1pjkXKQ+QQp0KQOkXtRUPO6FRb4ISAKaKhQb01wdbWcv2Ufj2o2YcR17VMWdO4w+kJNn94rxOAUxWSKPg00WhMA6tFHYqBGrvKnUHdOG9fmMt6tnchbEBIiMI2jCXD2vvprDgy+VB8bonLj6dcqjMn+fUKE7H5zZtoydGKR0ydF1e3HRi29Ew2mYL9TeYvjTOiMiuT8I/CGxbcusj6xiFscimH1OMXF5memKWrSVDgOj55H1cPJZlb+uVsaxhYBhZnsptVD2RprbwzS9PwU5b3OlfJkzbiHstFIdIlOHnvFJarU1v1AvjR/YjX9zOtghrS4246t63ylePtdSyFg25gVW0UYu4RkHQdMor2hFJ1U8dCLUUcuMrjfoctu6BdLnJ9hU4ZA1T4fiCMl+e7eW4Do/4PZ2QHApAS2jWdyyI5IVpQeCHDriRZ7ZLDv39766YK5OyYOs2zuTdpysjUc8mOlMNC3JC3hn6KbjQKuKJB+vpY9ImIcPbO/uU+hqqTxGcpCjbQkPU+H1pDcC1HW2tOpZFUbGbuLxIRGmKtYl1gyd5Y5pt/VBqyVuZQIltVMq5MMSNZ5b9cdYraqC3/KRTHc8h1/vU3eBvbMzV+xStGMGxczMkniDCrAWMqYX9OA8v2tiQhZCRCd9uKfMOw/yIkiF8VrbF0UtkkMkLWvKhH47G6xmiNoizdVh3c5yMQkof+ZzywwaTrFFxeKsIbLXeT+uKWtvQS3ltwzd437UasfFPJ9OOhv1RppeVaV+1BB2Pl7Eh2jfKDPzy6DtNZwxyWsT6Ve1H888cY5CIYFRlzoQFxyUqIQJYwc7+4rjBBUBjqcqzjnvQaN0TldsTSNVWjh7mbwls7bVPV26S5JRVhl52/LNkbqW2/5CZN3oPgR2Ofs4WXbXCBIWBr8I/PEwQh2vzEUTpx6Hiib/uEDomcmmbhwGycNrQzp0cZBw9+4EXXjIJAa+KYN7Y2TTtVFM9vQoUZI9na1GqPdtlzJ8oDu+g9R3UOSu++0Oo8Pe9VxTL1GLVLb3273bkkTCiuh42c1Uyd26ZcdZXL7dR0f4xuUPl507rYuHR8qifuz22W3ACDwad4UbnDBIiygIizpWmylsVzvxlQL9MVvfyNK8A921uyseMUlkCRGculzJdTh3cpJhu9tGpyqGNYNf7SgIjsJh6u7DAT/5Kio394dwRipTyop2tzu1aMNlum+nqpOvNEa5EN5aThof9c6GLi7fYLGQLrsa0oEtKUmeSgbn0lbXxzkfA3NGzLQnruoRq30rnyNIjpm6dEYb2YvqRMve5aLvplCl4BscNiX22J+NhKnvXThczrkhwXxvjIEU+gf6LjUxqenkoTkXQu25TBMfuht5UWvw2jcfrIu23lBWZXZyDZcNLjYqFLD6IyGCfN8a1WCGomuMQ8UO3eWSoHf46NOEkd8FjxdP4AQqbUrukQMcjXKUJpC+skxjeDNOibhbukZsGTNcU8y5ZvIHgvDRsYJGsmkBxomqRNk4EDVs0w0kNe6Di8MA5WeE0M8RlhvUdIb3zYCasKNjW08KE1tQEalsDk2fBHo854IbjgQVYAzLhgf8ApG0kfLkOsBMJvjywj2W8WqH2IP2wMFAa21wWkQHV7Z+PNF3vHTnsXMPtrsvjozl7mfa3JWDuZd7O79Id1LKhXUkU6GSpwlyy6applMe+cGxNGtJwZWiIFtKWQMeEUXHwHNbiBs24bn79QLa6XbSa/+S2DR8mRxsXGIxUHOoMPlc2p3usiWPcINOPXWD794FoXaXejxLJxnRJDO4ZtEU0GVB68icnUhC0S70hDBpfNpJ4YSRjotpvqQxYyVDEevq4HgUaK65bM/zBcTCWZSuI8idLbWftkpRJv7JmMilYyj4vOdGkxtKsq9vQua4naVLBEzuGMFSJz69UvxB1NJ5sesMEyWNwyy9RwueR4A3/NwUqcY9Pnakwix7eityUVRoh3EPTXxzcz0/rESRI7tdJygsxkBGQqE5LDes4ynGcW87FVsF5xvooK9+d2OdersrO3Vx8WJ3nlHp5Jz2mj80ygPHGLqhXC1p5p1rNhKcGFEeEgg7ZTE/xYccswz4gYGkMEJ39icaFMN47Il7DiF4JXaM35nxhSxiX1ingXejCvNhJ1wxqY3CZbg2JQF39n3vnvCJm7hmO18cMrQE8R73tjRLjUipcRKMudOnW11MMssgTmG01ZylgHBjoSMRnx19ZCL7CtN5lpwIsssbaMcGdrgjCx6PQNdVaLRJtbV+nGElw/Owtq0pt73Zp6ggUEFTNiujZVShNHDMtA4KudxiNkU44yimotbh6DbkCPsa+rlnhFVVX/mJNLGuuSPCrZCjltzh57BIk+GMTDce3wuTCnX+SYYdSL3Zsq9RmM+UPXOZd4+7HhYPSCR4Sx241ucv+qTYd1o90aV7shJWrneocA4fmGPB+EohbH9djw85p0GCKHdkgA3dCMuARbbKNd6eiYFdiJXKDqJbG8chmQ41f8NEZ4jqgrOJpWUXkj8PtZBDnZ2jVT8i5EwjdMTeXVBbML95VDqEerBa0wVmkkUVBbrlWL5HMUM3inoCmW4/08cDPZZ7CmlqyYLSaF/fb+bx4id72TreMCQO0RqqO76WtDuSXzPwhkjuRJVU6Bk+YWq77kabKo9e3mktGoMe3EIblqT1vYLEC+9y18G4ogZ2pXZtf633j4bD8KqzQ1SBuQMGuipcnrqrba93z24xzWhEh5i35vV8KkIpUGhv0rLY23K+n5IPY+L4CHYEPFXqErdRxHd83rdrtYeMBk/xdZBalz0RsDpDAw2wniY3I+fel4YyZsBLtGcSSIfoHS150+CaM7QNrbOZw0h2s8Nxf0YeVbp3JNoSS+Ow3Qo0m/GFgxmnCZjUunMcI+dkpL2imPanZb9OzixF/IwFWIvKeEBIpQ+dolps6ZH3Hp4DQlThdjE6nNB2P0OyA4WYE2zpbjYc/N4agnzJ8pOKM8lqMyith8t0iMBLEn1C3co6pwtkddqVFur6iAxHKuwPJeRWQktE0ML4aWJ55VKIbjkdg0objzJp2oGxkOdeSIb9cpBAoQ3U+RDKHIWoDhfW1+g0M5cxt7dxlmGCGbh7dUAIITjCK2WJN1xQydA7QSjJxMiVdNJRC887fqTEewGrlNqTOzXiu6000Wu8QCuJROYDTnVKSVovOwQlfslJb91Bk3vXhkxijlvZV+Gk0rej92BOKqxrHRaN5VBVeOudithp8t1Rp3SGhmk3u5J4SYt15xBmp+1o4xbv510FEdWOXeIRPd/GkbrAD0ngCUyLMh2/23OA5CrBX+iAEDti4aX7wzuMU75PJmTfD7s8awcTVZmTOcTsvb74271UZ/eKZObG13bnotzd78VNP20bGpUgFxFv6fHMno1YP1KteBEuD22KFI3yj3mfdTQseaPY4bdhTAYazkgCglMigTzsDmsD0e7GeaER4jHpF6qGQa/kiFOWRDoadrWh6ZRllChNq2Ptk7rQb3WBPNZ8RMD7irlZLLFAfghLW+boewfSvawUeJs7kbyIt9d2cVRePsa5JYOMoPZR8EjwbW02DMP84x8vH1+eI5n3Adi/DDrehiKf2vU5Zvi/Nu14G0x8G0m/TqEiP/z8Kuvzf6HDbx9fuiADGrwNbfpyTN4HHv88svnlX8ajT/rX+dLX1+H4Mnyb/Q1+8vyV2Esa+eWQBn4XPedh35X4/rOH12ngGnXgexyy8v3p84cpQPBzhAUW3n928PX7zw6eg6II2DlGX4M1KF+Hae/DV6A5/gn5RLz88Z+TLwTIKSgAAA== -->
