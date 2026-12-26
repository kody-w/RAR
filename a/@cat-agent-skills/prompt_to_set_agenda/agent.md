# Prompt to Set Agenda (@cat-agent-skills/prompt_to_set_agenda)

Every weekday at 9:00 AM, flags newly set up meetings in the next 3 days that have no agenda, saves one draft email per meeting asking the organizer for an agenda and pre-read, and sends a run summary to Teams and email.

Lives in CAT Agent Skills: https://microsoft.github.io/cat-agent-skills/#prompt-to-set-agenda
Take it from there. What RAR has is a signpost: an agent that says what the skill does and where it is. These steps load the signpost.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/prompt_to_set_agenda_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/prompt_to_set_agenda_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/prompt_to_set_agenda/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@cat-agent-skills/prompt_to_set_agenda_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@cat-agent-skills/prompt_to_set_agenda
Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/prompt_to_set_agenda/
Plain text for AIs: https://kody-w.github.io/RAR/a/@cat-agent-skills/prompt_to_set_agenda/agent.md
