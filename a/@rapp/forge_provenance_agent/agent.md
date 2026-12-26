# Forge Provenance (@rapp/forge_provenance_agent)

Stamp a forged artifact bundle with the fingerprint of the RAPP agent it came from, then prove later that it never drifted. Reports per file: current, STALE (source moved), HAND-EDITED (derived file was edited and the edit will be lost), MISSING, or UNSTAMPED (provenance unknown, which never renders as healthy). Fingerprints the agent's declarative surface, read with ast and never imported, so a comment change does not cry wolf but a description change does.

Needs to stamp the files with it first, right after they are made.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/forge_provenance_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/forge_provenance_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/forge_provenance_agent/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@kody-w/forge_provenance_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@rapp/forge_provenance_agent
Page: https://kody-w.github.io/RAR/a/@rapp/forge_provenance_agent/
Plain text for AIs: https://kody-w.github.io/RAR/a/@rapp/forge_provenance_agent/agent.md
