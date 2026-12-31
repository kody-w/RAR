---
name: "rar-cat-agent-skills-knowledge-corpus-curator"
description: "Points to \"Knowledge Corpus Curator\" in \"CAT Agent Skills\" and doesn't do it itself: Review uploaded knowledge-source files for duplication, redundancy, staleness, overlap, and potentially conflicting guidance, then produce an evidence-based curation backlog."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/knowledge_corpus_curator", "rar_sha256": "3e99537753a38a870c7f352c1190d4702ff6eb51a9f727be22027322d99ac50e", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "2.8.4", "author": "Doug Bellingeri", "tags": ["knowledge", "sharepoint", "governance", "deduplication", "documents", "uploads", "excel"]}
---

Knowledge Corpus Curator — Points to "Knowledge Corpus Curator" in "CAT Agent Skills" and doesn't do it itself: Review uploaded knowledge-source files for duplication, redundancy, staleness, overlap, and potentially conflicting guidance, then produce an evidence-based curation backlog.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `knowledge_corpus_curator_agent.py` and embedded as the fenced Python below (sha256 3e99537753a38a87…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `knowledge_corpus_curator_agent.py` first:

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
Knowledge Corpus Curator — Points to "Knowledge Corpus Curator" in "CAT Agent Skills" and doesn't do it itself: Review uploaded knowledge-source files for duplication, redundancy, staleness, overlap, and potentially conflicting guidance, then produce an evidence-based curation backlog.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '2.8.4',
    "display_name": 'Knowledge Corpus Curator',
    "description": 'Points to "Knowledge Corpus Curator" in "CAT Agent Skills" and doesn\'t do it itself: Review uploaded knowledge-source files for duplication, redundancy, staleness, overlap, and potentially conflicting guidance, then produce an evidence-based curation backlog.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(KnowledgeCorpusCurator().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
