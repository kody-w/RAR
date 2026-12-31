---
name: "rar-cat-agent-skills-conditional-chat-reminder"
description: "Points to \"Conditional Chat Reminder\" in \"CAT Agent Skills\" and doesn't do it itself: Schedule a Teams reminder that sends only when the expected person has not already posted a relevant update."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/conditional_chat_reminder", "rar_sha256": "ee9160760319252646b5ccedfeac7a38148886d408d9b877a710303354aca793", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Giorgio Ughini", "tags": ["automation", "teams", "reminders", "follow_up", "productivity"]}
---

Conditional Chat Reminder — Points to "Conditional Chat Reminder" in "CAT Agent Skills" and doesn't do it itself: Schedule a Teams reminder that sends only when the expected person has not already posted a relevant update.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/conditional-chat-reminder/
  Upstream author: Giorgio Ughini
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `conditional_chat_reminder_agent.py` and embedded as the fenced Python below (sha256 ee91607603192526…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `conditional_chat_reminder_agent.py` first:

```bash
python3 conditional_chat_reminder_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 conditional_chat_reminder_agent.py   # or on stdin
python3 conditional_chat_reminder_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/conditional_chat_reminder_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/conditional_chat_reminder_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/conditional_chat_reminder/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Conditional Chat Reminder — Points to "Conditional Chat Reminder" in "CAT Agent Skills" and doesn't do it itself: Schedule a Teams reminder that sends only when the expected person has not already posted a relevant update.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (automate), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/conditional-chat-reminder/
  Upstream author: Giorgio Ughini
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/conditional_chat_reminder',
    "version": '3.0.4',
    "display_name": 'Conditional Chat Reminder',
    "description": 'Points to "Conditional Chat Reminder" in "CAT Agent Skills" and doesn\'t do it itself: Schedule a Teams reminder that sends only when the expected person has not already posted a relevant update.',
    "author": 'Giorgio Ughini',
    "tags": ['automation', 'teams', 'reminders', 'follow_up', 'productivity'],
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
        "upstream_slug": 'conditional-chat-reminder',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/conditional-chat-reminder/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '168a1a1effb715e7',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'automate', 'checks': ['Every step is idempotent and the whole run is safely retryable.', 'Failure behaviour is defined per step, and failures are loud.', 'A completion condition exists and is checked.', 'The first production run was reconciled against the manual process.'], 'confidence': 1.0, 'deliverable': 'A runnable automation with a defined trigger, per-step failure policy, an observable signal, and a reconciliation against the manual process.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The process to automate.', 'trigger': 'Optional. What starts it — schedule, event or manual.'}, 'refined_by': 'rules', 'signals': ['tag:automation', 'word:schedule'], 'steps': ['Run the process manually once and write down every step, including the ones people do without noticing.', 'Identify the trigger and the completion condition. An automation with no defined end does not terminate, it accumulates.', 'Make each step idempotent, so a retry is safe and a partial run can be resumed rather than restarted.', 'Decide failure behaviour per step: retry, skip, or halt. Silent failure is the expensive one.', 'Add an observable signal — a log line, a status file, a notification — so a broken run is noticed without being looked for.', 'Run it alongside the manual process until they agree, then retire the manual path deliberately.'], 'subject_label': 'process to automate', 'verb': 'Automate'}


class ConditionalChatReminder(BasicAgent):
    """Automate agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ConditionalChatReminder'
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
    print(ConditionalChatReminder().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9162ZKj1rrmq6jzxuVDuZgRVMeOaISEBBIgiRmXo4J5EPMMDr/7WcrMqrL33j59uqOvmswIwRr+8fsHtPT7izv0SdW+fH45plUbp9VGj5O0TF8+vgRh57dp3adVCaavVVr23aavNl9euKoM0ue4m2+4xO0397BIyyBsv7xs0vK5gNU2bByW/UZ9pHnegXG3DDZBFXblTz343KQ9+O/CPPq8Uf0kDIY83LgbLXSLbtO+U9v0T9pdWAbdpirzZTMlYQkGw00416Hfh8GmDtuuKjeJ223Kqt+4eRu6wbKpq+456wJSeTi6QI6hDtw+/ATUCme3qPOwe/n8628fX1Jw//L59xc/dzsw9GfVnpp9Uwzsy90yBgvqBdirBM+AdVS1BRgKwmjz/vThqdLHzX/8x2Ny27j7+fOXcvN+fXl5/t2HNw36yn0V0Xdr10vztF8+bdh8cpen+v3Qlh2QvuvbtIw/ve38QamqN/94zn14Y/IpDvsPX14qIIL7lPzLy8+bqgX82uF5/+lJpf7w86e8msL2w88/6HSDlwEzPokBqT99fX9+JwsW/liaRpuv6vXAvfNqQz+tQ0D8T/o9rzfR38m9m+Tr2+IPVf1x8+8pP/X5B5D3DXAeoPvvyQIbgJ0vnzIAxQ/vPNpqDEu39MMPP/8dWQAv/5GnXf9/QLdL4/IJog8/b6DNr29jCYAWMOC7lX7++OrR38D82/R3Nn8vSQ0w9H8rxLu+gMI3Cb6b8+/Yvfr/n7jlaRl2Pzz+3+Tw72hA/9j8+rcW+K82fNxEX172YZ6OALBeHn7e/P6KrV9/Cn4M/vTbH4D0/5aMWg2t/0rha+GWaRR2/devv/7UvQ7/9NuvPw01gD/IKl+HNv93NP+d9V/5/MWo76s+/HUv4K+Xj7Kays334Nv8XtX/o/3j08Zw8zT4Md593vw5hJ8XtHkq8Y3pmwn+FMYgaf72Jzv+/PIHyFYl0GbwX6f/mqz+moc3XwYMQYnN/x9J++kJ9ni8H46sdthvDrJ2tz9tNEDSr8r+KfBbEQNJdAMyDmCWdn9KrBvw9OT/DQpfyjz1Wrdd/ufbyigFaryveTPv0AI57uz9lb4L0NC+0k37TxuhB5TbNgVAdL+U3zD3EUgNgNs9AZBX/gNsBzb/xvA5+01SoHTyfP6RuIC6ftUGT1t/KcHE4OWpv4nCMPBc/wGkelrnm0PLqgw3VQSMmvrJX7TaAOrt8mpUIARw0wbg8tV02ncl/+TK59as8l4Vqr+j5DkKiOWARPjx1fvdsyJ1FdjfdsD7gFwIFF3AXAeqyaeNXAEblvEmaqvihyzpEw9AxWDwgSmSsAUh+mbesO6eMHIDAA+3Db+UAHAA8K8cux/e6xK3flO0ah+bD8C/VQGgAJJuAZLwG7cnwSLsXYARdzMBFwL4zZ/ewvYtL2zeHb35vPlncG8+FKnfVl0V9a9Bpv/VjJ83Sd/X3WcY/r7sU5z2yeB9SivYd/tf3CexX7pXYvD7h/8jxH7xQRj88i0o4L+weEPr581fO66/LHkH0+cN+gn5hDynLqkfPtHyfn3eDCVYlEYpMPCHP92/A+XVGGHwcfPqr6c3nrjqQNC+JrZ7+Gb314B7M27quzkIV2/ZvLV9HfxtyVc3jtswfi7++qp296l+i+tX2sAPX8rvrn9HM1AfuLb7+MTOjyh7IuoJzbf8DCKpfCaADkyVPeAdPLN//Nql5U91u/Dlcznk+ceX0i3C/7I7q90WLOmB2Z7dHIAeSDJ9Gr4+fU+pz4e/drXmM1kB4AfV5w0olx83z/L3cfO9kn3cfGtKXlvHcgD93q/PwvpkCZaCj+9rv7fMXvgCOst+qZ8iv/Vwz+T9XlT/VYhnJgMS+2H3GoTfwP7k+C9EwE0cA43/hYhSv9nl0+ZVp6532/411N4B0b0n7I8b4DQQBiDSQPYawIZ/ZQP4tGEzpCANPtX9Yb8falVvuvzxaob+rRH+/eVbOL774LnkTToQhb90fjX0MAA0YAie36AE5v7Xv4TTn+Lo6zOOvrY/HP3cCbIDRlJgaxgyKIVsKQRHGYzEKILySB+knCh0/a2L0yhB0zQVEAgdMB693bpbFMERHCcJ13e3DA7ovUHxq18VRfqUhkGwaEujrh8RARIhNB5hmEv4BImEW5KiaJCMfdwLgh9bH0C0dxXfVHrar27DLmzHpwF/f3nX9PcXjyLAyhPRCezbxcGQ4W6tSzbXFrNSUZVY0E3jkmnuC7lfU8fyx+wYMrri8efHIJ8XdSk47S6aHMsG0zXtLvczqZ6W5FSo1yjAiHnQZVGWPePc6h0m3K5Rvy3H6zUKM8gpCQqFoYxn5tAiZyESqoE3SEjNorvudFUeizAH99wlN1SPuLnu5WA7UYpG+dY2qUzZOffpQY/Z+Bg0K3W3042BtJHSLmuUHmXXFQ+1p+2CIu8MJFHu9SIqjpqmEec8/EZDxeJBemnFFf5cUdZS5nehMMjcucnzxcKX3HG0eDJISS5jPCYTds6UOad53IDlsaI0gj609IEzkjBjL7R/NXpUiYL2dKGxaS7ha2yZ7TLf/XEsYxJfHg65dve6awRRwuYDLt+K3EtLan/rtMwrzv0YetQuljvkKhIBfMT0LdGgJ8pYL961y072g0CzeojGi7yOM44J/XqjlusY8RFlkUcHxZPCPBhJmlUmkW1RTTuxBfIYGD3y3blzvF28vylXXCxzKLT8td/ChR7T6xWCiKV3B2dXVPf7qTHFjI922mC3beTcil5oT4NT3vGjmWawDFsmmW/LO+swmKExC1HTpjMGTOZJOfWQBlfc22fsOpXF1HPVNSNX6gjix8Jh6VTteW3x9okTi/YQZQOVt5IZqMxu4ileNZyH1V2IqIC2K0bbOdrkvnG6Ze2NPJxW06lsMuDPHnZb1kofDsnxAW1R6ZZKhZ6sOlZsR/iKI1daxw/qqt/3u8MxDgQLnWOI6Mr9lZ2HmskMGkbaCIrG5XqlEWd0R1OUMbVWKR+iAx+GEcOvdyeSW1dRWcubvXK04tEmid0s3zcwOtxDgiXtCFWUYv1EHxNj5Aehwc7FFAvM2XfxB15lqsOyh92u56nDQxMUbNKJSa008nHukl0wEaQCPQixd87JI7yz/kycl0NjlL6KLekCgut8InBlhMuCHhCcZIJxnJ0xwgMGuoXR9RZOi1ngXcwa1BLDcaIitc2wTikEc3STSixDhUwi0b64EnE2NBU0Yu39elu5mLuKnD3L7LkaThYkC+LOU87ydq+7lnnwk3s2sDFy8w47rzKDNb6jh1ZX8UmxnOiCBP1SrtmUZWSptKiW6hPnd3aMqqc6tLVy1hqFbfn7OV8vhOiSp+S4y8TkthweuH609S3flgeH6zJqljx2XxzCRxL7zdAwEro/xFqEtFYknrupMvKdyXIpvdrkww4zja3JotsXi58ldym0NG2aQ0aluK2TVqjCwMZRiIXdmtgma6mTPte6LetnL913y46zH3wjx/tjvrWaoq9LZ/GnUOpN3BaJVIP9CSbvnOlmnZ3exxYXRGvHrpx98XfkbKZcPx0SrWm5zqyqvpCC/BTrpDx0RXm8MowJkrqLmtmx0wybmiDfQe6+gxuzbNhTKK5sSEqM5pznCLTPHNNk5Z4wVS4c4V1ESBiuu6xwgshSsKuDTYnyTkKVY0lrch6f0lSoTTvvbvt4oSW4dk9q3V4uTkfNR2G6KZBiUefDElfTmjTJwlEXzXAfw95z2YW/ekJsPJZ8DzWtgt1SVCpNzCgS0XOrWwKiw8gy+8zeK3KguVbsLFUQzmfcP85py/CN4bWqmxphCnf3MohXQUyZWs547maMzrRFw/11e635beJFWUbEhb1Ghuv0BTy1FNxHS3hPnYvonQy1pEQeNQ+kZlS7KzbSZ+QKU5FeoKQU946S37xesbbWkZDxnpJUZMkXKy7mrOwzmKh6Oo4e55anTN5wrtru8LiFuH30ZgTEdOboGHqLXP1U6UcETVct9zPaerQJnevhWR7MHTdfIGyLW9Tgp7eUWvXuEXhm7xxvsaNPyZUtLM2HmAvbS75rxrop3LfekJREI6aOAdOIccLO1cRuQcK47Y1bm8n9PlgeFtSdWmodKmYSMUQyy7Ng2KXWp3mW7AU1ifNByHO+c1zqcmYpcdZloKAAU1PU3fqUZm59W/q1TEezy2O1OW6vmTEfmWMZMDYzRaZwZFi62FV6Orvh/XQwDU07F2tuF5eLCY/8CVHWsdFJB35Q/tE4xtoukSef30nrEXWc1Zf2LOrlCjHTInbVev7gWd4qtTBIJvVtRE13hYdLPlKPsZS406Fe9G3FeX6sXcZ7cYapNOrjmr4E5H3ZExe7eEgPur3u1DNuSeH53CBqOfScDt9Y3j8Eez+oz3Es6ex8TB19r+isWXjTGZYuGYqq4bgL54soxiR0n6vILlZXsMWTYvDLQbAJ4nSSytK+sLrjZ5Kj0gO2FXPZ3rKBtU9F3uKNGmVax5IalYwE3JhkL2YkTFcSll+NpjnOrL4l18IY67QKWeagsFCG3NKVXxfhMVUWlTSdcBaZfKj96GBeMa4/Ug8l7vKVllO9uccX5JJiKn3GTU6ZusVs6LLlqnWHNZmRJrzQ3fDFOVAeeyiPpClqFy1MVwbZcdE9ZW2khJkc1Y/MpVFjXXZyRa2dIzVKEOc0vMTursjoGXlhmXKekAHaaLG1b4lkFk6uUNwfRp/nRN/l17naNWdmh526WfFZI/Hn9eQiF7r1a9GGojSwjDnocJkkgi3ohCanzeeOJvz+gUJ12cSxmFxRhV+42iLdZVm5pG+LXFMfe5R/kKFTq9DAX85ivetu1KQSu9SfMZEujGI9wXGGZ3wuYEp9CzRSMuQMOhZOzgsPGyYwe7pYJkJdXeswtAeJh+RM3SkdPglbFSSWYDAORIe6JKMvUX1B98fDvmY9bSR59LDTnCOb1RN722YXGQvDo3LyU0p+NJJg+ixphIgTif75YbfTg21ZUNIMHewLUQdjmxMvjkmuSc6EDeLuGJMtJ3azc8u9bUHaqP84VE5c7KTKPsHbw+VCiWcpVZOOs8Kd2hS8QCvJXG+d9SCOdxG9FlzHp/UaJ5q34zMH12wJdXNlibo9yoZUOKXWfci3aKqmni0y3sNmGQMSlnHbaWgWYUWxxMt+FaLANyt1oW7LZX+pImk+Vfd5bKO0KgJVJzjWzhBshuMHySfYdQnys0hy5lE5Gvg5r7BT6GQ6B0HCaZWLmvQN9KB686wGpCTI+tEXdsKAMTAs7Ume6+teo1RRwHYlnzunAKQZzvD6izRXe9LPBZGEoSm8XpulE/N0MKHtkeccvc93SobFVWqXinrnjIgrTsXtFjNwImtqcN4mUn0vtwey0+XDcBdBNUlyazr1mVDR2F1cE8YQiDnhy5suC3u1Fk2VPwwG5Or8oPI6S6LrNjvsQYGwiD2RaxbiQXrPsdM8aXlJOrnfHbI2poyrkma75fQ4TCc224uJd4BC264gg3WaYPUGDZTUulTyVt91RqMh4yVHcTsIXf2mXQYewx/rwWaI5lIVTcoRFOg+wmNY4LfuZI3SbkbYg3vdsWh3C3AptdVuvOxIEUceNjbfmMthOJo9QreG4qGGqieCt2f9bu8lpqMcCM0tAtZqH5f7rlClYC6KSS49b7TcRKOXtOCR2O37RVnTxwzehYDF/EJVqjVeIvMktmm16BqJuq15Jg2NjyOfW12O0P269pajbaBHQvL6e2hYhZXLbp5100A0++2F0uxTwVt3BLL5mZPzukfF4TQN1i3ah4viy8iVhCQVmhtZ6yIM4qPyAt6DVcUc4G2ujqvbUvWILpiDO+dC2h7mcRxGxd7fdR+5aOcHVDE7HWtQENWNFrUZsZuJO0S2/nZw0bpICqTTHKdA4tt5Ku+7RkTv12qGz9tzmDrn5uhOzTmyI7Alzy6ByAbyoEVnZqvNZ6hExeC+VmrU6sOemxBJYbMc7U+nC2NiBeHS63EVfPfBmkeNciCOIcwQwybt4Q+R5eOg5TJ0KEpKKsdxfFc4uGk1DB3qfOMkuaz1ZXyJHldUvp58c3fDyxbtCoNfkyMQEGRuPdyh9Nhtj/fgwO337sy2uGRN3MOQlhYK5MgTS7kusPqhewp+vUvrSegDToy0sbkelxk9kKLwELeXNlrnwbV9LM+YGO2d4crsqhOOD954ssTwmuzYLkkN8sQQuKXjVlaIhdWSrLJfeyEqkja+weVORfA0f9gDxGfRRQixLag4hROQC8hk1t4aGTO/YVQxKGgFqaACM1tTuRL+IBX5QXNZN1V3NA1LRy8ojXJe/V2qJ9eL1w/h4SCFg08x54tTGTRyfDC+FeM4lBVHw6MGllxILaIG4JTOG7ki8FU5gM4DewMQmXC8Va0jIHdIrwJVlcclxCYZO4NydHdk+KI5J1CjtWqd21z3wRt765jkZdfWsac22ZDDtyUJIlCvGP9U8lTRj0vSNXJ5Mp32JK53Z4gNyakKdHaidYCTJsondKtTcxNCBeujHDZvtzuNX8l+vDZOAAGDZyrpLLQOWtiguHkj7hoWJjjgzaLPHIyhRS/NIbEgpnzeT+q6T9TscdC7+xIWFrpn9+KpvLRLIqnTCBqLxDpn5mKjxaUMT4F0R8B7QLmOlsPGSU4UVjbtYxFfHVtzJkrLmNs+vVVHCOKkR1VSo3md7c4qcXiAtlsmhjg6a9NbHBUrDV449uVtsgnT2fM6p49HLZErXpXgNbwyMptia6ESaC5um/IW6T10udz7YXLlbLiD1iMK98hpf6tQe4vkKQo6Z3y2am97UpqKkOuZ5iLCPl2sY7ijOjzGI1/1KCUiU3Muic7Z6igd0RT+qFrRxm+IK5x7Eb81tZiplAAhPUo19XHb9xfrYrvebVai1e+FXTjeFza859NVvvfB4Yi44mRz3A5mTjR3QehGCK41xeYnyh2b0UMZ59og52mdA5NxIbhGdR3dljLr0TSo4ibJdj59sh8nXELh2UBQeazhxGlsZJXH/B6Ju3rNYd4Otw26v7TOrg0PAn6WtBhfWg7rrlsrC3b2AVh5W4fgRb/Czhm0lnWirGfgBXJl8EH2QjYnT1YKJfszFM9qHQ7yPYWQ7p41tE+Bbhw2TM+r2b7a5SSuVBAuaUi5gDqM7Pk6v2fErWedeqz7ObclVhp7S4J6ynt4ZEb6lhKb+yKKHDVCG7s2MHiLXpexPXboWaAR5rFP0BV+IOKd10lEQA7MdCIxQjS8fb0VGpo43LYBn3TWQaT1ZiY1zDxaRIHKZd9QHWUGaXMlR9huto+WWUyNeuSBfxX1SscldmjHU5SQRUyu3h5hsPwyJpW1fwwULF9FVOlXYVerua8ckS1+tpw7Jl5vjNbKqayGeHDN4XMHsjooM54KXjTJhBGwuatdho4OR1CGTcUPvVI5XAgmQZNWT6QZUdrb5JfiyMmN36OkUfus5jwk2W+YcS4soTbOReUoGmWxGY8R5TTWh0O2VHwaUch8v9VOU/bKjqm93Qku3cpTxxI31FVTHmRhRmc9WAIpPw6aKJO41Co9XY8dtapC45vL9n6t75gJBTXkoV3O4UuTV1GoUIJA4My1dCxmvktNRwtuaumj37Fly24r6dzRlst3UdTSR4g+walzU3N9iHa96nW2zEVoJpOBelq0YHFXQb5qaHIILQzPSrJ3mNv9fPWoMVdyIbRI0XMg20lKLEonmWF1kE59weELit3zhwy84lmXm0i7V8fNKd2SomVarEvwoBOPJzxTXjpl8RkNFg9Id/MR/Rx3x9O9P/swj++4kODdUgljh7WvftcxbM1nY8621XmG2jPP3B0omHc+l5iEYkUeL+P8NF3sXrxn/sAk3aO0UJnHndLyfE+83jVVD1fS2KOXPaUYIgNSDtR2O9oaxyPUNrBKLQ0SejAEmvulqh2a9+Ot6MAIGUAWvnT9YTo8v3ORiJtxpQdn5WRZLst7O4Y3rArHkupFDj9Hzohl9nb0l6y7gFSzdGXYIQ06lPSpmXpqtrY56WMKlIDGI4eLx3DhJ4hMzrMFL2lOOGSZRyEDh/BpUC80nLA4HGJGtqNjfbVUF8ekHX/rYbHGOc/hqqxq1IaD9zGDKPi9IwYKCRWeLvZnchErZeH7+nzOyCnKD0j+kNbqmmaDwZPYzYCtpfDiY7gNeqTpvUi6tvtFLVa0dEub2K4OEtIQu9TI9TpPD9i8T0pZZoh5npl9pg8n0rgZGtwjx7J9FntrZpkLvoftee+l10WYVoZpZ6KoD/JxMdt8K2WRU1M+1HoHlGPq2mjj3rImKkxgVjEJ1WNk5cayLx9fnidH7+c/f3sw8HaY8Klenl/L/z87HXj7Iv/bQe3ryU/oBp9feX3+b8jy28eX1k+BJG+HHl0+xO8HBf985PHL3x4dPvcBvIXF19cj5Ln/diTWu/HzN0wv347vXn+U1D/P4p+nJO+7n/dRlefV9HWoX161CZ6/HxjT/lW893NGIBX+CflEvPzxn+s6oRERJgAA -->
