---
name: "rar-cat-agent-skills-product-content-catalog-enrichment"
description: "Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/product_content_catalog_enrichment", "rar_sha256": "d2ba04e6ad2c9a8264b4725a4b79744a4378be01f3db515581a2a30a65218a2b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.6", "author": "Microsoft", "tags": ["retailer", "merchandising", "pim", "gdsn", "gtin", "catalog"]}
---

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/product-content-catalog-enrichment/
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `product_content_catalog_enrichment_agent.py` and embedded as the fenced Python below (sha256 d2ba04e6ad2c9a82…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `product_content_catalog_enrichment_agent.py` first:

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
  Upstream entry : https://microsoft.github.io/cat-agent-skills/skills/product-content-catalog-enrichment/
  Upstream author: Microsoft
  Upstream version: 1.0.5
  Licence        : unverified (unverified — indexed, never republished)

Regenerated automatically by scripts/generate_aggregated_agents.py whenever the
upstream record changes, so this file and its source cannot silently diverge.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": '@cat-agent-skills/product_content_catalog_enrichment',
    "version": '3.0.6',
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
        "upstream_url": 'https://microsoft.github.io/cat-agent-skills/skills/product-content-catalog-enrichment/',
        "upstream_version": '1.0.5',
        "license": 'unverified',
        "license_verified": False,
        "content_digest": '994a3034c01b9250',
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
