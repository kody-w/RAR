---
name: "rar-cat-agent-skills-legal-for-cowork"
description: "Understand, organize, review, and prepare legal documents."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/legal_for_cowork", "rar_sha256": "8e782bba6f4b099eca5534ed8cc20560614ed10a4c3f146ab2b14a0cb3a13767", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.10", "author": "Microsoft", "tags": ["legal", "contracts", "document_review"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#legal-for-cowork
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `legal_for_cowork_agent.py` and embedded as the fenced Python below (sha256 8e782bba6f4b099e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `legal_for_cowork_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#legal-for-cowork
  Upstream author: Microsoft
  Upstream version: 1.0.10
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/legal_for_cowork',
    "version": '3.0.10',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#legal-for-cowork',
        "upstream_version": '1.0.10',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '8bece2b9246b4487',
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
