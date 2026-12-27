---
name: "rar-aibast-library-procurement-supplier-collaboration"
description: "Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/procurement_supplier_collaboration", "rar_sha256": "4b16129225f94cc6a657e0663c5a50e24e62ea79793e4d0f7d526b8758462e18", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.0.0", "author": "AIBAST", "tags": ["procurement", "sourcing", "supplier_collaboration", "bid_evaluation", "three_way_match", "energy", "utilities"]}
---

Procurement and Supplier Collaboration Agent — Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py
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
    "constraints": {
      "description": "Optional. Hard constraints \u2014 budget, platform, deadline, compliance.",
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
      "description": "What is being designed.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `procurement_supplier_collaboration_agent.py` and embedded as the fenced Python below (sha256 4b16129225f94cc6…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `procurement_supplier_collaboration_agent.py` first:

```bash
python3 procurement_supplier_collaboration_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 procurement_supplier_collaboration_agent.py   # or on stdin
python3 procurement_supplier_collaboration_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/procurement_supplier_collaboration_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/procurement_supplier_collaboration_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/procurement_supplier_collaboration/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Procurement and Supplier Collaboration Agent — Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a design capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py
  Upstream author: AIBAST
  Upstream version: 1.0.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/procurement_supplier_collaboration',
    "version": '3.0.0',
    "display_name": 'Procurement and Supplier Collaboration Agent',
    "description": "Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch…",
    "author": 'AIBAST',
    "tags": ['procurement', 'sourcing', 'supplier_collaboration', 'bid_evaluation', 'three_way_match', 'energy', 'utilities'],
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
        "upstream_slug": 'procurement-supplier-collaboration',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py',
        "upstream_version": '1.0.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": 'a20f20c288c88cfc',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py'},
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
_SPEC = {'archetype': 'design', 'checks': ['Constraints are written down and the design respects them.', 'At least two options were genuinely considered.', 'The trade-off accepted is stated explicitly.', 'The riskiest assumption has a cheap test attached.'], 'confidence': 1.0, 'deliverable': 'A design record: constraints, options considered, the choice, the trade-off accepted, and the first thing to de-risk.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'constraints': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'subject': 'What is being designed.'}, 'refined_by': 'rules', 'signals': ['word:plan'], 'steps': ['Write the constraints down first. A design produced before the constraints are known is a preference.', 'State the success condition in terms someone else could measure without you present.', 'Produce at least two genuinely different approaches; a single option is a decision already made, not a design.', 'Compare them against the constraints, and name what each one gives up. Every design gives something up.', 'Choose, and record why the rejected options were rejected — that record is what survives the next reorganisation.', 'Identify the riskiest assumption and the cheapest way to test it before committing.'], 'subject_label': 'thing being designed', 'verb': 'Design'}


class ProcurementSupplierCollaboration(BasicAgent):
    """Design agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProcurementSupplierCollaboration'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'constraints': {'description': 'Optional. Hard constraints — budget, platform, deadline, compliance.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being designed.', 'type': 'string'}},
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
    print(ProcurementSupplierCollaboration().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WbObyLbmX1Hvl3JdXGaefONENBIgxCiBBIhyhYN5EJOYUcX5753ae9uuOl3V99yIfuiHxg8W5MpvzStXxtq/v/jjkDXdy+cX7rDlrPPLx5co7sMub4e8qcFnc6w3/mYc8jIf1p/6Td+MXRj/MjS/tP66CdewjDdJ023qeJib7rap/CHucr/sN0nXVGBrv9ZDFg95uOlrv+2zZvi86eL7mPf5k8U7HSABW/N6iGu/DuNNW/r1x03ot/ngl5u2a4o4HPqNX0ebfmjCG4Boy7jO+6yK62Ez50P2itHFYVOBT1EcbbpmHOLNh6Tzq/hVtigHy8PGn/0u+rip8jr/BVC3QLinJBugRdPG9WZ4bu9+fmUWl3maB0DHfmzbMo+7DdCgG8q8Hz4Cgn6Ou34zND+W72Pc/4te7RgA+gxIZIqnTeuHt4+bOc7TbACfghxoFDZdXqdvWvibzq9vT/G/qeI/8T4CmC7MvowYglHAS/HiV8AC/cvnX3/7+JKD3y+ff38JS78Hn16OXROOXfy0jfUu2a4pSz9oulc0AAAMnALKdgX+f763cQf8WIFPUZxs3t8+9HGZfNz8x3/cgM3S/ufPX+rN+/Pl5fnvGR5PHYfG75/qAI/5wWusfNpw5eyvPdBjGDtgDxAKw1PNT287fyA17eYfz7UPb0w+pfHw4csLcMWbrF9efn665stLNz5/f3qitB9+/lQ2wPgffv6B04/BM0qeYEDqT1/f399hAeEP0jzZfLWOwu6dFzB13sYA/A/6PZ830d/h3k3y9Y34Q9N+3Pw18lOffwB53xIpALh/DQtsAHa+fCqavP7wzqNrprcM+PDz38GGWRzengH4b+H++gacxT6I6Q/vJvn546v7fttA77p9x/x7ts+M/O9oAsi/sftuqL/DfvXsv0CXeR333335l3B/tQH6x+bXv9Xt/7Th4yb58sKDfJ9A3IGM/7z5/TVEfv0p+vHxp9/+CaD/SxjrtUg+Eb5Wfp0noCR8/frrT2+186fffv1pbEEUx371dezKv8L8K7u+8vmTBd+pPvx5L+B/qW91M9eb7zm0+b1p/0f3z08b2y9Bwfn+vf+8+WMmPh9o81TiG9M3E/whG3sg6x/s+PPLP0H1qYE2Y/i6/Ofi81pDv1WgzZ9K0IZLnwTPgoYSm/9/zPw/eMw8Y43b701hz50FfiPoZ/P6aXMGvMLmaUKg42v3AFz26pwhy/s/nAAb8PYU7Fuwf6nLPOj8bv3PN8okBwq/07wFEIgaID1nvuIDNwFFn7j58GlzGABy1+Ug1fwv9besAsbZgNTsn3Ytgb/AdmClbwyfq98kzfw+e77/qLCvmnfR0/5fav/NfOEmieMoALYDUgGI6Ft81k0db5pkM2d5mP1Jqw1A79Yn/gYIkYPoAZn36Wk6vQFqAnu/eug7ef48EYEU0RgCabO4iz9tnMwfNqAI9psgBsfakwZY4adXqE0VAxsDEb9buM/89k2YZ7S9C+hvwHGTp/Uf7f++BPLsmbyA248ciAcfOBxYcgYuAHG4vPn1u5TvngKiPtPlzUd/dva7pps/Jv9/fqlfJfRfU/s1GJ4ZD9z8wzQg7rvqLcVARbv1m6yp4vfwid/z/tNblXsro99l+bx561HfKke/Ud+/f6jysGv6JhleC9Plz475vMmGoe0/w3AK4n4MPoFwh7/vgP08AJ3LL68S97+8s4KDsgngp+bw2wL8P/+a7mnZdP3aDyBierj9Ufi+fsvUr+Efi94b5b9D+MroU7v+SaM3D3yzw5+W3rPg8wb9hHxCnktqHsbPMH9/Pm+0w/lpVzP+ERAAsAGlNH/6ad0E6+at9e/hbyRAjrSL0yfxm0g9kAlkAVgGHJ8u+1J/D5r3hAoz0FrG/UfgzD8k+tPhzxB48zCIjLpuhk0PluoB8I6eR2waf3p2pk/B+/jlcz2W5ceXGtTVf6+lbf1nDQbx1T97YWBkcGgNefz6BuoAkPJZ+l9f/3zJMV5/+OWnjeQ/FfhB+y2HgjECreLH54ExPLvAjyDd/Oh5JIPjAxT3Mn+WlKf0w9o+xX3rdZ+n4/ej83/n+5r3oGBFzedn+n/8dh5961ieXN56yCdyXI+gPf/12S09lQWk4L/vtN9vbkH88ttfiPHePP2NEPmz9DyL1VsViaO/UAWAvJ6ooEg/xfih1w92zRuPf76KN7zdJ35/+VZt3r3yJHljDXLoF3AqjQMMohYwBO9vUQbWvmXct1T7r3PmHQCUR4ykAAIRoBSKsRhGJiwRhpRPkXSMUBQekj6JxBgRU1js0yzN4jERIQkdkRgVMDTJEGABZQDeW7B+fZ6Q+VMo2vcROklwIiRZxiepGGcSxGeoBGNisDOkqITy2RD9sfUGquu7pm+aPc3YdnEfd9PTjr+/vCv8+0tAEYBSIvoD9/bsYAgNcFctltaBFvSIzFl4E+YmPK+URYyP3mkDqbh3+yGXda1zyn6bnnyuidITH/LXgkeqTuVJsV4PR9JKrnS79Cl3UKxlIC+01hp3p0FOx6Rl4DGqGY851DSBwQkheHEtLnFu6/tBNQbJ8xXNUYbLbpojLHOzInwoY5g+lMCTC5DAJKOG9+JkK6NRi3S/rudjLBbZ7gyTRE0UjyEqytL0RZQLghOudVe8yddyvcVmqtoXUqwMvJkkMe7I8aBoaxVJlufvKlFx7IzMedy3OAilJIXZc8VSjUxFyJqoeOf+VBUBxVYBajuJm5b4ve8fXVSpA5lMHiIsgm2Vvc3o41G0HFqBHDaBj8HZsVR+AKu10Bd9Nwsydu10DxcSSlZaSL4FPh0zNcFzXURO/ORti/h+Vlq7OSoe30x5xqcKgp7vVdIP2qEmAlpQzifZV+fjAtEzc3Cr2hC8Jj9ffKoIstpZgwOhO+vtPHrm7PnLrV/1I3F4VPRRxUIswh4P5CC6/W7njOWJxnzxcRO3wbRdff+eW7J7WdfsiOA7m6K3lzgIbvVlvwhrTEIy6/VK61XZLeojXoUtHV9v0WlwFSalVg8Wd4rClWrvSXuCxz23PO2pPOXV46AfjvQBJra4WBwCfTQvsxSOU4dSMuZp1EBIXIBeHHtvw+WDOJk8wVPsdUAbh7oSjMTS5bzIYp3VLYKU9fV8vWc+sQqxE5y9QjSbhe+9S7eydAvFJ3ixQ0WsBloXUpA4u+3I8TSzhhqT67120h+PeSUTBkkecMTSmDKZjLmoChWqve05JDhC+OUEH3kWZ06lusWUe2m1Sh0fdM54mJNyewiQEu7i3L1aJ1czJq0sxxBH1GxXlXa1V676mdyWk642R5Lz6Z23F7NbNkP30cbLs6IUtdqtxg3LZdPyKsGx7P0t26Oms0u57Mqj8NoUWz5fAq1hxupyLL3buruOa5b0xLI6eCnetK1uk/al2c0SV1RBdCXO7g1vrv5e1c3q3G2pVNX6aHdKG6NuDZSam0S2dawRHauvLyTHlVi1FtxNWDg/HeuKdUNgtb6z0f3Q88TWJKMEvgmXq3uizXDXVNRZaEhnZ4r70Xa9oj3lIl/oCndAmkA+tKuRNlAs0RM+xZQdJW5Ak9R0jqoVFioMjt2EdOdtapL+ic3FMNs55TWH8N3M3dgsH7GDdkEY+2S3w2nFpXScRRIVFmKYr4e7Mgo9cZyQW1/zp+3OXDkZW/hbqkSmf7AwQbpvuc6yOzNatopvnmaOkbnJvSysFFQ9I4wCDGe1NNW6LXtb7Ex0+OmeI5a/1oXonvfOiSJv8rw2mBV05F60PRMht/u0kyJhP98811CmwPQIvAhJ8mAomFXoV8D+yMqkK7ipRgq+n/TsbBbz45rb56M2dFeJOKxXgT3Y45VizU6od3Mt7+Cb02eW4pgDegs8/BzO1sWU+KxSMXh9KEJ40ScLvQ1lBvWSOY31vuYON2evXzp3FAjoZFb7QrAhlmmLR5FLO/XKbs+BNg6hdBSXKeB3pdL16KG/4UhdqdFWMOpTuSwBgxXavKVJKDnUUIjVZxotkCRArVtIGtM63zA4ELu8wC8GsUo2A/n82ZCYx5XU6x1sTUe7UM4jCQWxUar3h0PJVr6nEtu7k94lKa96wJV1iaJtM+FCfESSgbVkIj1Hk22d5YbFkjEpKFjGaze8s3tie+W77cWTocgxMBCPjS2odsxl3jioa7Z41+BEuHu9FztJiCsma93wuudF+RFZvCHy9rScpWu1ohN/GW3O9h7bO/UQkPN+HQJqO1s3ONaGUgprtXXTgS7QHH9EJpfHt0MjdIbj1duyZu8ulnCOukTTefHd6abwqS60UnLj6I6khXXlHNpz8d2yWnPW+MjYuQicsEf/DIE89OnbCZm1TtP76M554LhijiaFHpUasS0Nkw5EVjMwUZL5VqIcJie1O3SVdeShqtGsDA1ixZVlZhL1KJp9r5d3glg1YhawMWKsaxFSCDmutJKfJqc6sMyM6F5i0rBHR1zqIpfKw2Vtn4dhtTvLsmgc4hgiWfOqgaN2d1+RmKJbDzrkq7fdjodJrfvxSticCkO7nZAI1Kwqajd6uCPtFOSqLSpTDKkwcMKpxqCeVY29cFs0IcZPKnIXFTVE7TZSrsIt71Gz0TPmIvBZPwcPabfvdluVX+B27Uk8gB4UGStug+wJd0FGtTEgRhI0moslkxk6VAfVL/L50Jvlqj7fS4fQ9yV6gkw/qCMLYmtZOCzoAMdX6OJWEyJtnYpn/dPYx7aoVCE0Ix7/2A70Kehs57QSVrMquwcpHou4s1fRXk1tO63MfvIZxHSNK+dqVnkiK+12X4gYpzGyHTt9pdHS9HYMvTCe0/drt1xEbs8z5FhtD/rU0mPrGJfFDvQTcqfkBuMRxFDmPQ4aD4tNOhGCcpGG6Do0k8E3QSUbmFpstheFlmOYuahyX1iK2gvLYZQgqjTZe68IiihXd5NTw0qRrDFdTFXhHMFm7rztFzp/wnJL1KktaleFBd1jsbJ9Ac73lcbtCQ2qib00Lf09XIz2pA3p4ZqrQc0c8AU6nw0jJPd727yWRUYeE4ZeT/cLOBVoRSl9sjKErcwY3ni4nw5HrPXnJTxgeh2Zu22GjV7DWlow+frjct+XMi8qw9niE79/iCf9po/eDW1Qc0cq0vaAQeMhXEwQ5LCfyUc1jU368JAqtLPE/hjFu5gSsG2gzJA8x1q4kMxNu+WozBTJ9VY6WToBa6sSVeiX9tRWpj2B6A7YGSmrcXGVw/W0FXC9kKN5PXFIVRc0eWSdqeWtWfbT6/0IFy2Dnc4KheMBUdeOGzbhMe0L+jHGvj9FJ8elKxNfH2JeWvQQGixzbhlZjNNlXUWQ5p5rxwMasp3mdycQvga/2z/2WG9DjnNH7sx4kxPOupRl6AYMNSbBFLr0unOcaX9ei2uMJYjzeLh8KMhjeOFPUXLbxrJilVPQ2yjo96K0cAc1UG70pQ7Wea+N98McZ36GeOqt22tDnyOFuL1HvrYqsBGObT735M3T+GCQKs4Z5pkPCk7RedfVZdC/jdIkaDvO3rWLqV+UhXtc7/6D9brdzpbbe5HieUmP5b7hSKnyT1NwbuLlqNWuv4h7co9c7vPKsfLEcNp6EOW74HWoo+2UE79u7/cUSWYGwbCpFbL0opzd1uVqxjIqe3sYA88p9+2JOhTgVJXh1vL59KBe+qR18/nuxIF2F4/isBWrB4xdbFMoDfMhwTXRLJ1pYl47W0OBSdBuG1knwSLOPsYp2XDaUUndKpnbFvv1rprMvLIm163WwT6c2hmrQXR1otLUD/Vx8NqDRCSX29EBN3kdFHybP+5CPU3p7XnIit01DEs+qvNmZLCZHanDPr0WqyWo5ukg33q1yekzmVae33C6kHW1j1x6reBjeC/Up17VfSfS2p0QM0wWuzUNiSnaukGgKnQfEo3eolmV1bLVqMOM4LeODr1iPWgFfr7tG/9uBrc8opVHduoqzXmomHRt7i25r6S58P25uCAGoixWuH9kiOntOYGLR4a8HKzttON9mb4GN+saTTgLEfH9YT+4awguZzsSSBRqOpc/LkbPPlRec3Y7E/Uy62ZUknnHMcNfvDvPyyS9Ne97u0Z2oRZQE28MZKH44WJlJmPgJ959xJx22zGnwJioAfVBuYB0T+qvu6NVH25nYdKGJAk8I15l97bv9L3MQNfWMFu+ZAfHQ6eGaeijMvbB1kIfyVXHcJw7MapU57ppdRG65VgxzhZXMmiU3yP2snj7aR1a/q4LfHIT0nxWjdoLm2NlKl11F+mgQbQLfziPENxvM3mMtGosg9p9JGztkfCkQYLa4eRUQS0mzXRwVuxHKCHjnnTj0jYA3Gm2z77V4sPAl1TeYWYELi94nVjBGVX9a3YcKZYG+YBNhk9BuGri7M1L4RM2DDTKPiTfulgtdTbphzspfmG6awSancmct/7haImT73bxsUriAh0leFgyn0THoNnepj2TJkZbgRZCFo730GRUK8YiS04P1Opbu1kj9DuD7+UrscuOIXHsHwYHzYYgpeBaX12PWsi4+66myQofEj2n/YNbEkh9YtxHV9g4aJLysZYCl2xKjQrpqcRPZ5RoH948uNrAjkh8v9rdck7dENwcrcfSkUGOBfzwiJsL2Z4vDixMlCjmyRJXF+ShaAdlv0f7/BRdj2kg7y74PZEY68ZjKuNbj7OPD4+p2ubBpVdI3BtQerqeEi7VnaaWl7CYNCecH8oiZ+yJWXvYhY9hLU4rlMZxzsTUKKbwloVgdkVdjM1lkWFmVSQxxAgOUahLrIa4VXkpfVhkHfkAURQxYM51Igscvbiq2zFOcUUM/ZLUd2q1YLSgHV7YlVtmzZnkxAu5eawLMn3ALQXqcUBVsqDY3XASSyGxlq5IV6AerayMUTqdi1rezKqrY0heaS8kvd7ZpRAYIwE9E6hRIqQ6hDsNO1zQcj1TI6+4WTsIPkT93dFuPrQ97Lf6ZTkeT+e87lvbRCMdMrVdm9I3MiFXWgRFE225Cs4R+czdCK837kRZENm8IxFOceDetQ8acbnDsKuiBJPIpcCdMZFpPIVxRCHeUfe9UyyUNG+JzGSpwFGKxr8K+2OGuKCtLuDoxtuGHyWtWqAoTLQR4jGis6cfbTB0vQ1kj4wHKnSLsSgJLTYGdnkUD6LJpZPAQq0jVqQ28RliU1B3gydjKvd0uZOEfQSjYpdmsk7qcd/d9zBPthdyItgGxlg4Z/JtipdZj7M73gggPAiWKW57vTtTxArLsZ5MWweNVV4wBs088ojrSog3uhxGxtzCR4m+ZyF1LrXzyhGFRPgUtYJ7zU2b9vFONnnbw2jGamwU9oUYLkBjl6LrNUm3oGqjIAG8cqDziW6mqXXs6czMDwLG9a7GlXjaQ0uPbRdG7UW8pdJ29Ak8OaD3LXLGDKoa8QRLYumSsEbJrniE57HZxeDWSzTEso0oroVSg12ilR5kCFF6Q/C1FkW7h56da4YSTYy2vMGWUItGKOsm8yUJS9Sa0wwT3qCg2d09/eJ6gi4r5dYx2BqXGrPWOgjtKepBIU1Sk2hqa/Ntm0XQWWL9m2LSWYEIhzM6OFAraNfkbpoUOS3y9qKfjUhOKyM8wELZ3IjBqO9pUdxP8ILJHT+tRTjohTL0lRHR42zLga16Ge5wK8xegBroXWKK05nYuYkhh0fQNY+nJM7daU5hctnttSNCihF5CsBFiNixGH4Et3GEdkzobt1YY4/QEzOqBXxieVsdQSud1Y5gzWUz4AWEJFY/jbKHu6Bj74POhdxjVejy4mzDuCjqVSXhqFONhj4r5zXit3dNYg9RUhmTo+xuLIauiVZWSe6W0JHKTLWwRVVGEhVHgwFbUYb19nmEckMxWccLsj07GX1OJ4isk9pMZB/iRa+caKu38HTEs3L1jvi24M2BlIR6ZHNLmpvYt+jH/X5yYvxwaM/YBQplqN5BDyOhbYmDWBbJzQJmisj2jsmVah5buROjg1SdtOXq2tycP9REvHlQcGZ8mGGTGN266MPy4p69i+vRyU7G4hCJfIYE22j69WwiI4w3oTPBqL5Sl9Q/BuRUxOUpPpKyJENXLyuwWqVUqzySj+2x9/iKIPeBsh8zirzI0+PI3h+DcInMeIGu6gFiqaLurJYnyb5soXOtuKCBGwpOj3bXh163Y2nFFK7zcGPNRkNuH0h6FWVf2gmWwl6hNjUIrby3ITLBdCzO251RGER/ybAgSFye63Nc3M54RjcsXPgPBa+PLh9k/KlYLhFtirxGHQlD3LJEYyVoKcDn+jEk9B6WdRSvYyxA1qRfWCYq+76Z5GN2oyVGhiP9XIKefE5GZJtCzC4bj2k447G3THSi0ns71+iTw+L1Eix3DEKN670uYEmSQHV2fdxfzpBELRObJ/iWDTGG2e7GuVsstroa+F2z4wMct+4WnBE0fHS70U3t5b41BAwnQoJQWI69q6hB6ONUpaftRYUffoRUGEcdCKVs0+aA4Czo1QIjGIsgjsJ2p2Zzna5OslJ8lHamndfd8cy0Ut5nWJQRt4iaR+PO4Ue5GA7DAiVFxGACZ8fNMtVZjbe9w+sHpi4vYSPF+LKt3EW6jd4DXHMXX7tUuV9VszgYD9OXjlf0wYzwcWYZJk9D4zCdWzifxblq+9G19lcEhjIEji0E2jn3qy+QVHDSMWJCJkrVrJE70BzH/ePl48tzpvU+mfpvTPOec4H/a+OJt0nCt3H262Qo9qPPr7w+/3eE+u3jSxfmQKS3KUxfjum3kcWfZjC//AH0l2+gv/zrDKZf+yGuvr4O3pfh2xRv8NPn36r90VjfhiTP4dJzPvU3M50gj77Gk1+O3z48J/Px19lfv1b+EGavk7HnGBb8ePsDkufID+j0PhIFquDPmejLP/8XZyr3DO4oAAA= -->
