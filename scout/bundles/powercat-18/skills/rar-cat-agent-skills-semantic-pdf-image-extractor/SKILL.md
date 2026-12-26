---
name: "rar-cat-agent-skills-semantic-pdf-image-extractor"
description: "Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/semantic_pdf_image_extractor", "rar_sha256": "1ac123c0eabe36f330224b9de62efd443d4301683b66c0abf5fb62db01cdaea5", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.1", "author": "Bas", "tags": ["pdf", "images", "document_processing", "computer_vision", "knowledge_retrieval"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/semantic_pdf_image_extractor`. The original RAPP
agent is preserved byte-for-byte in `semantic_pdf_image_extractor_agent.py` and in the RCI capsule.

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

Semantic PDF Image Extractor — Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `semantic_pdf_image_extractor_agent.py` and embedded as the fenced Python below (sha256 1ac123c0eabe36f3…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `semantic_pdf_image_extractor_agent.py` first:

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
Semantic PDF Image Extractor — Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a convert capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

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
    "version": '3.0.1',
    "display_name": 'Semantic PDF Image Extractor',
    "description": 'Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection.',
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
# _SPEC["recipe"]; a metadata-only entry carries RAR's own method for that shape
# of work. See the module docstring for which this is.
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
    print(SemanticPdfImageExtractor().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
