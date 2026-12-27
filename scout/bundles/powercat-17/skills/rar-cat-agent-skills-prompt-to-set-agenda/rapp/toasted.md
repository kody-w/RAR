---
name: "rar-cat-agent-skills-prompt-to-set-agenda"
description: "Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/prompt_to_set_agenda", "rar_sha256": "716fbe10c0d2fa32c1aea069fae09f7cee58884a07b9550605038fdc0bff09e2", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Payal Awasthi", "tags": ["automation", "meetings", "agenda", "calendar", "outlook", "teams", "productivity"]}
---

Prompt to Set Agenda — Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/prompt-to-set-agenda/
  Upstream author: Payal Awasthi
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prompt_to_set_agenda_agent.py` and embedded as the fenced Python below (sha256 716fbe10c0d2fa32…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prompt_to_set_agenda_agent.py` first:

```bash
python3 prompt_to_set_agenda_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 prompt_to_set_agenda_agent.py   # or on stdin
python3 prompt_to_set_agenda_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/prompt_to_set_agenda_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/prompt_to_set_agenda_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/prompt_to_set_agenda/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Prompt to Set Agenda — Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a automate capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/prompt-to-set-agenda/
  Upstream author: Payal Awasthi
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/prompt_to_set_agenda',
    "version": '3.0.1',
    "display_name": 'Prompt to Set Agenda',
    "description": 'Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email.',
    "author": 'Payal Awasthi',
    "tags": ['automation', 'meetings', 'agenda', 'calendar', 'outlook', 'teams', 'productivity'],
    "category": 'integrations',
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
        "upstream_slug": 'prompt-to-set-agenda',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/prompt-to-set-agenda/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8f78b60570e2aaa4',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Scout'],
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
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 0.778, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation', 'kind:automation'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class PromptToSetAgenda(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'PromptToSetAgenda'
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
    print(PromptToSetAgenda().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/916WZOjRrvmX9HUjduHdrNJAvrEFzGAxCIhQIDY3I4O9lXsiMXh/z6pqupu+3z2mZmIuRrqQkBmvtvzbknW7y/eOKR19/L5RfUWr9zQk9cPafby8SWM+qDLmiGrKzB6fETdspmiqAi9ZeMNG+ozgmzoy8dNXHpJv6miqVw2fTRsxmZzj6Ihq8DbrNoMaQQG52GDb8DKHjyDxan3AG/rjZdEVeh93PTgud/UVbQJOy8eNtHdy8pNE3XfSG28vnj+PKnVXeJV2QoG47rbeNU7FXAXbpou+qWLvPDj61MP3vcbb9ON1aYf73cPqDDUGyPy7v3rhFc+n4Cy0ezdmzLqXz7/+tvHlwzcv3z+/SUovb5/mqar781g1Ho00K+8wIrSqxIw1CzAfBV4BsICce7gVRjFm/enD31Uxh83//EfxeR1Sf/z5y/V5v368vL808Y3Cw01MHsUbgKv8fyszIbl04Yup6fBumgYu+qpRj90wAaf3lb+oFQ3m389xz68MfmURMOHLy81EMF7gvfl5WdgMsAPWAHcf3pSaT78/Kmsp6j78PMPOv3o51EwPIkBqT99fX9+Jwsm/piaxZuvunpk33l1UZA1ESD+J/2e15vo7+TeTfL1bfKHuvm4+XvKT33+BeR9c0Af0P17ssAGYOXLp7zOqg/vPLr6EVVeFUQffv4nskEaBUWZ9cP/Ed1f3winwKeAtd5N8vPHV/h+20Dvun2n+c9sG+Aw/zeagOnf2H031D/RfkX2v5AuswqE1Dcs/5bc3y2A/rX59R91++8WgETw5eUQlRlIFJ5fRp83v7+6yK8/hT9e/vTbH4D0/5aMXo9d8Erh6x2Eehz1w9evv/7Uv77+6bdffxob4MUgir+OXfl3NP/Orq98/mLB91kf/roW8L9VRVVP1eZ7DG1+r5v/0f3xaWN6ZRb+eN9/3vw5Ep8XtHkq8Y3pmwn+FI09kPVPdvz55Q+QbiqgzRi8Dn/PNs9EBfLN5i3hbL6MGIJuN/8/p+EnNDTPa0eeNo6HzVE2NOfTxgCsgroaomrYvNUqkBxfWYIy1f8pYW6y/lWub77xpSozvwO8/vNtZpyV0bc5b/YeO5BxNVp7pe8B93hTJRs+bcQBUO66DJjD+1J9c0KgzgYA0D89oqyDAiwHenxj+Bz9Jmnq9enz+UdCAt4W1F341PdLBQZGv8yCTRxFoe8FBZDqaa9vMFdPDOp4M6VZkP5Fqw2gDswH6AOcgKjgZ6peTSfXQE2ATQzc58f07FlAgBThGABp06iLPm2sJ/YAjH7jR6AKPOcAK/z0SgogDWwMRPxu4T71mjdh6q74JqD3xKK+e0P0ZwTeB4EfPL0d8HuV5Sk+oOqF3gBsOQEQqjCa35D9Luc7VkBY4AvVG0p/hftd182fo+U/v1SvMj5db9i8ukNZPhPNn4yzGaLu3c9ACij6TVrfo3cHAp7wmlM+vaWFt7zzXZbPG5Y2XgNw2OhFVpb95sM9C7q6r+PhNYhvf0Xl8yYdhqb/DMPfp31KsiEd/U9ZDQfe8MuroL/0r8Tg95/mNd5/GepfQNz+8hZF8F+ovxni8+YvLdpfZrx75ecN+gn5hDyHpCyInm73fn3ejBWYlMUZgOXDn+7fMXvFJAIBW0Vg6OkzTwft0yh8TZla9APUd+Szp62XjQ/SzWuf2MPfpnz1kqSLkufkr68K958akLTS6I02MPuX6jvw72ERpKCfinqQg+o/hesTtCeMbygBdKuqHjY9GKoGwDt81pUkejZw5VPdPnr5XI1l+fGl8u7RPzRujdeBQeAU/bPFA8YH+W3Ioten72n6+fDXBvg1aEC0h/XnZ+x83DxL6sfN9+r4cfOtX3ntJ6sRtIK/PivzkyWYCn6+z/3eXfvRC2g3h6V5CvvW3j0Lwnuh/nchniEDJA6ivn/K8i0Gnxz/jQi4SZKo+3ciyuuNV74ngn7wOmDibPjmCj2QMxzL6OMGwAVcH0QKSICjV/4NG8Cni9oxA5n0qe4P+/1Qq37T5Y9XMwxvPfLvL98SwjsGzylv0oHI+6UP6nGAgSsDhuD5zYnA2P/8txB6i52vQ/0VxM5X7xvGz0Ugb2G7PVhFoPvYj1AkQEIs9nAsQL3IQ/ZU7EUIFRNBFO1Iktx6COFTux2yR3YITsZhgPhxjFARBui9+d/XoL7fs6cgWLjdkQSFhWgcBXufJBEkBMtxJET3AYXgmO+FmB8FP5aCshm+a/emzdN0oEz2Ufd42u73l3clf3/x91swU9j2Iv12sTBkeoQr5UNjU90+ppGcLE6aZA5ViAsXXOmGR97bUUtIAIj5ZLetrIvMWee5Y2E47IDYzr50YvEIuSdqmCSSk28hCW1vjd0blSn3U5XQXRLvdluJZNR5IGCIMeAMekit3iQ1xpbGI5d8XRxQjh0ZnJKwghnNu1SKx+WmYLMmlxjE4YU5S+fzEUe34Wq4cnTKH8wB313g9PjgMMlBu0Isld1csU24tIVMngux2JVnVlyPhrhDqiUflAnnau5yynUUi9wza6G3Zgyu1L54PPqmLJUDZ9er5Z0G2mAPeRbm0laMfMwOtVs3w2d7fylymtpL1ZaMPKK/QR3GtMZqBSvRzfLg3uFRyOe9tXQuv2BisZhcUbY9c6Juh0qeVYgVa5gLz+jjMaozn5wwz84C4THLruRzSw3rlr5f/SMohxXfk01JkA/Tgo/3vpF3LHqPIEiBbwZ/h4/IlAf1DVJCfdi5aHvPFMbsZwu1+wD0Pm54zHOSlu2wQneqr+QuSvJIse6ioLFQ/9IbcORaboO0runeyksNufHc7xWnGSX1glOmdFfu5JbGx3aOleCuLh3fxU4QnqKWOgacxXecbbVKKLHTOb8hvkAhEEWaD4iGt87Z0+NKlpnDWuzryA8xia/HLcVeMvvmiubc9NIKhxQBHUtvZWzLngqwSo1CBi8z14sMw/B2xSUPMkmjjSbOIOMmjhpHR2jfj0R8eEASzA2M1COw5mSDLR9sdE6h+FKh6g6sg6aaD3gEhtVqK1SRc+nQdGbmBL0SJxE9wQRWEtBZxoNWJQEGaXyutwc0zi14ZFgbR+Cj0jh+Kl33Ez0mfskVwWEu67ueS960LeE5cM4Gj88Z2VjpMeI6wzgke9mR4/tlRI9W/ah3CVmnGhccPVjnWs/Hrjp8JT0UZ3RI8sykDa+udPd2dctWMKFn1az0yaOls70oWUxH7IzAgwiahLPDFFk4ju5hKPYX3B0fszvED+IBVQGkcWf9lJjBybqyV5JMgugm8sWNuQepzVEsoT/OdYZMzkpM4ZxecjlfYH97pELkfBSN0/FQQvxOYrYp8fCYLaM9jn6yrItaX5Pt9SIfPVK0BpZNY21KFIa9p8rDvRpFNOyMFp+Ohz0P7eBmPrsMowdXtxUGOWBw0AsqdHe02nI6OZdQXImFbgpcDLHKw/TiLGcYlV0S3moPvpwILak/rtPZhI2Og++sJhvLnaiXkE7gRWYnthOULmj1SSCr7CIerfNsVQzUHogr5R6VScId76B33P68KkSRGzEZisXegEN9r3hWG1h3Di8jBva0kG3F255H+pxJDBoyFWg4eQ9UieSksAfWnAlDbmG/1g/9yZYZIu7KRI55nlUdqDr25sr0ncalprIPzvVerzTfD89Q8CAPCy2l9BWYCleZfHDZXSTguzxR5YwZeGkVPA3ho32lDfOYw3fCCb1c76P8RpPX68na0ls5Km5Hox5o/5jiSpMceppayjQQWoPPmz6s6FiZrv0I0yMSMwGX5esFdkdJLPjYY3BGOKv8Zb6fJe9Yi8tIniYyNSjN55ytkGCDiVGcq2QiJ5C3c8JIxc3xAxN3mDtPLYMnKPLDbJaWFzr/rNfRwLjWo4LIBF1ubpMcV489Fgt3qhSrdvXT6ajnnn90lPrq6VU88eIxq9WyT1Z+Z57J4yM4YB1fJQtGZpKYHmc5WpMVwOxhqssRaeinJCwZiIguWesxFaKa1c5/TEha9cY06vuS0jkcNU33YfQE7EbTOGBTeGdsI1RAYrXY2JOmsEz31qlXTvzJ85so1g+8KBJ7VahOhDH1WjO2snBFVSMhb/iRQpjL1pHkSbl0B7eJ22uZcFhrBPt1L4icOlt6wg+NWNgSRTMua0AEVa6UedQTAxlNXObO3O42XMMTmzLtQnc4/si0x30rPLT6KNMBhcI3LTCDwyNboW0n0RcRz2DoqgbCnb+6eHkUpIgjD+7VrkRH1LOgP6CFaDWepS8PZ76txjkSE54WEJ89ln7R1nlSWPSkwS3ryyW9nTtmy6+5ZZe3YAtjxINjjbHHMRvxb7Iy8SvMIs5c6LZuDPtrPRorArNHxXeKNpRsMwCupQuEhAEJnbtGHQhqd+LHA6PIeM8xcuKh7u0QkJTguiWPN5CIqeFwXP0GyW8c1Nv2foXgSIrtcqnXvX6DofqoNtdRDwt75G9XonqE2jJfqztyc7iZPEK2Z4iy46WPWJ1NWgraxbxkptEVbVDU7cQ6teZdMEeNj+uWT86mrwwR5xW6D3r++ibkoSHEmjVLJzFpMWPG7WS/6pLTHuBcr9gzc1sf/AG7aBecBnLd19Tb8WB7FLYzA+rocYma85i2VhfqSMoeO0sfbbF8UMjqaJBvIyioBSzhjFXWUBdLnK0+uQuFc6CdZzFSViENmPucJE6OWW7tk5pFbcvEadWIubbSVmgS80ywmE+JGRvChRKKlE6IXjfFlzOuCF6GWa1aZI2Eaebj6JUFWxt6a8keQSA53G7Li7o75vswbJxDoQsZaFuYwZUMkDvTO2ho8rC5HOYp0akBtqLcud+J3X5Lc03MjhYpBlcWYdlVP3dDgXK4WM+7idLMJMoonkGu6a1VTzVqMuMB4z3koJOj367R4K+4j3MZla62lCKrxqD3VUUiC82TA0vtcvvaghyW75ehO1/KCMmm3KCRJr06SHqaqDsOX/lHUufCTfFoW1AvKMPOJnzK1vJ+nIVGPNxVQzXtq32yBDbbpfs5PZqBwhRmdgpAfczq4srPw6AWFcHUrKIktyjnp/hmW0pV0cIo2GLrYgW2LtRQ4ukOSuIGsUVQG5vdhbzmqI6KrMRmJ/gWbfXyYEEZ4mt39xpdmf10om+6a4d8WNYJuSbFmTXoe9rl6W3mO6UpQOk901e+GkTES9JVc7Ud8OHbxYZr4OMQU7Y82OGC4oIMfcne9s4kh8iVS9RWcE4OtlylJUJwvegQCL25bBkQt4zgoPLcwotyisq6oA4pr6CymY1KB7zILJBCRC+ltdAHpzIvF+zsmmeHsw33gCeNNu7sbLWc5YS07HzobnPUquecRVTHDc47xLlBRameVJ+zbSKJ72nOYcw8hkXAxIf8hG2luCo1kbEnEB8F7ofwg2ac6tw1it2CZL2EvJa5gpnIk8DLFmRI7oHu1fs57A+VKq/w2DFkjy676rqP7ubZvJo1VR+9/HrkkDYAhTVKlkwU/FPAXbYAGT1XlLPhtNvTZdEZPTksj1SK14Om9PkBp73WOecrRjISeT+1W5otiT2bclPsc2LKs+YVEvXb2VESjAnokDdl2McD2s1oSt/RLZQXUGF4CrvmSF4YKz9lI73EzUXozEajJrGYL9R8X/CbanfjaqTh1Z6U5Vredr6Gn9w4VwhzMpZicis4HNzrVDyio9cyXV00u/1hbtu9Tyt856RC7VFixJ6pPA9vrNXvjzS7X8+c6wrIaS7zXGvVMKgiLR/iXVQqJ/3W9wE/TcB/zsjNOmXtyHPmjo2ua6NctowTVbhL8BzZ6AkuHg86feBXgpMLbQV7qIkIHVoPYuMq1mazW7ceLXBM6OiMD53TnT+HN0VCi3OTXvgyPsYNNrqWtW8pHeVrzGgGkw/9EjlpLkgXvunFplpd3apji5M4h0t2W1ez9cnTeFJS0P/to45PtsAhKwId3Ac7t2fsboSVUul3xFq7eJgLE3fPw524zv0g2MLl6rTMCR05DbQ4iym1IG/KLdgERgiTLOI9P2MP4t5PbjkPxhG3XC877gIZMZrtXrT2EryMYlUnei2XjGlKvTqt+kLN43JlD/4VH07ksOOURj2Fdh0vUuMQMrMiV1U1Ggy1cJGzlnLrbWd+ucReHfSIgCBUOSq+Dfh6a554akY8TkOLnfc3OK2Uhwkcj1/HUQ3HST2fZER0sfNJwWjv3PLaDm6zmyr0hwA7GvlSd0C88hAxKCS04SqOLN0kw+loEq1KsKwkgNZE5eGhWLEJ8RNMQiu/gC/GkZavmYGtXa0qS3qj/NPt4qAKIXX+MisX17WadKgDq3/EFN13GG5L02EReyFo6F4r7S3YguF4Z9qH+wmx85Um7cq54jJjyzqk7odGVuykPsNHwjup0H7H9pxxsciF2LensUP3p6Xwqnur7uq9do1RsHnh8e2lVfOGOSI0yhcHiIC2IkaMnUrxWJ0RfON3t9AtVc4158UtPSwstajSO5vS08s2clQ+BDmfqohekuCjzGx3EN8T0bgdZhbmiLA2tumWcDJVkxza6LUs4O0dRzMtu0cY2pghi1vx7bbZOcXu4hvaDCe4lqgHhS/sC7frdFp+cI1Dqg6rkZOFYAFGbptAdYpOMnHNW9nM7lAIkrJtp6qxDOGH3VUwU96wQrbu5MlvpjilrrnBu0m2l3OXVi+Eh6aI7dg2Pi31pRtQxcm7GBpCprreJyO8DRUzYMrOki4atVWvgXyULtTjamV71zCzKDrhU3WAmMjXiPSQiXYDbfee8igeuTli7HUEL/MR2QohtOeHihMsEzmoDeyEtDc+whgltCg+9VOXUVZFl1mAzgXWFo/MK9hcv28fo+nKsZXbaCYdbooiZqNQD6Ndm5ai3ncBveNwI9WZ8CzfiDQJgeM3sHGWC5Mu3HwKVebSNu1AeOwCWpnK4yM4OdhSD10uPm9sPZSgujvqH+5itM+3ZNPJsjAf4AcU8im+04iQpR4+2AEvSLBUp1IPiEexcn5L9W14ofLxMgwYVeFVubfjEr4d4mxgnHHY3oLGji6eT/MwjaFeCyW4ZVc+GoVO7XAm2glyy2Q9TKxjf0edY0has+/R8j3h8CpyryFkcKfH/Zq4rtjyZqkWY8tRFsFLxoNpo9m4QD1UogK5hY9sgzGEbnPKY72nutr3lKYfSfSh6hl/UcnLTRl90nL01Kl3yNjPlQrPqeVaUlPAUwbQWBdsDtycvPlVc3Fv4ZCVnkccLpLe+f15O91tCHVxwW7YEFQdn/Z2u1lqdmLKXYNrFeMWDbfLur+oN1QYmoDovBjZEsNDHF21viMduR8DpFaN4aEQsjrQONmnS2d6XNgaxu3ktKRNpHv30WjlGkVR6Wtk5+3w+ERua8kJ0W10tDSYKHt3RJXcDN18HUELGeDKsPqR18jIlcRMLL5wo5epDzIss7vFthc+r3c6Tvq4FMqxelkbKbSlG4HMyz2pG78aFIZqfIaHW+MqZJYndbf+bCxGuHWC2QsMJT+d5Z0grNGcZdOOpuGuP7HIpQzz/LbkQ31ZbSqV4zJYZ3O9UZS81TSDgChKcyN/h2h307JEWaywqzKLhklbGP8o62YQmj2MPR7a2tSNBZv7s4QJ5WlMJ+TUUMNotHak78W9voqybdxgZcC9kboSGmZPURnK6E5YoJNGhudz7IQZrqVrDYTKbg9xNeR5utx1eS/49fWOK/FqqFjqlpwkEI4rlA8+oHzUrO8l+VDAdsOAOQHpr1FXC6x72Snozl/sE9yRS3RE7eISFT5bSzSpgaakE0KFsTXqsV0vRbYD1AKa7jozso/tMBY4kY3t7eZWROx2yWW/nyuF6MHGnLpKeyWUNJU/12uWQAdOj++KUJmhrrIoRdhUYLeCbWL+bMbBCUrbAyfR8q6BdKOPV58cVKZIUofBiNP+BE8Sv4WY9RBuOR4figFjNVNAPR4dj9Aak2U6UvBZAYJR22yVh7AxO1nZ2iYIP0HFD9h2GMiby6QVCHQ58e3cAaUWjkT7tBoXkliX/BEjt4mK7YsjQL1xtQphbXQuPMGH0szuLH1OfcjQxiM2cZrK3Diwk6sYoqbGg6uZiEGgLWhOq3w8xct4Xb1Te5XPebONSxG6Lmcf80sbP5RRyJ4fMMZiuX1AIROH3QPSU/Kyh4JlG6BdcIZl8laVR2QovA4PHgkZ6rvqcvUffJ2eW9GzQtqatjK3D9E1VhdiJXk1QWrhkEnIHF97JhwuRWvpWIDA7YyEQqepsSvZ5/T4IERNSQlSmnaqkG538kTTLx9fnsc474cxf/et/u3T/qdmeX4p/3/2wf7t2/q3k9fXc5jICz+/8vr834vx28eXLsiAEG+nD305Ju+f7f/r2cMvf3du91yy9EN0//p6EjwP3w6kBi95/nPRy7fDs9f/Gfp2QA9uvy8PvPJ514HbehzKui6epy7Po/KXV6XC59HnIxteRX0/9gMS4p+QT+jLH/8LBoj3ZtAlAAA= -->
