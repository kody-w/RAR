---
name: "rar-cat-agent-skills-content-quality-auditor"
description: "Score documents, pages, posts, or artefact libraries against a configurable quality rubric and recommend fixes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/content_quality_auditor", "rar_sha256": "e03b0973d638df32c05c54815694273cf2399345fcb12b60f3cd92434f33fe8a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["content", "quality", "audit", "documents", "productivity", "governance"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/content_quality_auditor`. The original RAPP
agent is preserved byte-for-byte in `content_quality_auditor_agent.py` and in the RCI capsule.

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

Content Quality Auditor — Score documents, pages, posts, or artefact libraries against a configurable quality rubric and recommend fixes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/content-quality-auditor/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `content_quality_auditor_agent.py` and embedded as the fenced Python below (sha256 e03b0973d638df32…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `content_quality_auditor_agent.py` first:

```bash
python3 content_quality_auditor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 content_quality_auditor_agent.py   # or on stdin
python3 content_quality_auditor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/content_quality_auditor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/content_quality_auditor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/content_quality_auditor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Content Quality Auditor — Score documents, pages, posts, or artefact libraries against a configurable quality rubric and recommend fixes.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/content-quality-auditor/
  Upstream author: Simon Owen
  Upstream version: 0.1.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/content_quality_auditor',
    "version": '2.1.3',
    "display_name": 'Content Quality Auditor',
    "description": 'Score documents, pages, posts, or artefact libraries against a configurable quality rubric and recommend fixes.',
    "author": 'Simon Owen',
    "tags": ['content', 'quality', 'audit', 'documents', 'productivity', 'governance'],
    "category": 'productivity',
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
        "upstream_slug": 'content-quality-auditor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/content-quality-auditor/',
        "upstream_version": '0.1.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '68d65123dcb635e0',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork', 'Copilot Studio', 'Scout'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.636, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:audit', 'tag:governance', 'tag:quality', 'word:against'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ContentQualityAuditor(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ContentQualityAuditor'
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
    print(ContentQualityAuditor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
