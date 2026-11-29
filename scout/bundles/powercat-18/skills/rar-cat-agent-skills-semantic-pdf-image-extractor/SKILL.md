---
name: "rar-cat-agent-skills-semantic-pdf-image-extractor"
description: "Extract meaningful photos, diagrams, charts, maps, screenshots, and other visual evidence from PDFs with context, provenance, quality checks, and duplicate detection."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/semantic_pdf_image_extractor", "rar_sha256": "3f973579b7bafacbdde97a663687ba40253fde9de78c4ab312cd4ef5f6832644", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.0", "author": "Bas", "tags": ["pdf", "images", "document_processing", "computer_vision", "knowledge_retrieval"]}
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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#semantic-pdf-image-extractor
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `semantic_pdf_image_extractor_agent.py` and embedded as the fenced Python below (sha256 3f973579b7bafacb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `semantic_pdf_image_extractor_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#semantic-pdf-image-extractor
  Upstream author: Bas
  Upstream version: 1.0.0
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/semantic_pdf_image_extractor',
    "version": '3.0.0',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#semantic-pdf-image-extractor',
        "upstream_version": '1.0.0',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '43d5f038aff424d2',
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
