---
name: "rar-cat-agent-skills-fsi-commercial-banking"
description: "Spreads, credit memos, annual review packets, covenant checks, borrower research, and RM call prep for commercial banking credit and coverage teams."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_commercial_banking", "rar_sha256": "fdd4f4be4929a87432ef5c5e32a6bb15972a4af32c5bd22818b56a3ccc12c91c", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Microsoft", "tags": ["financial_services", "commercial_banking", "credit", "covenants", "spreading"]}
---

Commercial Banking — Spreads, credit memos, annual review packets, covenant checks, borrower research, and RM call prep for commercial banking credit and coverage teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/fsi-commercial-banking/
  Upstream author: Microsoft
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fsi_commercial_banking_agent.py` and embedded as the fenced Python below (sha256 fdd4f4be4929a874…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fsi_commercial_banking_agent.py` first:

```bash
python3 fsi_commercial_banking_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 fsi_commercial_banking_agent.py   # or on stdin
python3 fsi_commercial_banking_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/fsi_commercial_banking_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/fsi_commercial_banking_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/fsi_commercial_banking/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Commercial Banking — Spreads, credit memos, annual review packets, covenant checks, borrower research, and RM call prep for commercial banking credit and coverage teams.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/fsi-commercial-banking/
  Upstream author: Microsoft
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/fsi_commercial_banking',
    "version": '3.0.2',
    "display_name": 'Commercial Banking',
    "description": 'Spreads, credit memos, annual review packets, covenant checks, borrower research, and RM call prep for commercial banking credit and coverage teams.',
    "author": 'Microsoft',
    "tags": ['financial_services', 'commercial_banking', 'credit', 'covenants', 'spreading'],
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
        "upstream_slug": 'fsi-commercial-banking',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/fsi-commercial-banking/',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2154c8b8056b866b',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class FsiCommercialBanking(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'FsiCommercialBanking'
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
    print(FsiCommercialBanking().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
