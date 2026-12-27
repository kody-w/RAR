---
name: "rar-kody-w-wp-publish"
description: "Publish or update a post on a self-hosted WordPress site via the REST API. Idempotent by slug, so re-running updates instead of duplicating. Credentials come from WP_URL / WP_USER / WP_APP_PASSWORD in the environment and are never stored."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/wp_publish_agent", "rar_sha256": "0d2e51f233adabe41c5be35467adf84009cd0fd7a424bfaeee3fd83c807c7fb4", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["wordpress", "publishing", "rest-api", "blog", "idempotent"]}
---

# WordPress Publish

Posts or updates an article on your own WordPress site, as a draft unless you say publish.

- **Needs:** a WordPress site you host yourself: its address in WP_URL, your user name in WP_USER, an application password in WP_APP_PASSWORD
- **Sends:** your article, title and tags, to your own WordPress site, signed in as you

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "whoami"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `wp_publish_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "whoami | post | update | list",
      "type": "string"
    },
    "categories": {
      "description": "Comma-separated category names",
      "type": "string"
    },
    "content": {
      "description": "Markdown or HTML body",
      "type": "string"
    },
    "excerpt": {
      "description": "Optional excerpt / summary",
      "type": "string"
    },
    "slug": {
      "description": "URL slug; derived from the title if omitted",
      "type": "string"
    },
    "status": {
      "description": "draft | publish | pending | private",
      "type": "string"
    },
    "tags": {
      "description": "Comma-separated tag names",
      "type": "string"
    },
    "title": {
      "description": "Post title",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

## From its maker

WordPress Publish — Publish or update a post on a self-hosted WordPress site via the REST API.

The RAR lifecycle receipt and registry `_sha256` bind the exact published bytes
so skill drift is detectable without a self-referential digest in this file.

## In this folder

`wp_publish_agent.py` is `@kody-w/wp_publish_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
