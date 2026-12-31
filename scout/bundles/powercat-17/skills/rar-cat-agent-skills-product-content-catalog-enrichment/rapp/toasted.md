---
name: "rar-cat-agent-skills-product-content-catalog-enrichment"
description: "Points to \"Product Content & Catalog Enrichment\" in \"CAT Agent Skills\" and doesn't do it itself: Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/product_content_catalog_enrichment", "rar_sha256": "981d442733b2a506b1bd7839c2f4c8bb433d2d057746a1cb052ba88dd59785d0", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.7", "author": "Microsoft", "tags": ["retailer", "merchandising", "pim", "gdsn", "gtin", "catalog"]}
---

Product Content & Catalog Enrichment — Points to "Product Content & Catalog Enrichment" in "CAT Agent Skills" and doesn't do it itself: Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `product_content_catalog_enrichment_agent.py` and embedded as the fenced Python below (sha256 981d442733b2a506…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `product_content_catalog_enrichment_agent.py` first:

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
Product Content & Catalog Enrichment — Points to "Product Content & Catalog Enrichment" in "CAT Agent Skills" and doesn't do it itself: Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet.

AGGREGATED ENTRY. The content authority for this capability is the upstream
library; this file is the structured RAR container for it. It carries a
manifest, a version locked to upstream, a content hash, a provenance record and
a public feedback thread — none of which the upstream entry has on its own.

This file doesn't do the job. It points to the real one, and says so first in
every answer. Nothing from upstream is reproduced here: the steps it adds are
general ones for this shape of work (review), made from the metadata we index.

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
    "version": '3.0.7',
    "display_name": 'Product Content & Catalog Enrichment',
    "description": 'Points to "Product Content & Catalog Enrichment" in "CAT Agent Skills" and doesn\'t do it itself: Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet.',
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
# _SPEC["recipe"]; a metadata-only entry doesn't do the job: it points to the real
# one, and adds general steps for that kind of work. See the module docstring for which this is.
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
    print(ProductContentCatalogEnrichment().perform(operation="run"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
