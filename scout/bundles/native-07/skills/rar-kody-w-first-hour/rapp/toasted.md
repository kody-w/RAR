---
name: "rar-kody-w-first-hour"
description: "Walks someone through their first hour with their Brainstem, one step at a time. Call it when they ask to learn, get started, take the tour, or want the next step. Give the step back in your own short words and end by offering the next step."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/first_hour_agent", "rar_sha256": "c9db0320a031fc0801f3fca2d73bf8a1a3d44987e1da95d3758f933a83c46585", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "@kody-w", "tags": ["first-hour", "learn", "getting-started"]}
---

FirstHour: your first hour with your Brainstem, as one agent.

Drag this file onto your Brainstem window and click OK. Then say: teach me my first hour.
It is one file that does one job, like every agent. Read it: the six steps are below, in plain words.

Your AI, as files you own.
1. Learn it in an hour. It thinks the way you do, so you can see how it works.
2. Run it on any computer. Mac, Windows or Linux. Its memory stays in your own folder.
3. Hand it to anyone. It is just files. One agent is one file.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "step": {
      "description": "Which step, 1 to 6. Use 1 to start.",
      "maximum": 6,
      "minimum": 1,
      "type": "integer"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `first_hour_agent.py` and embedded as the fenced Python below (sha256 c9db0320a031fc08…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `first_hour_agent.py` first:

```bash
python3 first_hour_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 first_hour_agent.py   # or on stdin
python3 first_hour_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/first_hour_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/first_hour_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/first_hour_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""FirstHour: your first hour with your Brainstem, as one agent.

Drag this file onto your Brainstem window and click OK. Then say: teach me my first hour.
It is one file that does one job, like every agent. Read it: the six steps are below, in plain words.

Your AI, as files you own.
1. Learn it in an hour. It thinks the way you do, so you can see how it works.
2. Run it on any computer. Mac, Windows or Linux. Its memory stays in your own folder.
3. Hand it to anyone. It is just files. One agent is one file.
"""
try:
    from agents.basic_agent import BasicAgent
except ImportError:  # outside a Brainstem, for example the registry's own tests
    from basic_agent import BasicAgent

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/first_hour_agent",
    "version": "1.0.0",
    "display_name": "FirstHour",
    "description": "Walks you through your first hour with your Brainstem, one step at a time.",
    "author": "@kody-w",
    "tags": ["first-hour", "learn", "getting-started"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

STEPS = [
    ("Get your Brainstem.",
     "You already did: you are talking to it. It runs while its Terminal window is open. "
     "Paste the install line again any time to bring it back, memory and all."),
    ("Talk to it.",
     "Tell me one thing to remember about you, like your favorite coffee. "
     "Tomorrow, ask me what I remember. My memory is a file in your Brainstem's folder."),
    ("See what it can do.",
     "Click the circled plus at the top right (it says Manage installed agents when you point at it). "
     "Each one listed is an agent: one file that does one job. I am one of them: FirstHour."),
    ("Read an agent.",
     "Click Export next to ManageMemory. Your browser saves a small file, usually in Downloads. "
     "Drag it into a chat with any AI and ask: Explain this in plain words. "
     "It is a short program for one job: saving what you ask me to remember."),
    ("Make your own.",
     "In that same chat, ask for a new agent just like it, for a chore you repeat, as a file you can download. "
     "Drag that file onto this window and click OK when it asks. I use it on your next message. "
     "If it says the agent did not load, paste that message into the chat and ask for a fix."),
    ("Hand it on.",
     "Export your new agent and send the file to a friend. They drag it onto their Brainstem and it works "
     "the same way. Or share it in the registry: https://github.com/kody-w/RAR"),
]


class FirstHourAgent(BasicAgent):
    def __init__(self):
        self.name = "FirstHour"
        self.metadata = {
            "name": self.name,
            "description": (
                "Walks someone through their first hour with their Brainstem, one step at a time. "
                "Call it when they ask to learn, get started, take the tour, or want the next step. "
                "Give the step back in your own short words and end by offering the next step."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "step": {"type": "integer", "description": "Which step, 1 to 6. Use 1 to start.",
                             "minimum": 1, "maximum": 6}
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, step=1, **kwargs):
        try:
            step = max(1, min(len(STEPS), int(step)))
        except (TypeError, ValueError):
            step = 1
        title, text = STEPS[step - 1]
        after = (f" When you are ready, say next for step {step + 1} of {len(STEPS)}."
                 if step < len(STEPS) else
                 " That is the hour. Tomorrow I am still here, on your computer, remembering. "
                 "Your AI, as files you own.")
        return f"Step {step} of {len(STEPS)}: {title} {text}{after}"
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
