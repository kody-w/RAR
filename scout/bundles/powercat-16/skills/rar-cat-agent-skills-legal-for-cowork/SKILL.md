---
name: "rar-cat-agent-skills-legal-for-cowork"
description: "Understand, organize, review, and prepare legal documents."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/legal_for_cowork", "rar_sha256": "55fe8728e3e7d0cd344b024adcda31de89a431642dceb65e1e6c47267f5f36e6", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.11", "author": "Microsoft", "tags": ["legal", "contracts", "document_review"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/legal_for_cowork`. The original RAPP
agent is preserved byte-for-byte in `legal_for_cowork_agent.py` and in the RCI capsule.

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

Legal — Understand, organize, review, and prepare legal documents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/legal-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.10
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `legal_for_cowork_agent.py` and embedded as the fenced Python below (sha256 55fe8728e3e7d0cd…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `legal_for_cowork_agent.py` first:

```bash
python3 legal_for_cowork_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 legal_for_cowork_agent.py   # or on stdin
python3 legal_for_cowork_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/legal_for_cowork_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/legal_for_cowork_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/legal_for_cowork/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Legal — Understand, organize, review, and prepare legal documents.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/legal-for-cowork/
  Upstream author: Microsoft
  Upstream version: 1.0.10
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/legal_for_cowork',
    "version": '3.0.11',
    "display_name": 'Legal',
    "description": 'Understand, organize, review, and prepare legal documents.',
    "author": 'Microsoft',
    "tags": ['legal', 'contracts', 'document_review'],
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
        "upstream_slug": 'legal-for-cowork',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/legal-for-cowork/',
        "upstream_version": '1.0.10',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '284f0041abe996c9',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 1.0, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class LegalForCowork(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'LegalForCowork'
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
    print(LegalForCowork().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
