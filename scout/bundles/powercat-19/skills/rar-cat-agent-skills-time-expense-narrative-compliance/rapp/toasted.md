---
name: "rar-cat-agent-skills-time-expense-narrative-compliance"
description: "Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/time_expense_narrative_compliance", "rar_sha256": "23c97310ed9988dd0d0c08c0ae660531fc7b8a6282546755adbf7793ca875178", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.14", "author": "Microsoft", "tags": ["professional_services", "time_entry", "billing", "pre_bill", "billing_guidelines", "wip"]}
---

Time & Expense Narrative Check — Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/time-expense-narrative-compliance/
  Upstream author: Microsoft
  Upstream version: 1.0.13
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "criteria": {
      "description": "Optional. The standard to review against, if narrower than the default.",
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
      "description": "What is being reviewed \u2014 a file path, URL, document or system.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `time_expense_narrative_compliance_agent.py` and embedded as the fenced Python below (sha256 23c97310ed9988dd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `time_expense_narrative_compliance_agent.py` first:

```bash
python3 time_expense_narrative_compliance_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 time_expense_narrative_compliance_agent.py   # or on stdin
python3 time_expense_narrative_compliance_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/time_expense_narrative_compliance_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/time_expense_narrative_compliance_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/time_expense_narrative_compliance/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Time & Expense Narrative Check — Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/time-expense-narrative-compliance/
  Upstream author: Microsoft
  Upstream version: 1.0.13
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/time_expense_narrative_compliance',
    "version": '3.0.14',
    "display_name": 'Time & Expense Narrative Check',
    "description": 'Pre-bill-ready time narratives: gather cited calendar and document activity, draft grounded narratives, recommend phase and task codes, check entries against client billing guidelines and missing time, and build the pre-bill exception packet. Time entries only.',
    "author": 'Microsoft',
    "tags": ['professional_services', 'time_entry', 'billing', 'pre_bill', 'billing_guidelines', 'wip'],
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
        "upstream_slug": 'time-expense-narrative-compliance',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/time-expense-narrative-compliance/',
        "upstream_version": '1.0.13',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'aa3f111f018ff181',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:check'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class TimeExpenseNarrativeCompliance(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'TimeExpenseNarrativeCompliance'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'criteria': {'description': 'Optional. The standard to review against, if narrower than the default.', 'type': 'string'}, 'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'What is being reviewed — a file path, URL, document or system.', 'type': 'string'}},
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
    print(TimeExpenseNarrativeCompliance().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WZOjWJbmX9H4w1RmExlsEku0ldmwCIRYBQghMsvC2FexIwRp9d/nSu4RkdmdNd1jNo8jf3DgHs7yneWeq6Pf3/xpzJr+7cubmod9MzTJ+PbpLYqHsM/bMW9qsGL08S9BXlW/9LEfLZsxv8Wb2u97f8zv8fBlk/pjFvebMB/jaBP6VVxHfr/x62gTNeF0i+tx44eANh+XT5uo95Nxk/bNVEeA/AefT5s+DpsbII82beYP8YvD6A/lJmyi53qYxWG5Aez6PB42furn9TBuwip/SngqmNfpJp3yKAZXTwrw/i0fhufjp9KfXk+CKa8A3yzetB92beJHGL+M3bR+WMbj5439tPGbpKauls8Alfjh39oqHt6+/PqPT285uH778vtbWPkDePT2fGX/aON6iLVvRnENIMr9OozB65Vfp4CuXQDgNbhv4z5p+ht4FMXJ5uPupyGukk+bf/u3cvb7dPj5y2/15uPz29vzz5zql/Jj4w/veLc+MAJg+3nDVLO/DADHceprYP9mAAbU6ef3N39watrN359rP70L+ZzG40+/vTVABf+Jwm9vP2+aHsjrp+f15yeX9qefP1fNHPc//fyDzzAFRRyOT2ZA689fP+4/2ALCH6R5svlqGXvuQxZwdd7GgPkf7Ht+3lX/YPcBydd34p+a9tPmrzk/7fk70Pc9bAPA96/ZAgzAm2+fiyavf/qQ0Tf3uH566Kef/xXbV9xV+TD+t/j++s44A7kC0PqA5OdPL/f9YwN92Pad578W24KA+b+xBJB/E/cdqH/F++XZ/8D6PWm++fIv2f3VC9DfN7/+S9v+Ty982iS/vfEgV+8g7oIq/rL5/RUiv/4t+vHwb//4J2D9X7KxmqkPXxy+3vw6T+Jh/Pr1178Nr8d/+8evf5taEMWxf/s69dVf8fwrXF9y/oTgB9VPf34XyD/XZd3M9eZ7Dm1+b9r/0f/z88bxqzz68RyUyz9m4vMDbZ5GfBP6DsEfsnEAuv4Bx5/f/glqDyh8/RS+lj9Kz+Z/bj6qz+Z7+dlwr4r524Qh6Hbz/8s4KONPbzKiaO5Fxt7zm71mm1dAB9iETT2+bHxtiMDIDSg+QEA+/KHGbsDdU+a3cPqtrvKg9/vl398pk7yKv9G8u2jqATwmY774A1MBwk++OdBOAlYD3F4o/FZ/i1tg3gYE//C0o2qAHcDK5rvA5+o3TQG62fP+Rw17Yd9HT4B+q8HCFFR5uEniOAoAIkCrp+u/xUPd1PGmSTZzlofZn6x6QbY8+QPQgKrg31y/oNMaYCbwQ9I3tx/k+XPPAVpEUwi0BUEUf95cMn/cgDIzbIIYbBxPGoDC316sNrcYYAxU/I7wkPntuzJN/z1gfcD1nsfzH/H/WErj+pkeQNpLk6fygKcf+SNAcgYuAFH5ePfrdy0/PAWY3p4h93rpz87+sHTzx/T699/ql4Z++oT8FQxV9axMf4BmM8b97T1QQciWwyZrQNy9Gwfi4FWEPr/XkfdC9V2XLxuOsTfMi7dVgiAeNj/dvjVir6w//9knXzbZOLbDFxj+TvY5zcdsCj7nDRz64y8vRX8ZXszgj3/PtPklfi8Pv3zP1V/C7+0J/CdR76h82XxvCf+0+hGcXzboZ+Qzij/XlDyMn+H38fmymWpAlSc5cNBPf7j+8N7LO3H0aVPHYOkZO89AHbI4elVbM/7hXqBKcwPaPlFfNsGyeW9MB/gbyVc/Tfs4fRJ/fZk+fG4XENPxO2/ggN/q7yHwkR5hBlqxZykamj+k7dN9T4e++wv4ua6bcTOApXoEsqPnlpTGz0awepo7xG9f6qmqPr3V/i3+7zSArd8DShArw7NvBPkCSvyYx687YBVYyP3n9Z+7b/114Vfv0TyM/rMsv2rCR3Z8VNBPz/396dtnlwbM8t/7RNBb+lM1PtUel/ap53tT+NxGvu8x/1nqK32BjKj58sziT5tnP/BRu59bO9gBPpqtV2dcT6CP/fXZVjztBKTg33fa7weKIH77x1+o8dFl/Asl8mcFedacd3N/RJH/7rYWbFufNmdT+fRjnwKZNyygPb79hdlAYB93Uw7q8lPlHxj8UK151+efL1PG9yb997dvBebDeU+SdzVBJv8yhM00wiAjgEBw/x6KYO1//aeUfObi149c/Po9F7+Gf4yUJwdQErEdAVhgeEiTOIrEEU1TVBQhERIiVIj4MUEgOxxNQjKgfAKjsN2WIHc7PwoSkqTx0KfIHUpSgN97SD9l3PKnVli03VEkjUVoEodEQFEIYEoGOBKhREgjOBb4ERbE4Y9XS5CzH6a+m/bEEey8Q9zfn0D+/vZh8e9vAbEFlIftIDHvHw6GUB/eksWjPUAuApvmrNayJzaHZNC5wMKjB3FHqS0n4sNj2O4eNyaTc2zRsFI3Iz7ciTdh4uubZIhivFOILqik0gxxtc9pJu3vApPrJh65Dh3rfU/26C0pehcmVBhScthAyXNcNGbmOg0mF71T9CZTU9WF2N8Fr1XNyOsGcyqhgwM5YxbglsUd8QWBE/La6pXB4UjakpQBZ+pdwJTEufqlNRaqg/viw7X3qFBKQ1Uqh9NjbysRgndFzza40ArqkTSRwRZkzpkaXN1mZD6f3cetPa/rNR/3PrlcT3uqKqX+ukD33UKXRL2LUIXyNX2LPeodpBwWPClKxb4K+zNUU+iW4vz1kcy4gu9WbRyam3kK9pdEzotT30h1JJ/VngqgRpNu137CK323u0sxc8vhxHbdfMwRbMfVZ0xdFaMlLNNmj5V339k+n+R3ypSxFC0Tk5BxzBUq40rOtsLJ0vxQldgZib4tMvMi20E3qHEWeSSbcsvRQOU1h3Xl5g00tMrWwzvBNn3roypoeqfrJnSpnBy1/es80DLqm2OJ2aSpSqRbbi8iJNCaChvh4ApnYvWXY6wlyrzo8GrowlSj1Czs7MiJJZ9TlcFxL9sC37nt6bLLM443hlzg4VlATjVrhGSYSycdguA7PKdevnZGwzADbbZuFrAuY2YiczUU+oaZk3uscylBTJfZ46XonTSfCBw1255nz+pSSvBvg3kuZNfrdtGJTNY7xMP7kR512ZdyxChZnjLJbt3R8yIn22sajHVbrfCawPxWSsXDwojhGc7XRC91mVxaPqfPnqBB8j2BCSUW4XPEXAJ7i1mUQ5y2Z2cMVV4Yrye4uGYI42VcKpdIlfrNnlFBpZGUei69qz9PdKaaIllOD8U9LoUtUpIecldZPaX5agaEiUjnUmAY2BQ8lVyMC6fLqtPaeb0Pc6uwxhPTd7TQhtXaXqD9qVAPEChD7qE1rH1NPOQ6PIWoUicVyuJl2ChFyKvHiwDJWtqh59a7TSs/xzyFYdQdrx8kPB00FFK06EFNcGGUtrQso85EVcMS6YJwkbTwLVLc9nelFQPSzG/OxD2yh46kyFXlB5cMFC7F2ZSXOis1Ask4eoZxPVK74/WoRNt8wXlfXDjGPOr9LKrYsduaF9I8tHzpcBCTj85CK4G13wURYiShp4Rdaz+yaTddC95gKFx2iH0+VNfWVZnA3VenMG/0s1V1mNnhNuL76GENnPpm8xeNsRL82tqGF2V3nIVukx2cIH5wjDQP61xt5JhjkfPjQR0Vicmd7nEuJ7ThlSvs7Q+MrqXYYbTE0Zw8HUGWLXI8nyZ5dPrptsbljtmr2b1n1A5hiNMuVz1rf9CJJhqCdk26BaUIgp05RBBVutXp5G6j/LYMtDQyxmU+No9TWmOJp0gCKJqDFDaVdiO6vUnhVf5YTLYMKmPWIeZx7jlvf0yowfFKpSKS5MHXinGzhjOkjkWz3EL88jCLIsEycnvlKtpPxZolM5/R9Pax01vcudjtOGNVcRQvpympoBE5rC2D7/XtfZ8bxsD1NNlaglhCLr2e/eu11UK/yErUaA0F42LZ70ku3DbnvMzJcyJsVSU7sVuay7BZUcL6HJMHn3sMXu3rqVNqJ42AtKkL2L4xfXlYyMKVrWvisKR7SRgi8wjbyQqw8XUAcWkJiQMqtseoLSirGYfDST3tqh6SyDlS2NApbztXat1tvWP0eTvM4tB3frPQFwH1etZQD4f7maycmL9TGd/gNCdT2LmWBczeJkQVP7T+lkfzvVvPcQY/iKpWMJpT4Pucp5xgYWEsGF5X2s2hdRZxUgQ04hl24VJ+zsvF2aIWuszMtr5OaWh1lYyTq0yzYqfoVb+FD8vAasQ0GrtQ37unjmsIah2s0+BS51s1U1B1ZMxQqDqzTMVZgVwD7lETUPsKs/PxozzldF/lUnq9XRsNgY3UmvuLeMp3RTWLrEs23sIIToJID4+mQqcWxaGyYaby0mVepkjYz9UkzJPrWdSO2x1P7jjgV5pAc58hQI2/3M74lTL3U6Qfaz2DWZc3TgyBO7tHXso7B4/1C+yoEl8fkKU9NhEe3B8WQoyZBsfiY9b7g95y4UCfNHZAqM5gJu52G8baOk5n1HIbC5xh62Tb+CuxPd6tAUvVzEl1v8n2HeuZQ5wqdD0rRyLbHZJFPWF1dNW1h1TtzKQfSH2lr9OKE6TrkRRNzVLS3fKKSylVEdhxJH1j6jj0LlybvS4FwWV+FOaxPbgB5XLd2iKtbl9Spyfu1lmpOHV7GkYoi/WD8khAc3Ws9hCRCSjWHhF0EZVUoO0W9i5H5ag2W8x9rPhALKvLxb3sOQdRz9TVEFlIfeju+errgS4fqyWWyeHEXiCmSEdT6e53g8GFUHbqUxk6sjhdjCO9xDnYyFQtaz2zsQQMpeTRxa5Fti4ZTxjMLDLIklALqJigrdJqliNELL6dj5R5pbb2fNVdyr2fksFiL8qWvx5gEdMYCc0tFa6yuV+xiFgv1+aGObKeF91DRmtOOHLWvdPWrXoMIMTjTmbHU0gLFxXt7Hm5aLcin86dLbWHM9qLslXOvsaq+BbpL41S3i5BXzyMoNkK6w66blMe06swvoxuqyBKtp64IdhxwQ0XfCkuBeXIrM7NcaRVzBlUulQElMAGIdc8n1KOMimalew7pws0EexHZNXU6RVq1NTbUhl0tORzrGAWfe7lvR/intp5KcTiIShZmITMS8WYswuhs1a6ix5XGn1tFuy07VyNLuw6bVlblSWhYlSx6gsyisPLOeWjU6TPYmSOQnx2HiJl5uUcySwLGoPZlEDj0qBlW2J+SW79rSQOajId9a2+VOaOKR/cTu3nsizjM+5naJPL5WlvHYQhq5ljVDPRqSvd/lS0+U6KFG2tKJtrGWjG1X3byJ18jKpzyRYnlsaYnRZMSXi8U0Z3P7iCa5pqRjMX4fzg1uY4lITT2+HFCYxrDgsh1QytPs0XomRxQ8a1R7KzzYsTFRVZLiDJQk/1PC/wPdqeoj45R8DT1ay2edDBZykowTHxIXPDLVhwSfahNsHEpLnv8sORl8f7uRTFQJ5MJnLBecSyFh3X9AjKpVBKFrRlaGpNdvKRIIrUiGUGl2qCHFZ7vNYnf/Fo7LrbTfrJlsJ25cxp9XovhE9WXTrmxNtnNOsfKInZCV0IwaLu6SMkH3I8thm62tNaQx8CXZi34fFx8oZs3aVjHEtZgl3PQkXzLh6R7d6goke/iJZy71UtVmnqMjmcuN6Lajjh5IEIQAPKtGQ4NdiiBwJWVJCfgp511meusnrLEPSmS5SKii9ZfjjlJXE8UqCBJaAo9RCP4lkU63iNvsyxQDiC0Wj2HOdF2Np7dj6ap7rxAOyX9LhnL8VBF1khj1h9TzCHgxg3J1abROuqsJVNPVQUqTlFrDQQoH1x4QmSP3Ajr+xXO9Moxn3YkMspjrpQvi8fW5x2OEY9HmsXG1ZsEWyhIo3scuycpZ3JsDfqJbtCj6JapLvsc00USQ+utx14xIpMnbdaecOQ/YOglv2B2w97FN7hcrhSR2pJV4pYT7PC9q6mYg1tCW3p7IUq6sacTGyVsHnxGCv7ye/TcOH41bygRDEQKMQqzOFyEBRpgPyjPJ+bOGt19KA5sxXTNmPV3USzsocX9vachGFqdMdb5pN7XmwpZCmtyTnLpnu2xAZZlZzRnHN4K5jMHTkzQp2r3hKJOF6jrX/3qSuuZ2bj4q5JC7sz5iNNITcc0aUsLPQ2OZMt11cJ2eFzce3jXg/4x+4c8OXOgZLhwhI5QTo90hoYgawMrsNdTw+jEGF+78c7NVDWfr1pjOkzHoa1EXGPzn53sxc6p+fY3LJS2jC9NtfOoFQTdCg8F64wkWhSTldX3kKLSxVgtRiC85uHqwTpDSf5TNNnBHJA0zoR86I4CLcUxKgapyayyhus91A5GtYAaXxx0Oj5QT/O6ByADV0odoOaleWgHrY479TdthFRcDAu0svMwtegMrkIw2BOi1LbZmb+DvZ3LDhEzYrNjCB1Ie6XVIRxxXxFDgRTR7jmC4Wo9zXEarKXmcgltQ6IDzfjAS8zKbwajSKpQYlz6jWDbDUpnLtdMhQV4mR5rawj0tkT6fPrIIFWZjmzj8Muce+6GKZr2B4z8kR1Q4rTioof7pcGtFM5Fct77mrDDxIRUPzgWLaozy5PpUx9D06OlAdEMNnVcO0ZvCetah6hbr2LD+3ASYZwF4dJvAdd5Wd0JM67SwXVbdIH0BCN0mzjzEh5sy2dzCRItyeYncSB1MhddgS99zhGRKFf9IO479dh9VGaVHJML6ZadDhyoU4XlQxuJglCwXEx3ZN0Ts8viZFu3e0YZD6LKOEVSYaj2Nl3qQBNKTijs+gpH6WG01NvhhXktBRTfmLJye25igyHuyUH0oOS16PKBrE8DJd9dzyYJZk/Hn5xP8xaZRNRwMYEaDhHqzd217tbr1Bs5iKZqk61u9xUTOsud60LYPOad+zhouKWvThXTBMy5IQ4aA95Z8F5EIXkGfC20yW4kSX7jlfrATf4CBygJYgqAv3SlTd28BQ20Bp5Nq5X+lpuy5N7Q7jtQIsClWT6rQh2yhYN6Kw0pNO2oe86o8HsVsO2V2KZmB1s5Hxjo9ShnykkPmCK6m+piM/11NU4Tyt6BE8uexNsBM69Sm+Dll2jSeb3utasotgQ46XRwntMyRTT8WnabQniSg6DqO0Z3SkgVicGZz964JRoHPfNg/AIgiBPN0kkhXhr8nMxzo8S02rQUriYoctQrV0h67BDXfzUyXa9bHdUZE+75hDpxkje4QExz8RIjSl06xUDwrJ2KKMA1IROsenDfeUIeplliCah7Kyt/qW/LIKLgczlOom1icrrdciFz84UoKdIQjwNfbR15vUTgnc6ZyWobh1MT2k1Nr8gbMD3mkQv6gpVixCqLQeOOZbRy45MDxoxTto5ZY8uicoLsWLnc4JD1MwOV0tZNZvu3b3UIQXOGacoC9nzVr4m87Ed2cduoXKed9aWVy1jUNIDZDjjpSBYiQIllKByUCnJPdTZV8gLlORIGVemGvxsKO+92Bo7Gx+cBKPJUYomJlhTIU7y/HyUEus4RDNNI2KBXeMH6ELlAubObOXBJ5jeFXBu+2PewWp1iu+KQ+OiuzMpP06tAkbb+nTwVGsumh4vKOS63JVbeCdlET9cNLeH+QNq30qh31NG/1gFh2IzsJmf+WP9mEQ6Cw0uVUjLa9GtRcXmDNqZ8WL10xpdZrk/nEXeGcJWgbQ+u9/g3N8TFo4uj5iWQ6+R/UtLzKdEvqQSDF/LGrK76zCN/twYRw3PslVoH/oluOX+omsuOPIII8UiU1+rS3P0SWP/qA7eaXe74wOWO6DCjG62w8htnosGHWDdTByKNlPzeDj5liGn0TKPN0br1WG4OS0aGaQ7hzBSUiEhRNtoL1D8Urnz1t9vMQSv0CNedoVeVg/eoRdD6UN9nTCtXY/bRFDv6O6wQKCHiEQ52UY5nkXglGErtCwlOc8MeJo+nBNKaYnfa9D5viIianqmeDjsrAEtEC/27xZyb7HFcnfxNUjK5YJxDIIca1Wfev+8o7zQXWeA9q5AeFVmO7dST7J5vWr2sWOVR3eeqrulQFSopRLos5xtmGO4uLqT6AXNiWm4nbsICM2CDuISRKM+CLSglw1e789H2kzYpTH6A6dAU3N4xBDfbyFcU+NpIG+7GLHhfJAuTVsdRchJeNmFUZ4WFSlncoK5rAohrMvxRlGszdM7VMdHpJ3Ot84gEKEPPbiExaSY+FUxqXi/o7pVi7w+6vlke3W5WZfX0AgyzMDcVEfqB49rKZncrkdMhqHxbPK+1g+jjJZqDKtMLcSBXNQPdavQ/P0QPVCmgkzHkqRU6SIbUrHZdRh2T6P7x+kWHVxbFitDcx3tLt7NU+7rW5SUd8vY3HYM1ulFCp3dHStVgzOBQ4EfbRFPpODG8LRBitYJJgRozBo/QXaFUay36tFTq23GZ9OyIvKuETTPbvtbSLOTein20/PLe4R17QFx2RXXQqi/41QC8VYa6Uxn93Cb9XRTrm2k9LgNHeOpWaJpHaKMNRVU72jQtG4P8Kx38tWb4iJlGObvf3/79PYccXzMl/7LwcH70OFzuzy/tv9/Nj14/6L/24T5NeWJ/ejLS9aX/wud/vHprQ9zoNH7kGSopvRjoPAfRyS//Jfjyuf7r/nO19cs/DF+G8WNfvr8edZT4SQehtfg7OtzRpGH8fCcBb30fU5Swc3Hbw3eXoOMr8+7Hw+//vgBAng45+1T/4/JJ1Abf44+t2///N+vUw6wQCcAAA== -->
