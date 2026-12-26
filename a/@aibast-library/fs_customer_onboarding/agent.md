# Customer Onboarding Agent (@aibast-library/fs_customer_onboarding)

Orchestrate client onboarding journeys with unified workflows to accelerate revenue and mitigate compliance risk.

Lives in AIBAST Agents Library: https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/financial_services_stacks/customer_onboarding_fs_stack/customer_onboarding_fs_agent.py
Take it from there. What RAR has is a signpost: an agent that says what the skill does and where it is. These steps load the signpost.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/fs_customer_onboarding_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/fs_customer_onboarding_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/fs_customer_onboarding/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@aibast-library/fs_customer_onboarding_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@aibast-library/fs_customer_onboarding
Page: https://kody-w.github.io/RAR/a/@aibast-library/fs_customer_onboarding/
Plain text for AIs: https://kody-w.github.io/RAR/a/@aibast-library/fs_customer_onboarding/agent.md
