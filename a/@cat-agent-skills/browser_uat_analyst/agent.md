# Browser UAT Analyst (@cat-agent-skills/browser_uat_analyst)

Run evidence-driven UAT on any browser-based app — Copilot Studio, Power Platform, Dataverse, Dynamics 365, admin centres, or a custom web app — with Playwright execution, a screenshot evidence ledger, and failure classification that separates product defects from tenant config.

Lives in CAT Agent Skills: https://microsoft.github.io/cat-agent-skills/#browser-uat-analyst
Take it from there. What RAR has is a signpost: an agent that says what the skill does and where it is. These steps load the signpost.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/browser_uat_analyst_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/browser_uat_analyst_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/browser_uat_analyst/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@cat-agent-skills/browser_uat_analyst_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@cat-agent-skills/browser_uat_analyst
Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/browser_uat_analyst/
Plain text for AIs: https://kody-w.github.io/RAR/a/@cat-agent-skills/browser_uat_analyst/agent.md
