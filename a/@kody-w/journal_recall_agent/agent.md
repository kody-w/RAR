# Journal Recall (@kody-w/journal_recall_agent)

Finds earlier conversations in the owner's Brainstem Journal (what did I ask about X, what did we say last Tuesday) and pauses or resumes the journal's recording from chat.

Needs the Brainstem Journal, a separate program that isn't included, running on your computer.

Can't run in today's Brainstem: it needs a journal program that RAR doesn't have. The steps below will not get it to work.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/journal_recall_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/journal_recall_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/journal_recall_agent/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@kody-w/journal_recall_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@kody-w/journal_recall_agent
Page: https://kody-w.github.io/RAR/a/@kody-w/journal_recall_agent/
Plain text for AIs: https://kody-w.github.io/RAR/a/@kody-w/journal_recall_agent/agent.md
