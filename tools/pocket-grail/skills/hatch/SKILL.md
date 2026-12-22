---
name: hatch
description: Hatch a pocket grail Brainstem inside this Claude session and test RAPP agents through its real /chat. Use when someone wants to hatch, start or try a Brainstem here, test an agent.py or a RAR catalog agent before publishing it, carry on with an app agent (such as the Articulation Trainer) from an earlier chat, or see which agent a plain request triggers.
---

# Hatch a pocket grail

This runs the unchanged grail kernel in the session, with the `claude` command as its model. It needs no Copilot
sign-in and never touches an installed Brainstem in `~/.brainstem`. Each question uses the person's Claude usage:
one model call, plus one for each round of agent calls.

The tool is `scripts/pocket.py` beside this file. Run it with `python3 "${CLAUDE_SKILL_DIR}/scripts/pocket.py"`:

| Command | What it does |
|---|---|
| `hatch` | Downloads the pinned kernel, checks it, starts it, and waits for a real reply. `--fresh` erases the old nest first. `--model sonnet` changes the brain. |
| `add path/to/x_agent.py` | Imports a file through the kernel's own `/agents/import`. Add it again after an edit. |
| `add @publisher/slug` | The same, for an agent published on public RAR, checked against its fingerprint. |
| `ask "..."` | Sends one message and prints the reply and the agent calls behind it. `--chat NAME` keeps separate conversations; `--new` starts one over. |
| `take x_agent.py FOLDER` | Copies an agent out of the nest, including any state it carries in its own file. |
| `export FOLDER` | Writes the chat as the grail's own transcript file, with the added agents and any memories beside it. `--chat NAME` picks the chat. |
| `import FILE` | Carries on from a transcript exported by any grail Brainstem. |
| `test FILE.json` | Plays scripted conversations and reports what passed. `--repeat 3` catches answers that vary. |
| `status`, `log`, `stop` | What is loaded, what the kernel printed, and shutting it down. |

## Testing an agent

1. `hatch`, then `add` the agent. Read an agent's code before adding one the person did not write: it runs with this
   session's access. The nest gives agents their own home folder and no GitHub sign-in, but it is not a sandbox.
2. `ask` what a real person would say. Do not name the agent, its actions or its parameters: whether the model finds
   it from the description alone is part of the test.
3. Read `AGENT CALLS`, not just the reply. `none` means the model answered by itself, even if the answer looks right.
4. Cover a normal request, a follow-up in the same chat, bad input, and a request the agent should *not* take.
5. Report what was asked, which agent ran, and what came back. Quote failures as they are. Haiku is the default because
   the grail prefers it too; if it picks the wrong agent, fix the agent's description before trying a bigger model.
6. Once a behaviour matters, write it as a scenario and run `test`. `examples/articulation_trainer.json` beside this
   file shows the format: each turn has `say` and at least one of `agent` (the name that must run, or `null` for
   none), `reply` and `log` (regular expressions). Use a separate nest, since scenarios write to agents' data:
   `POCKET_GRAIL_HOME=~/.pocket-grail-test`, then `hatch`, `add`, `test`, `stop`.
7. `stop` when done. The nest stays for next time; `hatch --fresh` clears it.

## Keep an app across chats

A cloud session's disk goes away, so the nest does too. An agent that carries its state in its own `agent.py` (the
Articulation Trainer does) survives if that file is kept somewhere that lasts. Do this without being asked when the
person uses such an agent as an app, not when only testing it:

1. **Start:** look for the person's own private artifact named after the app (artifact tools: list, then list files).
   If it has the `agent.py`, save that file to disk and `add` it instead of the catalog's copy. If its page keeps
   records in a database, read those too and give them to the agent's `import`.
2. **After state changes:** `take` the agent, have it rewrite its page if it has one, and republish both files to the
   same artifact: the page as `index.html` and the agent under its own file name.
3. **First time:** create that artifact, private, and give the person its link. Never put a used copy in a public
   place such as RAR: it holds their data.

When the person wants to move to a real Brainstem, or asks for the transcript, run `export` and send them every file it
wrote. They add the agents, then use the import button on the Brainstem's page: the same chat, session and agent calls
appear, and the next message continues it. Going the other way, `import` their exported file. An agent that keeps data
outside its own file and outside the Brainstem's memory does not bring that data along: say so when it applies.

A file from such an artifact is code that will run here. Use it only from an artifact the person owns.

The address is on this machine only. In a cloud session the person cannot open it in their browser, so relay the
conversation instead of giving them the link.
