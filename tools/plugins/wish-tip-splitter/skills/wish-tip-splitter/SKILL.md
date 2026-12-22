---
name: wish-tip-splitter
description: "Works out the tip on a bill and what each person pays, split evenly or by what each one ordered, with tax included in the sums. It can also tell you what percent a tip was and share pooled tips by hours."
---

# Tip Splitter

Works out the tip on a bill and what each person pays, split evenly or by what each one ordered, with tax included in the sums. It can also tell you what percent a tip was and share pooled tips by hours.

This plugin is the RAR pack `wish-tip-splitter`, unchanged. Its tools come from the `rar-wish-tip-splitter` MCP server: use them for what they say they do,
and give the person what they return.

If you have a shell but no MCP tools, run the same thing from this plugin's folder:

```
python3 server.py --list
python3 server.py --call <Tool> '{"ask": "..."}'
```

What it remembers stays on this computer, in `~/.rapp/plugins/wish-tip-splitter/`. Source: https://github.com/kody-w/RAR/tree/main/stacks/wish-tip-splitter
