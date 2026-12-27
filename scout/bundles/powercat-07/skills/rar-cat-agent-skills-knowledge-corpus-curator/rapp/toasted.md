---
name: "rar-cat-agent-skills-knowledge-corpus-curator"
description: "Review uploaded knowledge-source files for duplication, redundancy, staleness, overlap, and potentially conflicting guidance, then produce an evidence-based curation backlog."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/knowledge_corpus_curator", "rar_sha256": "9cd40dd4196e7747c1e08f1bc3fcae8a65f0e62d27d02e2012de238e30599e22", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "2.8.3", "author": "Doug Bellingeri", "tags": ["knowledge", "sharepoint", "governance", "deduplication", "documents", "uploads", "excel"]}
---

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
