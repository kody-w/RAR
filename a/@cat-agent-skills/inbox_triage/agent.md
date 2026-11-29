# Inbox Triage (@cat-agent-skills/inbox_triage)

Clean up Outlook inbox clutter with a review-first triage plan that groups newsletters, notifications, old meeting mail, resolved threads, and duplicates - approved per bucket, moved (never deleted) to folders you can restore from.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/inbox_triage_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/inbox_triage_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/inbox_triage/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@cat-agent-skills/inbox_triage_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@cat-agent-skills/inbox_triage
Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/inbox_triage/
Plain text for AIs: https://kody-w.github.io/RAR/a/@cat-agent-skills/inbox_triage/agent.md
