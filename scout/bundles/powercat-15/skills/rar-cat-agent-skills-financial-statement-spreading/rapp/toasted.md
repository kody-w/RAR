---
name: "rar-cat-agent-skills-financial-statement-spreading"
description: "Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/financial_statement_spreading", "rar_sha256": "018b375b2e685ac01736ac1bcf030a789a8f4486337e518e0430b70d89a3e56e", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "sgshaji", "tags": ["finance", "financial_statements", "spreading", "credit_analysis", "annual_report", "ratios", "excel", "xlsx"]}
---

Financial Statement Spreading & Analysis — Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/financial-statement-spreading/
  Upstream author: sgshaji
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `financial_statement_spreading_agent.py` and embedded as the fenced Python below (sha256 018b375b2e685ac0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `financial_statement_spreading_agent.py` first:

```bash
python3 financial_statement_spreading_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 financial_statement_spreading_agent.py   # or on stdin
python3 financial_statement_spreading_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/financial_statement_spreading_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/financial_statement_spreading_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/financial_statement_spreading/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Financial Statement Spreading & Analysis — Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a analyze capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/financial-statement-spreading/
  Upstream author: sgshaji
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/financial_statement_spreading',
    "version": '3.0.1',
    "display_name": 'Financial Statement Spreading & Analysis',
    "description": 'Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations.',
    "author": 'sgshaji',
    "tags": ['finance', 'financial_statements', 'spreading', 'credit_analysis', 'annual_report', 'ratios', 'excel', 'xlsx'],
    "category": 'devtools',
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
        "upstream_slug": 'financial-statement-spreading',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/financial-statement-spreading/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2e6535af72105813',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio'],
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
_SPEC = {'archetype': 'analyze', 'checks': ['The question is falsifiable and answered directly.', 'The decision threshold was stated before the result.', 'Missing evidence is named rather than silently excluded.', 'Uncertainty is quantified.'], 'confidence': 0.667, 'deliverable': 'A decision-grade answer: one-sentence verdict, method, evidence, uncertainty, and what would change the conclusion.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'data_source': 'Optional. Where the evidence comes from.', 'subject': 'The question to answer, stated as a question.'}, 'refined_by': 'rules', 'signals': ['tag:analysis'], 'steps': ["Restate the question so it is falsifiable. 'Is X better?' becomes 'Does X reduce Y by more than Z?'", 'Declare in advance what result would change the decision — this is what separates analysis from justification.', 'Identify the evidence available and, explicitly, the evidence that is missing.', 'Compute the comparison, holding the method constant across every option.', 'Quantify uncertainty. A point estimate with no interval invites false confidence.', 'Answer the original question in one sentence, then show the working beneath it.'], 'subject_label': 'question under analysis', 'verb': 'Analyze'}


class FinancialStatementSpreading(BasicAgent):
    """Analyze agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FinancialStatementSpreading'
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
    print(FinancialStatementSpreading().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+16WZOjyJbmX1HHw1RVk5VsQohsu2aDEPsixCIElWVp7CD2TQjK7n8fV0TkUn3r3u42m3kbhYUJnONn/c7x47j+ePGnMWv6l08vQzpk/i1/+fASxUPY5+2YNzUYN9s+9qONXz///XIZ4k07BWU+ZPFzpJ78ctP0m7we4z6vNkle+3WYg8Fh9Me4iutx2PysH7kPmxNjbMb4MX7YXBXz+pzEmJdfNgm48OtlAyjzcdmMSxt/AOzCcoryOt0Efl0Mr+Lzepj6uB8+bSq/3YxZDP77OP5RENCi2fjPkTry+2gzvCr/YdNP9cYPw2YCMgDPMY9/baZx+LAJm6qdxnjjA2GjH5TxpveB4W8Cxz6uI0D0vI7iMr/HQNOnvtVU+r9GPRioN+wjjMvN3PRF0DTFK61gqcqmj9umHzdzPmaboZn6EPjNT+NNCOQ8XTt8BK6OH37VlvHw8um33z+85OD65dMfL2HpD2DohfvqS/OrhW/BACaAuaUPvj69tAsIYA3u27h/qgaGojjZvN/9PMRl8mHz7/9ezH6fDr98+lxv3j+fX55/BvDMqysbfxhBREO/9YO8BJH4uKHL2V8GYMk49fXw6tceyP74NvM7p6bd/O357Oc3IR/TePz580sDVHi19PPLL89gf34BUQDXH59c2p9/+Vg2c9z//Mt3PsMU3OJwfDIDWn/88n7/zhYQfifNk80XU2eZd1l9HOZtDJj/YN/z86b6O7t3l3x5I/65aT9s/prz056/AX3fEiEAfP+aLfABmPny8dbk9c/vMvoGgAJELf75l3/GNszisAAJNP63+P72xjgDcQfeenfJLx9ew/f7Bnq37RvPfy62BYD5n1gCyL+K++aof8b7NbL/iXWZ1/HwLZZ/ye6vJkB/2/z2T237VxM+bJLPL8e3NH1m8qfNH68Q+e2n6PvgT7//HbD+L9mYrwn75PCl8us8iYfxy5fffnrL459+/+2nqQUojv3qy9SXf8Xzr/z6KudPHnyn+vnPc4F8uy7qZq4333Jo80fT/lv/94+bi1/m0fdxUAx/zMTnB9o8jfgq9M0FP2TjAHT9wY+/vPwdFJ4aWDOFr49/rDubb4Vn863ybP7Xhn5dB/Jh83nCEHS7+f9LxP+rJeIJFprnDZanLfa4YTXLcD9uLGBX2ABvgri8rd9PrzydNGYgKt9L+AbcPZ3wFa2f6zIPer9f/uONMsmBNe80bwgA3os2Bm288vcBYPtXvvn4cSOOgHPf5yBX/M/117QApm+A0cMTo2UTFmA68O9Xgc+nXzXN/CF73n8vkcABYdO/Audz7b9hJtwkcRwFfli8hg7A6h1kdVPHmybZzFkeZn+y6gmLfnny3wAlchBjkDqvrtMaYCYIZtI31Xfy/LmkAS2iKQTaZnEff9w4mT8+ITBsghisS08a4IWfXlltqhj4GKj4zcOgU2rflAEx/aqg/wb+Nf4xAO/P0rh+ph8Q96rKU3vA1I/8EbhyBjGoo/jxFthvar6HCuhagUC8BenP0X43dfNj+v7H5/pVRYAj4PNXNJTlK2q/+wakWF+94RfUJJA6WVPF7/iJ35H48a1OvRXCb7p82jC0taFfeZtFXpYgcas87JuhScbXqmL/OSifNtk4tsMnGP5G9jEFeJ+Cj3kDh/7466uivw6vzOD3r28V4tdvifvr8LUAwX8S8+aRT5v39vVPz95x+WmDfkQ+Is9HSh7GT+C9fz5tphoQ5UkOIvPzD9fvYXsNSwyKQx0/Exug5mtZey3jRvw9rkCPpgJZ+3T3sgmWzVsPPcBfSb74adrH6ZP4y6vNw8d2AWiO33gDz3+uv8X+PTHCDPR4MSgvQ/NDwr4WOhDJ95IRggrbjJsBPKpHIDt6FqE0fraX5dPcIX75VE9l+eGl9qv4v2wrW78HZAAhw7MVBWkCFg5QDF/vnnj98ib29fZPG4XT64VfPpMJ5NQrluJ7Hr06HBRRUDee4H/q9Szgzy3Hazv5XIC+rU7/yPY1M0FJiZpPzwT9sHl2EqAqf20KPmy+tmmvDXU9gQ74t2dD8rQFkIKvb7TfNjdB/PL7X6jx3p/8oxLPxOwmUO6eZe65ftQD6F0/vK0rIPjP5vjr878wELDu427KQXF9Kvfd2u9KNG+S//6q9PjWyP/x8rVIvIfiSfKmEMjGXwewWI0wwDYQCO7fUAWe/e9/SKtv+fTlWz59GX6I+XM2SB+M2IHpCLoPcJIIsHi3J/wQQUl854doECYIjvjknvL3yXa73+E4GRPoPka2OBKQSAQe4DGxiwG/N4h8AUGv8qdGWLQl9iSFRWgSh7tgv0eQCCEDHInQXUghOBb4ERbE4fepBUi9dzPfzHr6EGg8xP396cQ/Xt6t/eMl2G0BpbAdRPrtw8AQ6u9w5TZmV6jfRXTllbKfX7po1aTT2E4sFt5zJ8SuURJfufbaIGLhHfnKpN1U8afphGOiXvFJq+0JmqnMpn5I0k0fx+N4UiSdnkOeSE4hmR63Zxjuax2mb1ZDnaziHB+8sFMecNntc9Ezzn0aweatpa/yUNVigdmY/DDvx2bHTe6SV6ohJSviSdMdacwassnz3YKo49562NVqnZtR9V29RcqlK6SdqB8uD7lQDcJUs2LBRg25KaGtGgtoEEwo7HvvPE9hr3InOYYmaVV8lT1SXj6oJsmGZ1bNdtJ4XuPaxmOjKB/w5bHnl0s23ThrH+MetuN0p1sXXRpP0u2xLb12Dw2VZRHE6VL0PGR3bGeJuXnVGvfmyQjS75UlQxTVU0LYd4jHIE7seiSvt9sVsYiuvG1tqzfU4c63Eq+6O7smW+1+maS7mwsa0wM9Y0XRDrCVFJFrVDmnGn2l3SUZjTBjZnrCnHAMOyaO+sjPj4m9adZAnVrcxTxdp9tKh5KTe3eaallywzSOUkwT0XCQ4tXGqvK83AheOZ1hdJD3fgvpd/ZKWDtLnE+xmqy4ecIfqso6dzxxt5A0DQQ3SDLhMONtLxF7JW2OKnSGshpv8h1MHBGjbFtpOmy3rDsFBR6VpOpwhvbYsjuhsj32OlnutYZIAoeIx9iVthMsdc5e7FiXmDK/sGALapjSHQ13jGicgzZeljPi5kfOyLEhLhJhRmCOe7D7i0sV+fE8qQL6oO9OTa23fLB27llRBWKsYaKA9T25xhUls9tuRhor7S0zg2R3a/LOXrvru3sCr9bdZkwEh5GrWA2OahqOWe6K7HxO8Yzh8ybq7WsplDxxILjHfuo1U3mQsdkuB/0gJnqCkcfJp3RlqBbevBxPruuYdoA40GqYmXOgr71KMFIb8yWSdNyhO2j0ZfCMJZaiw4VZWdcUOjPjZGFOAz4/afah4HyXxsWVUVGruYc3JtuyyUU2mcVZ5usMwLI3J4yZLr64e3DwsXRUX/Sr9gTt8pO9RYX8nGvJNXV7Thqda76aFKFwyf0Od4p/OXX16XG2aSV9zKJ7jE6OvADnKjcKb4Ur/nhA905p4Ph+3dbXO07BUBEnxfoQXXvaGge/Edp2OOde/qDHQsoiw1LhmSOqdKFXuzyNsUBzEaV7xIAqBkvPTZotFYPymFUWe5fOSDEQ6OOVVS2J8439YcVsdTKQMVUCdxx49gj2b75NV0wQ3ssdj7XE3NHWlapPzeWwFXDmZh4vwvFM+aFasuxUzo2tKmPZ50wq943ZeUrLQu7CXBwV5mhiZ5KSYfpsmVSIWZ1WXE5cgVsIdBq32qMgsoDAeONMUxeku+E1oZxoS+BJ7hwGXaZGGVTP9kGvhGDgQg/tHoV3cw4iWqB+qFP9rp0ioTmonCiy3Xo8tUezYLxjFd7jbGqNTt6N4nJHax5Kt0Qj0yrVxmM0Frwc3m37sO9XobsJO+bqQYJwEsl0YRJN6vnd42EI1WKOiZy54+Ke4xtz5SqRPNge08ZCj1yNZSVuAnc5ap7RcCdLuavZo4ajSFVP7W40NP8Wz1CKXUSo5w74tVE6LL/ZvH8fOEHnqIsAl25Ny/xdZ5OtiAc7jbbdhUhQzZAOqaWY2tbjjqSlELm3pDkrdia3cuZ5jGd0HS8nNGLSq6ndmXMQ7C+5jCxpM8+XKVsYt14y9GxrY331bPma9BJIDUHH5Tomd2yYWczW3qunYvSNQhJ1XGD8NMlOglrnF4JLd5JkEqmmip1wX2OvOu3Jcis6xG7kdf3ADCzbXjqi5Ic1taq9HWCJqVyZCiZvyxInVhI53lwkdB7oC5ZkhCC5fRWVkJg4hd9BYeOjYQ0lmEBM51bxr0xwcYy+RJMyRx8xf5whEp1u3Z0QqePIzNRxdepcTBo6Z6fL6lxLh5KxmihdsPE44qa3t0mXhq5qUk03as0XtUFtpxt3xrWTyUUTsZ7Vi0MzMf0pfohgUaYx8QxPcOTDlwO7lbm1vKzGofJARgugWac59HjYkTXKVxZ3kB8sp5UIpcHnY3iRwR+8f0TOHBtpZsMn2JaMSJbwNpfWuGNDrPOodclPhzqgUU/ljZvX9RGZMwC+N48fZyZil7zDVcMQONFntzqNpJFda31jLdpQjfRyV+dEx6eSueHWQCYZaXT4lkSSO0nvpyE4a/ADZRDTshbbOyQcqvsBT+bbRizwSyGeqgTiD3Z8EezdZTdkQhl7UMe4S4NmCITJ5j6mQUU5iRQsYppBoe68sPeLmiSrkT1giTATvb6RxO4Y6Tp+ZoL9kErA+YOKSCwyX1VbvCcyd85UMzClcS+olunwKwHKw87cHo7Xq+q1zcjYSMlyc2x62gELw2PuIWohX9wJO3BDYQrt2NlXoYcq7q65D0US09axHvhxqw5YzivXXqETvnVk5rAHtXoS1VQCtQtJeoHGUGOxXLqlWoklTNSy7v6pZBZvPTkHz5TxOHbvkZqyxMNVn8UsCwdB9C5apTQh0p2hm4VK2rxTgusOEdLyFD5yXC3vZ9cVy2Zda+J0W7MsbozaMXcQPWAq594afn+AIK7t1UPseBI2VyszivnBNldOyGZ8qGlIzdtoPt6lB0g2YetsB9hXM71BacSPEmiBldzIzkNIxevsneqiPba8J1zZEEXTdtkT9ThWOL+e0Jl0t8FD4mbWQBmBo+/0jceoHAqyozshacbCs0LfH+5RKeZlxR1EltP4aLBjcTzDJ7ym9uOyziTuhWu+vQhLKN15bLT9oLuNZo4fii7dHW7dSm6LGQhWPGWRVHp34/WzXJUSwmXkPXEXTDQTpzzkW0uCMr1z0wcah6aBZSOUGYzHTkWx4yL7cL4XkSeGPlmVoMErB6YQndak9aAqZsbnHPmKHwujsGgR5g4DgMEsgraPaZu2xPkqF04xhV4K0N6OfSefGZNwJA0SHoeHsx55Iz9cDOPIMIt8ZBENJMeFsKDxxrO8bXueTi9svHURqh16gxn8fQ0PIYCyDLqVO5vi3lG65V15IBL/UHX7MtePN0UwMp4+xGul0v1SJLrcaRJ2OLTxzgGLh6sLUo7nRdqvt45VODlCHV1FbKo3uZtLQIczZYCOu7Q0mvFK19F3W1tZSovviPZW4Mm5yyYTjUaJw9fjobQOWBpW/hTQrZ9NTF6ekosVCFuh3d38M1qzFMg2l5JrpGRaXaZwcl82nXb2R/qkKC5yXXRM4XlZ6Zkdft6JaH/Ozd0Zq3HckCHKHhzD6dHmWtuyPSKKxsHoTSSJI3qyRKSASVAMcORKcRJ5TETXb0jjArfqI8b2B6bR1xZZt+dJp2Tas5HRvzBZmYS1oiXB6ThOu1i+8l3Cl1dGViTCakKWSIrzGUrwzOdcBjNi6H7eSmpH4UdPU3YUnap9CHYZobdnPEZm90DiTRKTeQwRAUfkrRepWKp5Z4kVL/y5lpVTEI1pUdfsYc/ad/0cTu2FzgA6XdA69SNcMZaLDrrDypSi2vXZJdwC3buPVrGpjLoWA4n0i+IDuPEzlZccPVBD6lgUe7CSmZXZMU5nasuXbM1CW+d+gWqeK/yUP4ZFymfFKcMljMsfs1UJiM3cWEe+nKVztMuyTpHWtCR1lzbKy4mbTl2+A9tTuRMqbJZRZ4K7YxsdpMEwHpcxBK3r2TAMuwxuqlVnvbNimiM7JDZTMXXuoz0JFu2J752ZFOx+8vVqhwa6M0H1Sgx3D8JAa7NDtUDA+hump3aRecVyXNDk3sXG2SdOS0jiBpxmZ0085EE5eVq/RhQ/KfojmJZaqnfL6eiIDnwNFIKhUZeXPWtXG4LB1g947i7GTmG9g38vKoU6HUDrzafCcr13Og1a1z1YuMtbMHrnbNxiFy1qwUYX2+PupUrBqtxEezHKJm4N6IjK1iDyYkl+XK1bmMEIeuGUwImyx6LfoyVlVx7lmMSJ/ArLhOa4blFOSpQBjmTRyqAmijndPfkHFJKhWeuYLc2dePQGaqWri4IkGusUa7Al1VSZYlLqKDGu7rydMoaNUkc5fo+C46Hyx/SIzp2GXRFyqYSTOstOkBRHSSHJsGGt2MFAYwC2jQrtinm7V5I4RtES3YKGiiOjZpwJrMIj19kG5Az5fLVH0tuOg6Q9Wl2oB5mONixVCOkTvpYr3E5ZkIAsfR1p5MjSdw+IPF6oKhLdNeXtNJ/Ww4xBlBuNWFSvmiWeV8unUJ4Z+AumBaHjOffai+sJCVB321/jY0E5fTCYpwAi+R4+9Ep8sFIFwofOCq37I6hNBBJ5aBHr0LRXsXOpM6HqFNfSglxzZwO58RyB+Mg9aDLn1NdGzlCuY/VzJU1Qeh44r4Vo7c4jYyUMGQulvWmfAidMQGrLKCWSYthnhoJvQ1golkCr7xMcHGfLy7f5Sd+WjjddY16tOHQRVI9hbq7kCuz+cd9Zhz6b+/6KQM2QyWjsFkECbaNDZN1U0GTUzlGLoCiXqi3jQXFaVhLWHmNg92k5VUG4RejdWUhR3rVJ2LuPGTbdfe8UPPoHVIfieZsuk5PqIWIE8fFy5/3bfd4aZq1dhfYerVEhcLjeIftxmpbGW6/VLXCLOOvOHXoJ/G6v7vHpKj9aw/UzLC/OM8WBZpLpyweaXVP5HCEtntXWbdSGh9gcFyTZx3oop+xNDKmJkEoBtYRoCOTYK6LGDh60xsR4JOdb/G459/iBYL2f2EdkvYN1IBqazE6oew2hSlAJJRJh0IAMeHhdvbDZLfOkIPe5hnCeVCKxqkk8mWS00yCH2u6gnS2tu3NrL+xl9/ByxlePFqegfmTDvVKcyQZrEtXsdpfbwNJLlUQtCt98sO8/KWzEDIqZpjnf3I662p/gI8fdq3PqeWzHX0qhAB0pdQ045Rxm3Wmp4/FCybK+XSGVW4cDva0vGKLsfFs2CK0v9PnehwMqitt5P2eeSyYPKeuk9FbH9dycI9j2d50Ra2Ssmof9FNn9AT/B3c2PpETSusEO8CjtTKTDSHNSpRLWLtGjJC5kjKXXmdNA99BPsmsgCX0NcJtOIukS8cqY3Ka5ieBWI8IIx4nJxZsJu4XdXZNswcOQa4TV2KLdLPZ0jZ1M97eIxzj8nauocRfIthfixbUNEVfGp0hfkpPsYnQU11kJbN3fbirf6J1oqWGUI+pxItDMClb0qOZ1tkwUmWq3BNP0CbpKHlggiVY7jkrC36ORLSkq1Q2sGhwJrlm+k2+laI7bmhpvCdzkCo6OotoHqCIXe3aN+ato18jWPdXxIG6pAIsdZ0o9vZ2gsmUvJyXxZgFpA1nX5aS6eNJF319MRJ/IiLXdFa6Pbr9uQQsPSln3AFgPu0Ot0Fij4gDSRswLVxhuk3jEz7SJUnVD3s88khIkFRYkD5H31tyVhYGCjZU/DRgVgpYsws6T4F0P2/3YTZ5vT2ABbx76SqthjMARs21zSB2IR9Zc+rPrd6yH41e/1SAX3jHRNKyMeNKXzOvrYd6DRb9JrlrN3pd5XmDJngYpQsuKKYTrRZfP2GmSid350oSPHc1yKSUtoNMRB22bsdTxshxXmYCNEVIGLRWN6SiRY77DhfVcH4csKyKdmBTqEcQpVl96DcNqm4FywbQtKu/UbSOkcUft1hlZ+27a2vf7JSYdsBtD0QrGwF4+WcuDuW51QnJMCgoWDbrgDDLkLn3air5Gzu5pCxlHOpJUgYy202QvzclvTn0Idgd3lJnxJFmOqRztIcNDsMmGqKoOOTwFvXQwXbE5cKiGDHEv2aMHygf7hCKnujEB4ZvX3SnGcfIRQFDPktttfosWn5ivR2GvFPLWglS551iWRk/E3u9DaUzVPJY7XzxSJw03yP2JqfqGwI+XXnwIgmsmZXhwEBMBgSEtbC8f9mmRXDucqSeWgf2CiihVG9lJw4lrEgEvrUihEXtvBFubeGfHQd7gjNC6InydvCS+mtdVPKf4hGoMGp4ReceQNrGO1GrrHQnDfHKzG9xK5QIAxPVhX9IMtd2TLczhpzPIS1fUYUPMuuISY9wcUfetxroUoh/ULU3Tf3v58PI8/Hk/wvmXL/TfDgI+tsvzdfr/tbf6by/gvx7dvp6xAHGfXmV9+m/q8/uHlz7MgTZvhxZDOaXvL/n/85HFr//yCPA5dxnA6JfXw+XH+PWEa/TT52+p3v0TvzrtHzQbntN/YBX2cZSPX/z3XzWAkbffLHx5O59/PR95Hvi//l4rjEvw/SiHx9Oa9xNGYAT+EfmIvvz9/wDS821lUScAAA== -->
