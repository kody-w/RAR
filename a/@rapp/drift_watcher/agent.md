# DriftWatcherAgent (@rapp/drift_watcher)

Watches drift-labeled GitHub Issues via the gh CLI and stages each proposed fix as a pull request; proposes only, never merges or closes.

Needs Git, and GitHub's command-line program signed in with access to the project.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/drift_watcher_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/drift_watcher_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/drift_watcher/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@rapp/drift_watcher_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@rapp/drift_watcher
Page: https://kody-w.github.io/RAR/a/@rapp/drift_watcher/
Plain text for AIs: https://kody-w.github.io/RAR/a/@rapp/drift_watcher/agent.md
