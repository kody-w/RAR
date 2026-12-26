---
name: "rar-cat-agent-skills-copilot-studio-knowledge-readiness"
description: "Assess whether an uploaded or exported document set is ready to power a Copilot Studio agent. Produces a corpus-based readiness score, prioritized cleanup backlog, chunking and metadata guidance, and a test-prompt suite, while calling out any evidence gaps that require live system review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_knowledge_readiness", "rar_sha256": "5b4bf11d00899b78a229f77b994cf65ad7c3038faeb8bcbc8687ee9bafe9603b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.3", "author": "Jay Padimiti", "tags": ["copilot_studio", "knowledge", "rag", "sharepoint", "dataverse", "governance", "readiness", "assessment"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/copilot_studio_knowledge_readiness`. The original RAPP
agent is preserved byte-for-byte in `copilot_studio_knowledge_readiness_agent.py` and in the RCI capsule.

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
