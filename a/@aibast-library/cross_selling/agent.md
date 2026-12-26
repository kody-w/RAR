# Cross Selling Opportunities Agent (@aibast-library/cross_selling)

Identify and prioritize expansion opportunities to drive revenue growth and strengthen customer relationships.

Lives in AIBAST Agents Library: https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/general_stacks/cross_selling_opportunities_stack/cross_selling_agent.py
Take it from there. What RAR has is a signpost: an agent that says what the skill does and where it is. These steps load the signpost.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/cross_selling_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/cross_selling_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/cross_selling/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@aibast-library/cross_selling_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@aibast-library/cross_selling
Page: https://kody-w.github.io/RAR/a/@aibast-library/cross_selling/
Plain text for AIs: https://kody-w.github.io/RAR/a/@aibast-library/cross_selling/agent.md
