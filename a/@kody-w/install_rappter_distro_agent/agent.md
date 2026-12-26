# Install Rappter Distro (@kody-w/install_rappter_distro_agent)

Installs the full rappter-distro over a bare kernel by fetching files from raw.githubusercontent.com with per-file sha256 verification.

Needs to start the new Brainstem yourself afterwards, with a typed command.

Can't run in today's Brainstem: its list of files is out of date, so the new Brainstem stays unfinished. The steps below will not get it to work.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/install_rappter_distro_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/install_rappter_distro_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/install_rappter_distro_agent/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@kody-w/install_rappter_distro_agent.py
Page: https://kody-w.github.io/RAR/a/@kody-w/install_rappter_distro_agent/
Plain text for AIs: https://kody-w.github.io/RAR/a/@kody-w/install_rappter_distro_agent/agent.md
