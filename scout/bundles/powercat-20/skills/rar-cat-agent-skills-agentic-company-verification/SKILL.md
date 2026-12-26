---
name: "rar-cat-agent-skills-agentic-company-verification"
description: "Verify UK companies via the Companies House API (status, number, incorporation date, SIC codes, officers, PSCs) and save them to the Dataverse account table."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/agentic_company_verification", "rar_sha256": "1e76aa33901445ff347941ee0556bc7d232d397d8683c01ac4340e9a3f1b25bf", "source_kind": "rar-agent", "source_commit": "ee40fb51f0347d0d813ad3d4deb80eaacb3a7509", "version": "3.1.0", "author": "Suneetha Akula", "tags": ["companies_house", "uk", "company_verification", "kyc", "due_diligence", "sic_code", "dataverse", "dynamics_365"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#agentic-company-verification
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agentic_company_verification_agent.py` and embedded as the fenced Python below (sha256 1e76aa33901445ff…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agentic_company_verification_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#agentic-company-verification
  Upstream author: Suneetha Akula
  Upstream version: 1.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/agentic_company_verification',
    "version": '3.1.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#agentic-company-verification',
        "upstream_version": '1.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'c7ee4f602a977a94',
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
