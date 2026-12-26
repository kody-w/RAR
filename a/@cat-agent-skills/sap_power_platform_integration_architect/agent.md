# SAP–Power Platform Integration Architect (@cat-agent-skills/sap_power_platform_integration_architect)

Your SAP + Microsoft architect: when to use SAP Joule, Microsoft 365 Copilot or Copilot Studio and how they work together; whether to extend in SAP (Fiori, SAP Build) or with Power Platform; and exactly how to connect SAP to Power Platform — connector, gateway, API layer, single sign-on — with a shareable HTML architecture report.

Lives in CAT Agent Skills: https://microsoft.github.io/cat-agent-skills/#sap-power-platform-integration-architect
Take it from there. What RAR has is a signpost: an agent that says what the skill does and where it is. These steps load the signpost.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/sap_power_platform_integration_architect_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sap_power_platform_integration_architect_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sap_power_platform_integration_architect/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@cat-agent-skills/sap_power_platform_integration_architect_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@cat-agent-skills/sap_power_platform_integration_architect
Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sap_power_platform_integration_architect/
Plain text for AIs: https://kody-w.github.io/RAR/a/@cat-agent-skills/sap_power_platform_integration_architect/agent.md
