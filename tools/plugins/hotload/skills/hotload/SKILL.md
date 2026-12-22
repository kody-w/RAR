---
name: hotload
description: Get an ability you do not have yet from RAR and use it in this chat. Use when the person asks for something no current tool does, asks what RAR has, or names a RAR pack.
---

# Hot-load a RAR pack

1. `find_pack` with what the person needs, in plain words.
2. `load_pack` with the one that fits. It runs that pack's agents on this computer, so load only what the request needs.
3. Call the pack's tool. If it is not in your list of tools, call `use_pack_tool` with the pack, the tool and its arguments.

4. Only if nothing loaded and nothing in RAR does it: `learn_new`. Tell the person what you are adding, write the whole
   agent file, and give one test call with the answer you worked out yourself. It is saved only if that test passes, and
   then it is there in every later chat. `forget_learned` removes one.

Give the person what the tool returns. Do not load something merely near what they asked for.

With a shell but no MCP tools, from this plugin's folder:

```
python3 server.py --find 'split a restaurant bill'
python3 server.py --list <pack>
python3 server.py --call <pack> <Tool> '{"ask": "..."}'      # a learned one: --call learned <Tool>
python3 server.py --learn '{"name": "...", "description": "...", "code": "...", "test_args": {}, "expect": "..."}'
```

What a pack remembers stays on this computer, in `~/.rapp/plugins/<pack>/`.
