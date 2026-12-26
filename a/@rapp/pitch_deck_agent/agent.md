# PitchDeck (@rapp/pitch_deck_agent)

Generates a self-contained HTML executive pitch deck from a topic — one LLM call shapes the narrative, a fixed template assembles the slides.

Needs an OpenAI or Azure OpenAI key, or the slides tell RAPP's story instead of yours.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@rapp/pitch_deck_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/pitch_deck_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapp/pitch_deck_agent/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@rapp/pitch_deck_agent.py
Page: https://kody-w.github.io/RAR/a/@rapp/pitch_deck_agent/
Plain text for AIs: https://kody-w.github.io/RAR/a/@rapp/pitch_deck_agent/agent.md
