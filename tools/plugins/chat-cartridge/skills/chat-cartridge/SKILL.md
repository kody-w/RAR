---
name: chat-cartridge
description: "Take your chat with you. One SKILL.md any AI can read: 'wrap up' writes the chat as one plain file you own (the Brainstem chat export shape, with three next jobs after |||NEXT|||), and 'carry on' starts from that file in any other AI. An AI that carries on writes only its new turns; a small tool joins the files so nothing said earlier can change. STAGING: one relay across three vendors on one..."
---

# Chat cartridge (any AI)

Take your chat with you. One SKILL.md any AI can read: 'wrap up' writes the chat as one plain file you own (the Brainstem chat export shape, with three next jobs after |||NEXT|||), and 'carry on' starts from that file in any other AI. An AI that carries on writes only its new turns; a small tool joins the files so nothing said earlier can change. STAGING: one relay across three vendors on one...

This plugin is the RAR pack `chat-cartridge`, unchanged. Its tools come from the `rar-chat-cartridge` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

Its maker's notes (for a Brainstem; here the agents are already in place): Only needed for an on-device Brainstem, which cannot open web pages on its own. Copy read_page_agent.py into agents/; it loads on the next chat. Hosted web chats need nothing installed.

What it remembers stays on this computer, in `~/.rapp/plugins/chat-cartridge/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/chat-cartridge
