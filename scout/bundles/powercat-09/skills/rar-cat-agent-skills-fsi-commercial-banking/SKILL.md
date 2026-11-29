---
name: "rar-cat-agent-skills-fsi-commercial-banking"
description: "Spreads, credit memos, annual review packets, covenant checks, borrower research, and RM call prep for commercial banking credit and coverage teams."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/fsi_commercial_banking", "rar_sha256": "0c65cbb57dc132b7b41f9becac8e6610ac11f3fab1e30b6d16e05ab5674ef2fc", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.1", "author": "Microsoft", "tags": ["financial_services", "commercial_banking", "credit", "covenants", "spreading"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#fsi-commercial-banking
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `fsi_commercial_banking_agent.py` and embedded as the fenced Python below (sha256 0c65cbb57dc132b7…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `fsi_commercial_banking_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#fsi-commercial-banking
  Upstream author: Microsoft
  Upstream version: 1.0.1
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/fsi_commercial_banking',
    "version": '3.0.1',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#fsi-commercial-banking',
        "upstream_version": '1.0.1',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'f49f3700885f66d3',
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
