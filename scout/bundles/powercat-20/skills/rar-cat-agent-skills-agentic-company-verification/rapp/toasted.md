---
name: "rar-cat-agent-skills-agentic-company-verification"
description: "Verify UK companies via the Companies House API (status, number, incorporation date, SIC codes, officers, PSCs) and save them to the Dataverse account table."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agentic_company_verification", "rar_sha256": "96d60a975a3c8666abe1925d28a64925806f96968e9d76b69aabf2cd7d59101d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Suneetha Akula", "tags": ["companies_house", "uk", "company_verification", "kyc", "due_diligence", "sic_code", "dataverse", "dynamics_365"]}
---

agentic-company-verification — Verify UK companies via the Companies House API (status, number, incorporation date, SIC codes, officers, PSCs) and save them to the Dataverse account table.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agentic-company-verification/
  Upstream author: Suneetha Akula
  Upstream version: 1.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agentic_company_verification_agent.py` and embedded as the fenced Python below (sha256 96d60a975a3c8666…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agentic_company_verification_agent.py` first:

```bash
python3 agentic_company_verification_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agentic_company_verification_agent.py   # or on stdin
python3 agentic_company_verification_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/agentic_company_verification_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agentic_company_verification_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/agentic_company_verification/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
agentic-company-verification — Verify UK companies via the Companies House API (status, number, incorporation date, SIC codes, officers, PSCs) and save them to the Dataverse account table.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/agentic-company-verification/
  Upstream author: Suneetha Akula
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agentic_company_verification',
    "version": '3.1.1',
    "display_name": 'agentic-company-verification',
    "description": 'Verify UK companies via the Companies House API (status, number, incorporation date, SIC codes, officers, PSCs) and save them to the Dataverse account table.',
    "author": 'Suneetha Akula',
    "tags": ['companies_house', 'uk', 'company_verification', 'kyc', 'due_diligence', 'sic_code', 'dataverse', 'dynamics_365'],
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
        "upstream_slug": 'agentic-company-verification',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/agentic-company-verification/',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '2e3c26b48dd49ea2',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Copilot Studio'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:verify'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class AgenticCompanyVerification(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'AgenticCompanyVerification'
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
    print(AgenticCompanyVerification().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
