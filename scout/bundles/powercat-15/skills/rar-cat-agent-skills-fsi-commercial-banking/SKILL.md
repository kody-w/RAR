---
name: "rar-cat-agent-skills-fsi-commercial-banking"
description: "Spreads, credit memos, annual review packets, covenant checks, borrower research, and RM call prep for commercial banking credit and coverage teams."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_commercial_banking", "rar_sha256": "fdd4f4be4929a87432ef5c5e32a6bb15972a4af32c5bd22818b56a3ccc12c91c", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.2", "author": "Microsoft", "tags": ["financial_services", "commercial_banking", "credit", "covenants", "spreading"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/fsi_commercial_banking`. The original RAPP
agent is preserved byte-for-byte in `fsi_commercial_banking_agent.py` and in the RCI capsule.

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
