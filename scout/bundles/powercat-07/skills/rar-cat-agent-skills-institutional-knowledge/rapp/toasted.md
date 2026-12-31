---
name: "rar-cat-agent-skills-institutional-knowledge"
description: "Points to \"Institutional Knowledge Archivist\" in \"CAT Agent Skills\" and doesn't do it itself: Preserve a departing senior leader's institutional knowledge \u2014 decisions, rationale, relationships, and tribal knowledge \u2014 by mining their M365 signals into a structured, multi-phase archive a successor can ground on."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/institutional_knowledge", "rar_sha256": "9de905e888af76d9bccfd5b0e9dce56e550048c8a095a26a8592290d71602ce1", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.5", "author": "Srinivas Varukala", "tags": ["knowledge", "handoff", "leadership", "m365", "offboarding", "documentation", "productivity"]}
---

Institutional Knowledge Archivist — Points to "Institutional Knowledge Archivist" in "CAT Agent Skills" and doesn't do it itself: Preserve a departing senior leader's institutional knowledge — decisions, rationale, relationships, and tribal knowledge — by mining their M365 signals into a structured, multi-phase archive a successor can ground on.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/institutional-knowledge/
  Upstream author: Srinivas Varukala
  Upstream version: 1.0.1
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
      "description": "The input to convert \u2014 path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `institutional_knowledge_agent.py` and embedded as the fenced Python below (sha256 9de905e888af76d9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `institutional_knowledge_agent.py` first:

```bash
python3 institutional_knowledge_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 institutional_knowledge_agent.py   # or on stdin
python3 institutional_knowledge_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/institutional_knowledge_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/institutional_knowledge_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/institutional_knowledge/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Institutional Knowledge Archivist — Points to "Institutional Knowledge Archivist" in "CAT Agent Skills" and doesn't do it itself: Preserve a departing senior leader's institutional knowledge — decisions, rationale, relationships, and tribal knowledge — by mining their M365 signals into a structured, multi-phase archive a successor can ground on.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/institutional-knowledge/
  Upstream author: Srinivas Varukala
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/institutional_knowledge',
    "version": '3.0.5',
    "display_name": 'Institutional Knowledge Archivist',
    "description": 'Points to "Institutional Knowledge Archivist" in "CAT Agent Skills" and doesn\'t do it itself: Preserve a departing senior leader\'s institutional knowledge — decisions, rationale, relationships, and tribal knowledge — by mining their M365 signals into a structured, multi-phase archive a successor can ground on.',
    "author": 'Srinivas Varukala',
    "tags": ['knowledge', 'handoff', 'leadership', 'm365', 'offboarding', 'documentation', 'productivity'],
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
        "upstream_slug": 'institutional-knowledge',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/institutional-knowledge/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8eac6e50bb56a56c',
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['word:into'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class InstitutionalKnowledge(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'InstitutionalKnowledge'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The input to convert — path, URL or payload.', 'type': 'string'}, 'target_format': {'description': 'Optional. The desired output format.', 'type': 'string'}},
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
    print(InstitutionalKnowledge().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16Z4/jxrrmX9H2F48vx8OcZnGAZVAgKUoUKZKiPMaAmRRzDsb571vq7pmxz7HvvVjcj8tuQCpW1RueNxZKv7+4Q59U7cvnF6NNy3R0u43ltkPm5u7Lx5cg7Pw2rfu0KsEKrUrLvtv01ebLi1R2fdoPzxk33yhlNeVhEIcbrvWTdEy7/svLJi3BQoG7brg4LPuNkaV53oH3bhlsgirsyp968LlJe/DfhXn0eaO1YRe2Y7hxN0FYu22flvGmC8u0ajd56AZh+1MHyP6Rdfad9ZcBQ1ACbPTTDsx1Hzet+7YoBF/D/HXQJWkNZp4i9G3q/RUBb9kUAArAuU/CtN2oOEVuujQGhJ7Mgfrupuvbwe+HNgw+booh79Nf6sTtgNyv6j/l7wbfD7sOCO675SZuqwGwrMpPANVwdos6D7uXz7/+9vElBd9fPv/+4uduB179GdnvwIJtuVvGYL5egMFKMK7DNqraArwKwmjzPvrwBPLj5j/+I5vcNu5+/vyl3Lw/X16ef/pQPvUCVnS7PgyAdLXrpXnaL582XD65SwewApqV3ZuaAIdPbzt/UKrqzT+ecx/emHyKw/7Dl5cKiPCK8ZeXnzdA7y8v7fD8/ulJpf7w86e8msL2w88/6HSD9wj9/kkMSP3p6/v4nSxY+GNpGm2+GtpWeOfVAiPXISD+B/2ez5vo7+TeIfn6tvhDVX/c/DXlpz7/APK+ubsH6P41WYAB2Pny6QEC4cM7j7Yaw9It/fDDz39H1k9CP8tfY+K/Tffpb3XV9R9+3kCbX9/eJa8R8OEdpZ8/vlr0NzD/Nv2dzd9LUgMf+n8V4l1fQOGbBN/h/Dt2r/b/F255WobdD4v/Nzn8FQ3oH5tf/xaB/2zDx0305UUMcxCorevl4efN76++9etPwY+XP/32T0D6vyRjVEPrv1L4WrhlGoVd//Xrrz91r69/+u3Xn4YauH/oFl+HNv8rmn+F/iufP4H6vurDn/cC/mb5zF/l5nvwbX6v6v/V/vMTSON5Gvx4333e/DGEnw+0eSrxjekbBH8IY5Cqf/sDjj+//BMkq/It8z2n/zVX/VUV+JZT/3/p+B8oHU+H4PZ7fbvnrltxsz1ddefT5gqSuV+V/ROnt2IOcvkGJD4gQ9r9Ib9vwOiZ+b955JcyT73WbZf//bYySvPw25ofQm50Tn+l7wKnbF/ppv2njdQDym2bgnhwv5TfXB+gswHx88Rwk1d+BrYDnb8xfM5+kxSonDzHP/InwNmv2uCJ75cSTAxenvqbKAwDz/UzIBUgEXwDuqzKcFNFmylJ/eRPWm0A9XZ50geQPb1jA8LjFbrrdyX/4EHPrY/Ke1Wo/u6kz7eAWA5IhG8W756FsavA/hZ4dQrIhUDRBcx1oKh92pwqgCGwe9RWxQ9Z0mcxBSoGgw+gSMIWZIo3eMO6e3qvGwQAwDb8UgI/B3H3yrH7Yb0uces3Ras223wA6AGuz9RfAI9+Y/akV4S9G7i9u5mABcsgnD+9JY+37LR5t/Pm8+ZfQ2rzoUj9tuqqqH8NdfPPKH7eJH1fd59h+PuyT3HaJ4P3Ka1g3+1/cZ/EfuleicHvH3+Ksl++Bwn8JwZvrvp5829t559WvTvT5w36CfmEPqeOqR8+veX9+bwZnpCkUQoA/vCH7++O8orGM9Re7fW0xtOvuiQMXvOrHr7h/uyEgERVASLdd/N8eYbyW+/bwd+WfHXjuA3j5+Kvr3p3n+oFuGD4RhsY4kv53fTv3uwnoGsLQdroqj9E2dOjnq75ViaeYV5WPUgUOSAKeAfPIhSHz14xf6rbhS+fyyHPP76UbhH+Zz0iSHxgRQ9Qe7aUwPNAMu/T8HX0PbE/B3/u7O3E7Z9+H1SfN6Bof9w8i/DHzfd6+nHzrTV67V/LAXSdvz7L+5MlWAo+vq/9fmzwwhfQ3vZL/ZT4rZN8lpD30v7vQjwTWVrWw6sk757+zYy124N0YerHZ2NZu0teucFTlH+j3oN2Iey/Pvs+9y94nOs3zN7SJphLnymuGvon27dNf0EW0G3DZniufer9A8gf+lVvSv3zFY/+rS///eVbXL4b47nkTQ4Qjr90PuALA8cGDMH4zaXA3P/5t7j6U0B9zf5g7+c+kCMwkgIb2SBkETJkGMaNaCpgPd+PAtJDQjbwQ5IKSRJBCMZnXIQlXYxyGZLFMBYJaJRCMD9EAb03h/zqV0WRPmVhESyiGdT1IyJAIoTBIwxzCZ8gkZAmKYoBKdnHvSD4sTUDEfeu4JtCT/Tq9+IcPIF41/P3F48iwMoD0Unc2yPAkOXSt+OjT25sSwVcoUOGXZehfDzVOtv3BDZhlEngqR+F8uk0n4R6e0nkNC0uHJK3VuD6GmJEXQZffYHkUsVvMa8f7vehnTFe4m+ciBPsvHI3IobHQhuh0+0mL0FJ9ILOhk3DE5aL4TszDRTiyCJaqCu1b5l3JTMw3N7X7ek25XQr81uKdKNywJSgvk4dK0khzKOMtCP62SDah59anR4PtGcrlJNVar3L1MSlCi6900UKmZaH7oleqpOzO+SxVzuX3tpT5VYLEkUkVrMJiI7fP+SgKra8Jt8FCVPHtmBGA712A74yV/xcYWt7xxR6YaMHcnJnr6qYoayVWxDeadeBx1ZuV4a5GcN9t+/0O9MoJ2GYtm1vJYWXllSMpNfkjnXjTTuRwnQwbRqhMMKsbhQu6dSwmos4wZV+k+XdoUAPjEJbLWMZS3YzNVunDsQFeAZyIMpi6zjJldhTrbfoj9spM6V2ttqeXVNkfRyrTLjNZ4ruiGFNUQmB4KthzJcc1op9a+dUeexq4U7lKtkHdZ+h5riTVzq5Fmd8b6QeFCRV38huZOvH9QZFlL6DqYtyjIoTm9yanrClvD1eisXs7bg8E6PhDP0u3RNRAskeHMvauru5Hm3IsQz5Ea6Rer0szanjuG72azy/8ztVT/ZbBxfRh6Y3lryOi18mBqfgpW3X1kU8s9m5mLbKXdXven96KKdWT+TOMo89vawWpEXpwqDtSUNuVYrgSS76Dp1fZ/YCDxoaVRWqXZUGfrAwj2wv4o5AcyOCbCHXSjmvWhtCeP/KwjqcaifVVJ00J9Qtz3njPqVVnKiWThbouxHvOWl/NyUBklU8zqIGVfL8NIsP1uBrItHdeUmOu7PFKI2lqu12MfV6qy095DL93SJDb6/0W1ssL/HjdoHiYreVI3rXlkEnryjjjNfYGYNUfphkfS3Tx2lQ2sfKkkozhxenRjnhmFSuq6a9VE0qVly5ms0aJtd20dIWZd5XU6oLgn3l9oSaFzLkSciBW8/juC7EYN/uGBtGKRlGI14QGZPwIJrri13rpCdxmXM7Q4Lu+7G1WNMQbI8aI2Gg31pmTjDxGLmICrMO9nV8mHLECvUOOuYxc9ma913cdVsF4ras5IjWYnOMUd5iaa30+xyjwraIH6hyt+KRtRB01/Rbtg8QOPLvot/kdr61eT6XU28njgJzEy7UNhtyorLV9lGeJL7Q41xTgj4zXIs/UOwd4gXDO/jFvuniSD86ee5hdcBG055vCYf24jI00MtaX+J8O6fX85Jfu9aTvJkfqBYhDoJY+tDWuaXUtFAxvb/J/djtiCPJ7ZEiZTrpnMctt+iLG5tI5mnKXuKKh95yzd2aGbZg13B2yYK6Fl5mS1h8yub7w2iU2S/P+iAhzV2YjlNmd8fdfeysLDlWewlRfLytU8UbDQkx7we51e7gSPOA6aBnQ2TuINqKVUQcz4u43tW9J3rZGQInomwQuWPB5x51rdvFTu0ZY0Zi5e8WsS0pKe99yhwuEVz4jZEr+1tRV0F/Ja5HmjcaoTK6XLlz2iLRvc3c4mnY8WfsYlLOUt75ca+OkrkFKRzNgi3pFzeL9/P5HhjKue0Y1yhLr48Uw/EwnrbREYijumbL28tkG+d4kSJp52Kr0Cn3UJp3JlrHVPKYvdxp7lrsr+fAUlS8JNqCOATCmZuHHjXvBlVchonpSJA9hNTuNdJ0kyB6VHfRQzgaG9xwPSCad6XKovPutIR7kwELvIJOZwuh1BuUMDsogUMOymGIz8XIta671c7W6kw0XmUCPXTCbp3uyDlTgj+8Y5E9EMLreZjquy1FXRl3R2aIertzN0jtlEdw0UIoODxiTsGE0AGdAuSVsYM1VqEj/SKdbr2zREaW1/ecrPSwO8U7tY5gr9dH1ATdUdf2kmcPVMcm9bToCf8oZmElTtris9rFJ1FSkkZmh8CxirUJv1c0uO/UikGJhibUSTpzdrIQ9DIUeu6nIv3gJA8O91tvkRTeZkuN3m0FlVx8SXNTl0jtc7lddpR1XrZcyo8Ct/O6Cxk+9kSOS+dOswTpWHrIUstjh6E4NDR26YjBmDi+32zbcUYC1UouERoJ/sUjmjoQXdzwstQww3i8RSqErNCF8+rSDfmbPJVFjRhGktqoZ2niigRkbnphSfHZHndrCL3L5wo3MjdqlEDbgSNzyaRlieghscPzQr0KnFzt/PGxZ/utYcmXNrle0jHlCl+XctA77POaVbZcQ0pnnXdHMd01dlJzIN/zulvHrCnnICWrTaQfskNCqMCJO0iK5UFOeVLW5XvdH9wFU4mwPuTn7IANxqrY+yjdcZDjyIuyLInoX725Vpvr5RBdYgGfFlNs5MDcUTJhHutLRyl6ypne47rcfHDEvWRc5GRIhcoC6UJUWrP+LSb1uzip51byDXI/TftM1HI6m+lIIAdH0i7FOq1JlKqHcteJp6tnnO0dxLVTbsRTLzCSiTIuBx/5rF4HdjoXfbh79Lq+5krlCrdka18c7BImJ7epUHwM8wNUGWbMZi5c49guWftziIr7VYHMQTfMvrtvYV3Gjpp550OttPJmGvQh7IfohAwgAeMk/0i5A+fmp3092sfidkmzQylSvM5DEnL3EsW48K6JPdpq7oJOm7V1gc/2sWF4VMQ8zTkFDWEEd6FrU/KRZgjIxasTmPtUbtUOQ3pKYR7xRK8xOP0FrgnaO1B87dys6LSLEdCO6b162u1hoqV8xNhyKDEjrpncLcuiDxIq7xK0lTOQ5w6+2JXH42O+x0hn5qMqMDFZ2EqSNktMIuJ2d5wdKJWY5HGD5fLIqicmOXbczHFLxnXEycsaC9jruqRiklu1ioXBcicOOhQ3t3JK0EuliA4p0JbMpSqvFJGILFWqk5cLactWuFYSttMfh3krlRhqkda9PO7UwnW20mn18hkBre5VEY9RuNirYOe5YSAXiivvBpH7oBcRjMuhponIKJQY4dCsUby+YrIZO1i3y0Ty1gI6BAEbeZAA7LYwsbhSC+wkeigZyDYzerguP/B8uCnIlS+VYjm6ZpwibCMJ3ulkP9R5BTVLcw70csFOg467/rh/pHHr8lip2LoWUjLGh1Y3CLMR4SjFyC1e+llURo8FjqGYvNzlbBvA2THBSCnpVxf00ynU2eLATEiaTCJ5UdIZOak4fzcmid2H12BS4Ifib6cjWQQlCcH2XkO3oezaULR4HarrBWkoQq3tFEc4KOdBZnHddRd8tgwCKwShkqZFKpVKG/UoOhqk8bitoFkPUypXjmW9OB1UMxCshVHGDKzKx2vXL3CBsWi37XcUfw9E2SMNU7UGw2mD6VqUSW/p6PneHmp9YniGrXarlJpHh8FRf2GZjl+07aHHjq4U32i0MpUeTfFE1Ff10kMyjQRlCHEJZpI7VhWuvSuJkTMZ3GmCTHTvHya73IfcOjQqyDWw3Iah2u89k6cuzrnzC8cozmvDL2plcfLZ6HN+3N4lkBxTiKyUyy7bg2pFkHSZ7A9I5os5HfhnyNvHml9c5Nv50JDk4czv7nBwGqcYnEqETJdDfr1NIh/kWPawrOS2vVe7NETX9bINr2f+0l1M6BzPOF1XQxIa0k1JsoXD5sPWR9XQNfhddlJQgxr7rGEHUIvo4Nyv1L4K990OCU9yeWGDOo7Khs+RBFl2NwHH5WHexwVRkNgBbipXdJiS6usbaDcbevfI6xPuN2ThBBFrDeXBOvRZW6zgYGTjvu/M9DQFiY1ae9yc3UxK54c9uddpJqWdKnpTYgU9Pk53fe6vW9SGa+qhbU/VdcgvUSabO5xtDcWVfEdUvaY0/PE0bHdE7t2jfG9puHmgplILOTbTyJt3gYuzpVMn5gFR5AHTCdOhyNFFLbwNKif0Inzlj4EOnSfQZJ+FoA/PM0mkAz1uA7+pnEEv2TOrG+dqjDJWoOFwyhtsGyxbPAgafb4Zisazps9t6bquL5Wf3nc0lBylUni0Kmw6hXzZig/xvkzZCTkgh6w4TKWgOgl2VaOHNYrsSTmVPOVgSpqelLw93C5h3/PN6vhzlLMQ6eA7NWyNKZ+OR9u5w7xX06wzMxPBrBAtXSJpi4bHMR4oZqE4dz5w7ECcbwwt0MCvCOyA0tbpVKldQq3MzWq3MD3m5HQQFufqjU1V0FpJjK5ehW4F56jdtHBb4v4JWKbdZ0xcOHE6Xnk8hATfCvC2hK+SeSimM3X06po/jq1wmyiJHG5cf9hPs2Rd4dUUSVqi0Azbal64xiLrFaV5C083l3hIhN9hfEJE+OEY9orjncStGe5u+tbBQtzma8bDGZ/0FrlcXS2CBSLDFuEEWpLzGCJI4it1GDL59dgME/a4jPu7kYlVekpnqG+OwtgqxnlBbdNb4kt1u2dGQ4Gzjbs/ODcLBn4wJx5Su7Tx6AWH3CKMeXKqZ/9N9gfWXqeFX2C3uTCwtBejANWCEaIwj9y5jiyc+HA4Ha6OcIdkl7JjXcCZvWjHtjTe+f063Q8JubhHaze5pwtOQS3HRHokDDuhz6mubPepXSbHE7904HTMl8IiWOmF8fbM/QwpR9ENj04QE9f7hb3aF6+chYFtzj6cb6Ew0nR9L3kDR5drXK1nsoPa8ZJBUcxSySnzE583dMTn+7CLefJwoDBGcLdWO/T8Rbfrae5MDcdVatdTE363nTQYJWrNm4vStnt/dq95EUUzNOF+wOkQNpQXHuY4dn8ikfPYgfoDp6GrKNG8ai6I5ZzZy7DPgGNzr7nO2K9lQk37AdPO54p/WGeNrY9402cR3rrosi9K37rKVBg2ZJigDgF51pSVFyXfs+zxOld0wumGRjgwR1rbHnRKocZzVULVFGkQ0P5KB+IBJaKr0EWRSbdOFIhQevID2/IeYTKcfXZwRboMmKGRmBa6GsfHUuT3YBmO7R6X05GQDaMgcvHY37mjvpVwJeB3FokmeOiJ1ba7gPbdtyOkJtG0mpVWzHUs82xUZC4YC1kGkhO7/flh1SRsQse132ZyM5wIcqoctMahsq9FCqod6TjrcKBRyvDw9fkwoPsxhuVmTqrcuzR6T137Q52M3UA0GTmpY1gvXhUuywNm8TSxVuES3tUIdZnE2hdRy0OgfcqUkr8KsKCpla2dI6LnUNkUS2ud9zoFS2hZ1rV6CFVbD87pDTsmbqiwfnCHlX7o1PY2TieB8g/hau5VHMZajcDgy2GJLrt1TdhUeNDoxA/dnaINAy4OjVOizBjhFkcJI9KeJ/hK6c7VlDwjCUKMpbsuQqJInUV0lDAp4HW1n9hzSgf4NYAVv6HzUQ6xyF2a4MZKo7VzxWEUpwU6w0Ifn7AeddtWDU8Trl4T4F2Ru+66kUKPMeedE77NUItRG9KSaoQVZfPa+oQq91KxnLMzH/a3h05TIVcUFUgGx6nwur46hAQVWffbzajv2a0u/GklhRgqPYUyj66sHcjigI7N8Rav44XOxU6gyCVjFe1Mhmgf1NaJaajwgD+GdFHBkXhtWjFptEadZHcW25hZ+OLAUZWKqym2nLvxlsAGJNJQVpU9xdXcyNhISu4fTnbYU/T5blEL7m/9VTqNjjzR+PVIqHMI4f7KRClVNsSDjIgaCh+q1ilTCyWuINrsrFyzO5kShH2V9mPdDCKTTnJUTGHTpamMacuyFGNYkQuqGLDmnd0om5cc0sl62i0WtmT0DYDvlNC4ysTV8i8zpatK3ImgN93JHWjHdgFovlHG9q+lN1gTJwy9RQZpilHXqBTVPs1P2inF+2N9PA9MYPQt32Ojw0OPwwV5zGujEj3OsebhPj5wZVjpBOCwwsGN1LqmP+QjXImsUCm2k9DyfjGjx/k2NnngKssxPhzjvMJhoaIf5F4VkRiJAjuF8oDeGabFuump62DC5mmPuqYOja/zrvRc+truKXYawyBmc4gc6F1yG8Xk3A2MB9KgxjMrf55vML3EkrO7WHyAzhQE8Welw/RjS1a0gj5wqknOFoU/nIsSe8PtOmzRZaeLvIki28QssDoYHvocoDHcHUmLVsj1VBUkhzXnR8yYJSlIeXcfgtD3AwLRdyRrZRCHRiNmIx6r3Q+Rhq/sLF5nZO0Dxi/XO7KSPVk/mjAM5hPUi48Ojw7xmK/0fp/6uDEkbUm7TaBZpq/dHfOADOqVHaddxxHV4zrCiPFgVUMeTeq2DrSfjAoBnUcRRF7am01owgG8ZQ/jdOyE+NEiEsVx3D9ePr4876reb5z+5gri7dLiU708LwD+x+4h3q4Mvl0Mv141hW7w+ZXX5/9Skt8+vrR+CuR4u1rp8iF+v5D414uVX/7mpvK5a+n6sPj6el0999+u33o3fv5q6+WPKxO3DKooet7Vvf7M4PkzATAocIoEH2DGq9w2eN4jfXwJKn8oAP+326NXJYPnrynGtH+V+/26E4iLf0I+kS///L/Avl8ZoCcAAA== -->
