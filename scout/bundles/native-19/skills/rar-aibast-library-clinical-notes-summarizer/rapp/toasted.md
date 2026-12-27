---
name: "rar-aibast-library-clinical-notes-summarizer"
description: "Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a\u2026"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/clinical_notes_summarizer", "rar_sha256": "105732c05ae67e258e8c3550543c471cbb729f3345ebbb0fa2686fb0d0b8a03f", "source_kind": "rar-agent", "source_commit": "7aa07ff34c598a56e38f0a86f28eb87c66f6a9c1", "version": "3.2.0", "author": "AIBAST", "tags": ["clinical_notes", "source_summary", "medication_inventory", "healthcare", "clinician_review"]}
---

Clinical Notes Summarizer Agent — Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/clinical_notes_summarizer_stack/clinical_notes_summarizer_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `clinical_notes_summarizer_agent.py` and embedded as the fenced Python below (sha256 105732c05ae67e25…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `clinical_notes_summarizer_agent.py` first:

```bash
python3 clinical_notes_summarizer_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 clinical_notes_summarizer_agent.py   # or on stdin
python3 clinical_notes_summarizer_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/clinical_notes_summarizer_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/clinical_notes_summarizer_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/clinical_notes_summarizer/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Clinical Notes Summarizer Agent — Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a…

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : AIBAST Agents Library (microsoft)
  Upstream entry : https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/clinical_notes_summarizer_stack/clinical_notes_summarizer_agent.py
  Upstream author: AIBAST
  Upstream version: 1.2.0
  Licence        : MIT

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@aibast-library/clinical_notes_summarizer',
    "version": '3.2.0',
    "display_name": 'Clinical Notes Summarizer Agent',
    "description": 'Handles synthetic clinical-note review: summarize encounters, list source-recorded medications, extract source-coded problem lists without confirming diagnoses, and summarize referral context; for pre-op clearance it assembles a patient snapshot, cardiopulmonary findings, a perioperative medication review, protocol-matched anesthesia considerations, ASA risk factors, re-evaluation criteria and a…',
    "author": 'AIBAST',
    "tags": ['clinical_notes', 'source_summary', 'medication_inventory', 'healthcare', 'clinician_review'],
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
        "upstream_slug": 'clinical-notes-summarizer',
        "upstream_url": 'https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/healthcare_stacks/clinical_notes_summarizer_stack/clinical_notes_summarizer_agent.py',
        "upstream_version": '1.2.0',
        "license": 'MIT',
        "license_verified": True,
        "details": {'license_note': 'Public Microsoft repository with an MIT LICENSE file at the root; indexed as catalog metadata only, bodies stay upstream.'},
        "content_digest": '2ce0a9814de7d946',
    },
    "industry_context": {'upstream_path': 'agents/@aibast-agents-library/healthcare_stacks/clinical_notes_summarizer_stack/clinical_notes_summarizer_agent.py'},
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.333, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ClinicalNotesSummarizer(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ClinicalNotesSummarizer'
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
    print(ClinicalNotesSummarizer().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+1615Ljxrblr3DqRdJFq+EJoE+ciIEjAQIkSHhSreiAJUB4bxTn3ydZVW10Rzr3TsQ8zMOwHopAZu5c2629M5J/vHhDn1Tty6cXVuZYw3z58BJGXdCmdZ9WJXgteWWYR92mW8o+ifo02AR5WqaBl/9aVn20aaMxjaZPm24oCq9N12gTlUE1lH3Udh82edr1m64a2iD6tY2Cqg2jcFNEIVj/lA9mRHPfesG3SUH1nFG3lZ9HxevybjOlAOLQb4KqjNO2SMv7Jky9e1l1ERAA8P2weRvFUdt6+XNyD2T/YxNXLZAX/VrVAHnktV4ZRJu033hdFxX+UzVvUwM0UQlAlF7dJVX/YRN4bZhW9ZAXVem1yyZOyxBs/NxvU0ctGIpasGiMftDm3RYfnvD7KqjyXwuvDxKgj1dGHbBel3pPXF0avi5+1Z812E2bdtkmBlaonjYDWKPRy4c3mcAVwJRg4VNP7/OAIdgWOCmavaIG4F8+/fb7h5cUfH/59MdLkAOtgNP4dxedgIc646txWrAu98o7mFAvwKQleAZqAAMV4FUYxZv3p5+7KI8/bP7jP7LJa+/dL58+l5v3z+eX558+lBugz6avvK4H+gVe7flpnvbLxw2bT97SAS36oS2fxu36Flju49vK75KAP/75HPv5bZOP96j/+fPLu12r8vPLLxvguc8v7fD8/vEppf75l495NUXtz798l9MN/iMCAQSEAdQfv7w/v4sFE79PTePNF+Ms8u97gYBM6wgI/0G/5+cN+ru4d5N8eZv8c1V/2Py15Kc+/wR439LHB3L/WiywAVj58vFRpeXP73u01RiVz8D8+Ze/EwviKMie+fDfkvvbm+Ak8kCo/fxukl8+vLrv9w30rts3mX+/bQ0C5v9EEzD963bfDPV3sl89+59Eg8AFGfnVl38p7q8WQP/c/Pa3uv27BR828ecXIcpBJrceYINPmz9eQ+S3n8LvL3/6/V9A9H8pxnilsKeEL4VXpjHI+S9ffvvpjdl++v23n4YaRHHkFV+GNv8rmX9l19d9/mTB91k//3kt2N8qs7Kays23HNr8UdX/o/3Xx43t5Wn4/X33afNjJj4/0OapxNdN30zwQzZ2AOsPdvzl5V+AdEqgzRC8Dv/AOZtX0tl8Z50Ne39y65O6UGLz/+vJ/3v15Bld7H6vi3vWFIWNeDL168eNCQj+VWugyFuXAPj9Vf0+SbsfOH8Dnp7V4Gt4fy7z1G+Blv94mxmnefR1zlvIDC1QQmf1V/keiPD2VW7af9zI/dNWbfq04+fyax49zQSSsXtqkFdBBpb31bcNn6NfkSZel7wa9Runbt4C5anw5xIMDH4Ooi6OotD3ggygAiLCr+FZVmW0qeLNlKRB8ietQBz2wHFA/gaASEEcgVz7+DQdCPjkGURxWxXfp6fPGghQhEMA0CZRG33cOInXbwDtdRs/AoXsOQdY4adXUcDxwMYA4jcLd4lXv4Gp2uwrQO89Kn60//sQSLNnHIDdXpE8wQOZXuj1wJITcEEZRvObX7+hfPcUEFoAP7z56M/Oftd082O6/+Nz+YrQe83s12DI8ydT/mCaDQizonsNM5DgWbdJqiJ6D5/oPT0/vvHaG3F+w/Jp89aLvhFHt1Hf3/9cpEFbdVXcv1KR9WfHfNokfV93n2D4DvJ78D8GVQF/WwF7qQ96lV9fEXe/vm8F+3nlw0/N4bcB+H/+9TxQSPM+AYEZfel6EDUd/JW1vjxZq/vyjTHatwn/ZvxV9Md6+ZMObzb/qvmfht7j/tMG/Yh9RJ5DahpEz8B+/3zaHGXzaUk9+h4CQGAF6OIJIV82/rJ5a+o7+OsUgOPeRvfn5DdIHcAE4h4Mgx2fTvpcfguT9xQKEtA+Pkmyq35I7aeLn05/8ymIhRLovOnAUNmDvcNnGb1HH5/d5xN4F718Koc8//BSekX0b7vVGtArCGFggGd3C5IJsCRg1tenr0T2/P7nI4v2+sXL30IduKMMAfs+CeM9dbz7M9YBqYBmBLBx+2wpgT7eW1MLGmFvyPsn3n6pnwDfOthnzftWEP/3XV9zG+wRVp+eKQ5YGzQvgPi/9iEfNl87w6fkqBxA0/3bswd66gmmgn/f5n47hfnRy+9/AeO9JfobEOmTXp6E9KZuFH7njld/geoEKNLSVQCpCobimcMgLbsF9PLFX6gNNmyjZkgBaT8hf7fBd2jVG55/varSv50o/nj5yj7vzntOeYMJcurXDlT1HkY/ImBD8PwWg2DsawZ+Tb2/TaT3dYAlMXILFqIISeFYgJBetKUijKQjOsBJEiEJPCAoNPB9CmNiHCfIyPd9JPawLb2NfSREfNpD8BjIe4vgL4A5ivSJhfI8hIpjnAhIhvbIbYTTMeKBVRgd+TQVbLfx1mMC9PvSDJDsu4JvCj2tB9qFLmrHp/n+eHnX848Xf0s8z9dEJ7NvHx6GUB/GVV+vVahE6DmBZy6oA9534jbIhphaZApvlqYUL7l2G7ZIqxAXjK3M+4Vf2OleNLFp62RaYmKsitDiwsHxwrLiwXDI1hqbdXCUg8MXNQ7j6IrLOqRII749j5CaMuc52AnN1rJctNklrYJet9ZFhY025N1mQAo562xHodZRaBhxve5JJLs0Mc1Is9uqmtUTToQoJ5iboUNHutebZ+mDKTvY1mEsU2REyyqybN1fksCUw2NYmrHSlPZDDHLkkgWut9WsTnYV6rKCLjZO+5u4na/aaa/gk3+Xl8yaimuqPdplW1K47sXlvR77XV3u8d6U5hVyiEBMQOHrkhJZstEtIqyQ8IU6nEuEcgzDF53A8zpDPfLlKe2P5cWAiVzJiNTMfZSe4a7nT3NGR2S2R6n2miPDhURPj2BdReggH6pssWDG9E5xOtK6gT3sarw8dhJ1ThPNCAkuSXan67U5jQrQGNGnpt/tBzTHd1XpOJMsjqlEl7c5KneohkVxWqERK6pRUWSYhT10JfCKPGG9veX2/dzVJwlugoU/ESZp1nNGtFBJ+Gp629enWZUHpqJpOogOmkfFF+pgxUYi9gdvh/FJS9+ITrUqlbh2l2UltDmMaR6fZhsrYMy48mWpQmhkU0fHNsJJlAvZ1mhKlm+pLE8rT8R04Z34+hwOZkkrFht10IoqDWuW1QPBxMQ8FIrCngXPWXeG3PTOo8XMDt7DCwGhFHdGcIZDyhoXjhaJHWimGrelhxNKWRNXG6ZxeNryMpfSdFSZLqlu573Tn8udMqY3CDpvR6Kip1uluGEd826XMFWubnkjC8/lvkV1X7cxxFEqbDmm6P26vZj+pU+u8Uku9bt9M277uW+q/blThQi68Wo6ZfaeUY51pTvb5XZVMv009NhRVrtEicrGan3zuh11b877sL7VTh5zAS48wqa+LpyxS4L7+abOQhWsTWqqbFwaSXPTk4uxHEjHv12zIrmQA7/nfKNeB3p70Y1Tfa3x/OarB6u8e1ZWeQTGbh/M5LakyR3KB+ImzZhOxexiup7Xc3fj9r18ZY6ZZ94puzJc1JfGQ5mfKYTeWb6/p/b87qEaezex+1WupQCXPeVu7JFcg4IzHs/d0XzAMKypPbmNR8BzBV5SJDzI8CUj9qrAZRnvIImFUHm9rldDX4fwcjgHp3F3zHP/PjzIPcg0KM8HgtLFdKqqrYxcuWdKG3ozsL7O+aR+m+yadx7G9SjM6hxdrIexLujR3E6PFeW5S9IMj0bDdzemraWzU3f5YAe1E+gkn92padxNBa16tjXuDP0RBuNOSBc+NJtGuvGdbevQ4JwlHmL7K++H+i2Qc7gvgAJHgUOhC66Qp54BSa7YirdE8sLWTHuz+dO43dGJpRezLefYzXcu5ykRCaWvwp6w+NFpC3fQjuVR8I/FqB+R0KLOosVkwbwKKiecZf72cIIHl1e13QoEoTE+6Ns1lpBvDacx9Z6J1cM25TNVkiuU0ArhOOyqQ18uF8PvqUtCcIJvTNROVMm5qtE+lyKHvJx1LTmm4gh1zi1LHisEJcaO6HUbcWMIctKHTJ5v/s45dlEJWpsS00KkDGZD9nw02SbaVsFJ1M3pAnMPilWGqg/Oh5d5nS6txfJyMkhpE48aW5O+ldzzE35w4/URx/PeEqwUZm94u5qZIcdMyRRENawMceaSsPIlQA0H9rKVbBsZ9KPT3VBh2FcHR71j27pyNIzoLte43zfMLHF5aQmDJMy2hcKG1zXCaZ+AqEltX0OPhsKzxG0UG9XlkIeq522xS5v7Xpg9RcEDmx+5A85iMtwdE3+PlGi5iLduPTHSg1APA8koj0DxifDcdokwMmL7GG+QqTRt2cUeWZWBarT8gzGKqO4XZ7xkMMV4cKA0tmOVOyTP5CRU0fjEu3lHj3qDSU5AiJZWXiGG10DBvM3UtBMtQToLa6w3d3yecjXUdhnOEgwWJg3V7neDys/2bHTxLlSM3Fa33PWWHA5a48QNHO5jO2zk03ZnFNABd8s+7gT76E6yfeMjjmSMQZx08VEvR30lah060FR7SSJ5HO/VcK3wSY1Jftf2zuEReWIxgG4ol+JjTrIH6p46KMsz9Wg72GquV4KILuJczcNl1zbzaRfkj+bQ6IKoN/BF9hP5tjpCpMfkmteo3Kkrs71ZGYxQ/nw7tYTHeG5ODGqjbHuCR9pjJOhZ3yK15Bq0J1k7WAfp2+QG0Yk5aUa6NwR8JPFGyTSEJlCQQfdWa6Tn+lzQmWuDlkDbLz6HWe2BwPvdMIYHepxldgp4cimLPVo87v69T8kJ9Fe2WqXNwb6ZpqRqulyDpiSLpBgjB8zNMYYhjTqoSHAmka1jmt5j8VrVt8MhRMn7wazXDpSW23y5wNWtDyVTSGiV4q7mqBnHu5u5VRHD9LjitNsgcIrD8ACaATHONfaCdBcsRWmj8G9eZqWMRx6GM70bGNKNrjorZ3V+t5W5c/GqJ/mKurNn4g6OfWpWXWLpnpznENRbbeLZk9nUxy6dOMI5NVtblFWpnta0JIbFyko+jR8kez5p5c7EbXFSmBov2ULMiwIJW5OgSrVYVpc3Belm79Mj2Fh6cGJZ1Wp+6tJCenRU2Z1OiyPwwuoYDwyck5qFWjHHSG4WW8eXVodq7VbUfq08sNtJOVmXwRm7zIYG1ZtQoSjb5TK6Sfxgr/fjcrTXE89MfJcFxQ4fjJsS6KDjvNx8hYV0vhpnLq5kTt5VZ1m6yCXRmhL7ENdD427hq32lbs3sXCuxqav9Vs+vuULeRc09GBGcECPpQ8hBudh3PkVMSFKh8RKp7qiyV4FcyB2XQrssDk+LZ+rZhVfiodoDRZ1tIPctPp9LtoqxFXCmvtauVPQ2jMY9Juh8YZwODijn1Rz0XLRDgsFIx+B6vh+UFLi4x6CBbQO6UCHRMca9uaS0hoXIsApxd2QPw6UTLiEkJdHBUMIw6WxULEX7/gg72FcKTy/9JThygagRoVFpvBPNy5oTkZbwQcXXTQJqib/sTMEjxZod9lfC17TzeLzcCEs8iKzc4VfjdL0cZBlXTt5+LjUvQN0kqBuxQvIBq5KVaIP9ST/iZ8qypaWKkiq9EYaFsr3JsOa9UDK5EkVWODWSMxGSenDdcOa2RLX4Z+Xo5aiUGKeUg5ImOqqXjMMecj1JosZifSN4awAFQmz1oBMFls1aP8EeZjih1aFFBOsiRGJwKaHsuI0SnYFhQYzmtEm46rwI+3LpRe/hsrvK6oeLSAtIvZNBR3XwFIdsRm8185hgkx044J+UW0b6nn8NV3G3O8h2Rj9wL9n7V68o822aGBd0vGb5ZbnZWBXnVZMvlz1+oszSzx+Jw6l3BSKGm6Z6AXMfH2DM89bEwVFyvQFuHi9Kdy0rHFfwQ1nyxk0cKsct1oOv+piIVV29chlqcokfFkx5FtW7YzXYLVXoEc9w+U53p9oQiJZBdaSRG50hONzb+a5GXW9bEU7IFT3FCYqkx5TIs1Ny3mtzg2vFIipGq4cQvj/n9ECmcWoEdwxeuP1dQfWFKbWW7+glKNJ0dE+XDsrmuRsZXjEaunCbUidvBcYciDNLWjWkPobdjbygw1SIihmgO+W0LbJDtuQ7NggJolnXg0KKyLwM4nkrTWbEs9tuNbUjY0S8HajZYj+2VfHQB723dqQSZh3XDKOi9/ptf1WPElcSnF74ShVQ82nAak85gL7LXheVAAWH7dbtcnAe0aVQm8fB8B1XPFNL58bZpSTwNRVCSx4ttbODPYOrLuAImSsbbFX1FDQAiMxndUy01jmkmgUyryskRmXhSPxWCNjhcPEHy94Hca+qN/Nx3IZ6WQ10ap7syT6JLLRXitHqzcAl1qxmqrPnKDZjHe1Yn3DVyLPjTe0ahlqOBezyKZGUTshnD7/OuNo+jAvbrvFt6sQ2t/jo2FOzRXA9VmH7sGweCkIcZaYy2yEtCPQMCfPkktvjqXKvKJPcF55otMM1ixlrDlWO5VLEr0DXz48ZZOXjCRy2KMzPpYRKvMedsLt2dCoH2rejdeLjHiWRxCg1JGBsSIvgwT+ioCXrfIpqKW0fNPsaQrTusT2Htlmkh9w/cfegvfOg6RtAL7QfapukCO+UwZB0xHc2OSMTsde9nMCgas1DYssSBbNDIlGWpTPUp1O+9DydmzsiCWGMIPqzgKikx6jnNdjW0kqU+Dnw54CArrd5QO9tHSGnhBzhOBO7XiIo1t7RZI2hBCSVKU1hsIUuTcLThxiB0VCeeqLC82NMnXYqdvWxK2jiZNyz/A7lx9mT1ZF1/VDzeG6/6iOc8PKNuyHQtHdzG79QR1wVL8sU3yPjunKdSJBCV1zhfetgMscQpLay8zY71NYYYohUXo2Cqbx6tx3tJQKnsrVUmsMxjvbFLtvBZF0QHZXAIqmVDGTeV56H1OgeQUTTCOCoW8OxPB0IDMfAmR+6S8wReWBVr6mNx2BlHM60Rk/u6thh2GurraCSv91xa6iSmgE75/5Km/Jkemwn3y7m8a7H7Z2MY25QOqqntskhqxjfG1GF7XPD3w+acGgdvGvXCbK3/Q1EnoBwd3TGjw121rYWDilXWeOxVIrP9xbUQT/xOEsNLoaMiaPNl51OB/sLRbMoq+8ziz8b3dVtt+dExzkpY1wTT6gJu0Z3awQ8ZO+57NFfy1K47uvsJIRpeBaPrqiJWHiu7W5HTvrxrORuvGzjswtapvssMNPRzhf3Xmj9kUYqLErnHSJq3Ty4EpuuHS0I43BvV3xaquaRoPJ1Bt08OD49zJEQugM6X3FfCnJykAe6bLR9KhX23V+j8Fhv0ZJg7WkRw6UVLIFOpRraKluhzyjQPwx7M9CFvRMiGFreo9mj93hkoaZ7R+adfoOOTaRqMB/dDrO3YJhEpSyIorX19bEthtNqbinTVyPG7Q7EqVdd2fO6ldM4NOwBncZ9+SBBevMpBeJlGs5jYEzTsZK604i40MlL1Qcd8fpFyC30VsQQpyJhGgcTOPAlFepzbAJ1CsqQ5tL2qy1BF3hoIJLUgwDGz2ehtXGNhWt+qrCWCsRyx0x3Hz6Ifvww7kyVnejdIqEOSukUvWoj3InjqMDtlMK+YfvQZYEWJ5gamrWg+uwtsA6zLkyhUXi7z177cPbsnZ9oeHur9maUJPLxUEDnO5v10oWK5lkabghcB4nLK5fGSqx0u+TG6BSMg+9b3WUbBtXW7YOwrXhdAnnnHgV1PjygxkVOt1rAyrO18mRaTzb/kCREVCT3DKlH7iIjkZeOwuXe0k7rjPpiHAkie5D0MmFcb8GNeWVqVe217uzHvoyo6UB1CrkeR9g8d3ZczrCM8Bi7AzXAFGaDV/JzolHDxNLe6hNBhKYaztewiAj5ATZjjkai1ff6paGP+SUa/YjBnZh4xAHE5hLc2tq9qG56Uur+SNUDlEfOkfQxty+xblu6UCk1j55bnYQIy8c4tVchbFWn2a7SIwhXdopOQolVs6lOOdG1HXRtr93OjQsPHBadfXPcPyqSL2kfU4NTfER05DS0uwze1ktxT2pf6jmetgdeHye4WAlQ16+Os7vqJX0Exyp4h0y9jJrCeYUOJ8ZXsrMW0OsOzW+W3DFnUI5LY12LuB/crbXCu2ssUChuHPZneDmhdoVJj+ZxFJ2O3V7Pyv2WTFrKJbvMwRQF3bpn0ga5z3jWIfbDQ09zWOWyiL9jqZ2fbPNzlvLavVsEGyPOODi0PtLcJLLrMgiz6aJBQreCDqvVLFBct492GGjdu8BIyH1ADOC42XDt1hsSwQ88+CSHA700CnbG2ZvkDlbA+Hnta/3UgWMGY8IygXTXXVsJ+1sXamhjrjYJtzTv7NAzGzCVw10cjizk3aELxGkXHjQCOTo8XEeXZHbY+57oywQy/Lg9aV6YD/cDz5ZaLEkmse/o4MZg0xbBqxnhpIDWL+uSQO7uwJCyEaOoCJvSZMeqB6c9ipcBTmFWDFpsrlF0Tx937oLYDyiDmWMj+vBa7fzTuTqfDxVekvIERze9p0LVRw/NY2iS3n+odEkv3QmLb4r6gN2z6ABWOan9rYUFhih46EwBkpL8WIHZvj4/bEGZGGk8sZQQwdqVS0KBcYbEX2hBM6zDVDhwXUy7gjsX9YROOX1CPb1iTYtyJ6+fioHdqogthNzVOrgnAjOYPDFResZV+yFPkhTwcE5zDiIg96slmQujcDSXBXiDi4AoeWJbnQIYHG3L4YzT7QhNUqJvH3so2rtRMfsI8pgjm1vuIRXvtjc9owHgOBukQkCVqiATjHPNHpE4CDsFdBtT0HFUzftR4Zo1YXCWobIbu3WNhUbiVCCY/TzAh9nZOxJUca6aUdKdApUACZohuVAsy/7z5cPL8/Lm/crsv75dfF5J/F+7GXm7xPh6of56bxV54afXvT79N7D8/uGlDdInktfrng5E49dLkj9d9vz6p9+CdL/+6bLn7X7qy/sPMb7eIfbe/fkjuP9kke8XMm8inub4/sOKL2kJVOmr19ffr3afN3CvUlKv/PJ2d/ZE/n7/CgDjzwvYl3/9L3h6mj41KQAA -->
