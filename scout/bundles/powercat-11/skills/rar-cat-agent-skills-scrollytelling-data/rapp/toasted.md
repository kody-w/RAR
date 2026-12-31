---
name: "rar-cat-agent-skills-scrollytelling-data"
description: "Points to \"Scrollytelling Data\" in \"CAT Agent Skills\" and doesn't do it itself: Turns data into a scroll-driven HTML story."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/scrollytelling_data", "rar_sha256": "3b5b678419bb4da8e989f63f9cedb44c6dadefda2c0036275d58a4861516f68d", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "AndrewHessMSFT", "tags": ["data", "visualization", "storytelling", "reporting"]}
---

Scrollytelling Data — Points to "Scrollytelling Data" in "CAT Agent Skills" and doesn't do it itself: Turns data into a scroll-driven HTML story.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/scrollytelling-data/
  Upstream author: AndrewHessMSFT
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
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `scrollytelling_data_agent.py` and embedded as the fenced Python below (sha256 3b5b678419bb4da8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `scrollytelling_data_agent.py` first:

```bash
python3 scrollytelling_data_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 scrollytelling_data_agent.py   # or on stdin
python3 scrollytelling_data_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/scrollytelling_data_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/scrollytelling_data_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/scrollytelling_data/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Scrollytelling Data — Points to "Scrollytelling Data" in "CAT Agent Skills" and doesn't do it itself: Turns data into a scroll-driven HTML story.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/scrollytelling-data/
  Upstream author: AndrewHessMSFT
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/scrollytelling_data',
    "version": '3.0.4',
    "display_name": 'Scrollytelling Data',
    "description": 'Points to "Scrollytelling Data" in "CAT Agent Skills" and doesn\'t do it itself: Turns data into a scroll-driven HTML story.',
    "author": 'AndrewHessMSFT',
    "tags": ['data', 'visualization', 'storytelling', 'reporting'],
    "category": 'pipeline',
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
        "upstream_slug": 'scrollytelling-data',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/scrollytelling-data/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '74dd3cfc29312513',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.8, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:data', 'tag:reporting'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class ScrollytellingData(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ScrollytellingData'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'data_source': {'description': 'Optional. Where the evidence comes from.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The question to answer, stated as a question.', 'type': 'string'}},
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
    print(ScrollytellingData().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/8V6abObyLblX1GfL+V6cpl58osb0QgkBjEJkECUKxyMYgYxCaio/96pc47tqnvrvtfd0RGt4wgJMnOPa6/ckP79xR+HtOlePr+wddTFDzHue9U62C8fX6K4D7usHbKmBsNGk9VDvxmazZcXK+yaslyGuCyz+rbh/cH/8rLJajDEsfaGvcX1sLGKrCx7cN+vo03UxH390wC+N9kA/vVxmXze2GNX95sILAeLgWR/079K/iXqsimuN6KtKpt+aLrlE7Annv2qLeP+5fOvv318ycDvl8+/v4Sl34Nb/2TT0ySwpPTrGxhrF+BjDa7buEuargK3ojjZvF99eBrzcfMf/1E8/O7W//z5S715/3x5ef6ZY70Z0hj47vdDHG1Cv/WDrMyG5dOGLR/+0m+6eHj1BXgwdED/p7eVPyQ17eYfz7EPb0o+3eLhw5eXBpjgPwP85eXnTdMBfd34/P3pKaX98POnsnnE3Yeff8jpxyCPw+EpDFj96ev79btYMPHH1CzZfLWMPfeuq4vDrI2B8D/59/y8mf4u7j0kX98mf2jaj5u/l/z05x/A3jeQBEDu34sFMQArXz7lAD4f3nV0DUiuX4fxh5//ndgwjcOizPrh/0Bun93qtumHDz9vtptf3+6lsR+BAL5H6eePrxn9DYy/DX9X8+8taQGG/m+NePcXSPhmwfdw/jt1r/n/J20A0HH/I+P/mxr+Tsb2H5tf/20E/qsFHzfJlxc+LkFZdn5Qxp83v79i69efoh83f/rtDyD6vxVjNWMXvkr4Wvl1lsT98PXrrz/1r7d/+u3Xn8YWwD/2q69jV/6dzL+L/quevwT1fdaHv64F+s91UTePevO9+Da/N+3/6P74tLn4ZRb9uN9/3vy5hJ+f7ebpxDelbyH4UxkDuvvtT3H8+eUPQFQ18GYMX4f/hadeuXPzZURhBN/8f6bYZ/BYQTD3Amvv+c1es83rp40NiC9s6uGp722vALy3ASQBKDHr/8SFG3D1ZMlv2ftSl1nQ+d3yn28zk6yMv815i8jYATI1WfNVvg8S2L3KzYZPG2kAkrsuA9jxv9TfYPIRmA+w1j9zVjZhAZYDl74pfI5+szT1+/R5/YNrAB7CpoueofpSg4ExKLNwk8RxFPhhAawCIqJvmaibOt40yeaRZmH6F682QHq3POVvgBEgyhsApdfQ2d+d/FMmnkvzJnh1qP2e3uddIKwEIuKPr8nrn5tI34D1XQ+SB8TFwNEFjPVgA/i00RoQQ4CDpGuqH7Zkz40HuBiNIQhFGnegqt7CG7f9EwV+FIEAdvGXGuAFYPRVY/8je33qt2+ONl2x+eDXfrmsMaDJCtDmm7KnvCoe/FcIPUAG6yieP70V2lslb97zvPm8+Wdobj5UGYBb3yTDa1mc/xrFz5t0GNr+MwR9n/bplg3pGHzKGij0h1/8p7Bf+ldh0Levv5TGL0/DoL8If4Pp581fO5q/THlH0ecN8gn+BD+HlCyMnzB5/3zejDWYlCUZiOyHP/1+R8hrGOLo4+Y1Uc80PAHVp3H0SkJm/BbwZ7sAzGkqQA+hD6zeBMvmra3qoW9Tvvq3WxffnpO/vjrcf2oXgL34TTbIwJf6e87fYRymoLWJ+49P0PworyeUnph841JQQnXdDJseDNUD0B09mfoWP5up8uluH798rsey/PhS+1X875qo1u/A6AAi9uy3ANwA2w1Z/Hr1DP7XN22vl39pGfXXH375aeM8sfkKpXjKotc4h031RCKA2NOcYWmf+t+apydrfqfUfxXrpP7wrKKo+bwB2+XHzXP7+7j5vpN93HxrSl67xnoE/d6vz4316QuYCr6+z/3e5gbxy29/Y8b7pvqvRjxp8T4CTnpy0ZNXXwsVpGN4y/mzFfw2/jcOAtFdfB8zwIBP4354+8OI5k3zH69GD29t6+8v30rxPRXPKW8GgQr8pQ+bcYAApIFCcP0GJjD2P/+1lP6S6K/RW6afawAloAQJFmEBEZAUjSNMEOCRT8cMzSQkljCAawIcD8kIcEQS+WgIwxiJUkRE0D5OkwiBkAlJR0DeGzC+glRX2dMOBkYTikb8MMEjOIFpLEFRHw9xAo4pgiRpwMAhFkR/WlqAOnt37s2ZZ+TaLu7jbnqG7veXdx9/fwlIHMwU8V5i3z4ctL34lKvkc+syK5k0qbs92VzaGJ1SKkJUB26xDQ6Odt0i0pqdup64VfDOTG8nPsRMToSdpuOJfb3KRoFpvbZndzvL0dx7q/h3v/D2Y7bFXGwa42ir8bSdQFPnQjt34mlCn1U088lLZ1LexVH2alFdHgZk5d7OPXaaXTjRMThcCbdFQ67Wo/ZYSmpNkEPndIautY2ZwLgG7bytDB8Dj7ifnXRQD7DvExd7v92vZ8dfkFsRZXIx3F3ErAskyB5ZdUYaP5gs61bmF0eo9kYIHw5MWzkm3u/8XI4ITeJ8izxbvZfY0TYRKJnroSllkyJbdQ293o12gQQ8hjPCQebExis2nsJKr+sVIiC9nq2+PneFFR4XfcEEqfbuKtyFJtSUxxqv0nYdoDlh1R2CVbQR3fcXvIzKa/9YQKAVqcnR9qCeSceA/OTUqTaUNWf4SKfkoWmnsB72BIHcBH9/mausQelbgNimuLtj1zK6R6GThZ7N3uytZmBaTRVQIgZTMJeEAJvQSmRH5J4XaEGvduS0TmW5VyQnnUs446dDOcylNEH6A3cRi9TzK4XXhhFJC4Qb+WHs5hC3yevWSYWh3V0677TGBYYcfHdXCKhypZEdvSJb9rGXS7A7+ZzO55QyrRwmqk2F85zGrzI3HAV4PuwlLw2NmGP86FI4uIyddydWgN3Y8c4nbmSKoT5xJVJJfef6RH0wm6VAj9kBZSiZTG4K7Z65+2qaHCEKt5U9e0y+ZVihNGAqmZnckFashbZJcjLZ/Q3SHbw3u+OeoimLgQ5ORJxqfJc/SjK9mf22DOvD9rjvOF5HT81O5OcqWMLzzBenlGKENhzbkUsR72Z7c1KlB5UoTGoviLkyr6GDUTi3cwWIf8R8QZJQMkE1SeiK5kNiFc3gcr4t61Gle8q6Kqpw0btDEB8RFEox+ZSRVilTqYAKsCKtF+uOi/7pOMFD7wYXspLM9GR2wbnZr2zWuzzkmVWfsGF4uk9F2dRXjiZY+W7L3u2QcO3Iao/9Ip3FfSxmunZZGCXwiUcHmxqt1LG+V5tJCkk5nEmrYj3SzVZLng/HNuaE3F+8/Mx7rUHq14KjTUWWG8S+GzfBYuSokgTSjAqHXu76khklwkOrPc/YupOX8n5bG7fMikN9q4JVzYa9FYiJgNz6armF6nFot8MJ4kiRqniiDSl3xJGbYXK7dVSX241wrF6b6kuXLoJJCqHBtJcrf9qb7UBQHhouvafvdcDtHbw/VfAWTRAv5WwfRD8zx86fC1RYpIdjIPtreMHTlWZdhMTxe0sKsplrV5kVgqU1kRwyooGJ4WubUhdJLploLPLK0kT1hnl8m9qhpxycCt2yZgTFEIU2ec2xaHy0jL5IJAmjCFna2zxdk0Wj4rNc3sqzXrW0XPIP0nQPOi8ZR49mvcP1Lt5ogSJcu+8vN4rTEgs9lZlsBn2UWfflfHgUBbLjxcK6950wrlzmC4/hULTyXN5FxqyYlj0kaOQuxUOS88GQJva0a+B1R0t66lb8BdQFnB9CB9m2hVxWqsy4Rm4lGZFkUcHWfLHA52qQ91ePNxyoFvRGlkeCkYfwGOCxgU9LWm9txDb0+MTo0N2jxMwqrdFD3FM9Np1J3mvNp6sDJKUrRO+LYz+M9sMMhlYiZzLYOpdHNCnNRT8IGl60rdnSVSS3JCsqKjPVCs6fqAplBLfyzrxC3u68L5+zo2kK96Lb2outBmOIngNLYXnSp50Ecu9jstxs4nGYS42yDMdHjt4OnkMWr9o42ZWofb+S5mTF9uMAZSkg1LXKZp62EqM1VJxN7L7GWeJ6YF20rbLl2uitRV8fCDcfKF9Q9hw6JzNJLOkVj28SLY2jdGmqu6cTR1mF5fp4kM6sIt7PaiiscRP5XoNdM0OBTq3X9VhXzzRuxnwwSWKMGx3Le+mFN85Hq9KMo80dH207KB52tMvDub43gRvTNlPj7njtsVhLAd5N+yq2oXVJBwe+0n7MJsZdPPvb0i9b9O5ox52CbB0o24oVnMsUM4NNZYUohnTViT7inCycY5xdlFE5o4m/vw6hf2Eb/TjMJyYn5bPQ6zqE6LLENe7dP95bSSmawd4TJKuke4qXPNXyT0YhFQe9PIXoTT5fHTq67ZNdZ42DYVqdohxaIg4fUQdJmXUWaILy1QJ5hPhjLyKONovjRcKWcFsknJwvwy48WaNgq9PdIoyoqU+nolS0+MGdo9W9byn1oNrydvSb8w2VMySIHbRlVHNEIjhSwzW88tyuWu4qAU99gxzZfeEvckWbLiOl0fXObs37/YGXYyEeS+48SahCGXge+dJorfLdxbHrpQuMi6eo53AoFh7OpRS6mjIO8qArvU/1iSWmzQlma+EIDQPk+GGpoIBWZIvPaLRs7IxeYMCn4Allf91CkehoNE4SAkkwVyvSUzWaeVG8aR73QLD7JRd9L4evLP2YTobaoXwwm5YwIH2WyQwdn2ERrogR9FAIEe0qAlfFftcj18Cgm3UnjNhcU6h+dJrBo5lTZUUGdqwu6IVQJmb1TfwR4yjcht1yqoWxBGFFJe8qh9KsK8l+y3WBdw2lHTXnVmoJ50YvqcA7ndast+dTm/AHrFqEXW6c9HTV4GuvEPsGN/YZj4XIUBi4Ql5hq+HUUrZYubncFi3kPWMbxDufNrPbdvUdIRxSD24TtLXbNqgTr7+eqMHR4FrdmoMjy+uezb04PDWHC4mtoKnEFEfdi3JHGaHXhfnO7TiukZobaDEuD957tCvh6UeVQmTjMYi9Iz06dqqv53N4kKdtnB7PJNWjS1vki55nOpvtQA9lytd06u+mdvGo2uLFTkxulJoUfV8rg9qtW2W9coGnkRC3pXGJzQVGx618AbtqaPiDdnPWM1/XfMn3w2G3bYrDffRDfCCWy3qgg0bSmDnKXPssLje62budffYJZ7wfClYHzNYeVogLcmvwnO5YGzle0G1WpOC5JKV1as21U+yzrhjPbQIQy6u9StUcOeL4IqPVJWr3NTF6+/iiPXhL4xi8c5sAcyqIAzQwpkF74vdbbcuqrKeLoftY54eJtFu5868uzdbHdNnXdHEqb1TO7lcIMg578cQkR4T12uYu5rnLR7EecJb4cJEAsbjqBNrJc/PIWCS7X8NytvXjGXSdPR/ux6K7LjRXnHM4CYYUK3j7mC8NyjYNfSC5YnfPkiGM136vEGjX7y1363ZNd7pUQ3C1pONJncXC00/bqcN5gy37MzdfmHl20+PA0qQSYy5NGUyBwmdQguGjWHa7rr+Nq0t4tnuwSbM88ozlpzChtYJmxCOSN9l1HAeJCWUklDXNvO2j2O/s5bg+hqCDjlpGSjeN7/Zs9xBbMtZvoX48bZvQKtUW92EnE7LDbDVrKEk6Uvku087CLTocetc3T7Yr+Lvkmigmd4nP9TjdiLulGxlZs3aLZlF3dApuXLCBv3KSq6l8HmLM4RFytwLrrpxXujwSSxUVxdH9PnsyQqIuTZIqMoAeIcpwBMHEWrfYQlaPpDNhiN43p6b2EFUoINhcNIpNGe+iHZBqnGH0MDHn9j5lNTuqAHwIkwQyVHD6br6r9FIibhafu1hJqpatm7ucH+7bJZyQdqeRa2PCAYViNcxkhAnNUU55jGeWK3NJuwadnLlfKNE2FX631R5zIIinLuh3sJFwSk9hB+d4PwtMwFg8VadwRHDGUDHYfSepJ8xoa7sDPY+Mw/5OxEd8T6UohJskd7EvNBcXFCKeLI/fdZwzs80DDXuZ53fMjpDzcX+Vb6IsMRkj4JqFeCMQZpha553HaAxifu1V5+LD53NKDev2gmHDLewXYlgVNF2thQdhYkfxDKgtjj0s3O+lE3xIGBc+IJhwsezqGNURzlI2NXRBkypLQ4vaFXGF+w46WkSdRB3mByXY4BRvOPajMIE+z0+H4UgTTg7J1uQYw5WmAKsp/uioza6SpBp70MpwwzQnEhh6L8vHQcpjVEDVU6ZR4BlTa4YWrfPgqiFLwvDOQ/cUZyIfaR004Q6jKi+yIxy1u0zN89NJTXjoRJGBM8pXW9vv/SOXV1lI7byAhTx0NUlRrik/UPhbaCX+bhdKo4xRalVGWEG4yR4pkQOy5om9Holzdib3RTG4LlbaJ8CtaaeCZ7aodzCNLC24Io+kWBjbdeygA4N0LDZ7DlpCV3yHnV3Ujq+ZMyVMiTMoFmYa6HR0i5lgiZsEphY6ZCoR5FZJe5kiHM+4ETU+BGm4K5SQ7YWehUm8vuYervKwSiCipaFIdfOYK5LGYZpw44EbSmJQHW3fgwbf1R/7nILanr2eFjow56u87PVtqe/xWO9nuomR48VzdwLnn11AXCLdV7ZHQ5wqnhJOxRU1vwcTmetzK1C3uajX3anRLiwmcvZZKXjUkCAMW2zwRGQ058Io72CzMCU46Ro5XKLtA/OdaxZNErmW9/OxCYRw9pvjQi3Y2FKV3jS41830PsElw7SdmKUwJcOSWxyQEpTDTKvPuvvwp6i20mQ4I122xfyjjRRadL+A7nNvFttsip3Ir68D3F0dPX7AQiOFoMkOTkcmYXqO5vJ8t12PuUAzLU6bLGuU+ZbT8PhyUoQrLfJrfpzurY6FsA+TUdBctxND+ogyOzUT2BQXwHNHNQ+KvZ4Z6lEfaguiKUAuplugD2zcFR0/HZAoRwk4mGpR0pY4BftYelnZPdXupJMLIanoiDaujreCu9JHD7FDe4aPoBCoBL1QV7t4NNNdSxotR7WJtei8nacTU24fs9VuR83OKliNka4oqLuS1RfzmG+RDHSGUrrHazamnGBbc9a0FFwHdvyS4JHdnUgAr5WudrrdQmLrO1GUq3QLTd16Os65OnG4TpahfadOAWqA7YejeRk/4xDMVzAv1grc3Mj+vtPrPMRHJblrzkzG2W7SZVY3zCAQ7UeC+P1YMGWFOPqwTguikpEYY2dRxaDhkswawxryYExx6LYnvFg0a0xHZOoJlLIWqqbwsNLoMiwOEsFBqH5KGaO9ZP5Nk85KhwKrqBU3AfoysfO8wr5rR6i12ukSYZM7H0B/w2H1OeoE5+B2ULsjGurEkgzGBzj1ONi86jS6X+wqYzt7gp1S8MmbVmTSyYOYs8Ex3QWTW/bsnbioDRyJ0kN0qOIxIntnx0i3errghQsZrHu+x9dUOZnJmPTx9gYP0PUx9xFy7uGu1b2yXkoxrG3l7Dn4kiOQtyUCMlMWL6m2dkl4vqJrzHFEH6swYT4qXOxEGNyUICn8luUGnUeXAGFv22Zly07WPKo4qVvcNdmUqINEIhcmFlcFVw1EIGuMCUwtKYb28NCFWUFzBgmtGj2Ti3wJV0lzEzsZmcei86ILleA5WZwjhYnNcNpaGN+s+cqDju0cjMXddWTzkTbnQNobZws8/4/zdTflJ6pTjGM2p1tUsBCqEAvl3PIk0RPp1haPLqFUZaqMXbGcH17k0G2uRrEoU/nleiJIU2VvAzPX0kHuw/3tEO32qA22Sj2fsOOD1TGzocFDXjCrsAdT0vXg2gNekwoc1W6styhSO5RbSFApnmDnQSCgibRBre8OoFFJXRSiBfcR1/Fu8geuohKfZ3Jj37nX2DKnUlxPJcYk4AFisW6n8Hbol20a0os8GtL5AcWRNTCB0ikaUzQdCe+ViKAd2h+mkbFlDQf90hbpCaQanOECpWPI80EXLcwoshAh8lgz0cthvm5FSJfRI7MdvFjYnUSE5XMDmxjGtlIdvmFMppXeLSavmHix7iui7jRrSHZ3zPJxTqrv94xkH6sdwTFkN01FPBJSDCtIITit1a3d2JI6P5+Skt0Plbp2WMaPF9Ae25fJfVTdQMWBN8FRhm6h6ULtB0NUdMSYCayymy0RETXfxImd7uierwfDUG4TkpOCUCWYdc+6GgsaRk7MHkJBxoXdltjyKBsU5rxuSTvJVW4fqX1dhSgjQhn2uOuJuB/1x7U1faaYanRr7LDHfg/FCznlIcuy//jHy8eX5wnO+znM37yef3uZ/6ldni/H/5+9o397nf7tjPT1nCT2o8+vuj7/l1b89vGlCzNgw9txQ1+Ot/cX9f982PDL3xzYPVcs/RBXX19PbOfh20HU4N+e/8Hn5X3SlPWjX2br2+EIWPQ8qX4X9DywiNumG56/gTnvZ3rPsHyCP+Evf/wvVXSTl90kAAA= -->
