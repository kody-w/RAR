# Order Entry Validation Agent (@aibast-library/order_entry_validation)

Points to "Order Entry Validation Agent" in "AIBAST Agents Library" and doesn't do it itself: Turn inbound customer purchase orders into validated draft sales orders: extract every PO field, check prices and terms against the accepted quote, catch invalid product configurations, classify the order, and hand a specialist a draft with each exception called out before entry.

It shows the idea on made-up data and lives in the AIBAST Agents Library. RAR only shows the way.
The real one: https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/manufacturing_stacks/order_entry_validation_stack/order_entry_validation_agent.py

Don't load RAR's own file of this name as if it were that skill: it holds general steps only.

Page: https://kody-w.github.io/RAR/a/@aibast-library/order_entry_validation/
Plain text for AIs: https://kody-w.github.io/RAR/a/@aibast-library/order_entry_validation/agent.md
