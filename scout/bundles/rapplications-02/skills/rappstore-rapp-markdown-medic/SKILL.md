---
name: "rappstore-rapp-markdown-medic"
description: "Check a markdown file or docs folder for broken relative links and images, skipped heading levels, duplicate anchors; or generate a table of contents. Never makes network calls."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/markdown-medic", "rar_sha256": "68c349d82161b59278bb31dbbafad199f23d1cabba2487c9d0d79f0dfc68882f", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["docs", "markdown", "lint", "links", "local-first", "singleton"]}
---

# markdown_medic_agent

Finds dead links between files, missing pictures and muddled headings in Markdown documents

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "links", "path": "."}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `markdown_medic_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "Which check to run.",
      "enum": [
        "links",
        "headings",
        "toc",
        "stats"
      ],
      "type": "string"
    },
    "path": {
      "description": "A .md file or a folder of them.",
      "type": "string"
    }
  },
  "required": [
    "action",
    "path"
  ],
  "type": "object"
}
```

## From its maker

Markdown Medic — find what's broken in a docs tree before a reader does.

Four checks that catch the things people actually hit:

    links      relative links and image paths that point at nothing
    headings   skipped levels (h2 -> h4) and duplicate anchors
    toc        generate a table of contents with GitHub-style anchors
    stats      per-file size, heading depth, link and code-fence counts

No network by default: only relative links are resolved, because those are the
ones you broke. External URLs are counted but never fetched — a docs linter
that makes network calls is slow, flaky, and fails in CI for reasons that have
nothing to do with your docs.

WHY DUPLICATE ANCHORS MATTER

Two headings with the same text generate the same anchor, so every link to the
second one silently lands on the first. Nothing errors. The page just quietly
sends readers to the wrong section, and it survives every review because the
link "works".

WHY SKIPPED HEADING LEVELS MATTER

h2 -> h4 renders fine and reads fine. It breaks screen-reader navigation and
every tool that builds structure from headings, which is most of them.

## In this folder

`markdown_medic_agent.py` is `@rapp/markdown-medic` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
