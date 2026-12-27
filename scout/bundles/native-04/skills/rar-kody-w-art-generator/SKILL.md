---
name: "rar-kody-w-art-generator"
description: "Generates original PNG artwork with Azure GPT Image 2, falls back to GPT Image 1.5 on failure, saves it locally, and optionally opens it."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/art_generator_agent", "rar_sha256": "bc54973a21c902f273d1340391840ab8b1025232dadcd17175d0c1a2a77fd34c", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "RAPP Community", "tags": ["art", "image-generation", "azure-openai", "creative"]}
---

# Art Generator

Draws a picture from your description, saves it on your computer and opens it.

- **Needs:** the Python packages requests and azure-identity; Azure with GPT Image, its address in AZURE_OPENAI_ENDPOINT; Azure CLI signed in
- **Sends:** your description of the picture, to your own Azure OpenAI service, which charges for each picture
- **Keeps:** each picture, in .brainstem_data/art next to this skill's folder

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"description": "A fox in the snow, for a birthday card", "quality": "low", "open_in_browser": false}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `art_generator_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "description": {
      "description": "A detailed text prompt describing the original image to generate.",
      "maxLength": 4000,
      "type": "string"
    },
    "open_in_browser": {
      "default": true,
      "description": "Open the saved image in the local default browser.",
      "type": "boolean"
    },
    "quality": {
      "default": "medium",
      "description": "Generation quality and cost level.",
      "type": "string"
    },
    "size": {
      "default": "1024x1024",
      "description": "Dimensions of the generated image.",
      "type": "string"
    }
  },
  "required": [
    "description"
  ],
  "type": "object"
}
```

## From its maker

Generate Azure GPT Image artwork, save it locally, and open it.

## In this folder

`art_generator_agent.py` is `@kody-w/art_generator_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
