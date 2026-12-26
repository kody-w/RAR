# MomentFactory (converged singleton) (@rarbookworld/momentfactory)

Converts a moment (commit, message, idea) into a publishable Drop through seven inlined LLM personas, calling Azure OpenAI.

Needs a paid OpenAI or Azure key, and a Brainstem that can load it, as the standard one cannot.

Can't run in today's Brainstem: it refuses the file. The steps below will not get it to work.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@rarbookworld/momentfactory_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/momentfactory_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rarbookworld/momentfactory/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Required environment variables: AZURE_OPENAI_ENDPOINT, AZURE_OPENAI_API_KEY, AZURE_OPENAI_DEPLOYMENT
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@rarbookworld/momentfactory_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@rarbookworld/momentfactory
Page: https://kody-w.github.io/RAR/a/@rarbookworld/momentfactory/
Plain text for AIs: https://kody-w.github.io/RAR/a/@rarbookworld/momentfactory/agent.md
