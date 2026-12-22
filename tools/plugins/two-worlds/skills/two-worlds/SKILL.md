---
name: two-worlds
description: "Keeps a person's worlds apart inside one Brainstem (personal, a side business, a day job). Every thing is placed in one world; before anything is moved, sent or published the Brainstem asks may_go and gets yes, no or ask-the-person from the person's own map, never from a guess. A crossing happens only on the person's own yes, is written down, and can be undone. One agent file, standard library..."
---

# Two Worlds

Keeps a person's worlds apart inside one Brainstem (personal, a side business, a day job). Every thing is placed in one world; before anything is moved, sent or published the Brainstem asks may_go and gets yes, no or ask-the-person from the person's own map, never from a guess. A crossing happens only on the person's own yes, is written down, and can be undone. One agent file, standard library...

This plugin is the RAR pack `two-worlds`, unchanged. Its tools come from the `rar-two-worlds` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

Its maker's notes (for a Brainstem; here the agents are already in place): Copy two_worlds_agent.py into your brainstem's agents/. It loads on the next chat, no restart.

What it remembers stays on this computer, in `~/.rapp/plugins/two-worlds/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/two-worlds
