---
name: "rar-aibast-library-supply-chain-disruption-alert"
description: "Points to \"Supply Chain Disruption Alert Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Analyze a synthetic supply-chain snapshot for disruptions, route risk, mitigation scenarios, and alternative-supplier due diligence. Use for planning and continuity questions. The agent never changes a purchase order, activates a supplier, reroutes a shipment, or moves inventory; procurement and operations owners must approve actions through future authenticated tools."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/supply_chain_disruption_alert", "rar_sha256": "b140dda7c30a5e7a345219db638e3e14c83b78a9294e3bb5f7b9108460a12012", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.1.1", "author": "AIBAST", "tags": ["supply_chain", "disruption", "risk_management", "logistics", "retail"]}
---

Supply Chain Disruption Alert Agent — Points to "Supply Chain Disruption Alert Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a synthetic supply-chain snapshot for disruptions, route risk, mitigation scenarios, and alternative-supplier due diligence. Use for planning and continuity questions. The agent never changes a purchase order, activates a supplier, reroutes a shipment, or moves inventory; procurement and operations owners must approve actions through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/supply_chain_disruption_alert_stack/supply_chain_disruption_alert_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `supply_chain_disruption_alert_agent.py` and embedded as the fenced Python below (sha256 b140dda7c30a5e7a…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `supply_chain_disruption_alert_agent.py` first:

```bash
python3 supply_chain_disruption_alert_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 supply_chain_disruption_alert_agent.py   # or on stdin
python3 supply_chain_disruption_alert_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/supply_chain_disruption_alert_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/supply_chain_disruption_alert_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/supply_chain_disruption_alert/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Supply Chain Disruption Alert Agent — Points to "Supply Chain Disruption Alert Agent" in "AIBAST Agents Library" and doesn't do it itself: Analyze a synthetic supply-chain snapshot for disruptions, route risk, mitigation scenarios, and alternative-supplier due diligence. Use for planning and continuity questions. The agent never changes a purchase order, activates a supplier, reroutes a shipment, or moves inventory; procurement and operations owners must approve actions through future authenticated tools.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (analyze), made from the metadata we index.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/supply_chain_disruption_alert_stack/supply_chain_disruption_alert_agent.py
  Upstream author: AIBAST
  Upstream version: 1.1.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/supply_chain_disruption_alert',
    "version": '3.1.1',
    "display_name": 'Supply Chain Disruption Alert Agent',
    "description": 'Points to "Supply Chain Disruption Alert Agent" in "AIBAST Agents Library" and doesn\'t do it itself: Analyze a synthetic supply-chain snapshot for disruptions, route risk, mitigation scenarios, and alternative-supplier due diligence. Use for planning and continuity questions. The agent never changes a purchase order, activates a supplier, reroutes a shipment, or moves inventory; procurement and operations owners must approve actions through future authenticated tools.',
    "author": 'AIBAST',
    "tags": ['supply_chain', 'disruption', 'risk_management', 'logistics', 'retail'],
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
        "upstream_slug": 'supply-chain-disruption-alert',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/retail_cpg_stacks/supply_chain_disruption_alert_stack/supply_chain_disruption_alert_agent.py',
        "upstream_version": '1.1.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '2b777541db39809b',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/retail_cpg_stacks/supply_chain_disruption_alert_stack/supply_chain_disruption_alert_agent.py'},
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 1.0, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['word:analyze'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class SupplyChainDisruptionAlert(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SupplyChainDisruptionAlert'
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
    print(SupplyChainDisruptionAlert().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WY/byLLmX9HUS7sv3SbFXb44wHCRRIqLJJLi1m4Y3PedFEk1zn+/qaqy3T23zzKDeRqMbKBEZmTEF3skUr+/eNOYNv3L5xdGZBndePn4EkZD0GftmDU1eH1psnocNmOz+fKiT21brhsu9bJ6w2dDP71SbZgy6scNk0T1+OVlA9a+vHN7ezds5MzvvX4Fi14dbsImGuqfRvB3k43g/xCV8ecNU3vl+og23mZY6zGNxizYDK8CfwleBQ611w5pM27ipt+E36UPHzd9M43Rps+G4uOmysYs8V5hDUFUe33WAIqnWK8co74GS/fol1fGWQT4TBHgVWYAZxB92tyG6JV9W3p1ndXJ68agqcesnrJx3XRTNLwK/bQxUoD1qd6mju6AEwBZJ9EA8LdTDx4Ap6YPox4ID4BMb3xd+yYYgI5eYb++TLO2Apw+gh2bqrmDl1l9By+afv3PTds3wdRHT4JXOE0b9a8KDptmrqN+2FTTAJZaQHiPXqU918YU8E/STTyNYPfm6WfAIQsAkBC4symHT8DZ0eJVbRkNL59//e3jSwa+v3z+/SUovQG8enf4q79/uPvV22ArMFECaNoVBFANngEsYLoKvAqjePP+9OHp3I+b//iPYvb6ZPj585d68/758vL8p001gBoBRN7wRBZ4recDh4zrJxBXs7cOwFJAg/rVUGMPnPLpbecPTk27+dtz7cObkE9JNH748vLdTl9efn4a9stLPz2/f3pyaT/8/Kls5qj/8PMPPsPk51EwPpkB1J++vj+/swWEP0izePNVv+y5d1l9FGRtBJj/Qb/n5w36O7t3k3x9I/7QtB83f835qc/fAN63TPQB379mC2wAdr58ykGOfniX8YyB2gPB/OHnf8Q2SKOgKLNh/N/gO2RJ3TbD+OHnDbT59e1dGnkgvj+8W+nnj68e/Q2svy1/F/OPkTzT7P8UxLu+gMM3BN/N+Y/Evfr/f5FWZjVIt+8e/zcl/BUP6G+bX/+hBf7Zho+b+MsLH5WgMPWeX0afN7+/xtavP4U/Xv70298B63/JRm9A8Xnl8LXy6iwG5err119/Gl5f//Tbrz9NLQj/yKu+Tn35Vzz/yvqvcv5k1HeqD3/eC+Tf6qIGVelHkdr83rT/o//7p43pldkfi9fnzR9T+PmBNk8lvgl9M8Ef0ngAWP9gx59f/g4KVg20md4q3vd69U8b1ObLhCJbfPP/+9r/u33tGanM8ajtj4yx5zd71dCcN8WeKr/Ke516npo/rTKm2fCHxrPJhteW9C1VvtTlm5//840yzsroG81b+AEg4UZjtFf+wKfAbE++2fhpI46Ac99nT4N8qb/lJDDeBhh3eLqzbILiFfp3gc/Vb0iBwdPn84/CDiwcAA88bfalfnrFL0FIxVEU+l5QPO0D6vK3MK+bGvgr3sxpFqR/0moDuPfrk/8GgADR+rT6q+mM70r+IaKfW/PGf1Wo/Z47z7eAWQlYRG/RODw79tCA/T1wXgbYPaNoBWsD6LafNmoDbAgCMO6b6geW7NnlgYrhFABTpFEPStibeaN2eGaTF4bAgH30BcQiMO+bxOGH94bUa98Ubfpi88F7SzrQkyrQo96EPflV0eiF3uhtZuDBOoyWT29V7a1sbt79vAFZ+1d5vvlQZUHfDE08vhai259N+XmTjmM7fIbhJBvTyf8UNBX8fQfsZT4YcX55za3hl3dRsF82PlyBmIHfFuD/+dd0oOJ6Wfk1aJOvwwj8PMBvReTraxH5+qNufPWeVeuN6F/QvIr41K5/0uUtNb5Z4E9L7xH7ebP9tP2EPJfkLHgWmG81+fNGEY2nRbXozU3PnAQMm8p7ZmgJiqy/bt6OFwP8jQTgSPooeRK/QRoAJhCx0VsBAn77Un+PlPfgf69KH5+h9iMpnwH4jOS3dgcSr65BXR3AUj0C2eGzmSbRc+4tn8CH6OVzPZXlx5faq6J/Ne+2Xg+oQK0dniMyCFZQr8Ysen16xtTXN6mvj386Qp1fv3jlp431jOzXQIzuWfhqORAjzzgGAfqENa7tE8fbnPtscN+L4n9na6Xe+MzBsPm8AZPNx9fi/nHzfej4uPk2P74O+vUERvNfnzPQUxdACv58p/1+7POjl9/+Asb7/PPfQTyL6rfm8QTzlubALeOb759t4Nv6XygIWPdRN2Wgfj7B/dD2B4jmTfLfX0GPbyeM31++JfK7K54kb4BAsvwyBKADwSBEgUDw/BZUYO1ban3LqX+aHe97QWFBCRJs9rc4EoYeFWCIR0SUh+EEut2FPonRERZt8YDGfIr2dugOjzDfJ2LK320RGicRbwtKMQr4vQXIV+By0M0Byx2CxhS99YIYD5EYobEYRT08wAkkogiSpEEdDzA/DH9sLUDRelfyTamnBds+GqL+/jTh7y/vuv7+4pM4oBTwQWTePhwMbQFaOV9aG3qQcZPa0NXg0nkZyRG1WXQ7uQElpZ1/nMpAd90qsJjr4bxnPTn1C8bTxoMlZKdLxcUuRSyTzZSSIIVBZo12q3caeaaMlobLMxEdL+kBhqAxprn7mUDDWmxg3iMqO4dPqq9cSaMzGIzmz5xEFNUA7fXOwjE9UR436DA5pKEp1/bywHxCm0w6l+O93SMhzJ3OB1Su9Q5ZpStqsaTjLbW2J/Z9AWrIvt5D+9uRbODtsWtn7FAdr0aV97F0Lg+cZ1duxWIHNb6rGlufZdZsHtbxNDEGmxR7aq/OFX1vKzgfL/lsy+sFQfIQHIjxGD6gFKvY1eNxcUelNXZ4U9BQdLFrNJQ77eqe7pqkF3uvlmanIkq3RfEWmhGxwC13kkfqESUKt81qpx5hwqyPkFRqUN9dyZUSrzjXnvZkV1PEaVIhWXVYy+GtFibxPugupPAwek5F2NNDVbQxSe+uuQ+kLrr6lrtbPGmplP2+RG7hGuY4XO96E1kh7iivTGpnJUOhfpXJcjEiK3YEjtOuvm1pRK+eyoS7FPqWKtzHuDSDARuXrbkG2I088ZeJnOPpip5FNCNiPDDa+4mXc4Y6bMeWV9wTTorzfi9Pzq6t7/fsfKeZSiFqtEPpzOEPNbYl6f1WqcIoYpMDdfRMv8CKBb9PO2pH79ym7LiLf8LQ01WArKBTQymvTfxAGow9Femhk31fFFHlyNiZ2eFDBF8MOoqzbklJb2wWnW3rssdxBp4e2s6YA61zko7O4+gBExPM0NSDZZ3xeudELRsjk1OsQOPyyhUumY/BRPdIDcUurrEyUE5TC6dchGOjEuwAHWkK3er3M8MvR551S6U9chHE31YrgPcXBtUxly5o1RhubSKIh9ARXGjOG/OU0MuQ8If+eETHgFc0K70RMn9Ftwi3nEXozkz+KeVFoOpDSeXgcNtXoTOlxzrnU0s8ncXbvs+CQyVJmLy/FAMXiojR7XDHy3VBShzicV+cWSiaG6g7xQnVqTzj9YxdY0265Q+Ra5B7I12RPRP56S55rEI1YGyq6KjnCyiV+cwoUSLhh/rltKLUfD3XYUAcWtbndFUU3MQY+0vHaGTuHc54OToGd3N0ic4FL1euHCx1OOqUWGFxKMfk8uF8AzFQHE0pFyCH52Gyuz/ULaxi1JaQQ4KmIYrmYdcJj3zEW9Otrc+GwabVvDKy2bL2o0yZ+cAWpzFYUYYMnAdxT5EIZHJ50A/LPjvZtcHiUhqsonxmpZqRJabb5sXgMHtWuouWIxoFN6fl9YTKbTV299GTjWJPyxEiBNaVbZmCYCfuXBl3xiuKw43ztq189FCOPrW5mIl1ZbtSY1bj3r/kgaqQ+cyWd/3icequaHVtzM5LGPrdUQgvnLDTJYM4mVh1WhQkaeBy8FVFADXsPNuFWgZGkyC7iujOlewvWsGSo+9R1ngMDtD1AI1NJu153tWZdR0t8RgR+xPLKrM6sg9GOO79+wlqQ8tBr5Zz6eLrdlALEm2TLM6M0S60SYKVhKslzq8Za73SeM8yNnPERGQt7XkPU8JhUsb62JSm0MficsAos7SOZ4rBbvusqrbOuWOwq89x4w4kVauOFGf4ST49VDU5I6Tl2N5WO4hXO6ctva71ITqigWb0/NkmqvVy1o+h2LcUaTz4VU3wk9EYVOVUd2NHq+wU610T0zxt3NSMvRsiV3ULOutD4PJleWauo22VlOYqk9rYRnbIKMVh1B2v91Qg+xNzTLldaVHioQiPHrREha5fj5U3m5znQIPoSdm9VeDFkdmgHEjMFhsbrwiGEoYKU9LxeimYFu2VR3qtd7qLgjxF992Fz/H+eqVih3NgK5795aKjMYgzJpKDIdNoLZK6Eil6o4gRohljDF4gCL4LabfTsd1t0UfT9CFjvvTJGtkJ6ad5FmTH/RjH7THJIip96Ki/N7NKyvqjKEq8Qz9mZrbzrF0C0TIQGz/79KDG68xlzUMWWClzbmyvt7Ac6FtYPsrFo5hcLGXzjG6TwjsIN27PiTyG3TNWqGjJxUeWvENRFWfyuUvzOntAJMPkdTL164WW8+Z2Dj3rPj8stlIikRDndNimh9y9YR5j3m1FvIVGxe2Ufj56Qc4g5WwG2kkzxAW57z2Q50cOv9qKRa9z1BUJr8AxeTudyXxPxUttIDJjo2JMDcgwkBf7XN+LhrZS8mivXaaeGzluc71VLSmQSt1penGMEbK9eOWe9AbVjdBIyA+Ls49w+JYc0XM0bE+cc4NnouXw8+A2ob2cJ/KR4cnlWhKzui61iPIn8XokjOgMyZV5tNz9qgRHZRJNhdHpmxfYPrIN7/e+xHHoFPujMrexXKsdmtL76eSzFPOIpkEj7ZOfnSypE4fDRXbNgMp5iPYF2d3lCZiyot4d0BjedbtLszPrO1xjJ2rnTtqZ0jQcZQO2XU+lFQ854Z9uybDyMXIWoCTudjJ1PDjJidNw/Drk5m61mQj0A0bKJAgML9vTfuacJb/tzRyRy6QsxuZx8ruBqwxkH5jGVb6n7ckm2dlJWAkpkGp/UzixgvxksISENlRUuRH7vaa1k8BjE9UvuuXOSVZShaZdeyW48UY11Xh22l8vYiW3JtY68bhEexHjF1nwrO6yPdtiNrgEayjmkOV2dDnXbZ1JWhWc9fJwhQwuv54hvcQDz0jZrm6oA2j/LK6wq7Lg6hR7crvtG3kSR6LkmLukC/mx4yNduB09AmLbU7yetEO9tlmukc3jtt4kt9BM+l4dbsfjUG0tjsrVvXNWSTlguYb1C7zTF9gOoEpo7wnCzEUMh0XcHx6FdrvxKSVXRTY6EqEFW/xm3LyI0I9gXD+jgeSMiOeFvYuNmdyuF23lhD1r5UZ/0GX6zvoplx9v3OVgSGKvpW5P7x6CR0vDNC+lqcfZ2T6g7miXBBlSGRpdSaTE17ggKvICx+2opXUY35FjUd4OC2ValhW73DBbVs+7JJGvx+1YQ9GJ08vRHq7kouNpHggWmGGs3XqlUp5I87XPBMYV71VEr1q+2F25t+ZKcHilFvUzUZ6KEL0nuM48knJHKcOQ7liYPeq5xrr3gt57YDLIbGZnaLe5KIU9HU4M4pDbU3B0QylANVd+TN0ud/C0jzRVsFUz0SjJ0Pe8cCSJAy615vUq8IbTiNP1PMJX6qEaleNrQXJBREhTeFAszPnUWpMc7tPDbXeReMvgzFsRso4+y0sGRWCmoOwOGqYiX5Scc0pebZKGrxWUdlDplFr3/Va4CYd8p/h50GViy60OJD8SFqWuF3qL1R23zLbNZfqh3LZOs68UizixgS/RhbAmYugfaxVzOcW36seeB2UDX+lrJMm7rcHQpGdqp/3pJiPn4MyHhi+QjN3lrr4151UeaT0qF5B7vSAFc6qVHZJwN0Ofwl6LZljEM8NeDraHLfiB0PqLPorpqFaKRw94eUN9tKtRVbY1L508GfcK7Y7HKnHh6wce486eXuL91mZ8SGDNI3W9r6xyZPvHta3oEYp5XLjOu0CHJKt9XFl4mo5gwrkfqhGFoqyjWtdVJbxxdEOuz8317B5BKMJ7/poRDu+c6e25bLWLzUdjYMU2x0+HluSTR83Qna8oeHuwctWB6SPtYVu283G9Qh9iRqseMx6dQncznYPFZrcYmumc1MJm94O5FwPdCQdI6iYcWuH+2E/VrImQkian26BbO0ViyrWRUlOOWUEnQvZikLdi6yv+uXHzBmPcG15cWojrjinbM44HlTqYPGhEto+Y2TNrMOcMuTCjwT7IUnVR7HCcAv3aKqfKTA97Zi9VhNk1F+TUqZVcg1FClnV2XfzMFmPbNVIb9xSy7UuGsMvINJc4cEuXTRHfqA686QmabqY0VfWINpjHw3E5zudD+mg8/roVlj69PVaMEDXb14WJQNS22ZX0HcUliRpG2yG5ZcgF21b05WSJy9OGJhiofW+iG7NDMNSFWJYhr5V6J0dmnEL6ciRSWg4rqxmooyZ6C4c9KI+iCy1xdK0ajyGCa5SgqZoTn/almCvE0fR8nj7P2OB0yYHICTBmQElE34MdUru7pEkpYEZkqtqxl9e74V+YnSo4/q4ix0BCUQcX5DREw13jVyFvYhzcbsFBBL0RvDxCu3thhU7aREZa22M4a0SD0OoSLqus2LWmdgfzkM7E7mrjWnRCgiOSenu+5L2VlTHFRvZFdekiu45QLty5nbp4WxCu2VhHa3u8mHGzFfHzOdn5hWxpq9AhZyLO78o+aB7M4haRWPk2JszJNXw4AjXwW7ynBnxvw6RtY7Z9L8XBHxcDU2o3DtWlXEGmpbqlijOUxpkyHmpYC92KepyO9ELindz2W1zUm5C63c+hcSkf5BBH8xxv3UVpln3BbMWCJwiIwlFq6C+PavZOMTcapwk+HhO9kHdYmKN5BAezZxjJdIvbe2FkiemT05VYCeHqBuBco7kxt4ZgmAohxuJmGOspYbLKQanWoyQrfV8o/okaGM+X4Aktwamxi9U+TaKQlNQdQmZ0RcKSxhdqbdXlMnlzl019buiIG6zXyOV03ZJ7Gr1tt9GMew81aRDqgC3mdQAV0kzXhnrINnShmu5wz7JxlKHtkmd6FT1qnM3UhQjv526JKaMy6lKnapJBPKIa63HCbOp+6v2zojUyunZoHF3vi2dL+E6MiGTWZ94YmDEL7GS+iI/+JhV02Z/vMk4YHATtyEOQqb6W68HgSd4ZUu5qcjo84tBhrm2Jo3kyG4OE3UpHT3HyIawpdWutbYg4pza7bHFwcF9d9XKBzR2G4UmwJTWkrHeWXaD5OIcVJewN0dcZzN5fb/x4HLKIeAiwcWVGBacn9aRH5LDlyft2Ni29hxt/kgeTw0Tz/Kj2/G3aKv5uv65TNzkcXF6uDinVl/F8SfKI50jytsx3S1JyDZ5P94a4dPYog67bQ429h0EL2rptfyabncibHUe6XWKpY6H7hNkgoRsh8u12PuNoJIpRvBJeauLKzi3xo3CG6OY8LaHq4Iq+MrAqwIyf0F2TPScaQTiasSlFE4dQs2fHzQxNOzfayrBZbcFIx/jk3Ps7jmKCG4jN4oBFME0XuXk865RU4SLbuMuELQJuen19gHh8xstFEMcktUPZ9rhrItO9Lg0X/3EPNWU/JlVvjuFFYKaTVU/xQKGzoIEjxP5+xyZzVHNGjFoUx6qwhEBKtdGkullVKNG9LxCy07La1KQcGrPkRB5cQwDHVCro4mLSwWCcuKPSKXcubHbBiVYhpTvRgkhJYbWtzUG715dyCUgGtKFxV7KQ1XKl7VyiBbrtPLPuNL4S6CQ4Tz09LZLY1VKSpyR2v6Q7TG/Q2lh1c5nFFKcOWnqBT7TVpYiGTtu90wcHw8IidDioqXrZtRR0imQhQSqDqgUrupyC/nYXjQHUkgvsXe0AjvmCwEq/KBrhUk+59xAQqLROGbNNr0PtWyEm3UcR3SnJzpPUTNWGtg+qnjXuVDuhrSFNhLuaY4UOvWDBBrHVrcTvMUVZNNgvB7fannJTdfPHhC4JMYVhjbYrZpd6OXNqd523a7tCghtk5a1z0gK/tAGn2H4Wc1DB6Bg3WBrc1ZzHSup1d5rtse2xRwPPdcNGOE6Rnufe+stqLHw+GVMpgQ64qASmUOcRugqEgiFU23QBOPnmlygdRWXtoS1sDCmSViDJWpZKF8OFFLodKNGO9mxRlkk+hKQsXJiTNCvkgz/ZOqGPObGDKR+td/m0w/cNRthREuTlcFMTOKyVHtIFx23KoKj6pnWuwrgdqQC7jHaPHXBo7KaZNFMqLrZtQVz7Yz35WYnCV6YipNCJzsdCP3TLKeanwmJkGjmTpIyIuQMrh3qKdvxqNlYKB6h+hU9LMkLaSXZYzNLdozaGFd0t6hjWBsb18wKiQWGScQcygJWGEEn2IX9E84tShrYTHRImmHKTGG4Q6hlhzStjVqrCNsOQsKEvdnR0CJJqQ5lkYj3vPNmJOhc+LM2lF/l6F6cxMtOgL009xffd/UoM4CgK9zJn9qur5cF6ZjXQocKIsLr12dp9kAdHYDI+ujC3FYtUfdyFcm+qaLW7TRFeECVMSum0ow96uNCQfbFW2/K2HmJEPOZauysVrvREyUMAIho5YGqKx+JS4vmOLEPKc/P6doUYGnrsTHShldtuIg361LM+LpgrZFTdNp0rZmrNC/7wT2bB7I3tTSO4uCvBGSPPqI5NaHvtkbbGp4RydKRwmnOewBJLyKJbG9PJDhr50TI91JcKxm93FeU3hwiDLj1GIaWS72qvdnDq4SJRANFoilwuy7KHLfaB1nU+36R5x6aNzW+lpmt3KCnoNuLcd8mU4fMFuzDWzNOZcoZhAz5smVQwTucSmWoNIx8RbDDrouZ3RLe8hra3QywkMH1IZcheVJFmGOZvLx9fnrdt73dm/94V4/MK4//aTcrbpce3+/DXW63ICz+/yvr8b+L57eNLH2QAzds10VBOybeLlT9dEv3yx99q/PKD3y/fLomGdRij6uvrff0yfrtQHL3k+Zu6P1nnecn2ff/zeikbiuevdACm548gnreSTZINoN8Pz9XXC98nzvdrVwAP+7T9tH35+38B4AcIZ7YpAAA= -->
