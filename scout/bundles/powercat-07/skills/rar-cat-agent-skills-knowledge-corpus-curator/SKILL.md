---
name: "rar-cat-agent-skills-knowledge-corpus-curator"
description: "Review uploaded knowledge-source files for duplication, redundancy, staleness, overlap, and potentially conflicting guidance, then produce an evidence-based curation backlog."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/knowledge_corpus_curator", "rar_sha256": "9cd40dd4196e7747c1e08f1bc3fcae8a65f0e62d27d02e2012de238e30599e22", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.8.3", "author": "Doug Bellingeri", "tags": ["knowledge", "sharepoint", "governance", "deduplication", "documents", "uploads", "excel"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/knowledge_corpus_curator`. The original RAPP
agent is preserved byte-for-byte in `knowledge_corpus_curator_agent.py` and in the RCI capsule.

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

Knowledge Corpus Curator — Review uploaded knowledge-source files for duplication, redundancy, staleness, overlap, and potentially conflicting guidance, then produce an evidence-based curation backlog.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/knowledge-corpus-curator/
  Upstream author: Doug Bellingeri
  Upstream version: 0.8.0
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `knowledge_corpus_curator_agent.py` and embedded as the fenced Python below (sha256 9cd40dd4196e7747…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `knowledge_corpus_curator_agent.py` first:

```bash
python3 knowledge_corpus_curator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 knowledge_corpus_curator_agent.py   # or on stdin
python3 knowledge_corpus_curator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/knowledge_corpus_curator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/knowledge_corpus_curator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/knowledge_corpus_curator/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Knowledge Corpus Curator — Review uploaded knowledge-source files for duplication, redundancy, staleness, overlap, and potentially conflicting guidance, then produce an evidence-based curation backlog.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/knowledge-corpus-curator/
  Upstream author: Doug Bellingeri
  Upstream version: 0.8.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/knowledge_corpus_curator',
    "version": '2.8.3',
    "display_name": 'Knowledge Corpus Curator',
    "description": 'Review uploaded knowledge-source files for duplication, redundancy, staleness, overlap, and potentially conflicting guidance, then produce an evidence-based curation backlog.',
    "author": 'Doug Bellingeri',
    "tags": ['knowledge', 'sharepoint', 'governance', 'deduplication', 'documents', 'uploads', 'excel'],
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
        "upstream_slug": 'knowledge-corpus-curator',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/knowledge-corpus-curator/',
        "upstream_version": '0.8.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '241431e9fa7cf7ab',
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.5, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['tag:governance', 'word:review'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class KnowledgeCorpusCurator(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'KnowledgeCorpusCurator'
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
    print(KnowledgeCorpusCurator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
