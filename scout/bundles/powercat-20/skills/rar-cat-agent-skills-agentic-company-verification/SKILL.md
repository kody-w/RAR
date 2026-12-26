---
name: "rar-cat-agent-skills-agentic-company-verification"
description: "Verify UK companies via the Companies House API (status, number, incorporation date, SIC codes, officers, PSCs) and save them to the Dataverse account table."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agentic_company_verification", "rar_sha256": "96d60a975a3c8666abe1925d28a64925806f96968e9d76b69aabf2cd7d59101d", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.1.1", "author": "Suneetha Akula", "tags": ["companies_house", "uk", "company_verification", "kyc", "due_diligence", "sic_code", "dataverse", "dynamics_365"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/agentic_company_verification`. The original RAPP
agent is preserved byte-for-byte in `agentic_company_verification_agent.py` and in the RCI capsule.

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
