# Pocket Herd

Your buddy herd on any Brainstem, a phone's included: one agent file, `buddy_herd_agent.py`, brought in from RAR and
hot-loaded. Nothing about it is built into the app that runs it.

- **What it does:** lists your buddies, pets one, talks to one, or says what one remembers.
- **Where buddies come from:** each buddy (one per world, each its own species and its own RAR card) arrives as its
  rapp/1 organism egg. On the Mac, `brainstem-buddy`'s `buddy.py sync` takes every egg out of its card and puts it in
  the AI Raptr app's iCloud folder `Herd/rars/`; this agent finds them there, or in `.brainstem_data/herd/arrived/`.
  Memory never travels: each world's memory facts stay on the Mac.
- **What it keeps:** every egg is checked before it hatches. Everything done here (a pet, a word, the buddy's answer)
  goes into the buddy's own rapp/1 stream for this device (same rappid, instance `pip`), so it never forks the Mac's.
- **One file:** rapp/1 is RAPP's own `rapp.py`, pasted in unchanged between two markers. `python buddy_herd_agent.py`
  runs its self-test, which also checks that code's fingerprint.

On AI Raptr: Pip › Library › open `https://github.com/kody-w/RAR` › Pocket Herd › bring it in.
