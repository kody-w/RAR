# Commons Life (@kody-w/commons_life_agent)

Records the live commons as signed frames via Playwright, grows in-between fidelity with EZsharpen, and emits an HTML LifePlayer scrubber.

Needs a separate recording script, commons_show_capture.py, which RAR does not include.

Can't run in today's Brainstem: it needs a recording script that RAR doesn't have. The steps below will not get it to work.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/commons_life_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/commons_life_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/commons_life_agent/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@kody-w/commons_life_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@kody-w/commons_life_agent
Page: https://kody-w.github.io/RAR/a/@kody-w/commons_life_agent/
Plain text for AIs: https://kody-w.github.io/RAR/a/@kody-w/commons_life_agent/agent.md
