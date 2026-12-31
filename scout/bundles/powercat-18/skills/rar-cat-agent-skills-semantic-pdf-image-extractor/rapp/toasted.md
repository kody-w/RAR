---
name: "rar-cat-agent-skills-semantic-pdf-image-extractor"
description: "Points to \"Semantic PDF Image Extractor\" in \"CAT Agent Skills\" and doesn't do it itself: Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/semantic_pdf_image_extractor", "rar_sha256": "c0096ba488780f53e5e941e9ad283f0792391d2d1a53b8e58cb4fec817609415", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Bas", "tags": ["pdf", "images", "document_processing", "computer_vision", "knowledge_retrieval"]}
---

Semantic PDF Image Extractor — Points to "Semantic PDF Image Extractor" in "CAT Agent Skills" and doesn't do it itself: Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/semantic-pdf-image-extractor/
  Upstream author: Bas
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
      "description": "The input to convert \u2014 path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `semantic_pdf_image_extractor_agent.py` and embedded as the fenced Python below (sha256 c0096ba488780f53…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `semantic_pdf_image_extractor_agent.py` first:

```bash
python3 semantic_pdf_image_extractor_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 semantic_pdf_image_extractor_agent.py   # or on stdin
python3 semantic_pdf_image_extractor_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/semantic_pdf_image_extractor_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/semantic_pdf_image_extractor_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/semantic_pdf_image_extractor/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Semantic PDF Image Extractor — Points to "Semantic PDF Image Extractor" in "CAT Agent Skills" and doesn't do it itself: Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (convert), made from the metadata we index.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/semantic-pdf-image-extractor/
  Upstream author: Bas
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/semantic_pdf_image_extractor',
    "version": '3.0.2',
    "display_name": 'Semantic PDF Image Extractor',
    "description": 'Points to "Semantic PDF Image Extractor" in "CAT Agent Skills" and doesn\'t do it itself: Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection.',
    "author": 'Bas',
    "tags": ['pdf', 'images', 'document_processing', 'computer_vision', 'knowledge_retrieval'],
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
        "upstream_slug": 'semantic-pdf-image-extractor',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/semantic-pdf-image-extractor/',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": 'ba1c21beaaeb8412',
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
_SPEC = {'archetype': 'convert', 'checks': ['Record counts reconcile between input and output.', 'Every unmapped field is listed with its disposition.', 'A round-trip on the sample is lossless, or the loss is documented and intended.', 'The conversion is rerunnable and produces identical output.'], 'confidence': 1.0, 'deliverable': 'Converted output plus a mapping table, an unmapped-field list, and a reconciliation showing nothing was lost silently.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'subject': 'The input to convert — path, URL or payload.', 'target_format': 'Optional. The desired output format.'}, 'refined_by': 'rules', 'signals': ['word:extract'], 'steps': ['Characterise the input completely before writing any mapping: schema, encoding, size, and every optional field actually present.', 'Define the target contract with the same rigour, including what the consumer requires versus merely accepts.', 'Map field by field, and write down the fields with no counterpart — silent drops are how conversions lose data.', 'Decide the policy for the unmappable: fail, default, or carry through as an extension. Never drop by accident.', 'Convert a representative sample first and diff it against the input on the fields that matter.', 'Run the whole set, then reconcile counts and checksums between input and output.'], 'subject_label': 'input to convert', 'verb': 'Convert'}


class SemanticPdfImageExtractor(BasicAgent):
    """Convert agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'SemanticPdfImageExtractor'
        self.metadata = {
            "name": self.name,
            "display_name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {'operation': {'description': 'What to do: run, plan, checklist, describe.', 'enum': ['run', 'plan', 'checklist', 'describe'], 'type': 'string'}, 'subject': {'description': 'The input to convert — path, URL or payload.', 'type': 'string'}, 'target_format': {'description': 'Optional. The desired output format.', 'type': 'string'}},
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
    print(SemanticPdfImageExtractor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
