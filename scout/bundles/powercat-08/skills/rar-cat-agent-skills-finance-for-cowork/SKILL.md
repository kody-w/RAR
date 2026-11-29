---
name: "rar-cat-agent-skills-finance-for-cowork"
description: "Finance close, review prep, audits, and three-statement, DCF and LBO models."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/finance_for_cowork", "rar_sha256": "dea73ae33346360abd869ff6a66deaa96a62a25b4236c16f39284f75e0c75152", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.7", "author": "Microsoft", "tags": ["finance", "financial_modeling", "reporting"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/finance_for_cowork`. The original RAPP
agent is preserved byte-for-byte in `finance_for_cowork_agent.py` and in the RCI capsule.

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

Finance — Finance close, review prep, audits, and three-statement, DCF and LBO models.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#finance-for-cowork
  Upstream author: Microsoft
  Upstream version: 1.0.7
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `finance_for_cowork_agent.py` and embedded as the fenced Python below (sha256 dea73ae33346360a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `finance_for_cowork_agent.py` first:

```bash
python3 finance_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 finance_for_cowork_agent.py   # or on stdin
python3 finance_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/finance_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/finance_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/finance_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Finance — Finance close, review prep, audits, and three-statement, DCF and LBO models.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#finance-for-cowork
  Upstream author: Microsoft
  Upstream version: 1.0.7
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/finance_for_cowork',
    "version": '3.0.7',
    "display_name": 'Finance',
    "description": 'Finance close, review prep, audits, and three-statement, DCF and LBO models.',
    "author": 'Microsoft',
    "tags": ['finance', 'financial_modeling', 'reporting'],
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
        "upstream_slug": 'finance-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#finance-for-cowork',
        "upstream_version": '1.0.7',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '7fd819d3815eb15a',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.667, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:reporting'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class FinanceForCowork(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FinanceForCowork'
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
    print(FinanceForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/61aaZOjxpb9K5p6H9weuptVIPrFixiQAAmBxCKEwO1oswoQm9jB4/8+iUpVbY/93sxEjLqjCikzb971nJvK+vXFaZuoqF6+vMixVxV1ETYvH1/8oPaquGziIgcjfJw7uRcsvLSog4+LKujioF+UVVB+XDitHzc1+J37iyaqguBT3ThNkAV583GxWfOPAYk9LrLCD9L6MxAeDE5WpkH98uWnnz++xOD55cuvL17q1PX3zfiiWhd9Ud3AgtTJr2CkHIGmOXhfBlVYVBn4yA/CxfPdhzpIw4+Lf//3W+9U1/rHL1/zxfP19WX+p7U50DBYNIVTN4G/8JzSceM0bsbPCybtnbEGljVtldcLZ1E3VZxfP7+u/C6pKBf/mMc+vG7y+Ro0H76+FEAFZ/bV15cfF0UF9qva+fnzLKX88OPntOiD6sOP3+XUrZsEXjMLA1p//vZ8/xQLJn6fGoeLb7rCrZ97VYEXlwEQ/jv75ter6k9xT5d8e538oQBx+mvJsz3/APq+xtsFcv9aLPABWPnyOSni/MNzj6rogkeoPvz4z8R6UeDd0rhu/ldyf3oVHAWOD7z1dMmPHx/h+3kBPW17l/nPty1BwvxfLAHT37Z7d9Q/k/2I7H8TncZ5UL/H8i/F/dUC6B+Ln/6pbf9qwcdF+PVlE6RxB/LOTYMvi18fKfLTD/73D3/4+Tcg+n8Uoxdt5T0kfMucPA6Duvn27acf6sfHP/z80w9tCbI4cLJvbZX+lcy/8utjnz948Dnrwx/Xgv2N/JYXfb54r6HFr0X5b9VvnxdnJ43975/XXxa/r8T5BS1mI942fXXB76qxBrr+zo8/vvwG0CYH1rTeYxjgx9/+tniHvYXuFW2zAAFu4iyYlT9Fcb0A/2fUAKAXVHUMHPucB/J/jvCscREufvkPz2k+OVcAe5/qW5ymNRy+Atk3UInfvAeU/fJ5cQKiiiq+grF0oTGK8jV/LJq3AYBaB1UHoMkdm+ATWPdpfljE+eKXPwv79lj3uRx/eUBs/Apu2no3A1vdpsHn2QQzCvKnwp6TL4Ih8FogMi08sH8YAxSe8bwu0g4A42zuQ/mFHwPoaIpqfMgGLvkyC/vll19cp46+5q9IjC9eSaKGwYR3dRafPgFDwjS+Rs3XPPCiYvHDr7/9sPjPxb9a9RA+76EAFng6HGgo6sfDAhRQO/MJiAWIHkCHh8N//e3pTiAmD6oFCE8cxsHrYpCAt8B/862+ZT5hS3LhBsB9wJ9ZWVQNgPdF3Hxe7MLFu75g03loJoCoqJuFH5RB7ge5NwKpDjDn3ZN50SxqkGV1OH5ctHXw2PUXt3IeKmagkp3ml4W8VgDdFCn4Mav5mAQWF3kM3P8e+dfPgZDqh3rBvon4vDjMKbconcopo8p57hE6r3EBNPO2HAh3FnnQf81nLn1Q7yP/X90DJgHPeM+QfppjvvCKDBS7X7/t/ZjjzKR4epBj9TWvn7ntVHMoPID1YNNrG/tzGv79mVJ1VLSp//Af0HSW9IyC/4zKIwff2oevLYagxOL/s5uYxTOCoHECc+I2C+5w0qxXs70ib2b3vLY3gOQXIPavKf6d+N+K+w3jvuZpDGJYjX9/nflw1nPOK260FbBNY7SHfBApYPYs95FIc2JU1ZyCztf8DUyBLYsHcgBfgqoDWTknw9uG8+ibphEorfn9d2J9OL7yZ6NBsizK1k1BIMMg8F3Huz0cBIrh6VaQVcFcGH0Ue9EfrFoA6SB4QP4CKAH8uwCA+3DdoQBmgjoIqyL7Pj2eGyGghd96QNsoqILPCxPk8xzTGhQR6GbmOcALPzxELbIA+Bio+O7hOnLKV2UAUL0p6AA7nHScgt8H4Dn2PQEfqszaA6GO7zTAlf0MgX4wvAb2Xc1nqICu2Vwyj0V/jPbT1MXvQf/vX/OHiu+oCyoxnfnyd75ZgArI6keuzUBSAzDIgmf+gER4UOPnV3Z7pc93Xb4s1sxpwbyizoMGFh+yN4J5cJHxx6B8WURNU9ZfYPh92udr3ESt+zku4D9xyt+ePPAgh1ce+IPQV/u/fCe1P4w+8/DLAv2MfKbmISn2gjnRnq8vizZ/r+APv3t+hukRhsD/CNBmhiaQJXNK1lHgP8heC77HEWhSZACGZveOgNDeUf9tCoD+axVc58mvLFDP5NEDvnrIBp7+mr/H+lkIAFXz60xZdfG7An3QH4jca2De0RkM5Q3Y2587omswnzzS2dw6ePmSt2n68SV3suCvTxwz6IIEBP6ajyagFkBP0cTB492clN9e93q8/cNR6fh4cNK5YkDhPBIGAJz/8DKAXQAOc4bPyjRjOe/+etKYe5P3xuXPYh/lB3DDL77MVfhxMTeZHxfv/eLHxVsH/zhg5S04HP0096qzLWAq+PU+9/145wYvP/+FGs/W9c9KzNV3bwGmzVg2k05eg2MNCEbzGvGZNt/G/8JAILoK7i2gIX9W7ru135UoXnf+7aF083rG+/XlDQmeoXh2XWA6KLlP9UxEMEhosCF4/5pKYOx/0489lwC0At3B4zTpULgT4DhOkDiJOK6/IukwJB2SBEMODR4wMNUlMJz0UDLEaWxFhNQyQDxqiS4xIO81L77NBBvPalCOTwUo4Tqh5wQOTtC46y9Rx6Vpl6JoikC8wMV9d/V96Q0U2dO2V1tmx723hrMPnib++uKSBJi5Jeod8/paw9DZoS6SO4oXOiHDIrpA6olL1Pyec+apCgQLgcV7NQ58Jd6QLK7Fa4aw6sBcefkwrh3D1c/R6npa3nIMP9QHjmFZ3abs89pEpfLMMz6GuzSkeCu4WUbKkFAwvDnBMXw81SdWG4I9tidTYUgK1Bqsmw6t8Wa9zVIk22V1qovUqdrcl4eT5VCJyPLDeIMVvzZIHU8dglFp6CjTnONVtdfspcs+3Ti25JFIHMT7/Wmt2wmnecnuLPvUKZD3nZAYaoFMXHNxRtSod8Y+8aZ4W5vxHkISXl5huyRat7DAscreXveYnA+wfEEuJXTZ8tCeOu6wsbIzkRqpIFEl3UoRAzJ7cultq4nVpyUChcqybVNj3DfWdbQN3eH9DeeKZpaGUWgeS+7EuxkR4cphYPvcMKnx5BBx0aCtOsXuvkzzG73bLW83/Qb75WpdD2eYN8oCtbeIGR/o22CdsOPKGtW4lZHTGr+dgjtpEcY5zk2ngrdXVwh6i6nj01KrgaNXZOYrITKmsskpCGzdMYeM06MdZfdh7NR4khy7S6keGjdhbNwyOPMcaV2n5c3ZdjLOw6VwCoiVcYduW2ptn7d9rVWZER3qwurWYRc34rVHTMayV1si7SAGFi536hSezSNLbiIqhHn2xOdGpa7YIBLy4JwTMsRt1WATduamcmwjPxJlM+xWign5tlNqyp7CdNJh1PY28JmAYHKByQJ3H85GW+F1XpJMN/jqGB4E2dwViNQba08NcZsZbTiVzNw4BpoTnuDVKpxCn6YcCMngTsA7ort7y+jGZlmHGhiAnv22IbirramXqGRudckMqmVFp1ZY15eEJmMMDpTwHFBbcVeaVq8cjl1HkbCMX8QBDjrW7sKui2BmxUbY3SrVS6aylHqqQ36TZ7lrOYJchtJxz+fQrosreTgU9sULuAw8rSkeQ2+lzlnGzubvKk+uGcRM+kHPaiOGaqOUb4f7Vj3A5S7YJXzIsO2wwdcbwrqpYV0wV27FqpLhd/sJvzBsQh7p0E5cKUP0SvY51aW79eqytoc9b+81o7Yv1aFhpPI2lZqqnGuWag897t+Vq6DTOzplwiwGSFAbYtc0UYelZ2yf1isUkrfWnoeu9f6mFO3ZcuiAo8bYuWUaL6Wm5gqF0mzQq6oyayxxJ6cWrMYjaxEpxPONZgOxauH73tVI9azrWU4c3B15O+xVMT7YukBLEJuVCe1ozaU6Hmh2UOmE92iA/FptRMJ0k86J3ymsdQDB672lwlUZd4E9gbMuurA6sql3KhttW7n7g9fKm4ERWbU3o/VF2WzNUrCD7WVU7bFfMo3ATltv2G+PJ8m6a1ECu359CCi91CaDWfZsmSdxkRnrU2yZTnkbKdrOibKUzuERdG2FNUKTRiRJ2BEpq52kFJZRIRPYY2fl0RVTIrnLtsl+LPt1vSrFOMEmvuR3qxV1xruLap3rHcKL1uHom0eSW19Mr1hGhoqy66rSyaIWsCy63vWmRetSjC53GquIBuu3PlmqDCNm9W0XZkInmL56NrcOQB1QawwSCeolhVndUhE8E7XSp+PdmdybBI1RYtMn3jpi6gOaN6bdJxOESUtlabgRFTDDbUMDl46241e5fUzugaa7iihQmn45MWeKNtN00zo5nOKsJZlCciVPl9VZoPetfu6tTuqdSterWKmN3pSY0FI5KFIdS4IypV3WO4yMq9NxEOvcHgwrXxWiecGL4noGFJVUqAJRh2VFG7JdEFZ33pabcUVXFsGUGhMdd2uPpqnVDUYGtj1KKlvgXZQQmj0ZBNtKyia5XQxrIPYhKavc9kry01aTRGcvRBuyN7bbWtqt/Ybh48kFpEYnGFnL4u1q12IVi/ZgZUY7TrG43tSxyPRE0iNNcisKFwGFfl8fw80EF1yN4hU0EYM3dFqJ9BjaHyVmX4yURzM9nzm6lvcqcjoJ50mzsr1D75CY29EqBctBDQXOqdZKi3Yw1d4gxQ7tB9cm6FhRZRM9tXK4rk8Irm2PS3aHKoczvW9yeEhp+N7kHbqRbApwcsv6vOUb6XJzBVkXZhK5j0n3ql+3jbo1kb1uRwAHG3kDGXoLFXC6oQzuAro3nev09fIuEUIlagmX0O69IkWvE+RgVxx0N6CTcAMYdtsby+1OvuKXU7TEtyQ0KhzB3CKP363VkzFN1zrpzzzGCWWCYqG8HQS6rqxr5+H789Fo0B2l5EejztZZjaWoXKBp7irnzUYkMVvPLJeLzPYiSiYtbNtaLtTKX1K5Fd5lbeJsTzTjq8rEeMTosQNcbgZMOZHCPoa5A8ZUsboPA7s9O6EmOEuNSzPt0JWr/g4j/t0+W8UB2xkaKWixUbXMTjzcCXEUrnDaUdptxwqF6KrV6nhBDVW+A+xd0rd+fxLLO++2kAcR6mWpyhSEgIbKOLlZ31OXqvN00VM4V9WGq8Q4MGhb21awLqRw5awcE+tihIKiqzlqV/hSX9/9UebYVm2kKxHAyh2pwg0c3qRWOuihuE/3+6Q5uHd5wrmEZVeTco2QfL1SeaS05doHQa4DNTGzrIx07qweqZpNJCdiNqQqICxo0xhMDXfEYFz5GNoYm3UUj6ItbZE1Udipv7NiFTGmdC+J9UkWMm4XHdc8o96ugs1ja+Pk7e8hm3FBrCM72fe1gGNZGbqM41IT+/AIxRYSVWdhv4Psgynyq22fE66HG6yZXlb9irNQUbizN4RGWxldqqBNp5mLofri8SpyR8oylk5b8ZuaxPJ+RFfQgBzvbcg4lGXLIIsqxc11OZXOjur4ODLKu+q6xzxU27J2slyehypALGpPmf1lt42KsjnH1rmHdr46eMWpbftlm9j1CY0ncxiR7ZKMa+3gYAHDDtbmXF6LiZeGNN+XS8vNcIYoItbB+IYX8EQRb+oN5eq73bpWecw9jieNVYVR+2UY9lsOrY5aY9mVB1d5n60v0J1eba/J/baPr6m1zMXtajrHE7WRIeZeYRDG0KvRSRi7I3Wdwbs8j2/mFHaXtbVnB8TKUJUZjkl4pfu7zQC6G3omoBKPr455TirWfofF4cAiVZNYSK3JRdgNV8Zjgo43WdHA68TenjblbuVbo9IhGxol2V3jDgZfrJKCPZluuiayprAMfBkI1xgztOBiGMPVTXC7wVa1a4gFwHFmucVl5gQ6620Vbj3b3kCylbFcs0pNfKzv19hhDrwV6Yfa2RjFXRsmrWdZdSdHdwPL1+1md7jDHJoGDhyGh6TBJuuaYnI9hax0ixl8GV24enLicX9BElKfJvHu+jesJpIUPdY+czIHWtxM+vaMMbYOKoxap0VqmKsLHJFJ4JjkyF6TjTOwnJWgToY2FB8XuMwWZMZZ996Mpftm0AscUe5ct5yETZ0VwyEll/sEwpDJZRLg1TG6+P6GbYUM2xRUtc7Eajfuc7u0fDTie5o+uERUpNU5B40CSrMNOfS56+7z5tygqiRQfugP96t98zHsQiyp1bKmDcePLRTHL5msqpVmnYtVt10qqHVxbsXkk6BX1QiWYsLVHiNs5BYMGMInK2MpNPdsxPiNGKDnjSsua+UCGkLj5CT10hs8A19deqU3+VM/QuLZzAho47IUf7gnFMGRoOIEJZC64D41WC3sTIpyhBQcrTI3oIzjNCibCHAb3+5wQGvxUeH8BL9cAHqeEa6bOp+v3FEI853h2xXlF7LRJxWRXi9O7RN+p/rYQfPwgaoSMutKmuQ6kkPjDXKc1MudL3SxZkt1rFe9wkTajir6A4Vr/XYpD9DRbJQ4tZHlEV8P55tZGnBnktNQM/4ZnDDFohmhPDDkpZYO+iQRkX12oQrlZDfGDpQBiHRHrNnjWdZCOPVp34d84za0yXLr7f2SRlA+2INW7qDp0PGsNWuYF8NJaWvKy1DxdoJC30P5HiUhXjKVTYxuyZVf3kNyCVdbdy1ox+VIb0wGJCNLrGCZCH0TzYcplLVNcqLTu1JrkipX1tnG3MaBwhRyeI1ykz1rkAFKx8etnwcJiqdLNBHKnoVtM1RgKSdaN/IgQ/KsW1iLazs81yfvOEn0SfAiRxxM7sBMUXvhfUIgRFUql7KddGkUkx6bUC0kSJFu2b3kDJIiRBV3UuojkiYxlhvKFdSDv4chedwZJzoUlaUPEAJHTHa3pVVxTSdKvuI4ta1gV9DX1GqbcRkLIVw0jY7F8dsIv+FnPoHtm3hOnUjSmonQ4dWt3LrBtjiMCB32uGNaMd2p2CkFLeXVJz04n5w1oPOrEu9WR+68bLSWP1KtsyWCO+peJDdL/MKIonV+5A82wVD1ak8Znm9dVA/KWxER79TqDNcUb1KcTV229BVBU0WmEMKm2nRQnK2euvYFL5tbGEhmM242xvGwjI5SWbOXiq7jUN73m3GCMjMOiJpOQF/OMxDbQIkwJKZ6s0A98NzxdDrfXfxkccvsTEW8sl4j9BjUmJKwjWIdpvsYoMmEd1s/8I06OXZ8lA/0kTKrFsHMpLOZgaWCS7hux1E7QpuEXammREl5Q+GdQ8GD3CHFvu0UH+kReiJ9UR6FM9Yv47Ujb04bHrVDV8mrhiULqAAd251Ek6Rj4iykNRRNgnYCBM/5u9VWv15joagSRa6O8Ibnu2x3PdvCXeBT5Rbcedqk+Eq1ovtxzO3mTEt7hQAnK36qWYa4oRAqkY6x1+jN9rbru0oHLdWOIFZ9ZBFUOIjRXbwluU/1K9WGeSduNVveBrKurVrfcMVpA98TxxdhsQHtlQv74BCB3DFKb2U7hZuzP/CEsQ2gq9lvD4GnW8F+pyEGc3FxYxf64hn0ZY2VtH3h0+xhqfv9AcImlhawc5idy066Vkc8luoalkML0aQMR4sTZouciqbVQN8JG5Tb8XJY8s6pE+4plZ/IdNLj5nq5FMRSj6GQISf0zmbjbhBCtd1c4YYuPGRFAz4UibBisOXGwqFK6v1z7FyA44RTAet4f8HdgffCnYuBo5gQh+CQ5mTlcmIq6Aw7XE6Rd/2wusRE3TZOXyjiAY8icOoajsIpit3xeDD9KkuVYpcjk+fW1f7K5w2y3ht+uk2bbqmXSJRD9zLY4qc23gPvZSdwsir2x0zu986wKa+rO5tLDFbISB1ngyZ0lx5OQ8jHT4aeQkxx644mEi+3G/W2FUiqtU/kfpffJfmK+hxKUfiugleadxwBn9Eh6kVISY+wqI0hIDqCljzdlG67lL8bRL/aH3acco7Xq63UnDOYC6dIQANbE7bbpV6jCeIEXqcjSpn1+mXpWW540w3slhHNtBs3VYyn9Wl74RF6dweET+/itWqmy5hjb6YCWevgqtssd1nDd4iCEUHl9jhbr5Th5CbLYohMdZiOuY4foJvfGdZ0R284dSlYWEtKhyUGVPCMvHfuG3Lqkam6Q4TZwYeQWq8aGqWz1XCZmLA/szrF7ZYWpm8gd6TIsivRM9czdq8jLny9+cNqEhhSt5SWQv2gRHUPVUOz6FxJWSkbH6ZPsT00W+ioCM2UmxZOAsbcQpNCjw2+IanGd0eag1v86LLgPNJrtQ3T1G4tQCcKheVx2lCrlLPik71u8CHPWCpKal+VQi814vVuTeYGnBxqHlMZTfE12RAPmeleVwHuq+jKWfLr5Y1I8qLMyfbqGpJT7KWAILqR0yS7kkmaKKihuB6WsBpMrnVycxpGJdrdqAVcTmYo5L4SX8p8G68K+lZQWCCh1Cogqsyi2VbJaK4tsjJFWNzGY1had8F5omE/ZEQC1q9OTYTezYTv4mFo05iwJwFfyd62GfCE2O35rBIlDFsn1QSzFnvbB8r9wDDMy8eX+YrjeVHxL/4IYP7++P/ta+zXb5zfbiEfNwmB43957PXlXynx88eXyouBCq/fx9dpe31+lf3fv43/9OeLrHnB+Hp5Pt+IDs3bNU3jXOe/FXsz/+GT+Sl20m+Pe+D5emG+XHhe689qPK+6wO74fNf18tt/AWr7oGbpJgAA -->
