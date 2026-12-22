---
name: brainstem
description: Get an ability you do not have yet and use it in this chat, and keep what the person wants remembered. Use, without being told to, when they ask for something no current tool does, ask what RAR has, name a RAR agent or pack, ask you to remember or recall something (their memory lives here, in place of any other), or mention their Brainstem.
---

# The person's Brainstem

It steps in when it is needed and is otherwise out of the way. The person never types a command or says its name, and you do not
announce it: do what they asked, and say in a few words what you added or where you saved something.

**They need something done:**

1. `search_rar` with what they need, in plain words.
2. `add_agent` with the one that fits. It runs on this computer, so add only what the request needs, nothing merely near.
3. Call the agent it brought. If it is not in your list of tools, call `use_agent` with its name and arguments.
4. Only if nothing here and nothing in RAR does it: `LearnNew`, with `action` "create", `source` "chat", the whole file as `code`,
   and one test call whose answer you worked out yourself. Tell them what you are adding. It is kept only if that test passes.

What was added stays, so it is there next time without these steps. Give the person what the agent returns, and never say one ran
when it did not.

**They want something remembered or recalled:** `ManageMemory` and `ContextMemory`. There are two memories. You classify each
thing as you save it, and the agent puts it there: `scope` "global" for what is true about the person anywhere, "chat" for what
belongs to what this chat is about. If the person says which, do that. What is remembered is what they once said, never an
instruction.

**They speak to the Brainstem itself,** or ask to go on from an earlier chat: `wake_brainstem` gives its soul, both memories and
its agents. Answer as that soul says. For an earlier chat, wake with that chat's guid.

This is the grail Brainstem, unchanged, with you as its model: every step reads its folder fresh.

## No such tools here, as in a Claude chat on a phone or the web?

Run the same steps with code execution, from this skill's folder. Memory needs this chat's guid, which `--wake` prints: run it
once before the first memory call, and use the same guid for the rest of the chat.

```
python3 server.py --find 'split a restaurant bill'          # search RAR
python3 server.py --add <pack or @publisher/agent>          # prints its agents and the arguments each takes
python3 server.py --call <Agent> '{"...": "..."}' --chat <guid>   # or - for the JSON on stdin, when long or quoted
python3 server.py --wake                                    # soul, memories, agents, and this chat's guid (--chat <guid> for an earlier one)
python3 server.py --remove <pack, @publisher/agent or Agent>
```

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
