---
name: brainstem
description: Get an ability you do not have yet from RAR and use it in this chat. Use when the person asks for something no current tool does, asks what RAR has, names a RAR pack, or wants something remembered or recalled.
---

# Hot-load a RAR pack

1. `find_pack` with what the person needs, in plain words.
2. `load_pack` with the one that fits. It runs that pack's agents on this computer, so load only what the request needs.
3. Call the pack's tool. If it is not in your list of tools, call `use_pack_tool` with the pack, the tool and its arguments.

4. Only if nothing loaded and nothing in RAR does it: `learn_new`. Tell the person what you are adding, write the whole
   agent file, and give one test call with the answer you worked out yourself. It is saved only if that test passes, and
   then it is there in every later chat. `forget_learned` removes one.

Give the person what the tool returns. Do not load something merely near what they asked for.

No such tools here, as in a Claude chat on a phone or the web? Run the same steps with code execution, from this skill's folder.
`--list` gives a pack's tools and the arguments each takes:

```
python3 server.py --find 'split a restaurant bill'
python3 server.py --list <pack>
python3 server.py --call <pack> <Tool> '{"ask": "..."}'      # a learned one: --call learned <Tool>
python3 server.py --learn '{"name": "...", "description": "...", "code": "...", "test_args": {}, "expect": "..."}'      # --learn alone prints the shape of the code; --learn - reads the JSON from stdin
```

What is loaded or learned stays in this Brainstem, in `~/.rapp/plugins/brainstem/`.

## Memory

`ManageMemory` saves and `ContextMemory` recalls. Classify each thing as you save it, and the agent puts it there: `scope` "global"
for what is true about the person anywhere, "chat" for what belongs to what this chat is about. If they say which, do that. With
only a shell, memory needs this chat's guid: `python3 server.py --wake` prints it once, then
`python3 server.py --call ManageMemory '{"scope": "global", "memory_type": "fact", "content": "..."}' --chat <guid>`.

If they speak to the Brainstem itself, `wake_brainstem` (`--wake`) gives its soul, memories and agents; with an earlier chat's guid
(`--chat <guid>`) it goes on from that chat.

## The same files as any Brainstem

Chats and memories go between this one, a grail Brainstem on the person's computer, and one in another chat, in the grail's own
formats. Memories are only ever added. Do these when the person asks (tools `export_chat`, `import_from`, `give_memories`):

```
python3 server.py --export chat.json --chat <guid> < turns.json    # [{"role": "user", "content": "..."}, {"role": "assistant", "content": "...", "agents": ["TipSplitter"]}]
python3 server.py --import <file or folder>                        # a transcript, a memory.json, or a Brainstem's folder
python3 server.py --give <folder>                                  # add these memories to the Brainstem there
```

- **Out:** give every message word for word, and the agents that ran; their results are filled in from what was recorded. The
  Brainstem page's import button takes the file. Give the person the file: it holds what this chat knew, so it is private.
- **In:** go on from the conversation it prints, with the guid it names. A Brainstem on this computer is usually
  `~/.brainstem/src/rapp_brainstem`.

## Keeping it

On a computer it lives in `~/.rapp/plugins/brainstem/` and is there in every chat: `soul.md` is the person's to rewrite, and any
`*_agent.py` put in `agents/` is loaded at the next step. A Brainstem in `~/.brainstem` is left alone unless
they ask.

In a chat's own sandbox it is gone when the sandbox is. So after something worth keeping was remembered, learned or added there, run
`python3 server.py --carry <outputs folder>/my-brainstem.zip --chat <guid>`, give the person the file, and say that a later chat can go on from it.
If they give you such a file, run `--from <file>` before you wake; it names the chat to go on from. Only ever their own: its agents run.
