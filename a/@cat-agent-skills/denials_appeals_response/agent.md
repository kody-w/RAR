# Denials & Appeals Response (@cat-agent-skills/denials_appeals_response)

A denied claim from the remittance to a draft appeal: classify the denial and its reason codes, attach the governing payer policy and chart evidence, rank the queue by deadline then recoverable value and draft the appeal at the right level.

Lives in CAT Agent Skills: https://microsoft.github.io/cat-agent-skills/#denials-appeals-response
Take it from there. What RAR has is a signpost: an agent that says what the skill does and where it is. These steps load the signpost.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/denials_appeals_response_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/denials_appeals_response_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/denials_appeals_response/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@cat-agent-skills/denials_appeals_response_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@cat-agent-skills/denials_appeals_response
Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/denials_appeals_response/
Plain text for AIs: https://kody-w.github.io/RAR/a/@cat-agent-skills/denials_appeals_response/agent.md
