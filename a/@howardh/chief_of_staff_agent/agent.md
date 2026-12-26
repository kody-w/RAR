# ChiefOfStaff (@howardh/chief_of_staff_agent)

Generates M365-grounded briefs, inbox triage, meeting prep, commitment tracking, and drafts via the WorkIQ CLI, plus HN/DDG signal scans.

Needs Microsoft's WorkIQ program, signed in to your Microsoft 365 work account.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@howardh/chief_of_staff_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/chief_of_staff_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@howardh/chief_of_staff_agent/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@howardh/chief_of_staff_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@howardh/chief_of_staff_agent
Page: https://kody-w.github.io/RAR/a/@howardh/chief_of_staff_agent/
Plain text for AIs: https://kody-w.github.io/RAR/a/@howardh/chief_of_staff_agent/agent.md
