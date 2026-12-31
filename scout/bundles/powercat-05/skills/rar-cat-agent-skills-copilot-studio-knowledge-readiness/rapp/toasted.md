---
name: "rar-cat-agent-skills-copilot-studio-knowledge-readiness"
description: "Points to \"Copilot Studio Knowledge Readiness\" in \"CAT Agent Skills\" and doesn't do it itself: Assess whether an uploaded or exported document set is ready to power a Copilot Studio agent. Produces a corpus-based readiness score, prioritized cleanup backlog, chunking and metadata guidance, and a test-prompt suite, while calling out any evidence gaps that require live system review."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/copilot_studio_knowledge_readiness", "rar_sha256": "dd44acabcb8ad42f12463713f6040bf64394e0e67c486413643322b9236145d3", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.4", "author": "Jay Padimiti", "tags": ["copilot_studio", "knowledge", "rag", "sharepoint", "dataverse", "governance", "readiness", "assessment"]}
---

Copilot Studio Knowledge Readiness — Points to "Copilot Studio Knowledge Readiness" in "CAT Agent Skills" and doesn't do it itself: Assess whether an uploaded or exported document set is ready to power a Copilot Studio agent. Produces a corpus-based readiness score, prioritized cleanup backlog, chunking and metadata guidance, and a test-prompt suite, while calling out any evidence gaps that require live system review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_knowledge_readiness_agent.py` and embedded as the fenced Python below (sha256 dd44acabcb8ad42f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_knowledge_readiness_agent.py` first:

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
Copilot Studio Knowledge Readiness — Points to "Copilot Studio Knowledge Readiness" in "CAT Agent Skills" and doesn't do it itself: Assess whether an uploaded or exported document set is ready to power a Copilot Studio agent. Produces a corpus-based readiness score, prioritized cleanup backlog, chunking and metadata guidance, and a test-prompt suite, while calling out any evidence gaps that require live system review.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.4',
    "display_name": 'Copilot Studio Knowledge Readiness',
    "description": 'Points to "Copilot Studio Knowledge Readiness" in "CAT Agent Skills" and doesn\'t do it itself: Assess whether an uploaded or exported document set is ready to power a Copilot Studio agent. Produces a corpus-based readiness score, prioritized cleanup backlog, chunking and metadata guidance, and a test-prompt suite, while calling out any evidence gaps that require live system review.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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

    def _signpost(self):
        """First in every answer: this file only points to the real one."""
        src = __manifest__["source"]
        return [
            f"This file doesn't do this job. It points to {__manifest__['display_name']} "
            f"in {src['source_name']}: {src['upstream_url']}",
            "Tell your person that, and use the real one from there. Below are only "
            "general steps for this kind of work, not its instructions.",
            "",
        ]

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
            "RAR carries this recipe as its library wrote it. The link above "
            "leads to the source."
            if _SPEC.get("recipe") else
            "RAR only points to this. Open the link above to get the real one.",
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
            return "\n".join(self._signpost() + [self._header(subject), ""] + self._checklist())

        if op == "plan":
            return "\n".join(self._signpost() + self._plan(subject, kwargs))

        if op == "run":
            lines = self._signpost() + self._plan(subject, kwargs)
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
