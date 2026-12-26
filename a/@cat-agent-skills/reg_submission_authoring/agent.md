# Reg Submission Authoring (@cat-agent-skills/reg_submission_authoring)

A cited first draft of a clinical study report or 510(k) section set: plan the sections from the locked protocol, SAP and TLFs, draft each one from source facts, check every number and population against the sources and assemble the draft with its open items.

Lives in CAT Agent Skills: https://microsoft.github.io/cat-agent-skills/#reg-submission-authoring
Take it from there. What RAR has is a signpost: an agent that says what the skill does and where it is. These steps load the signpost.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/reg_submission_authoring_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/reg_submission_authoring_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/reg_submission_authoring/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@cat-agent-skills/reg_submission_authoring_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@cat-agent-skills/reg_submission_authoring
Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/reg_submission_authoring/
Plain text for AIs: https://kody-w.github.io/RAR/a/@cat-agent-skills/reg_submission_authoring/agent.md
