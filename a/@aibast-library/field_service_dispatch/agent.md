# Field Service Dispatch Agent (@aibast-library/field_service_dispatch)

Provide read-only field-service decision support from a synthetic metro-utility snapshot: tomorrow's job dashboard, schedule optimization with travel savings, skill-matched crew routes, an emergency outage response draft, live outage status with customer impact, the post-incident review, and prevention work orders with the monthly operations report. The agent never dispatches or reroutes a crew,…

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/field_service_dispatch_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/field_service_dispatch_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/field_service_dispatch/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@aibast-library/field_service_dispatch_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@aibast-library/field_service_dispatch
Page: https://kody-w.github.io/RAR/a/@aibast-library/field_service_dispatch/
Plain text for AIs: https://kody-w.github.io/RAR/a/@aibast-library/field_service_dispatch/agent.md
