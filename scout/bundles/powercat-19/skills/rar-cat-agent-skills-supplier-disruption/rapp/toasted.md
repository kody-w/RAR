---
name: "rar-cat-agent-skills-supplier-disruption"
description: "Points to \"Supplier Disruption Assist\" in \"CAT Agent Skills\" and doesn't do it itself: Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/supplier_disruption", "rar_sha256": "cd830d80fe1b62de99a2f3f07b34a82771df8ae4f03012c27f90964fe2a44554", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.4.5", "author": "Microsoft", "tags": ["supply_chain", "procurement", "shortage", "po", "erp", "mrp"]}
---

Supplier Disruption Assist — Points to "Supplier Disruption Assist" in "CAT Agent Skills" and doesn't do it itself: Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/supplier-disruption/
  Upstream author: Microsoft
  Upstream version: 1.4.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "audience": {
      "description": "Optional. Who reads it \u2014 this drives register, length and what can be assumed.",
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
      "description": "What to produce, and about what.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `supplier_disruption_agent.py` and embedded as the fenced Python below (sha256 cd830d80fe1b62de…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `supplier_disruption_agent.py` first:

```bash
python3 supplier_disruption_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 supplier_disruption_agent.py   # or on stdin
python3 supplier_disruption_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/supplier_disruption_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/supplier_disruption_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/supplier_disruption/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Supplier Disruption Assist — Points to "Supplier Disruption Assist" in "CAT Agent Skills" and doesn't do it itself: Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (author), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/supplier-disruption/
  Upstream author: Microsoft
  Upstream version: 1.4.3
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/supplier_disruption',
    "version": '3.4.5',
    "display_name": 'Supplier Disruption Assist',
    "description": 'Points to "Supplier Disruption Assist" in "CAT Agent Skills" and doesn\'t do it itself: Get ahead of a supply problem: take a late PO, shipment delay or supplier notice, map the shortage through BOM where-used to the affected products, lines, open orders and at-risk dates, recommend expedite / substitute / reschedule, and draft both the supplier follow-up and the internal escalation brief.',
    "author": 'Microsoft',
    "tags": ['supply_chain', 'procurement', 'shortage', 'po', 'erp', 'mrp'],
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
        "upstream_slug": 'supplier-disruption',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/supplier-disruption/',
        "upstream_version": '1.4.3',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '10926f0112aa8693',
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
_SPEC = {'archetype': 'author', 'checks': ['The claim is stated in the first paragraph, not withheld.', 'Every section maps to the claim.', 'Numbers are sourced and current.', 'The ask is explicit and actionable.'], 'confidence': 1.0, 'deliverable': 'A finished draft with a stated claim, an outline that serves it, and an explicit ask.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'audience': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'subject': 'What to produce, and about what.'}, 'refined_by': 'rules', 'signals': ['word:draft'], 'steps': ['Fix the reader and the decision. A document that does not change a decision does not need to exist.', 'State the single claim in one sentence before writing anything else. If it will not compress, the piece is not ready.', 'Outline to the claim: every section either supports it or is cut.', 'Draft at full length without editing, so structure problems surface before sentence problems.', 'Cut to the shortest version that still lands, then check each remaining paragraph earns its place.', 'Close with what the reader should do next, stated as an action rather than a summary.'], 'subject_label': 'document to produce', 'verb': 'Draft'}


class SupplierDisruption(BasicAgent):
    """Draft agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SupplierDisruption'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'audience': {'description': 'Optional. Who reads it — this drives register, length and what can be assumed.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What to produce, and about what.', 'type': 'string'}},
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
    print(SupplierDisruption().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+162bKbyLrmq6jXTbkOLjNP7tgRDWgAMQghBknlCgcziFHMULHf/SRrLdtVe1edPtHRF33R2LEEZOY/fP+YSv3+4vZdUjUvn1/U1G+qtoq6l48vQdj6TVp3aVWCEb1Ky67ddNXmy8ulr+s8DZvNNm2b/nXGhmvbtO2+vGzSEswQOHPDxWHZbS5ZmucteO+WwSaowrb8qQOfm7QD/9swjz5vDmG3cZPQDTZVtHE37Up93tRN5eVh8XnTuVkIXuduF27008dNm6R1sZIOwtydN1XztmKVp6y61A8/bgq33nRJCKZWTefGIXhoqj5ONvxJ3YxJ2IS/9G0YrNqs09woCv0OPAOeQe937cdNnpYh+KjqsAQcgrBpXxVwu1+atM02ARAGDDehXxVAlmATTnUYpEBCGEjjtV3a9a8PDQAxCYM+B1K9ItC4Ubfxqi55E/Cb5FGV59X4S1+/zlqHANxhU7r5BlBwgfIryF6ThtEnYJtwcos6D9uXz7/+9vElBfcvn39/8XO3Ba++2+eHecCS3C1jMFbPwNTrcx02UdUU4FUQRpv3pw+rRT5u/uM/stFt4vbnz1/Kzfv15WX9Z/Tlq3Rd5bYrYr5bu16ap938acPlozu3QOWub8p2tWTXpGX86W3lD0pVvfnHOvbhjcmnOOw+fHkBUDevWn55+Xk16peXpl/vP61U6g8/fwL4hM2Hn3/QAUA/gN1WYkDqT1/fn9/Jgok/pqbR5utF3wnvvIDd0joExP+g33q9if5O7h2Sr2+TP1T1x81fU171+QeQ9y1gPED3r8kCDMDKl08PEEof3nk01RCWbumHH37+O7LAf/wsfw2u/zbdNo3Lumq7Dz9voM2vb+/WCAMAvqP088dXi/4Gxt+Gv7P5e0lq4EP/p0K86wsofJPgO5x/x+7V/v/C7TUuf1j8v8nhr2hA/9j8+rcI/FcLPm6iLy/bME8H4LAgRX3e/P7qW7/+FPx4+dNv/wSk/7dkLlXf+K8UvhZumUZh2339+utP7evrn3779ae+Bu4fusXXvsn/iuZfof/K50+gvs/68Oe1gL9VZmU1lpvvwbf5var/R/PPTxvbzdPgx/v28+aPIbxe0GZV4hvTNwj+EMYg5//2Bxx/fvknSFQl0AYk2HX4D3nq3+vI5kuPISix+f9V5/+ZqrP6E3c4GLsDZ+62m51mGrdPGxOs8SuwCCDz1kWAUgDoNoBa2v6hPGzA08rgm0N/KfPUa9xm/p9vM6M0D7/NeXOSvgHYGJzxSt8FyDSvdNPu00bqAOUGiAXw+VJ+ixyg6waEX7vKnFd+9gb1N4br6DdJE7dN1ucf6fcV1CZYcfhSgoHey1N/E4Vh4Ll+tlpy9ZR3ryyrMly9ZkxSP/mTVhtAvZlX+hsgBHC1DYiuV+jM70r+wR3XpY/Ke1Wo/u7q61tALAck3u3XrnW1rcD6BsRGCsiFQNEZjLWgJn7aaMCyoNJuoqYqfsiSrrX4zbkAFKv/fX6HN6zbNRTcIAAANuGXEgQNCNtXju0P67WJW78pWjXZ5sObfX9eHT0I33it5Iqwc4FnuptxdZ8gnD69pZ633LZ5N/Pm8+Zfw3PzofjWbr4mCuvPIH7eJF1Xt59h+Pu0T3HaJb33Ka1gHwSFuxL7pX0lBn/7ePftX4LvWQL+E/E3LT5vvre6fxp995/PG/QT8QlfhxQQ26uDvF+fN30JJqVRCjD98If7d994RSAMPm5eTbQaYHWlFkTja0Y2wjeo17gHklQFCDEQaCDzePPmrd9u4W9Tvrpx3ITxOvnrq67tp3peM8kbbQD+l/K7td8d2E9An7dmibb6Q2CtTrR641thAcFTgqS1acFQ2QHewVq24nDtLPNV3TZ8+Vz2ef7xpXSL8O86ytptwCjIF+3afAJHA6m/S8PXJ7cP0hW29f7PG4nT642bf9o4SbX6efDqi+/wvYocNECe1XljkNzDBuTFsIxB7lq1GBN3DX6QlYBWbdsXYbCK3c31Kudbx7mWmu916N8lcFYSIM6C6vMG9BgfN2vP8HHzvfx/3Hzr5F5b7bIHTfKvazey6gymgo/vc7/vk7zw5be/EOO9E/l7Id7j8y3OXa/qu1cV/0InQK0Jn30K0uIqzw8Ff/Ct3pj981XO7q29//3lW4C+W2md8iYDiMtfWh+whNFPCGAInt/8DIz9r38PsHcf+Br80QnWNSBPYCQFFvkBgyMBg0Qh6lFYELKsi0V4hNAeTrgMRtNoEDFuSEQIjqCYj9ERi7AUEYWYSxAkSQB6bx76da1w6SoHi2ARzaCuHxEBEiEMHmFgsk+QSEiTFMUA//FxLwh+LM1ACL4r96bMilwNSmLYDCt0wDnfdPz9xaMIMFMkWol7uwQYQl36qnjz8couVFTdROpsCo8z21/Ma8Ee4Gpu7u3tORN5c2G0tMh4kxZ20k2p+Ms87R28kPTTDrr4FIufOX53NLPijj1r8R7IWbfTMBLHCXZZaFxTGBOGT/oA8eJgMvDJkA+Px+X5NBjbdWjxkhoKoQSIGrrl5Za6sy0VTXBzE4SOBK+8XIQjPiO0FrQ+eYlSHIl7mj1cxwR/0jsl7bX56EzhHncft6ZOL/GcOed53zxvwrHsXQU17BbxUiQtduiTcvg+TwTU8gr/zC6xtRC4JRtkOznpvj2XO2Mr31MZU/Ea1Qf2XocRakWaUZd7/F5ECQEPFlHvsTad5ch0fSa84/fb4NIGzdL6HmkKw2h2TiSnj3PT8hpdn+du0iHA3kzvhysAwcOVs9G2ZYL7iR1SxTFQslNg3nCVmXQ3s8bL3fWghhX6KYB3Vleh9y1ynO7QTFTm6cTs5jF9qKot4PmdtZBprLu93KIRpZ6hto3H/L4r4WLpqGioIaqjgsjwJILwWB2TawykEsakz3OKJp4Fufulk/bm+FhK83GcRFYfMQdNqQzd3dmlvcIZHzD51OMox1Dms+8E49Ct+Mz7Xsuu6N4VlUxSQ1yx9PmuM9zWJ6/YAcBD8GxJMwScCoXSx1k8ChNS1MFe5TX+IHk8betOie7JNtWHJPb3iOiGtX3bd5qkFGdCufm1ZWg5JrP6La13lo01dVdGVDBMImN5WznDhsR6NKXJWXf2AdE8levIElnQUsZ3EYlgrdxxJk9oY2M2c7u/BKcmsJxQ9/CISBdzrxGSKAjEom6D6nytJ3gnB/muVDSNqwx6Ufa6nuxLZgszztFp772kEXtJEB3ZaG6C4SlYMO8wzNQM7Bg/Seua+jOnSNCBSOl9Uzqk5D8Rs5/3uyacTi21iw29v7YF7gbF7ShwmuDk96BhoiXQGN6/B+cjvM0cMVYy9+mkXA1N93w6JOfrmbLNZI8E0r3iDnnMcOaiu152URdne5P1Y5uc92jpdrcbEZj04V4LKGbB3I7fuah9Fe5P4mHEpFyd53HiZr5vg5iWLp7cZItSOuZ5Z196c84MLm7N5OJrSsVaT5GbTjg9kTDUaNQtuCqM03gLxMAUdJYWWGa4BpGyPttSJ0V0zy6PF8Zysi9H+KyWSMIUwSDIShYc+Zq74XcdowpZQ/2bLKuIxQEP9q1tdk2XpOV3A3c9XySVPZvZlleSkHOmyRx2R+ipsFx+xswWt/2HAfKVqk2ypyN6VeZ+hVjP6bwj1RNfJqGSqEF6ty+MfTwcGFL3eWWejublqCy5+8QeoCgxXK1oj+L8yO+ykobjM/ErCJWD5iQcWEjEMPKoZ91VpW1JL9pbuhS1RQNXP7AjKpxdf5sAC0bcTZk8f6wRYpj8OsNg9NDy1JiZiHxKhbLAC5TrBgnGLNU4GoetwZVz80BpjSyCFF0C5qF6kuB7mjWdrmGL76XMc1tZcJjsql4Pt9LR2rGettllf2rQbrImhEAPaveo5sJHncl4LDC7OHhCLhSaadgW32GL15YPI+lm0SsdrhieeabFITszE3fCiSCqCqOZxCPJKxCOzJYcelV+u80GgcGzgROEVF30pDigO6q/TXuCYMR4uCpUfd6K+0bqbnFm8LfkTlcX7aFShkO19UVOr0aOX+7HwFNCuzpLrrmVEN2NNfqOWPNlZo5bZ3FSYT8fYAmi5pkXd7M/YVKleDzyUKZSya9Su+1uitxUzmXZqfhuqXhVTPjJu4SFE57Z4Q5XRMQbKi7Gz258PsbRz0d5D89hf8eH9lIMpMYa4+Iz27pKjpR42jYaaZhlHWEDqfrDMMC0zpktouViEnT3Y0bhzyoRtTolDkqVKwXHYy2R8o80EQQ6HQxRBOmCsfkDPPcmQjFd1GKsuk2jvl3UR+7N573bMYhay6HVCvXM43wa55ESRd1ciUiliZfJgqoSUymGFYintotwSdHPDCRVwo17HppZvea3QwRVFvEkNVHW6ac6Dr4Y7+8w7xipGiP99RBi/nhRSjfyC3OLevOoOCbvy6jq6t4YG/bJLITR5XTDSoMT2SjWxVqOx/iWxo5MYydnnKB7oGx7BdUEgZxY9XnxaNUM4MrJK0zCSyIUd3I201VwXvaBpSzR2BoHSH5eL1i7y0lgXMpXSByu2DskkRbSdAeOIQjfPJfHu8ErcleXM0sd0/mp+hOjGLrX7QavwtO7gbME0w12xYR6iTxIiIWhym6mrjxKt+LIIfGRjA4D/eRKGbH6/SAcwx0J7GAca/G6MJZ0tGbB4Tl3K6do7ySN5N94nXfvuWDJaE54RVUZSi4a/Ym/pt3plkkhSMQDHXHTA6SanAhRGhnafCwvu6g0jLLZ7raIVJwuqnEtrdtN9iD5mF9Cocl6XsJ5T4qcCxXXmDnO1wsoj2SeCmiUOsmjXTLjOQ8PrLZ3elo1jp7ndfTY1b06nseO0HlOhvWQv5tiDZkHlIvZ7U00pbJkpWR7c4UewHclwPSMv2a0aDv1sGtuCAc5x6MJRdTecfDBkfEdVzi9kUqhFVG8bPB1RtbFIwoWymBBxcgO7cNjT8ncQkGxOPHtRAZzNsuXfFKOJTmdJnKu4yMKkVkX7Cf/qGk0XeypSIAwRvV9btl6XtXtMYNJ6RQ5LwSUKPUt7Q42kQi1vAjUwT5y5q24Df3eOc7RACrjznvUYzTWyz7vYMFQsmsTHCq/DbP7HSL5PcjQWkWWk10sV8bhxQA6NAdSINIeOxD5WBsYfE/yOB8fh9sN06ApqsidKvE0mVQIyrmVeJpm1jrHYXWRZKtJipE+anB6Sguj6AtSsR8GrteXsltKpAUCH1uUBwX1COrbrvIzcnKWKG6x8ylzNFmCZGkAHRXkYPN14W4Vxxdcf6fS411NWk3yMcnfmS1njRyaGmm8v2zHtuC5RwIHCZ4/CYS0dtSWiCOxEu2deMpOV/NgIfVkimc2wPlDY9EHbFZsATmjmeGW7rNVmXoaeFbBDl0/HlgifUpoYveidc8acTvJdzSutYIbLnkVi0piD0VwwetrEG8PgoLDwyhaJ8LcKZNvIezJyBfeMv0SiIruMtpP02LLp84lheujloQPx1CQuuo6pr5zyPIMyVSYRCiTTWHf0B7T3m8EaLqDbcFM+PyohMaAele7brVFbpOETW8YeWMUnEiyJovhrdhW2wa2UTLg43CxlHTaZblIVIfTIT0amm6XYkBeTZuzpssSIHrtPw1TdLQzaOWXNm8fQ8OjpO7aNuphQiMbl7jI49rg9snhYTGJFJyC58LYfuLjt61Fcq1w1Ui+83GurR9XydzXe/PQVemOWgjiGtkhbfin8G4JKGzjXEeGMcIcvc7AEU5gA6zH4aNYPbYN8mzpCyptsxyTdErRr7Jtb31HTp66JSzapad0O4HQouWUQUgVtwpU834wKNTd+tAsmDV6fpIHvRgbzN4dav4ZBaCnMcq+uk0Ef1SCoPYP6PmyJ/LznURj/9KjNEfbKWI+8wsxL896zKYLPHiGPHGYSxEWZYinLsBSrowmeotimZ/mlzY+sgtpQjPdxVvBTfIiOSNPQSk0OwgcqOGbLiMfuinH5WDgFeGaJ/VC0resRYUQH7MaNFsBkWG7hFpuZ1zXFt0XOZADMMQCNHrWS489npiPq9tIzIBV+kLXffdszOVWnFpoIrb5qGAYf68bxq+fKKdl9O4YM2Wy5eNztS+I4mntoyXaTm0F76fJcX04v1guc2hNms355F4v2nPnw9X5wcGLg5jIeU8LU1iHV4xBj/xCeFgmosgJ8ZNhF6XejbGjHXL3WfQmU3xDt67X4f1VMfesxpHe0ENMC+EngjiUo06BGLzwXgpD5YW4HWqxf4RKTfc3mbzlnbEdjabCXcuQXP5K9EJlcvjZ1p7HjmPPC5x4Uio8Kgu6a+olk5TDAc8SKbzplQL2Jo4u8al4V1lGO1BsnUf9EhR8ekMFKnsElLxdWs5O3PHeRTMFM4xXHCS7vmHUTmtUGU51bZKwx8hjRNmxDnx/EDqh9/2zB+mqmEKcULZQdPXq1iMKZYaeaaE6l/OlBmURLyL2gUzBODaFClHU81gvJHXEMlcsnjoa2M9nyfoQnaTJIhdHlTgWktQgY6ANMb6/BhgJIbPIz7qi7jvcj0cTxR5RbHgqr2NgU6skAuXAuU/IzY1FdydRpfUoDRdvpsfb4OzsiM/cdqdvZ+ZCJzXAvq1Ten7K3OOQhvQYeHEIt9gDVouoq9sm5Kfj2O7FybyZcDvb1+fJhEPYdK7WfowPD/1AXhqpafLkFoWoxl9x0PzSbqMFfmOdwQ6batNgMkiDx1g2IvQDfCvQ4/GE1HRcaV6TnL2HaqCe3ldlwhyye3dN7vNVw1KiIYc7m0P4/IRGcydwbAt2fuehIPIovSWW5J9V/Z4gFZtJjmowfhjh6l14wKOoleeA8fNnMJyn+Poc7Jm9ne0lkA2/AS21LifLdOfk5KQfxuhwiUB1ccoUE3enHWbpiZ3t76AQDm5S4qSjiw+U3FVuAhG6H7oFyVQiyUB1y+4TLFJvx3bJ5bJ2To/4+ESR3UmqYBwfzXNaTEjlHmT0xCFVd9Px2aGeDZv0Yzvtl9BAcd2K92dcJVO8VJRentgzIQWcAWF9eRZgfmQP5VKZkVhs22gXIJYJixmJnmaoj5OIxrADFBwXe9+BzZDYcG5jDiZ7HrR95dAXfLA9bXg0LjofihI5Nxkr6oY/GFSrRtqTOJuDwJr90AeaRahbiie2CiOCjd5TCvWJOJLcyTZtB4/MWd/Wdv/YUoR+xdYvieEnulY0xibRgK01WaGPwT1W+hom+QbuBVhm+cHf1pcOfpJDKpOqDe+QxMt5QTHalLizljZn2VUBGx4zjvR4pnhpz451aXeTLuKySuBazmPdDduf4Cp8opU3nraZFh0pHA2DKo41Gx3Y3TN52HlU4MaFRYp6u5OO3dPCnHHXnhjqgd9bOOkNe6sYspNYDxrJ3cHcRnd7sY/b9A5Rw7FPaFnWYTSU91f1yJPFBNvNvLdcLxy3iHi/csZJKERoF3pnNQx0KQFlzeK1yKFGxvBvFDshfgwNp6N0go2bp0djBLj0Vlfap1avxMesCZgvnhb7wFAwJg80BdnEDN/Ja6mhYi5nYG+IB7cthGcorerWpHu1Cx/lPbLXm2EKJr1GO/XM5/IepT28h2Z4q7ELsrXa5ZZaj97tS/aULiEO2njZf9L5cAyxyJ2fgccqg713t/2wHTHoBAtdrGGd5jaNGmozrm4TEjlF7rIfdApVYrE5JXyTTXtGfZK2VCPs9miZjU+ox04qZtD08GF3fRg6QvBaYDF1dY17p7ORKWwpswdXclluzUUl83Lei37pyZSluEddJHMRHZC7IVJDm6Xy2D3b26hX3mWrpnBgMznA6lSGZVkNl5Mc6UuJ7ksbfvSpmobt2R11NQ7SsS+4baNWbXyV0WHQh7GCrGcfDYUt7aEznonS5O1iQhfvi3y1ug4v0n1xdvtehn06t/1DBdqqXg+Vuc6hTuqv3dGr8Ts/PbDGg8XK7wSwFW9xkZvvHMqqwYwLupBg9iWwUXEHNkWgsLYh60256+RsDwkWvN3uaSQ2HTo+CLV1P6FgV5ZpbNNC0W7viWoY88JNF5hE4C+KyKuGfW7wIklHGw160uE4mdKuOSQrXq1hvjpjsoXgjgpN98MdhR8F2J6C7pjiIuRGOSBFnZ7hFIY89UAaWDnLEEYnT2ibwyVJXwkLU2iwA7ZZHtlLrTTkx/naPaALbAdI3Eg95/eC84iYw6PXs/MIkumDfqLXBnTPVGehR98hUk+JsH3c07BkqBFNEumidUFtN0FIRMNxvM6wP0TpWGJ2DLU947DLLRTJQgjSAV5y7owoXA927CoDwdJdk3eUKcMV1dEngbywCiLal+eCqpx26SL+iV9cQpDK9JlS3Di7dMX2D94I8JjOZDKHFXKrVUXNIc9TmRDWgxSkerj3duSrNokYezqYsSimejzosv2AQ0pzpSGQLcnMvTIUDbYIYTuz8zTp+p0p4UMyYeIAoMdINhXPJ4U1zznOdvtT+aROB4Y5gb3O4QihzBbjbpZBLhBlDogq7ALrGSqJ5z8isLNDddVOy/1NsqoOIguFjsS4ZFsI4RbvdOa4l48v68HT+/HRXxwdvB00fKrn9Yv7/2vnB29f9X871H09tgnd4PMrr8//pRS/fXxp/BTI8HYU0uZ9/H6I8K8HIb/8xRHjumJuu7D4+nrEPHXfzs86N15/pPWGwPzVT9z09Ripqfy+CdcfFLzq//aDgXWgWo+cmhr8LcBfINX7iSQQBv9EfCJf/vmfefVOna8nAAA= -->
