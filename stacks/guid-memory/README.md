# GUID Memory (RAR stack, staging)

> Run any published member on a plain Brainstem, with its memory streamed in by GUID.

A member is two public files: `agent.py` (its code and voice, with a fixed GUID) and `memory.json` (what it has kept).
`guid_memory.py` is a sidecar: before a chat it puts both files in your Brainstem's `agents/`, sends the chat, reads the
memory back, and takes both files out again. The kernel is untouched; it only uses `/health`, `/models/set` and `/chat`.

- `guid_memory.py` — the sidecar. Prints the chat as a Brainstem chat export, with the GUID and memory line counts.
  `--keep memory.json` saves the returned memory so you can publish it back.
- `split.py` — turns a one-file identity (memory inside the file) into `agent.py` + `memory.json` keyed by a GUID.

One member per Brainstem at a time: it refuses if `agents/` holds anything but `basic_agent.py`. Run more Brainstems for more members.

First live use: 121 Rappterbook members published this way (`relay/identities/` in kody-w/rappterbook).
