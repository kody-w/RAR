---
name: "rar-aibast-library-deal-stakeholder-engagement"
description: "Points to \"Stakeholder Engagement\" in \"AIBAST Agents Library\" and doesn't do it itself: Engagement scoring, relationship mapping, engagement planning, and sentiment analysis for deal stakeholders."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/deal_stakeholder_engagement", "rar_sha256": "8a9632943c57fd58905af0e07619aee48e32d9303d81d5733c0bf7e37f6faf60", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["b2b", "sales", "stakeholder_engagement", "deal_progression", "relationships"]}
---

Stakeholder Engagement — Points to "Stakeholder Engagement" in "AIBAST Agents Library" and doesn't do it itself: Engagement scoring, relationship mapping, engagement planning, and sentiment analysis for deal stakeholders.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stakeholder_engagement_agent.py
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `deal_stakeholder_engagement_agent.py` and embedded as the fenced Python below (sha256 8a9632943c57fd58…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `deal_stakeholder_engagement_agent.py` first:

```bash
python3 deal_stakeholder_engagement_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 deal_stakeholder_engagement_agent.py   # or on stdin
python3 deal_stakeholder_engagement_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/deal_stakeholder_engagement_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/deal_stakeholder_engagement_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/deal_stakeholder_engagement/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Stakeholder Engagement — Points to "Stakeholder Engagement" in "AIBAST Agents Library" and doesn't do it itself: Engagement scoring, relationship mapping, engagement planning, and sentiment analysis for deal stakeholders.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (general), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stakeholder_engagement_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/deal_stakeholder_engagement',
    "version": '3.0.1',
    "display_name": 'Stakeholder Engagement',
    "description": 'Points to "Stakeholder Engagement" in "AIBAST Agents Library" and doesn\'t do it itself: Engagement scoring, relationship mapping, engagement planning, and sentiment analysis for deal stakeholders.',
    "author": 'AIBAST',
    "tags": ['b2b', 'sales', 'stakeholder_engagement', 'deal_progression', 'relationships'],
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
        "upstream_slug": 'deal-stakeholder-engagement',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stakeholder_engagement_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '84302d03cef19f07',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/b2b_sales_stacks/deal_progression_stack/stakeholder_engagement_agent.py'},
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


class DealStakeholderEngagement(BasicAgent):
    """Run agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'DealStakeholderEngagement'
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
    print(DealStakeholderEngagement().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/916aZObVr/nV9H0mzgXx+wCPPVUDQgJgRBIgNjilIt9X8SOUvnuc9TdtpOnknvvTM2rkbus5iz/9fdfDqd/f/HGIW26l88vrMixuvHy8SWM+qDL2iFrajB8abJ66DdDs/nyog9eEaVNGUbdZl8nXhJVUT18edlkNZh9I7Bhk+i5Qc78zutWMOnV4SZsor7+aQDfm2wAP31Uxp//RGPTB02X1cnHTReV3pN1n2btpvLa9nU0+rGyLb26fh18Eu7BUPY67tVeufZZv4mbbhNGXrnpf4jbfwKKRYtXtWXUv3z+9bePLxn4/eXz7y9B6fVg6IUHW/6k4A/ZwE7AMgFL2hXYqgbPbdQBLhUYCqN48/704anUx81//Ecxe13S//z5S715/3x5ef7TxnozpBGwpdcPUbgJvNbzszIb1k8btpy9tQfaD2NX9xsPCP+0x6e3nT8oNe3mX8+5D29MPiXR8OHLSwNEeLXal5efN0D9Ly/d+Pz905NK++HnT2UzR92Hn3/Q6Uc/j4LhSQxI/enr+/M7WbDwx9Is3nzVL/vdO68uCrI2AsT/pN/z8yb6O7l3k3x9W/yhaT9u/p7yU59/AXnfQOcDun9PFtgA7Hz5lAM4fnjn0TVTVHt1EH34+Z/IBmkUFGXWD/8HdPssqdumHz78vIE2v76NpZEHMPHh3Uo/f3z16G9g/m36O5t/luQJ2/9bId71BRS+SfDdnP/E7tX//8atzOqo/+Hx/yaHv6MB/Wvz6z9a4D/b8HETfwGRVmYTAKxfRp83v79i69efwh+DP/32ByD9X5LRm7ELXil8rbw6i6N++Pr115/61+Gffvv1p7EF8I+86uvYlX9H8++s/8rnL0Z9X/Xhr3sB/1td1M1cb74H3+b3pv0f3R+fNqZXZuGP8f7z5s8h/PxAm6cS35i+meBPYdwDWf9kx59f/gD5qgbajMHrNEg8f5+LN19GDEGJzf8vWfvpCFYQtL3AGnt+s1cMzfm0MUASDZp6eCXwWr9ADn2lMKSA1I+8ugFPz4z7DQlf6vJNwf/5tjLOyujbmjfrjh1IzBqrvdL3ABi6V7rZ8GkjDoBy12UAh96X+hvkgEIbgNv+6f+yCQqwHVj9G8Pn7DdJU69Pn88/8hYwGzBg+DTJlxpMjH6ZBZs4ikLfCwogFSARfnNp3dTRpok3c5oF6V+0AnYeuvVJfwOEAG7aAFi+ms74ruSfXPncmjf+q0Ltd5w8R7un/QGbdyc9C1LfgP1dD7wPyEVA0RXM9aCYfNooDbBhnWzirql+yJI9ixhQMRwDYIo06kCEvpk3avsnjLwwBAbsoi81gBzA+yvH/of3+tRr3xRtumLz4X0RSLkVSMFvzJ70qmjwQm/wNjPwYB1Gy6e3oH3LCpt3P28+b/4W4JsPVRZ0Td/Ew2uc3f5qys+bdBja/jMMJ9mQjv6noKng7ztgL/NBBf/FeyX5yzsr2C8bH64AZuC3Cfh//cM6zP/ae6AP+QqgHhQ9/IT9s5olXdQ/cfQ2Dv8pEL7+iKSvr9Q+tetfxH6Lgm/K/mXqHZyfN+gn5BPynJKzIHqi7/3zeXMWjafxtOjN2M/eBBBsKhDSgVeW68ZfN289YQ9/WwLkAPImz8VvIvVAJgDO6BUlTxd9qb+D4h3nQQr6qKj/+ETVj/h7Yu0J2rfEDWKsrhuQWsBUPQDe4bMsJNGzgSufgvfRy+d6LMuPL7VXRf9F49Z6HVg0ABM8Wz1gY5Bhhyx6ffqebZ8Pf216rdQbnkERNp83oJJ+fE1fHzffi9zHzbd+5bWvrEfQCv76rLlPlmAp+Pq+9ntH7UcvoO0c1vYp9Ft798zr7/X2n4UA2RSY4d8z29A8Wf8bNUCui+5jBpLYU6AfGv5g3Lxx++NV0OGti/395Vs0vVvpueRNCIDYX0CWHwcYwAcwBM9v7gZz3/D9DdivOP571L7vBLGNkVuwlfaYLY4xBB6QVBySNIOQXoxECLVFGS+KCDrCsZDBETyk0ZCkcDxA/JiKcCrexl68fUryBpevIDKr7CkNg2AxRaNeEBMhEiM0HmOYRwQEiUQUud3SIJUGuB+GP7YWIG+8q/im0tN+LQjCqJueBvz95V3T31/8LQFWHoleZN8+OxgyPd++5Et7hB4lvXA4nVQmn1DT/V4fuYnaLkx/Y0wP7cuTLZQu5/BsoawGt2PPzqXsU72ks8u6gxWZro0LIVlJe7yNIUKF6OCN3PmBMBcNucAowj8II4anzoY525bQ2E7u+XxHEFJXHzfz3pu7+QAncJ8J7LB/nA1Plw9xe8nQuDogh95cELGEL8bq8G47DwotQbk2EZfLcjZPR0XMDmR9VjznGGV9HmXS+TSKSCZe1/2yLzi0nUrJz5dMPBdJMfiGR5Z70a+iwl14HF+inr6xRUSdtSa1AyNjKz7aSdg1zkMm1hm9uV9k2sZPTa1P7laitnCc47juVMpZaQc1itkKtXxs8c9TXdD4uckVrdBbdCdJvGFoEVkb+jTX8kVy6hOOMPYIitAhqRDv2FMYbFauIR8x05jOyUqTYrPuVNcg0QtcbkWYKMrmGF0VR7bhBfd6spmWcy/iJ+ls1OfOOV/6ugh23pIpnRwRKO8XtMAqIgHdfLWjt2NbGzhzLvkrp98bV6OKFKv2sQ4ly8EdLZXcSVV/xq3jnNxjArsJQRvJlxvOuNtcNsHhh7JD/VJfsjqTVQ/HODyLl0aTEylXUqmLhcgo+5uQOPOlcRmqmWJah+cFmSv4FuD7eGetEDT6tH7TQpTcS+xkSqK5tL30gEOGgonSeqi2Zc+JTQRw5HNMmble1Bl6tbKu0O7t7JobuE6KYoYKSZjLrWlPsAA8Akldaih3KOf23hjpU5ftoU455iNndDx0MAvo3E1QHM9RRM7Y6DGjFJL2sCgwRJfhUunN6TDrOvqAT84jICY8ZfiBJgf6iOLp9pzC2UVgH6LsiTe5yWCr9zrLPrtHzyP1wTHUgxMIrDlh9+QMSUoJy1fIkI6HqyvP1+UEQJUv9MpKRKNWvRgYxSMS0zxs4gdLwHDX3fEwrhmIjtYpiu3hwVwBktbwvKcvxg7jlq5fOfKhQOl+b8kH8/yAWT+yMc1zL7LDh7M9RWse9wjHqieEu5IiV6nrKGqYzFrZ7QZOR9Pec/l6NyYOz7Gxl9jFXPl7bptJuXbB9neex0ZzZWT/FswXomGgx+WCJAWQ+aS56STm53PAP5y06m6ntcgllxsFa9aQe+Igc0Nur520O5t+2VGJjSpxxrvrfkAuOzmUHrxr+Ba1JEd94WBDiuji/njwSXLq88IOkOv1KNv6CfJrodIDPtOQyOa7efGD1peiftHbS0jdMouFr8U91PaBKAhkwQOcu+wVL1Rkv7+y5ao6O3sN17GF+gdC9klPDmd6izjj7ZDrlaUNwqiNEoJctaszZ2Zz6KsLdpqvKMIWmHIOuzaT7Ia2GhI50ahenx4XoVUg1DcTvkTOfaPukCrn0LtwW6bkNLnuPLaPidCNCA/PEWPtSCDJoOhcONruiR1Dj3WOYgThj62ltI0n4Mw0LHeawB/LUohzfoGFcEub230R4wrsjic/IyeO2LeeuIzBgdBLlbhORXJfZ/jE9mfSTCfsdt2yO/OAG85pVNq7TuAQi5Z3NRdMfSSU2bN0xdUfSGpu73murWf4YPgioq7i9p7SerNYfLtL+tpGqrAQ1tkCegyH8WSO3HiFWkJVcNG+Hch87I93Qz7YPibHEn1QiRGf9w9ZQfYo2t4vbk0rxIMGaS48sR2tZgcFu7SD2XgBXksX5NLE7AXeBrOtUsqYosMKtf4ljzlrvLSUtgP/r6Jo9xSM8ztCkJ38etiipRbzUKhGLIixbTRzrYuuh90IoWdtr7BTLp36g8tmjQvLDFXTd5NzWGGAxQteoVrFGbebuINY8hJHkCRE3lwdbh6PBwFyhvdkYLqXKctn6nIghV1A9vB8n1LSrizsoYxOpyoJGQSSkTwkbD5a1+xkTpS0Rfn9rgrr4MLNO0bgsjt+dr1jlu1YaB1up0nhBdYJrqUcLo4D1bvyTE90ATJkHWPxXtY8SJiMBL1wZBjV6xTC3plbrJrQLQtAyyPEI7NXqpsJylkTKZkRyaIZEKBx1LCD3A2RhgxxV4n4fWBY4ubM7cg7vbQ+bsHuoDLklbqY+nQjr6JR7Bw6y5fKaggBCookcaP6qGxN8iSNtZWW+zrM+fjMHvV0yuDA8kOGiSZcSfxsYfTD5YHc3XzNzP184LE26rfWNpRiKRNdrdEiAtSw0rpB5wuVNv5AnCQFHv34gsOYWHdYpKf2A4eoaPIOGCX4pHDU2EZUdyRFIjEfnQqlSsL6Sk4knk8naGHHrCU4l12NcGtsobSRcNk97BYz3PcBtVOVnUfEWc0Wc2edPV0fz/rZdQ66EO7Vq7j1Itc0ZaZl2V4VJUcNQQHPikeaSd0M8aZZLEHGN02B88DFhwrWjbMpwkpUrZIO1MxYQ53ufqLeUF3Z0wF2NEYs1rg+0Xo7c5WbGQSohVKn+cDm7rW6k2RThT10M/sMZw5lK6Si7aerY8b+s8uQJu/en65wwM8On0n14p08Pm8cZH8YG9v1K61bK41YbixcLKVUaDixs5dUPjPeiOgnCY+uVLUAfG+jXurpxhapQt+RxnU3LCBFF5Y2i3190NSLRx2RlPaI4SzuOXtLwWl5uGLTKa2d8nizC1pcgiBFt4aoKQbCi/Gkl4NiKGO943sopIjyQQQimeRZcbze7r6HRmb2CJf9NWc5TZaUMRSUglVW116J00qRqQNjYRbYOEn12OASIUWTAYGW8nIm2mag3SUz9nlZS4FTcIUJJFXNncV2rtjLNzY+evJ9R8qsyQQ6VrUXkk7NpFp4nWTPMtFnRpLA7KEz9ssiqJrYjN717Kdmvd+fVd++A1i7mIaN+X1O/JtakKy213bY6ZblW0VFgy0mH3NxKwvy4bhcqyLJvWbAcpaPGO1A7bUIkVir8dngjEAPrmevaN/1u3UxmouTogpfPTT3ZIlpu/OudVlqBgd8mvnmY1v4xXoURX3Obch6iPW+cE3R0twe1IGEKmbKWiaNQg5cIERb7ObhonoPXEiLGKeeCs48z2KTma0lsdlo3jWhsovOVpP84SDuSjX61rrQ3bU4+THCHNOBE7b9AcL3fNCKBqJdOLY6cEeZpXEpI8Xynt/6Ge/OlWHsRDNpz4KT32FUDxIhKb2ooq+wueSyhXJsM0tHAhcepznL72Z8sHDsHB8yqMWpe2pmiptJDIu4yA45q2WZSqp2M7uCm+hHeYmtJLZUqG2vRetS/bj3cJxeVlMtrNlQ2YtukcKUtGxSoGLRppTjYLwqCirn09mcB8pdvVWkjuAUmZAt7G5R5XZTIdDteZdbqSAya6Q3jr1VcD/c7JzBHrqd4eF95kQv7fxp6Hnao4eRakBLq3FI7yJw5VwFRjrt9wfYJg6HdV8MHU8e8mN4F/J7UGk3dtvyuqs9KqFfIhREQmAuUbmuaLGtGLk4U6Kdc9OMNXZI3O51SnBXD6esebzP8WlbGcw4qHKY9TcL9mUoDisP2/a8uoAoo3LorOwkvjsMFWgLL+ebUQX0WJKgpdREdiuGltLVfr+l+UoQkB4nHunJZa5KXfMHldubR3Dw2F393n+IbdjSwnG93a0lrc1TmpKn67bFhFKDNCaf0UDS0mUwQ7cRpn7pHxRoz088B4HmwOGtgWlURiEIKdNGFPdWKfHImDnZ0SKMcmkE0VKPc9ihDjaLy8NlB5Q19lEkzFO0VcounWuUE/OKLpik2h5t5zbHSZclxdlKc2+Zj7Ry3PNVBc2g8YEHpB7KBpfulVn7FaVmYoCAA7BCq2rC+CorNlyuE7FRKwLdLLB0yJgEaXtYhkSkPtSWuT+6a4CTKu/yBxGqwQnZNm07r6SzrUH8EtdeHCqp+UCDvtMj6ZZL1LILxvUxgbZGyVBw+q1tmzd6VB+0OhQW0koZEJ1rjYMklvaQmJZSMBvylTPchIhBxVdHKnoQbaHuJI+9KyGyT3aPpbQGK8O8RzS4Tf/gUspiqID0WidHLn0UYKo8qCu1doSAdtk6TZrShzwBU1QdDZLjK8t+H5G2uXewEL+xGGTCYdnx8YJgfs0SNKUGO6rwch6bQizRVSlUbEfZ+6ZHQ6WMUrKqII/YOj4GkE6hMaGY4V5QpM/ezqoNzhRhz/EhI09bxd7GCr31g6Kg9HrciaiLFA7vODt9dIbhwMQzkakrcR71YNof+TjCxWGCPdPeKq4x7wY+xJh+9TMUkjHyVi8cQlcCkmDXwV2Oy+xMbVk3znqqRZKGO6HnF5SClNkxm9pEcAfZzaHqhvJM7uXYILiWl5dJPqSUqFFbxtFbyn3Uu5TanY3TuBqg29UZ6H4gmPFx2DEwTl2Zs8Td7COfg6PX7LsQpj7QNFULRRpNOdVv/KD2qUbKR8i4sgN2c2yhb0UmIPltYsyTOw6sNtThOlVERiJhQviF0B6jSbVuqB8Su3MEpUZzV1Z0D+0uxPnYXLGIPSGX2Z8WVlGEuF0uyqPXTWbrVhawgLId1O60nSKau5tKhKKOJtzDwRoNV8ENpbPIo2HcFX5R63oY7QaAMVJW2uDLW2JeJlXIR4FDWRrK6V2JRGZxORD0PkuO0nSfuxu8M6hhV6MgDvQhvvbkfeswvJopUXRjHD5KMTVgRo+nVIbBTAzJpgZPmHKXCH4s66h1yxwH1scDdAjW9RDs9SLklF1+nAf6PoeTCqHrTaS4C2YdQMAHywGWD5WGlb5nMrSGwrtKdryILcnaf0QkZh93B1ljbn7HK57D2LYilbafq02CCleqZA2PPQ8qjSUUDUXXSTpxZVF1rnpldK+3yW4835d5L1FnWDFr+7bUpUzQoGCd+cqOXT2eqnTXDfnoLCc1wuvW3FVHaKfaukovdLY/2OWVR6OgA7TJtQuGiytSj0zjW+SUu96Y0x0I96KfkGoJe+9yPPuP1MVOzaOCmXs3clOh0TVy8GgiIuYGmYO1VxAQG1XMCPIY2Pe1QR+XWjlp1INII3dRBzJjH7syVIWempDxYcA6czxJ0aAJmnU3aOe68yloC23NoV06K6CZE5aToKtLIEkldWumujk437UYr3v3joJMErg53FtcFuNQufpRNKDmtaGDam2uEbVimOAG9+rmhXkhcegYqHtsH5CXQuWi/gHaNJpmD+GNdq/2NERIdttG7uUe3toCpDGku7gSkWq4hOtZn4eaQuLnZhxG7UgL/pbNgoGXTWfpwytWCO4AO77b1mf6MKIX9RHtbzcI7iHECmtYxfbrabtwnUivHCbvsIbF+gffspXdEfAQRyFsDEuMaBoVVgzJrSOoCdGBwGisJM8R65eEFfIaIsB4EmTTZAtwOBASMZ0wa4ukZLQvxzoq6qO6Hvb2uLVmbD5dCvdQEYTgn4QxxS35KtPIuN4ffd84U8QXo7WVHuhkWalnrzQhGbBCs9G6sNsxuUnlUlB2OUm3GpoeEmGY3nXZXvtTAvKQIPKnPqSbfXgS1pvgcrWLHXlnx/oJFh2JYYB6pJwp0XHta+1kcK3id8VFvYc/5Cg7NS0yHHrVvDIZQvPoLbSgc3CngMIdteKMjzag2GEy0seqwfCIIFpOzHFcAwv0CIfK42pCVKDikqxNECfhx/nkyJ3UYNvB3dKWZputGFE6pTBrreBTgqYHxr7sLXfqlNPguzAHeoVoMiEyspXMj70ttcjwOXXs3CG2Ihy1tvYwzvjt5OEJPcbHfURBteHi/YnhBBkc3e6DE0iJfDcN6Iytpstye8bcR8Zx65JjTpIByiKR3GrUCZx7GwHdYfddlmyDmtTORd9WYURbIVHcavJgMTHrjfhADgJs3A8lDEM5vmd2pTwy6NJSteFAZEjWxh0yjBR4nMdT5HLs76hBHAXIOev38V7XRjscDSs4LuHeQKZgmpdEQNkgiO91R6fg2KJJpT5bVPogMQbXtg44BNSEJCs3vcNWMZ9DmGPElpk40Cuw7MvHl+ftyPsdx3/yav37hdDzxfb/s/frb6/Cv11Uvt5uRF74+ZXX5/+WNL99fOmCDMjydnHQl2Py7WX7X64NfnlS++VP1H75y7VBv/ZDVH19vURdhm9XP4OXPP+M58XH/Oea523a8/uf7h7+/YbteR3xpxvr/ins+z0ZkBH/hHxCX/743w77YXUcJQAA -->
