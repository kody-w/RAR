# PerpetualLoopFactory (@kody-w/perpetual_loop_factory)

Spawns a self-running loop of local twin brainstems that take turns appending frames to a git-tracked artifact, with audit and dashboard daemons.

Needs git, and an older Twin skill, because the one in RAR today makes it stop at the start.

Can't run in today's Brainstem: the Twin skill that it builds on has changed since. The steps below will not get it to work.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/perpetual_loop_factory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/perpetual_loop_factory_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/perpetual_loop_factory/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@kody-w/perpetual_loop_factory_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@kody-w/perpetual_loop_factory
Page: https://kody-w.github.io/RAR/a/@kody-w/perpetual_loop_factory/
Plain text for AIs: https://kody-w.github.io/RAR/a/@kody-w/perpetual_loop_factory/agent.md
