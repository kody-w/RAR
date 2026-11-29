---
name: "rar-cat-agent-skills-product-content-catalog-enrichment"
description: "Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/product_content_catalog_enrichment", "rar_sha256": "0dd13446eaca883e995514efbb40460fcf680f38bd096b6c102c3a595bdf8ac7", "source_kind": "rar-agent", "source_commit": "7ad7e14bafcaea3493bd51ab99b779740ceb3db8", "version": "3.0.5", "author": "Microsoft", "tags": ["retailer", "merchandising", "pim", "gdsn", "gtin", "catalog"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@cat-agent-skills/product_content_catalog_enrichment`. The original RAPP
agent is preserved byte-for-byte in `product_content_catalog_enrichment_agent.py` and in the RCI capsule.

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

Product Content & Catalog Enrichment — Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#product-content-catalog-enrichment
  Upstream author: Microsoft
  Upstream version: 1.0.5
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `product_content_catalog_enrichment_agent.py` and embedded as the fenced Python below (sha256 0dd13446eaca883e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `product_content_catalog_enrichment_agent.py` first:

```bash
python3 product_content_catalog_enrichment_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 product_content_catalog_enrichment_agent.py   # or on stdin
python3 product_content_catalog_enrichment_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/product_content_catalog_enrichment_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/product_content_catalog_enrichment_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/product_content_catalog_enrichment/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Product Content & Catalog Enrichment — Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

Nothing from upstream is reproduced here. What runs below is RAR's own method
for this shape of work — a review capability — generated from the metadata
we index. The upstream library remains the authority for its own instructions;
this agent is callable on its own terms and links home for the source.

  Source library : CAT Agent Skills (microsoft)
  Upstream entry : https://microsoft.github.io/cat-agent-skills/#product-content-catalog-enrichment
  Upstream author: Microsoft
  Upstream version: 1.0.5
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/product_content_catalog_enrichment',
    "version": '3.0.5',
    "display_name": 'Product Content & Catalog Enrichment',
    "description": 'Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet.',
    "author": 'Microsoft',
    "tags": ['retailer', 'merchandising', 'pim', 'gdsn', 'gtin', 'catalog'],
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
        "upstream_slug": 'product-content-catalog-enrichment',
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/#product-content-catalog-enrichment',
        "upstream_version": '1.0.5',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '02afb1f1fc2c37cd',
    },
    # The platforms the upstream entry targets. First-class and queryable, not
    # buried in prose: this is what lets the registry answer "what can I launch
    # into Copilot Studio / Cowork / Scout", which is the whole reason an
    # agent.py container beats a bare skill entry for cross-platform reach.
    "platforms": ['Cowork'],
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
_SPEC = {'archetype': 'review', 'checks': ['Every finding cites a rule ID and an exact location.', "Coverage is stated as a fraction of the inventory, not as 'reviewed'.", 'Severity reflects consequence, and blocking items are listed first.', 'A clean result explicitly says what was checked and found compliant.'], 'confidence': 0.6, 'deliverable': 'A findings report: inventory, per-finding rule/location/severity/fix, coverage fraction, and a re-check delta.', 'operations': ['run', 'plan', 'checklist', 'describe'], 'params': {'criteria': 'Optional. The standard to review against, if narrower than the default.', 'subject': 'What is being reviewed — a file path, URL, document or system.'}, 'refined_by': 'rules', 'signals': ['word:against', 'word:review', 'word:validate'], 'steps': ['Establish the standard first. Name the specific rule set being applied and its version; a review with an unstated bar is an opinion.', 'Inventory the artifact. Enumerate every reviewable unit (page, slide, endpoint, control) so coverage is measurable rather than asserted.', 'Assess each unit against the standard, recording rule ID, location and observed value — never a bare verdict.', 'Classify severity by consequence, not by how easy the fix is. Blocking, major, minor.', 'Propose a concrete remediation per finding, with the corrected value where one exists.', 'Re-check remediated units and report the delta, so the fix is evidenced rather than claimed.'], 'subject_label': 'artifact under review', 'verb': 'Review'}


class ProductContentCatalogEnrichment(BasicAgent):
    """Review agent, toasted from an aggregated upstream entry."""

    def __init__(self):
        self.name = 'ProductContentCatalogEnrichment'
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
    print(ProductContentCatalogEnrichment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
