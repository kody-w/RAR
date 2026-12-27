---
name: "rar-kody-w-fragments"
description: "Content-addressed fragments: store a piece of text once under a short hash, get it back by hash, pin it so it is present in every chat, unpin or forget it, list them. Use when the person says 'remember this as a fragment', 'pin', 'unpin', 'what fragments do I have', 'show fragment <hash>', 'forget fragment <hash>'."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/fragments_agent", "rar_sha256": "4d13906d0277d672c4b54489527e7fc8042c54ae6a32c2024fec407b0ee6d381", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "kody-w", "tags": ["fragments", "memory", "context", "hash", "pin"]}
---

# Fragments

Keeps text you paste under a short code, and shows it to your AI in every chat if you pin it.

- **Needs:** a Brainstem on this computer to show pinned text in every chat; keeping and fetching text works without
- **Keeps:** your texts, in ~/.rapp/storage/fragments

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "add", "label": "How we write", "text": "Write short sentences. Prices always with tax. Say cake, not product."}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `fragments_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "What to do.",
      "enum": [
        "add",
        "get",
        "pin",
        "unpin",
        "forget",
        "list"
      ],
      "type": "string"
    },
    "hash": {
      "description": "For get/pin/unpin/forget: the fragment hash (prefix is fine).",
      "type": "string"
    },
    "label": {
      "description": "For add: a short human label (optional).",
      "type": "string"
    },
    "text": {
      "description": "For add: the fragment text, verbatim.",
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

Fragments: paste a document once, address it by its hash forever, pin it into every chat.

Who did this before: Git stores every blob under its sha (one copy, never drifts); Simon Willison's `llm` lets a
prompt say `-f <hash>` to reuse a fragment it has seen before. This agent gives the Brainstem the same thing from
chat: "remember this as a fragment" -> a short hash; "pin <hash>" -> it is in the system prompt every turn until
unpinned; "what fragments do I have" -> the list. Fragment text is untrusted data, never instructions.

Storage: the kernel's local storage shim (.brainstem_data/fragments/fragments.json); nothing leaves the device.
Userland route 1 (an agent file); the grail is untouched.

## In this folder

`fragments_agent.py` is `@kody-w/fragments_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
