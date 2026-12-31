---
name: "rar-cat-agent-skills-product-content-catalog-enrichment"
description: "Points to \"Product Content & Catalog Enrichment\" in \"CAT Agent Skills\" and doesn't do it itself: Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/product_content_catalog_enrichment", "rar_sha256": "981d442733b2a506b1bd7839c2f4c8bb433d2d057746a1cb052ba88dd59785d0", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.7", "author": "Microsoft", "tags": ["retailer", "merchandising", "pim", "gdsn", "gtin", "catalog"]}
---

# Product Content & Catalog Enrichment

Points to "Product Content & Catalog Enrichment" in "CAT Agent Skills" and doesn't do it itself: Turn incomplete supplier data into channel-ready, claim-safe product records: normalise attributes against the taxonomy with GTIN validation, score completeness per channel, validate claims and regulated terms against the approved claim library, and draft the descriptions and review packet.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/product-content-catalog-enrichment/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `product_content_catalog_enrichment_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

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
      "description": "What is being reviewed — a file path, URL, document or system.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

## In this folder

`product_content_catalog_enrichment_agent.py` is `@cat-agent-skills/product_content_catalog_enrichment` 3.0.7 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
