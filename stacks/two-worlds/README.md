# Two Worlds (RAR stack, staging)

> Keeps a person's worlds apart inside one Brainstem (personal, a side business, a day job). Every thing is placed in one world; before anything is moved, sent or published the Brainstem asks may_go and gets yes, no or ask-the-person from the person's own map, never from a guess. A crossing happens only on the person's own yes, is written down, and can be undone. One agent file, standard library only, nothing leaves the device.

TwoWorlds: keeps a person's worlds apart (personal, a side business, a day job) inside one Brainstem.

Every thing (a folder, a repo, an account, a client, a file) is placed in exactly one world. Before anything goes
anywhere, ask may_go: same world is yes, another world is no, a thing nobody has placed is "ask the person".
The answer comes from the person's own map, never from a guess by the model, and never from the wording of a request.
A crossing happens only on the person's own yes for that one thing, it is written down, and it can be undone.

Prior art this follows: Android Work Profile, browser profiles, managed Apple IDs. Their lesson: separation has to be
a structure that says no by default, never only a classifier that is usually right.

Userland route 1: one agent file. Drop it into your brainstem's agents/ . The kernel is untouched. Standard library
only. Everything it keeps is in one folder on your own device (TWO_WORLDS_HOME, default ~/.two-worlds); nothing leaves.

## Install (one file)

Copy `two_worlds_agent.py` into your brainstem's `agents/`. It loads on the next chat, no restart.

## Status

Staging: new, one install. It moves down a layer only after real use on more than one install.
