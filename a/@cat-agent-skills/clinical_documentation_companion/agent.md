# Clinical Docs Companion (@cat-agent-skills/clinical_documentation_companion)

The documents that follow a signed visit note: draft the referral letter, after-visit summary and clinician handoff, build the coding rationale for codes already on the claim and check quality measures, each cited to a line of the note.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@cat-agent-skills/clinical_documentation_companion_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/clinical_documentation_companion_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/clinical_documentation_companion/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@cat-agent-skills/clinical_documentation_companion_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@cat-agent-skills/clinical_documentation_companion
Page: https://kody-w.github.io/RAR/a/@cat-agent-skills/clinical_documentation_companion/
Plain text for AIs: https://kody-w.github.io/RAR/a/@cat-agent-skills/clinical_documentation_companion/agent.md
