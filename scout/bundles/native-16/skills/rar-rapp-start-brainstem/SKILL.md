---
name: "rar-rapp-start-brainstem"
description: "Start the person's Brainstem on this computer. Use when they say 'start my Brainstem', 'install a Brainstem' or 'is my Brainstem up'. It reports one already running, starts an installed one, or installs one after the person says yes. Pass yes=true only after the person has agreed to the install."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/start_brainstem_agent", "rar_sha256": "d79d1b29cebde0efd3d59750fe7291cd5bb2e8b84a5b752eec86a045fc345dc5", "source_kind": "rar-agent", "source_commit": "a12ea00788f1f38a27375c04d8be93b7e62584be", "version": "1.0.2", "author": "RAPP", "tags": ["brainstem", "install", "start", "onboarding"]}
---

# Start Brainstem

Starts your Brainstem for you, and offers to install it if you don't have one yet.

- **Needs:** the internet to install a Brainstem (it also installs Python 3.11, Git and GitHub's gh if missing), a GitHub account with Copilot to use it
- **Sends:** your GitHub sign-in, only to GitHub, while it installs a Brainstem
- **Keeps:** the Brainstem in ~/.brainstem, its command in ~/.local/bin, a log in the temporary folder

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "status"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `start_brainstem_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "start (default) or status",
      "enum": [
        "start",
        "status"
      ],
      "type": "string"
    },
    "wait": {
      "description": "seconds to wait for it to answer (default 240)",
      "type": "integer"
    },
    "yes": {
      "description": "true only when the person agreed to install",
      "type": "boolean"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

start_brainstem_agent — starts the person's Brainstem for them, so they never type the install line.

What it does, in order, and stops at the first that fits:
  1. A Brainstem already answers on this computer  -> says so. Changes nothing.
  2. Something else is using the Brainstem's port  -> says so and stops. It never stops another program.
  3. A Brainstem is installed but not running      -> starts it and waits until it answers.
  4. Nothing is installed                          -> asks for a yes, then downloads the whole installer to a
     file (never piped half-read into a shell), runs it, and waits until the Brainstem answers.

Ask it "status" at any time. It only talks to this computer and to the installer's public page.

## In this folder

`start_brainstem_agent.py` is `@rapp/start_brainstem_agent` 1.0.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
