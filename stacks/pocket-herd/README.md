# Pocket Herd

Your buddy herd on any Brainstem, a phone's included: one agent file, `buddy_herd_agent.py`, brought in from RAR and
hot-loaded. Nothing about it is built into the app that runs it.

**The file is the species.** The first time a device uses it, a new ghost hatches there: its own rapp/1 identity
(minted at random, once), its own name, rarity, stats and memory. No two are the same, and it stays that device's buddy
through updates. Only loading the file hatches nothing. Moving a whole Brainstem moves its buddy along; copying just this
file hatches another. The newborn never leaves its device, and nothing is sent anywhere.

- **What it does:** lists your buddies, pets one, talks to one, or says what one remembers.
- **Where the rest of the herd comes from:** each buddy you keep elsewhere (one per world, each its own species and its own RAR card) arrives as its
  rapp/1 organism egg. On the Mac, `brainstem-buddy`'s `buddy.py sync` takes every egg out of its card and puts it in
  the AI Raptr app's iCloud folder `Herd/rars/`; this agent finds them there, or in `.brainstem_data/herd/arrived/`.
  Memory never travels: each world's memory facts stay on the Mac.
- **What it keeps:** every egg is checked before it hatches. Everything done here (a pet, a word, the buddy's answer)
  goes into the buddy's own rapp/1 stream for this device (same rappid, instance `pip`), so it never forks the Mac's.
- **One file:** rapp/1 is RAPP's own `rapp.py`, pasted in unchanged between two markers. `python buddy_herd_agent.py`
  runs its self-test, which also checks that code's fingerprint.

On AI Raptr: Pip › Library › open `https://github.com/kody-w/RAR` › Pocket Herd › bring it in.

## In Claude Code: one buddy per chat

This folder is also a Claude Code plugin, around the same agent file. Each chat hatches its own ghost, kept under that
chat's session id in `~/.brainstem/buddy-herd/chats/`. Resume the chat and it is there with its memory; a new chat, or
`/clear`, hatches another.

```
claude --plugin-dir stacks/pocket-herd
```

- `/hatchling` says who it is; `/hatchling pet`, `remember`, `id`, `open`, or say anything to it.
- It sits above the prompt in the terminal. Followed from the Claude phone app, it has a panel of its own, and shows as
  a card in the chat when Claude does something with it.
- A pet is answered on this computer. When you talk to it, your own Claude model answers as the buddy (opus, then sonnet).
