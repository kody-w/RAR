# SharePoint List Insight Report Generator (@cat-agent-skills/sharepoint_list_insight_report_generator)

Automatically discovers and validates a SharePoint list within a connected knowledge source, analyzes its structure and data, identifies key business insights, and generates a downloadable interactive HTML report. The report includes dynamic filters, interactive charts, sortable and searchable tables with pagination, detailed record drill-down through modal popups, and direct links to open items…

Lives in CAT Agent Skills: https://microsoft.github.io/cat-agent-skills/#sharepoint-list-insight-report-generator
Take it from there. What RAR has is a signpost: an agent that says what the skill does and where it is. These steps load the signpost.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/sharepoint_list_insight_report_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sharepoint_list_insight_report_generator_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sharepoint_list_insight_report_generator/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@cat-agent-skills/sharepoint_list_insight_report_generator_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@cat-agent-skills/sharepoint_list_insight_report_generator
Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/sharepoint_list_insight_report_generator/
Plain text for AIs: https://kody-w.github.io/RAR/a/@cat-agent-skills/sharepoint_list_insight_report_generator/agent.md
