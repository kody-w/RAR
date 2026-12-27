---
name: "rar-cat-agent-skills-content-quality-auditor"
description: "Score documents, pages, posts, or artefact libraries against a configurable quality rubric and recommend fixes."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/content_quality_auditor", "rar_sha256": "e03b0973d638df32c05c54815694273cf2399345fcb12b60f3cd92434f33fe8a", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.1.3", "author": "Simon Owen", "tags": ["content", "quality", "audit", "documents", "productivity", "governance"]}
---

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
