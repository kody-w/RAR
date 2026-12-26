# Procurement and Supplier Collaboration Agent (@aibast-library/procurement_supplier_collaboration)

Run a utility's source-to-pay cycle for network materials from a synthetic snapshot: requisitions from the maintenance plan, capital projects and stock replenishment with the recommended route (framework direct award, mini-competition or open tender) and eligible supplier shortlist, answers to supplier questions from the published RFQ pack, weighted bid scoring with a ranked recommendation, purch…

Lives in AIBAST Agents Library: https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/energy_stacks/procurement_supplier_collaboration_stack/procurement_supplier_collaboration_agent.py
Take it from there. What RAR has is a signpost: an agent that says what the skill does and where it is. These steps load the signpost.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@aibast-library/procurement_supplier_collaboration_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/procurement_supplier_collaboration_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@aibast-library/procurement_supplier_collaboration/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapp/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@aibast-library/procurement_supplier_collaboration_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@aibast-library/procurement_supplier_collaboration
Page: https://kody-w.github.io/RAR/a/@aibast-library/procurement_supplier_collaboration/
Plain text for AIs: https://kody-w.github.io/RAR/a/@aibast-library/procurement_supplier_collaboration/agent.md
