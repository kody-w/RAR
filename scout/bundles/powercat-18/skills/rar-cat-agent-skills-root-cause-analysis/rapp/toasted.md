---
name: "rar-cat-agent-skills-root-cause-analysis"
description: "Diagnose the true cause of a problem \u2014 not just its symptoms \u2014 using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/root_cause_analysis", "rar_sha256": "3dcddc303b368398a31313b59fed372ca3e5e681e7f738d75ba360f6b49ddb6e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Nayananshu Garai", "tags": ["problem_solving", "analysis", "decision_making", "investigation", "debugging"]}
---

Root Cause Analysis — Diagnose the true cause of a problem — not just its symptoms — using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/root-cause-analysis/
  Upstream author: Nayananshu Garai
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `root_cause_analysis_agent.py` and embedded as the fenced Python below (sha256 3dcddc303b368398…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `root_cause_analysis_agent.py` first:

```bash
python3 root_cause_analysis_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 root_cause_analysis_agent.py   # or on stdin
python3 root_cause_analysis_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/root_cause_analysis_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/root_cause_analysis_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/root_cause_analysis/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Root Cause Analysis — Diagnose the true cause of a problem — not just its symptoms — using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/root-cause-analysis/
  Upstream author: Nayananshu Garai
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/root_cause_analysis',
    "version": '3.0.1',
    "display_name": 'Root Cause Analysis',
    "description": 'Diagnose the true cause of a problem — not just its symptoms — using structured techniques like 5 Whys, Fishbone diagrams, and contributing factor analysis.',
    "author": 'Nayananshu Garai',
    "tags": ['problem_solving', 'analysis', 'decision_making', 'investigation', 'debugging'],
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
        "upstream_slug": 'root-cause-analysis',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/root-cause-analysis/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '4faafad8626b2b63',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.8, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:analysis', 'tag:decision_making'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class RootCauseAnalysis(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'RootCauseAnalysis'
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
    print(RootCauseAnalysis().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/9V62ZKjyLblr6jjpbIuWckgQJDXjlkjEIOEACEmqbIsjXkexAxl59/bFRE51Ll1bneb9UsrIi0Evn372qMv8PzzxR36pG5fPr8o7uJWbtUlw0ZwWzd9+fgShJ3fpk2f1hUQ4FI3ruou3PQJ+NcO4cZ3B3BZRxt307S1V4Tl5suAISi+qep+kw1dv0n7btMtZdPXZfdtcOjSKt50QIXfD20YbPrQT6r0MYTdpkjzcENs7GTpPm74tEu8ugo3AVi6dUtwy62CjV9XfZt6Q/9UE7l+X7fgvlssXdp9ArDD2S2bIuxePv/+x8eXFHx/+fzni1+4Hbj1otd1zz6BM+9TwIzCrWIw1CzAFxW4bsI2qtsS3ArCaPN+9aELi+jj5j/+I5/cNu5+/fyl2rx/vrw8f/ShevNN7XY9MMt3G9dLi7RfPm2YYnKXbtOGwOKqAw4D5gP4n95m/tBUN5t/PMc+vC3yKQ77D19eagDBfYbhy8uvG2Dtl5d2eH7/9NTSfPj1U1FPYfvh1x96usHLQr9/KgOoP319v35XCwR/iKbR5utVO7Dva7WhnzYhUP6Tfc/PG/R3de8u+fom/KFuPm7+XvPTnn8AvG+p5AG9f68W+ADMfPmU1Wn14X2Nth5DkJF++OHXf6fWT0I/L9Ku/z/S+/ub4iR0A+Ctd5f8+vE1fH9soHfbvuv898s2IGH+bywB4t+W++6of6f7NbL/orpIK1Ab32L5t+r+bgL0j83v/9a2/27Cx0305YULi3QEeQfq+vPmz9cU+f2X4MfNX/74J1D9v1VzrYfWf9XwtXSrNAq7/uvX33/pXm//8sfvvwwNyOLQLb8ObfF3Ov/Or6/r/MWD71If/joXrG9WeVVP1eZ7DW3+rJv/0f7z08ZyizT4cb/7vPm5Ep8faPM04tuiby74qRo7gPUnP/768k/Qbqq3xvYcfu82m9d2s/nWb761wf8/+unTx4wg6AeBMQ7c5qAY+u3TxgCQn9PCqt+87SCgy21ASwDGAAt/dL4NuHra9y3IX6oi9Vq3Xf7zTTJKi/CbzE8W6Iz+qt8FcW5f9ab9p43UA81tmwK73C/Vt2wCRmxASnbP0Ba1nz8dUH9f8Dn6DWnidsnHN+e+dxaQNn7dBk83fKnAwOAVqb+JwjDwXD8HqICK4EcQqtfoTEnqJ3+xagO0t8tT/waAeMYIZNyr65QamPl0a1uXP8TT504AUASDD9AmYRt+AiFy+w0o/m7jhaCdP2WAF355VbUpQ+BjAPG7h7vEbd7A1G3+DaD7FrY1/DkA72NxWD2zFiz3CuWJHih1A7cHrpxADKognN8C+x3me6gA1hIE4i1If432u6mbn7P+P79UrxDd+Onz12woimfD+Mk3IEVbkMDP7AOlnHebpC7D9/wBifDaGz69lfdb//iO5fOGZYwN86r7mqdF0W0+lKnf1l0d9a/FaP41KJ83Sd833WcY/i72KU77ZPA+pTXsu/1vr0B/616Vwe9/WlC3v73W42/fSgH+i/I3P3ze/Ctt+ovQe1p+3qCfkE/Ic0hO/fCZd++fz5uhAkJplILAfPjp+3vUXqMSBh83VQiGnknzzNAuCYPX5qeHP8IKANUlaEtPby8bb9m8cbcO/iby1Y3jNoyfwl9fTe4+NQtI5vBNN3D8l+p76N/rwk8AMwpBn+jqn+r1GbbXRvQWGt+tnv2pA0NVD9YOnjtEHD6pWPE0twtfPldDUXx8qdwy/DcUrAHOAwkJHPYka6A2QJPt0/D16pmkX98We738Cy1VX7+4xbOCQCG9JlA4psGrm32QVt1rxj/R9EvzXP6Nej2b9fdO/l/VvpYj6CNB/flZlR83z1334+b7Bvpx843SvFLOagBs8ffn5v20BYiCP99lv1NpL3z5429gvO/l/xXEsxqfbfx12wJgQJ4Bngei0b+F/Ekkv43/jYFAdRs+hhR01Ce4H9b+AFG/rfzPV9D9G+n98+VbZ3gPxVPkDRAowd86vx56GGQ0WBBcv+USGPuf/6WWnkX09bWIvro/Iv2cA9oXRpBg0jbwg8DfIltvS1JbmnK3KPjxCDoKg+0O891tSIQkhYa7aLelgh3huVsSiUgPp4PAI0Og7y0xvoJQl+kTBxbgBLWjsQCNQp/0KApBAmTnbZEAJX0a2WKeG2Be6P+YmoMyezfuzZin55o27MJ2fLruz5d3G/988UgcSIp4JzFvHxaGLBcmZG9uRKhCqHkP0/vzILBdtVbNKTMwuz+iJWbdILhfCn4R5tu6lzyZukmMxpy7OVx7S8dTg4irwaV3+5Rh4rZrB1QuwK/Jx86Z1gwkIyG46g4VPtAwtIxQKo0GtVV0Uk0EPrCz2wPrbbU4sNHUby8J0QbH9NgezTREyIkcjTPGj8FRkqpINigUm9fiFPJVs89g/B6xsmqVJ6cwvXwpknMB34U50g/8sZDOSS475nIwxBDZpmk71yh/VM5H2cK6zJJZPn1sz3i2U/Z6JLiFoSmphFza8ZgwxmJfUiWTyV0lk5m5k7kFPoTEVsACT521UfaoW+J6hyGtJgzgigPblTEbCuHQM0irPTZ8Kqu8Yjd8vjfC2RasxxHG+1MO3FV4WyoZAo+VsyPeb49Ku9qz1/hJ9vCEpqqO5FU39seiGQnHVaI0ovQrllm5doH5CPN4NkS3cWkfTD3JbgLeeqhjiNeyMx+rFdU0R64Lx1j5NSL1kid9x1yDHVSaeTprUOQfw95SjbtvpvnDsliiOt2FEHUiljkr0DFHVmq36r5VNOf2VuAVPtLSAuOSwavoNroZZA3x7NFdkGNXyBZuwLhVMsY2mTPMvqYQsaViplItOutbKWEigqaDMVEMvjKdi7S/k9xlTDGmjDPmHMOd43FQRpW6iNwQiS25XjsMPVumhbVKAd+dzMctXVYTED7dzE7e/UEGl52m97AUEI/wZN57fd9EOivgyfpYZ3yGeq3TbiZkUEsOEzS8zw8XjiViVU6VeHBMAdlRsEvDBxJCxwO+PugsSa5505TJpY9PJXG9e8eakYQ8IWBTaVj86vCOu11ufYcjV9N6RA516pqalBDmdGf1sDdhNGY5/UjX1BVOo6it7pjU7qxAnnL+tswP4ny73jtTqr3LFBa5fRRugCZJezvLtyIzq9sdSYeahtEK5qGQrPQQNcBJssg9k8+SfTleOIsUTiLK3dQ9e7ovpKWS+wrSo+7hY2lFCO7FPV1DMLuOV19x3VTDBG1eeL6w2fV6JaaEdi+z0AxXBr9STsxDHcPPKZTZrADlgntYulPgZj1hhw9yf9OVCikGa8muKS3Vy4E4H/dVEsrJOUjv1pWyjoKCr7dJtCrobtCdtW1dZetm+D7vFu1+YnddKSzeVBrRvY8jIVDyEjhpt7/cPe+EZyeuspPSrLXQbLskOxG3x+LdkH3fRV3KxpwweRzWgl/nXF3d+2CLViNqpoMaBqldWNUdzrLMqCSyP12Ix/l+PYg2Lte2iE4ZqAFqR+6zpGd1YmfQj11Us1x3FOA9OXp8zFtZvuc6mL3qrPIQLjqr7R/8qb57NX12T4F317VijUN2bzYCg0jXHXEnt5IhT2R0DVQ7kooJp26eo+fnBjx4ZKIQ0TQ2zTuVLA6Kzg1MFwPO6XBqFU56exW90mbKsTF34wHuh0Qfj2Ej+vikTXp+gnbaJAQEVS8KL4UeXOL5MuspjVSc9NAEzznbkMnrV/5OGCnP1Fhrn2Zc2ydBszs0TS5M+XW/18ZZlCpP0JFsaCzOFI9D5j3K2N2Rpd2w5c5Z8lLoLyHab7dTjS45OjXMTVYEozm1guD6F5QrWBHpnIfJFzWh2/6ERgePUYq4e5SzL5912TfCWLz4mJ2q6uPEzB22R5tsr51FcTR3hR5yPWXW+R3Kq3DNjPGMZiQCNUQrYOGiYOmhr7l+tC6Eu5ZztF5xL7hiiJm4waJMWHOQXKrfFpQyBje5XOztgSv9VBXDrJRuDyQ1DqGACjDtSsu+r/UDHqo7QT6PrbutdzQtJ0fHDkodbRDNOWWkmW/53LQbQWB0piICGBqtA1wkLXJ3xatNHyen7dgjWwhVzBmkU03Hm3PihdnQFwJiVhg5bPlw2t5qeJjAlsK3ibCb79Slu/VZrica56nCmsKSUzHaVO1DLL5OtxG1uZXb6d1ZPrK+tB1qvn7o58pHq8eRvZspIexqsRuWrNjX8iKHQ/hQ42qG9yjrtkeYoG6jIiNukCpwyKUTO8TDQbud93e1zHWKj01kLnzEVtJyvFqSdtZcFV5yWcNZerQ75NBQCYBXS+6Ceqcb3Y23s82DWGjHtgzS0qFrXXdlKLg6xbVzYThaCYIaq4WiYGqSxwfO5khcnU8WJyitq/EnBh2KO3M7XekuSArpgbXxhRE68ny9mqjJ32UZKRiaUXgRAl3NnwgVVvLrxUxNDpsORXvLt46FSwPnoJLtp+bVdj0Do9pYDAmnUGN+cPR70XLneb4oJVcos2A7tZK6IVLFJyJrSk/iPUAX5Ec7NNrV8k5FcVl2mKmPFYYN2N3NGmJLEGaT8jMSNBVIqnFOy4o7gw0YoclprHVImbR9rEhVe2Ca7AR1nHW5DIlSNQUbHWxNPXQCmas5lcsUV0ytae8zBwsKoQW8qLb9o1GMOzY6kwUroWbdIRLaWLKqW35+cnLpapQtqSik1kR0fT3Emam1dUupDmpezg+2ut1UJn2c07wJTtAdg4x9ZXFpBF8D+zbc9PswaEL/MGJLa/UsZTTT9fYcgaenkxOBLewWc/c7A9XIzbsL8SVxIajfE4mJJ67DE/DgWVbICnv47FDitYAOpV2P5BaFssXy4e5wjM7WIl7O9P3isI3jclHHz3x1sIysq/0GeLccGEpsGWdO3QPCqEpakH1iOStUp4kknOQ+F05H75Dzxfa+x72ZjVLNKW/JdW0LJDaLjD9Jksjecsa4tqc6OEMssoDt3kPEwlMZqnZPd4rs8+XkZOFuZxTlgx4Cf0K4ZbjusPN+JEEcr4fM3T0Ot8N6EkSbJypSA512WURLfByxurjpJ8mXgpBqr4WuniIDkSNq5FWwielOlzDEap8aiNHP14c6LAlOIsZjykBnvC/tSUnxClkeoEfEUmsLWcxOCeAW/iOva5VysJjt7TxAs1E+XdMj5Wl7xJMvJqYjNugTjWxNO+lQo4U8J9XxaDDBuqtv5oXpndaOs+16OOZTjl782hu8e53svb3fySvZ3n04ZmHEu9qPiV+8cTCWUr3Gp4IUp914DvL6wOgXfLBVIukPYnJOHiQ0D32nLoraXe9yvUWxVJfHZJpV92BNtdOwaNub+zS486BjsGdjWfGYkpoLsJ4yLxq9lskDbgYV11h2frBnMzoFyFbu64sWwfSsc7gmLj3D24KQ3RIc7QebLgI5qbXRcsXzKhpWjM1pMeum1vuVQU1VcmoS96HLIH8q6sCHst6GCNgQ4sZibxYONQwXcUYa0lI4E7mG64NzPB046ICGfGH5nstKeo3d2UO9vaZGVCVHXFLn2OaaG36Q0oeo3dPrMvZRNxarsLsnE2Cct3sUF8ssedTUp/a9uEiFV1oBs6ceWLUl9g/Va+hK1gyzsLQrAyFDyVLlThMPoo46g+/sEhcGHDokPEZ23b0i45x3rSa8dU4LXvJbxmUfyXLq+DpxGw088dOX0lC9nB4K8e6DdLKTarifGuHeXke7xc36Mq4UOs+VogPvWOfkQChXo+uO4UVt22hQwsbvqJvCzReXq0lr2PX22Z3dsWjBAhiJUBcUox4t3fVEgLltA/VnT17btVQ6s441DJMn2hkeamBc7uoq3UQJZ8qLMvApvn+4si9G3DxIUbpNrNE583kldMnAQJizXPZcCh7KyuCIYFKlyrBi7DWdcWSZJwsi9LJYnsXaQB4ima3+NQskGCQa/YDy20LY7tIjjtXeII/WMl3m9qBjoq4EyqhLIBTHxXIcMct94Fd1hQHra2OPDRGakKpu1W90aiO50guDsDOzZN/xUbo8jIEZpOWOPA57hdMoVschlhtzvm1uB7bi3IXJtbMzHXJbJYlLyvpmBq2HKEOzK+1nSrVfcOyRJgrZ46oa095Vtuya2wk7qm+3BauewUOMj9FSaTnTbonFAN/5Qbcnopzax/WpxEdKGsAnLutrDRuUOIgqApEeWx1EKBTqJhJPkppE6aMnKtikCeeen+6ZNgxuervSUdo3YkK4Ge0Auyuoi+gJuzSVsfiIVNSHuot9bZxgwQkGgrog68EnkTG4Zy0DeJi95Uur2mFVT0RlYiokscR3f+sKq5jZ6ziT28VdJsOUWNhvlWqyVsouQE2m4tCxCnboz+MRkyCVk+ktYKnpcdYPCrMmg9NAKOcfbg7ij/bBg5SbOrK3YUfq3GSVZc1gQFE20fFRpC7kdV69NeUnurkOlrNX6fNJDseyovpyJSiYO4sXmJVPjtAie5NKKSzpsuGSkImS+/P+3FFlyiY6EhA9ermBh0/Wsqw6xT0qVMe4V6WyAlzuhFuelg3XbuWd0OhFzrquEnImRqU0FVdMp+g8IxepXd2MEgKIopRJ9PTe70NXwearcDgBRoMCGgbnU9vPM5oE+5UM8OpStvXRgbZd6nV01fsAgOGa7NoaejWyzoGu6VPTF1FYYnfo0rtb6axccA6T8KGs+XDEliM1tQxTD6TqnuVih6nI7WBypKCRTCQoFjsP2l7Ci8U91Wuwilx1XnqwxeAXIRtXzJ1BKTc7a2hsA+tDmyNxeX3MeYHg3ZnWiNVFjSVmUX37wC6aVxqEW4bGETy7bDHt4t28dlQANcQweL/Cq59x3TIOqlYDUudc9JN6WQbMOl8MIz5ZWw6VQwsuHpNC1urBVUsXR43zkVvsgNpjpwvEXBXVEEOjli5x3TwfXjV/PdJXgu0EM7GbtBFR/lSEtkrbW6G+xF1Lu4UXNCugETOoBuYmHEp4qeEbmrByP1EFd+DuTnxXWEGEDifH8CHvLF0oxCejReDWDGfJB8k3CDUBzl9w0HgbFIROI6sBe3xfoFUod+IVUi6Ya6GZX1HWtrOiuSA6KRgYb415O0pz8yjpqD1t9S1ysaJ7shNEwk8VqosiSyRYGHaYHS8ggMVAdzemQmHcDedxyfCJZlARag01UbeHPBEte5T7cS5c+0xEWzN4qJ3bOpClPapAOtlHKnSy8tTiHNdydi0YcuYHMIur+z3Y31djh+R4VyVQnXmIkkWlCzgOYAxnu70RbEZ7Dhcp4wHVkWRs0ZIij3QZHxtXbBWWOpo7mvRHTc0zFUWRh23x+L2kztCl1hpsCs7eTd+TcNdRPX05UKWx0xbA/OxhnaW7jpmqi0LE3WoMjXqgeBgMkFQnGazTj06NO/KWPampkHNLLQLecI85dz3JR94NnAxCKX4HlVNh7B51MeoqAp4islsuCuRuuBukJFUP+RyjwQne4SIwXzHCkG05ESPMZWvnmjzlIrG9HdcMa/d7b8hKyz4aKcd02zierQtKKZHbKtAeVg67O1GYph8V7GKPQU2w2+Y8W8XudpSp/gyiosgeawQ2Hd/3KOothZK1KRTmvCeew/i4v2lXKmH3C9hBzrp2UfyE5aeRNLQmYRY2sXGtSrCT5zua2rGzoN4xciDHbVbssjJQu3Lr0rFIngPuqglqvaY1xaFmYENiHtC+xlqApsKmU46AIG1LHMJbiK0lE+K83qJ63oerLZpaKL/nJ6bHAEHcxqZCUGwp7paHMnqN4TeKGaG1Z+MLfITPERfswBMtDqMrwZceuV53tg1PcLiPxwIiwi3Xy0MVtEEMrzcBJTA1TLXtw5p8RGbSmtgGETmjlDoLJwS7tAF938UhftuKJutsFUuKU2ZoUA1fvX1gMgdjaxo8692LEjiiX00lEgb9MtxVidid7tBYCyiLPdg0Jn2HuJ7zrigB3zUDHDFFaqy1e99J/QrBJAp1CW6GCDFqGTdUs4cs2Rxa++US7CKepNcj/hAu0D4USw551CWRYPtI36ajxo3DvaGj0IlNirvG4YCP1+KszXxJG81tEIK5oKcsJkZATpPkMqDk0R8uVMjBkxbWBIxJ2Y1hmH/84+Xjy/NQ5f1o5G9emb+9YP/ULM8X1v/P3pu/veL+dg76enYRusHn17U+/7co/vj40vopwPB2BNAVQ/z+8vxfDwB++5tTtOeMpevD8uvrqezcfzsb6t34+T92Xt5Pvr92oEifpxgfX36aGoR++jxR+1q6+dtgWo3P84/47WDjKeENcfwcAzjfz9+e/vqEfEJf/vm/AKP6L9zwJAAA -->
