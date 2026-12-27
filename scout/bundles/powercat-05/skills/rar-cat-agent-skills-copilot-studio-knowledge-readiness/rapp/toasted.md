---
name: "rar-cat-agent-skills-copilot-studio-knowledge-readiness"
description: "Assess whether an uploaded or exported document set is ready to power a Copilot Studio agent. Produces a corpus-based readiness score, prioritized cleanup backlog, chunking and metadata guidance, and a test-prompt suite, while calling out any evidence gaps that require live system review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_knowledge_readiness", "rar_sha256": "5b4bf11d00899b78a229f77b994cf65ad7c3038faeb8bcbc8687ee9bafe9603b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Jay Padimiti", "tags": ["copilot_studio", "knowledge", "rag", "sharepoint", "dataverse", "governance", "readiness", "assessment"]}
---

Copilot Studio Knowledge Readiness — Assess whether an uploaded or exported document set is ready to power a Copilot Studio agent. Produces a corpus-based readiness score, prioritized cleanup backlog, chunking and metadata guidance, and a test-prompt suite, while calling out any evidence gaps that require live system review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-knowledge-readiness/
  Upstream author: Jay Padimiti
  Upstream version: 1.0.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_knowledge_readiness_agent.py` and embedded as the fenced Python below (sha256 5b4bf11d00899b78…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_knowledge_readiness_agent.py` first:

```bash
python3 copilot_studio_knowledge_readiness_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_knowledge_readiness_agent.py   # or on stdin
python3 copilot_studio_knowledge_readiness_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/copilot_studio_knowledge_readiness_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_knowledge_readiness_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/copilot_studio_knowledge_readiness/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Copilot Studio Knowledge Readiness — Assess whether an uploaded or exported document set is ready to power a Copilot Studio agent. Produces a corpus-based readiness score, prioritized cleanup backlog, chunking and metadata guidance, and a test-prompt suite, while calling out any evidence gaps that require live system review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-knowledge-readiness/
  Upstream author: Jay Padimiti
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/copilot_studio_knowledge_readiness',
    "version": '3.0.3',
    "display_name": 'Copilot Studio Knowledge Readiness',
    "description": 'Assess whether an uploaded or exported document set is ready to power a Copilot Studio agent. Produces a corpus-based readiness score, prioritized cleanup backlog, chunking and metadata guidance, and a test-prompt suite, while calling out any evidence gaps that require live system review.',
    "author": 'Jay Padimiti',
    "tags": ['copilot_studio', 'knowledge', 'rag', 'sharepoint', 'dataverse', 'governance', 'readiness', 'assessment'],
    "category": 'integrations',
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
        "upstream_slug": 'copilot-studio-knowledge-readiness',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/copilot-studio-knowledge-readiness/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'd7c74b918db443b5',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance', 'word:assess', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class CopilotStudioKnowledgeReadiness(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'CopilotStudioKnowledgeReadiness'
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
    print(CopilotStudioKnowledgeReadiness().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
