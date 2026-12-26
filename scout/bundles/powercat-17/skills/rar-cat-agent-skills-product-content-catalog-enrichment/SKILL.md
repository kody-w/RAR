---
name: "rar-cat-agent-skills-product-content-catalog-enrichment"
description: "Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/product_content_catalog_enrichment", "rar_sha256": "d2ba04e6ad2c9a8264b4725a4b79744a4378be01f3db515581a2a30a65218a2b", "source_kind": "rar-agent", "source_commit": "2d458792d1fec6b8800d07b30d16c9032bad2bec", "version": "3.0.6", "author": "Microsoft", "tags": ["retailer", "merchandising", "pim", "gdsn", "gtin", "catalog"]}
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
