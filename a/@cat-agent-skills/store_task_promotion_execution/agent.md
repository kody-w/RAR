# Store Task & Promotion Execution (@cat-agent-skills/store_task_promotion_execution)

Turn the HQ campaign pack into a store-specific, verifiable execution plan before launch day: map requirements to the store's format and cluster, flag pricing and signage conflicts deterministically, rank exceptions by revenue impact, and draft the readiness checklist and shift brief.

Lives in CAT Agent Skills: https://microsoft.github.io/cat-agent-skills/#store-task-promotion-execution
Take it from there. What RAR has is a signpost: an agent that says what the skill does and where it is. These steps load the signpost.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/store_task_promotion_execution_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/store_task_promotion_execution_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/store_task_promotion_execution/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@cat-agent-skills/store_task_promotion_execution_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@cat-agent-skills/store_task_promotion_execution
Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/store_task_promotion_execution/
Plain text for AIs: https://kody-w.github.io/RAR/a/@cat-agent-skills/store_task_promotion_execution/agent.md
