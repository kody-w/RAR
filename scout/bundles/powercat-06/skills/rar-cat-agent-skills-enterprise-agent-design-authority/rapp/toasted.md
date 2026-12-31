---
name: "rar-cat-agent-skills-enterprise-agent-design-authority"
description: "Points to \"Enterprise Agent Design Authority (EADA)\" in \"CAT Agent Skills\" and doesn't do it itself: An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/enterprise_agent_design_authority", "rar_sha256": "8775c973413dc69bcfcd1d6b00764b5bb24c3e2872379115f64f5b59b080a602", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Faride Ilanda", "tags": ["assessment", "review", "architecture", "enterprise", "design_review", "copilot_studio"]}
---

Enterprise Agent Design Authority (EADA) — Points to "Enterprise Agent Design Authority (EADA)" in "CAT Agent Skills" and doesn't do it itself: An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/enterprise-agent-design-authority/
  Upstream author: Faride Ilanda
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `enterprise_agent_design_authority_agent.py` and embedded as the fenced Python below (sha256 8775c973413dc69b…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `enterprise_agent_design_authority_agent.py` first:

```bash
python3 enterprise_agent_design_authority_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 enterprise_agent_design_authority_agent.py   # or on stdin
python3 enterprise_agent_design_authority_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/enterprise_agent_design_authority_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/enterprise_agent_design_authority_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/enterprise_agent_design_authority/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Enterprise Agent Design Authority (EADA) — Points to "Enterprise Agent Design Authority (EADA)" in "CAT Agent Skills" and doesn't do it itself: An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/enterprise-agent-design-authority/
  Upstream author: Faride Ilanda
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/enterprise_agent_design_authority',
    "version": '3.0.4',
    "display_name": 'Enterprise Agent Design Authority (EADA)',
    "description": 'Points to "Enterprise Agent Design Authority (EADA)" in "CAT Agent Skills" and doesn\'t do it itself: An enterprise design review framework that helps architects build secure, scalable, governable, and production-ready Microsoft Copilot Studio agents.',
    "author": 'Faride Ilanda',
    "tags": ['assessment', 'review', 'architecture', 'enterprise', 'design_review', 'copilot_studio'],
    "category": 'analysis',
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
        "upstream_slug": 'enterprise-agent-design-authority',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/enterprise-agent-design-authority/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2bf6cf323cd65ad1',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.375, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:review', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class EnterpriseAgentDesignAuthority(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'EnterpriseAgentDesignAuthority'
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
    print(EnterpriseAgentDesignAuthority().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+V6aZOjSJbtX9HEl8oashIQiCXH2uyBBAiJHQESlWVp7IvYF7GU9X8fV0RkZlVP9fTMs/ftKcJMgDt3Pff4dXP9/uKNQ1p3L59feK/LwmgjFl4Vei8fX8KoD7qsGbK6AqNanVVDvxnqzZcXrhqirumyPtowSVQNm0PUZ0m1YV5FZcOy+cAxB+bnLy+brALz98zlfaJ5z4qiB8+Bjk1YR3310wC+N9kA/vuoiD9vmGoT/ZAfvknuokcWTZu488poqrv7Zki9YZNGRdNvvC5IsyEKgHX+mBXhpo+CsYs+bvrAKzy/AFdJ/Yi66u36qbnp6nAMnp790kVeuGzkLOjqvo6Hzb5usqIGlg5jmNUb72l2/wmEI5q9simi/uXzr799fMnA9cvn31+CwuvBoz+E5NXRt4B8jwd4HUQ1AfOaBTyqwH0TdXHdleBRGMWb97sPzxB83Pz7v98nr0v6nz9/qTbvny8vzz9jrIDrEUiD1w9RuAm8xvOzAqj4tGGKyVt6EKph7CoQlk0/dFmVfHp784ekutn87Tn24U3JpyQaPnx5qYEJ3jMiX15+3tQd0NeNz+tPTynNh58/FfUUdR9+/iGnH/0cRP0pDFj96ev7/btYMPHH1CzefDU1bv+uq4uCrImA8D/49/y8mf4u7j0kX98mf6ibj5u/lvz052/A3je8+kDuX4sFMQBvvnzKAZI/vOvoADAqrwqiDz//M7FBGgX3IuuH/4XcZ/Kbuh8+/LyBNr++PUsB0EAA36P088fXjP4Gxt+Gv6v555Y0AEP/t0a8+wskfLPgezj/mbrX/P+DtiKrov5Hxv+HGv5KBvS3za//NAL/3QsfN/GXl0NUZKCknxX9efP7K7Z+/Sn88fCn3/4ORP9LMWY9dsGrhK+lV2Vx1A9fv/76U//6+Kfffv1pbAD8I6/8OnbFX8n8q+i/6vlTUN9nffjzu0C/Vd2reqo234tv83vd/Fv3908b2yuy8Mfz/vPmjyX8/ECbpxPflL6F4A9lDEj2tz/E8eeXvwPSqoA3b7z3Z87672l882XcIii++f97CXgmlBEEgxOYC3fYcMrFuH3aXAAZBzUwFnjmffcdEBcwL+v/wM8bcPdk7m+I+lIVmd953fIfbzPjrIi+zXnLEnAg3BiM8SrfA6DqXuVmw6eNOADJXZcBPHtfqm/QBY5tgJP9E0dFHdzB6yBX3xQ+R79Zmnp9+rz/wX8gvEHdhc/QfKnAwOgXWbCJoyj0veAZ62eQvgGhqqtoU8ebKc2C9E9ePfPWLU/5G2AEyOcGwPs1dJfvTv4h589X89p/daj5jq7nUyCsACLek9U/F7a+Bu93PYAJEBcBRxcw1oNF6dNGqUEMqwSAoy5/2JI9F8O3PINQpFEHKv0tvBHADMCbF4ZP7ERfKpBiUDevGvsf2etTr3lz9Im3D28IBMxdAiZ/0/UUV0aDF3qDt5lAAqswmj+91f4buWze07z5vPnHGth8KL9h7rVSrT8H8fMmHYam/wzD36d9SrIhHf1PWQ0H3vDLKzJ/6V+Fwe9fPwrnffitfH75Dk74T6reHn/e/Kn5+9OMd0R93qCfkE/Ic0jKgugJmffP581YgUlZnIEof/jD9TtaXmMShR83r0l7puQJrj6NwleSNKK34D/bGWBNXQL6AlVbLBt/2bx1oD38bcpXL0m6KHlO/vpel80CcBi9yQbp+FJ9z/87pIMUtF5R//EJoB+l9oTVE59vXA/KqapAyfdgqBqA7vC5kiTRs/Ernu720cvnaiyKjy8V4J//ScPXeE+mApP6Z58IYAiYecii1zvgFRjIvOf1n9ts9fXCK96YpR+e6ehe6/id/7zEe9L4x+dKXQEOeHZlTyp86wtBL+mNxfA0e1iap51vTeCT/b8vDf9Vq/OkUqAjrD9vwLL/cfNcxj9uvq/IHzffmqvXTrgaQd/667NBePoJpoKv73O/7xz86OW3vzDjvTn4J0aA9PjRs5Tf3P2BIu8tbY03AOayDAmYVAdj+awmUK79Aoq6/Au3gcIuascMcOnT5B8x+GFa/WbP319dGd6a8t9fvlX1e/KeU97MBMX8Sx/U4wCDggAKwf0bFMHY//kvVfmjHN8mfX0rx6/eH5DylACoZrsjgAiKJHcBTWI4ioUBQftBHIRoSPgIQhK4v/P9LR5g0ZYitxhJo+guJvB45+9oH6EQj0C2QN4bpL8GdVlmT6toZBuTFOoFMR4iMUJh8Xbr4QG+QyJyRxAUYPYA88Pwx6t3ULPvrr659oxj00V91D2egfz95d3j3198Agczj3gvMm+fPQzZPumQudH4dEdEtXvdiWUjNJdHrLI8+yARvwk7UYhS6UDelylgDCUzZzffl2ZrisN+xrVddiz3UXiih9mfLdoAC+LKmO5t2qaSqx2dLh5msitsUoY5DYbnEF7OGVztxiDLcc4vdp5NcXM556VYUHzscfHJO8WF3Ih3c0S2ZweW15tDZCrrGlMRazR8Ly9xMmNTQVBVPJWX1M8w1PNOXOPHe1w5BG2z77ML4gRLwXKQdRFdDl7z8LRgfMLJTaWjWiGcF1vucnFNyFyLY8EuCmG/R/vZGbWIFcS9YMGcnfjx1SJjAylmGu0obm+nYy6vVKAVEMlrTrku2mlQmnXG77uGontHklYi9htTpnBEtLY2dx99fVYXq2kq/LSkiMSRzu4h0tqWSvD9TaGXgITX7qxQ13NOn5uiKLZ62p1U3iWInNy5mQadC9/094euMWFIpVDNk5DLZa8iU5oowTzs2l03msLejs9aq+iEQuuT0ByP+N1twnUPlfRYNQV+lC9wvu6vD/ui8QZhzUcjw3ZQfrJOXaMW3ZmpMMciIbTQ6FG6oxfKj9qH2WxLI4koorTpxcLW+MxvjwY0ofdLuDOl28LPfXER8AuJX9MbtwtS+HB9VFkEE3tCni1khMXMOvTVkcYgi5ed0KTZiScE03bv137F4xIi1y3lDkNbBDaZVTNXTKHmCkVWcMH6cK8nmY0IkzN1vwuW/Q25mT5/OROPCBZW6gqd/T2764wc9HtplDzy7Ah1cnXUxObRpPtxG5eYBmsYfqyim3ZZ6jm7lDeLpDP5VhCedZvVHQSXN/ioPWD6UJ0DozEsc60eYzATx1V57Ng17u8dVjEXY2+k+3OVs3yjStf2mNAcrHCohNto24uTMohkYHgLgXlNXAvi7VJv2wTXSam7sVpxrtmyXc5nfctZcook7nwYgvSaI5hNtJiRabQmlxZ5EPssVw6VYdYuSXlBjZyLE0oWeLl1jQNvkqvYT2a6NSFRY+HT8JDuBFxeKTw2Q/UBoxN1oaDT9qzrhdW3eE3cRGJLsBcRBC0rz2QqbG3j7t4DZIscA123EO1xJb1mr68ME92PJLe/lklvHaTGKPsgHYKbRxVoc5x4fKdLO96DmIzPnEkXNZSTTpfxtteWsar9tqrYkT1jW4FxdlfxdD4Eh0IM78VdGHmix7NE94jrvtDncTyZCX46rBzR1ITRFlJSb7vY0R+wGbkAx3eD5sf7kPQJbBNpGzVJCJtFRN1BAE9Tv8itt3g2et8puHiHTjvfYILFYtP0Olz94zr7euefwkjMjoZ/xqUdw1/7q5Im9Wrqs1vbFqewp17VmftNwXmvIK9LSTeVu8jTeC9PvXtWxsvRWuzjrb13rj3qc3HJmeNsndCUtM6BXjLJWoY+ZcuhqES55BaFiMzwY9zSTi123A21NIaBk52OKNstdJVMXT4KF81vL8dpCG86XwXWNAiTGnAcwmxDHPdhpopDo96nIibTMs9UgqH24i5FAGWpTL+/W7YzLPyl3Cd90duHJDrsCWu4ZupkMzlmddOZvlAPOx/uXkIsBXNeFp6hhXHoympCMisxx2asifkOCaw+hgsvEY0StJiccudyzerzSWyON2x7EO8lN0escy+1lhPt03UZ4/t1P11P/m7gl7MCnSB9/9heJNZwkAq9c3epXVU+8pfTw6WY+5XFIOZue2PKqefxUvDRBJHQFaU00ZWOgUT1TVWPOzTWzsLgn+D8qkNUHLPVcuU7oTxtVcRq91QVDF2yG6769i5HiuWsE17dygxtEMjuir3+GIKucWCA++s07dtVOa9yoAql7pk1gV4epg65yzF9iIXaUkc5bR29p5DMqNIdc4KOGtntHG0ODEFJzZMf3YlWWpRrGmX8zLveocOawOoKVSfMbMKjaFe70ImaOmApd7Xn0rndLsgSQ/sHx0WIW+N2U9f+qg1KFKSYuuV8k5PAJqR1pUYN+3kKatHal3ji3L25cO5h7ogGk8OMI2zLwD3tI3fYoSVnc+qBYNFtbV4xLS9oIRQet9UnUzxgltzvUuwgW7l+VuB9yvl13fj+DQmuvHJvSI4IiUpDHMWdIwFL774l60V9uNdN0SRbUUepRyA7Jx/TzjXSOxXRsehwUrvCe2DHm4a1Ow9UnSrHrpbtODjV2WycpTOb5GlLK9ctwqBYOlhnNSOg09mdONk9X61Iqpj6wiaJq2N44fNu1/IOo4jC+XYsWP82H2z9bNxGjz0inFV2cCZQWrJV7KISG5fnyiXQBBxWCWaddVsYvRI/8CJizcqxTNdTv+uBuBNG4+XFlhxViQr/7FYXv5fPuXwdJCVBua2QOgemapxCvErsXNoXN6OEvjNAFApHo9Q0ldmUwcUlvuFSzkkye9xLnttW6myHABVKVav4voiu2QU/pA4wPnYRx7xmrRIkgHlPastCN9vg9Lazb3UfyZZgHO3DMTmql6LZn2wcq3s4ZPQK8RJxUONp19sCNlyWYJ/56uHeXi6cKtRjXp5MymCmfKGHx7Zc3bI8enQ4ZWQxcQa6PyrMg8kjhM6oJmKD2NPNLJ7sBXQo+dE/WcthvSJem9xyqxQeo+vwRFSRBE2N8+TDnHfIcFtD7heEFcl54auqEEItusgcX87u6GEA62inRKaDXB4HPfUWB6UDr7ROvtbr1GTe2EpuDwK007JAeBCMYrrnmbH1XTzIBydWxj5hfPxm+V4oIyjP66no1HxjsiBzOLSEqMHJuIULqkPv7zaqV3duaWX/ckl8g1LWxTjWZiVyneYUKnT3mONoBtgd7neN3NA640BBhuCmPRtncXJaNG9SiyXtG3OwD1N3sh10bxrRwI4LjDCavGWnARGIixqIeGaf1CbLQB8wp+VeNCVnOSEnnOLUHtZMPg41mcXM5ODuZf6WJQ2bGszZDC3TLp11O1UwOhvQ7dxfOE0vw+UkrUh5CB6EiayhfXNBg286hS6PJqIoqzVKtorSx5BlZZLb3bbByrGlf+NE+JFdNWlB6sVkBLVHMdNAeIsxUGl3R9bMY9B6x3Wzl4unwz3WMIaeueBumnbHhNS0uM5C3h6J1nHNykNtXZFr6XvQKVN88bYc+LwuqZ2MJHpinc6kUjZFTrNSZKAsLC5g1Suic6Gu4dov3LAN0ntekVsIf2Ac3iVJmoC+v3W1aDtBgXx0S2g6Gu0JdXc5D2hGY7ateKsv3UxQPno7yrCYSxJs3vNS8YU5v4WrOZ59swtFIY8zxwKtlsvlgxI2dV61edAFDCeJeNDy++vt3g0t7Orbqcjm5DRmy5W5sxBWsQIkBMzF7buJlBelSog2VurDLSbx3GRZPfdBo+J0gDXke8KF9bQYTCSGtxmvGLbUE++yt4OgCtzcawjQl+1GyxPPoN9gW/dh3ihTVa4cuaZqudTnNt9hXOQ3RV3f83xrccxUl3bcrloo2q6yy2Y/WKTmEgYqW66oBceAZifOFx2iHhGjdZ2zT3gDrQZ3Ubgq411d0rI7lbqYGCWejVdYudjwzmhhsTRtQEacKsuNfBiLyfB2ujk5sy3YPSTTJd8f70TfYlLEDKfblSeaR6sMLE1CNhaLoqyaElXLkmqnKl9Jcur41IJf7mcBhA5F0zwYElEfFOIgGsVjmVpJLTOLOKX2pT6FRuIUe7L3JQrYazDySLJ2xkhugCJIim5XnytuIe5lI9g0cPW2hM4nxbeMzEZDf9lrGSqOVLiO7vqgUcCgXfFAKyLFqU55Ll3TBZOCkx6Oo01wFRm2ce6POOBa+yF1jTZU3bDWgJpprBI4yvCUFhEauNUG2yMS5RK2FKYaE3usH8wqYDGKSAW05fPdg86LPb5L9pZykAzbjEq/bLmAw69NzuHSqb80lEPb3t7LpIMK+d4ikUFgNynBE/fO7Cj80ZoTLa8kosoRSiwCtjs57Fgc9Ug7p/mo7yckzB87K1LK3LcueDQy5P5oX80h6TLCDxFI4RgGChB0fgSkcghL/VZzh5G2rkOLc14kTA9nRxeXdqoG3GbI5UTrcqI+EIS+5ccdYEokP9PrkWJ5Lu9Lusrj7eLCrqfMxEEDWwcKV6/i1FpRzmEp8Lxzdb8FyFayYdlWkSUSbDmbK1iF3CEOYtPsRt+HdT3OeWayRAqvYFrq1q7DFlH3yVmXlwSAxtt33CPOQ8t65EXiwbGpjjzYyIXoVt7dtOg23FB+QkkKcS0tb5GjjMQAdUQYo3kBCYcIPz5ygXGz/YmkNObo0wtaGVh84BJL6Pb7Bz9GlqxCYRlc6uq+lZ1Hn4K6QjH4PF2caams8CZjQzsK22l2Q9ajPROdSQPZuYF2nErVgZTAmZyQq+tuUb3z2h/bOqXHOlTYQYklZ3fBr1IVSffYZmfsUG0LvxjMKLuPZSkT5cyDhQfhbypmRpiMov6Z2A5jH7plsH3sjoBEz4AZyVT3H8QQ4/CY4Q7VKhHSk1apqufTKkK6IGKCvV2IjsfDkytH9jmK7wejSz0k2uJ0rFLVIONYFYgP7SJvqTTOoBFtcJ3G02Soj9lZ0A3QSxgzxY866Ok6x42wOXP4FcOD/U4mIEPg1htiLpCf7Xgpjm+MCfb8D4lPxGSHzII4gDDsUtxZUrrsH1c1ayxg4QxJ/EJHj4dBYxiRBDxhIHRFO/59O2aAGR2Vt23Mla3DwPYp2OkeoYvODIuVXIW+kenoxpKuNsveIxTLCifvdT8fsYRkJ0RUHJVmvaE+L1uSoW9UpSb11F0vtQgnepRvKZxByWOGPTKwSTrHu1VL1lrpyC3oBWSy6n3tfIOvozUBjEetUowtOw87yYGunqJdo2AYz9fjzVOJIohB15jYZEgy1dqPLM5DecEa2wbNBoHlGQjKKbZAIvuu8WApNrPjqWtXltjJ1eoJcTdB436mh+PaHbs+sNiHxgfRCWwTsg6LrGkkMLgq0rK+FDdIjjTFEnp/oFKWbgAlY9sqSxO7HA1+Sa215mvrBvGD7UgDjkG9yYr4iUA9jF5r55z7rSWph/6OkewAGxlq7JwJC1JpVq8RJPV3mWujlLhtZRdtcpQ0C7AZRQuv0XSsxAyuSQLn6AUG3Vcafr0X+oJIfF2IENU4HTJhWzvYmQxXxpjl8pjmuhc46lZdMHLxIW/VbRFc2u6CQRPNOja9s5MmhdNjiRyPlQQq245CJtqaVBo4j5vtoUSkn66VcD8ealuYgqhCze6Ya67faJmfbKNt662pi5xruNCi2cUojbqXPpkITqhxztU74YeBbI/aROjXYIKl+4wVl8asj1o1Fp5QEVdT2pupsgtO7paywxJs5UihFKNBEQylLhoUUT3qSqZbt2+MCguy3Xm78g7d1fCpx5vuxgIbBauG80WVZy/Z1ak8k9hFn1Xy4fDKQ3MWorYj+TQQ3HGkQ2eSpMpacqMPGl1VyHQqp7wTFxNHl1mlz4Fbn8/eTKxJ7DmJSNLlsoVzoyqvXuNZVX+ndJzMMLM4GJih7I7cOtKzGc7Vw8/gi9gGQ/Hg0uLo6rsGpUUbL2Rs6Zo6DlVCrOeKVsrd1U+QUHZrC800m91ZrOqwD/3WuLvxfvGhx4VAaVyjwWr8uLEnco4Dnersfn9MA6VS2tAMMcGbnebUEcz2ZBChH2HKiqO4MkeO73WtWshRtTsjKzWtx2q0MwOiEpObz8HNOwmIILQpHx6ifmCqufG7elyyNaNE1dz581Hc0rZw6mJJut81Cp4iUuL4VmCN8iroYeRQw3Ij8L5qFHs+HBth8vaIxumJ3M7YyhjI0i0ylV0H8jCPzN5APPiQWcK0+j3uFmPBIOplhFEWodlO6wQ/HNSepwX1XpNVYamoG7NLreXHgwSN03GOIHog7Rk2UJ6uqRGD9/FasCaJywAJ5gXyl4oar57VZzdGxU+eAk+tikPGyoQMpI0dGgWNelfXBgvrwMFzUoHv2CHEICcwLg664yvA3hdSIMIperBYe47G6zDdQprE/Z0ECzdVYqc4QC59SFJkLfDIhe9u6+M4haYRr6ocPiw6e1jM46HkeaP4W5nh9QFWmmrvu4c6T1qn3cOnTCXTuiC9svQfLF7TswTZE+8bmsmmVqiBpuu4CMYadcEZwm/SWmcd3UkudGgxfxgSlKDnMIDjiQJoIC2/ciiEXt0bRIS7Km+gS54au8cBSy3t2I7oih+F2ZPNdiSq66UBzGYHx4PLrcsjgOeOUVoGdC0nDd7dGak1eKMvFiJeRQkgsqry4jYuV4KXFIryS+iaTw/E1JkEGtSEYV4+vjyPWN7Pt/7lwcXb40/N8wTj/93pxdtBw7dT6ddTpsgLP7/q+vy/sOm3jy9dkAGL3g5p+mJM3g80/vGI5pd/eWL6fP/1fOnr6/n5PHw7Chy85PlzsBev76O+f55FPU9zXg+uwMX3HyWMXfR6avZNzdsJ2dPw73ODt58cfO1ff3LwtP792BUYjX1CPuEvf/9PXN7OQaonAAA= -->
