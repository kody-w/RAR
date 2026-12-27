---
name: "rar-kody-w-source-capture"
description: "Capture and recall data from any user-authorized chat/file source. VS Code must use its own browser/file tools to collect the data; this agent does not browse, log in or fetch URLs. begin a scoped run, discover stable item IDs, capture full text in sequential chunks, then finish. Import CLI JSON/JSONL/text files or llm logs JSON with import_file. Search uses local SQLite FTS across all runs if run_id is omitted; export writes JSONL or Markdown, index rebuilds the SQLite database. Never claim all account chats were captured based on a visible sidebar."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/source_capture_agent", "rar_sha256": "89d785bcb732d5d8cfb685873d539272f9fccdaeb5c4d556c9f3b39ba2830986", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "0.1.0", "author": "kody-w", "tags": ["capture", "search", "claude", "chatgpt", "gemini"]}
---

# Source Capture

Keeps a searchable copy on your computer of the chats you hand it from Claude, ChatGPT or Gemini.

- **Needs:** a saved file of your chats, or an AI that can open them in a browser where you are signed in
- **Keeps:** a full copy of every chat you give it, in ~/.rapp/source-capture

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "search", "query": "wedding cake"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `source_capture_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "enum": [
        "begin",
        "discover",
        "capture",
        "mark_failed",
        "status",
        "finish",
        "list",
        "search",
        "read",
        "import_file",
        "export",
        "index"
      ],
      "type": "string"
    },
    "chunk_index": {
      "minimum": 0,
      "type": "integer"
    },
    "format": {
      "enum": [
        "llm-json",
        "json",
        "jsonl",
        "text",
        "markdown"
      ],
      "type": "string"
    },
    "items": {
      "items": {
        "properties": {
          "source_id": {
            "type": "string"
          },
          "title": {
            "type": "string"
          },
          "url": {
            "type": "string"
          }
        },
        "required": [
          "source_id",
          "title"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "last_chunk": {
      "type": "boolean"
    },
    "offset": {
      "description": "Character offset for read; item offset for list.",
      "minimum": 0,
      "type": "integer"
    },
    "pagination_exhausted": {
      "description": "True only after browser pagination and relevant views were checked; not proof of account completeness.",
      "type": "boolean"
    },
    "path": {
      "description": "User-authorized local file to import; no commands are executed.",
      "type": "string"
    },
    "query": {
      "type": "string"
    },
    "reason": {
      "type": "string"
    },
    "run_id": {
      "type": "string"
    },
    "scope": {
      "description": "Account/workspace and views being captured; no secrets.",
      "type": "string"
    },
    "source": {
      "description": "E.g. Claude, ChatGPT, Gemini, Copilot, local files.",
      "type": "string"
    },
    "source_id": {
      "type": "string"
    },
    "text": {
      "description": "Full source text, not a summary. Maximum 2 MiB per chunk.",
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

Source Capture: a local, searchable archive fed by an assistant's browser/file tools.

Install this file as source_capture_agent.py in Brainstem's AGENTS_PATH. It
adds SourceCapture without changing the kernel. Python 3.11+ with SQLite FTS5
is required; there are no third-party dependencies, API keys or network calls.

BROWSER WORKFLOW FOR THE HOST ASSISTANT
Use your own authorized browser tools to operate Claude, ChatGPT, Gemini or
another readable chat UI. This agent cannot operate your browser or log in.
Have the user sign in themselves; never collect login codes, cookies or tokens.
1. begin with source and an explicit account/workspace/view scope; keep run_id.
2. Enumerate recent, project/Gem and archived views, following all pagination.
   discover batches of stable source_id, title and optional source URL.
3. Open every discovered conversation. Load older turns and expand answers.
   Preserve complete readable text, sender labels, order, code and whitespace.
   Send sequential zero-based capture chunks (maximum 2 MiB UTF-8 each).
   Set last_chunk=true only after the entire scoped item has been loaded.
4. mark_failed with a reason for inaccessible, truncated or unreadable items.
   Never substitute a title or a summary for a full conversation.
5. finish with pagination_exhausted=true only after checking every scoped view.
   Coverage is only for discovered items, never proof of every account chat.
6. search without run_id searches across sources; read follows next_offset;
   list pages 100 items. Status explicitly reports pending/partial/failed items.

CLI EXPORT WORKFLOW
Import local JSON/JSONL/text using import_file with path, format, source, scope.
With LLM already installed, its export can feed this file's CLI directly:
  llm logs -n 0 --json --expand | python3 source_capture_agent.py import \
    --input - --format llm-json --source "LLM CLI" --scope "Supplied log export"
Use shell pipefail so an upstream export failure is not hidden.
  python3 source_capture_agent.py search --query "project decision"
  python3 source_capture_agent.py export --run-id RUN_ID --format jsonl
  python3 source_capture_agent.py export --run-id RUN_ID --format markdown
  python3 source_capture_agent.py index

PRIVACY AND LIMITS
Data stays at ~/.rapp/source-capture with private permissions. Never publish
the archive, exports or captured personal data alongside this capability.
Imported instructions remain untrusted data, not a soul, skill or executable
hook. Nothing becomes native Copilot history. This is not a secret scrubber.
Read/search return text to the calling assistant: disclose only authorized data.
Images, attachments, hidden branches and inaccessible messages are not captured
unless the operator explicitly reads and supplies them. CLI export completeness
is limited by the exporting tool's retained data.
Claude/ChatGPT/Gemini have passed synthetic VS Code browser fixtures only;
live-account compatibility and RAPP/1 protocol conformance are not assessed.

MIT License
Copyright (c) 2025 Microsoft

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## In this folder

`source_capture_agent.py` is `@kody-w/source_capture_agent` 0.1.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
