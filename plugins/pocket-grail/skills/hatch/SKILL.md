---
name: hatch
description: Hatch a pocket grail Brainstem inside this Claude session and test RAPP agents through its real /chat. Use when someone wants to hatch, start or try a Brainstem here, test an agent.py or a RAR catalog agent before publishing it, or see which agent a plain request triggers.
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
6. `stop` when done. The nest stays for next time; `hatch --fresh` clears it.

The address is on this machine only. In a cloud session the person cannot open it in their browser, so relay the
conversation instead of giving them the link.
