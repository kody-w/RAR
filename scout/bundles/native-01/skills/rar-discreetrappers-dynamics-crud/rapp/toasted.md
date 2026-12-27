---
name: "rar-discreetrappers-dynamics-crud"
description: "Performs CRUD operations on Dynamics 365 entities (accounts, contacts, opportunities, leads, tasks, activities). Handles disambiguation when multiple records match a query by asking clarifying questions and learning user preferences."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/dynamics_crud_agent", "rar_sha256": "5ecb7c5df541c3659764417cb7cc0122fec1954583390881e4e9fee7bea60e3a", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["integrations", "dynamics-365", "crm", "crud", "microsoft"]}
---

Dynamics 365 CRUD Agent - Entity Operations with Disambiguation

This agent handles Create, Read, Update, Delete operations against Dynamics 365
with built-in disambiguation when multiple records match a query.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "data": {
      "description": "Data to create or update (field-value pairs)",
      "type": "object"
    },
    "disambiguation_choice": {
      "description": "User's choice when disambiguating (1-based index)",
      "type": "integer"
    },
    "entity_type": {
      "description": "The Dynamics 365 entity type",
      "enum": [
        "account",
        "contact",
        "opportunity",
        "lead",
        "task",
        "phonecall",
        "email",
        "appointment"
      ],
      "type": "string"
    },
    "operation": {
      "description": "The CRUD operation to perform",
      "enum": [
        "create",
        "read",
        "update",
        "delete",
        "search",
        "disambiguate"
      ],
      "type": "string"
    },
    "query": {
      "description": "Search query or entity name to find (e.g., 'Contoso', 'Q1 Enterprise Deal', 'SPS-2026-0142')",
      "type": "string"
    },
    "record_id": {
      "description": "Specific record ID for update/delete operations",
      "type": "string"
    },
    "user_guid": {
      "description": "User identifier for preference storage",
      "type": "string"
    }
  },
  "required": [
    "operation",
    "entity_type"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `dynamics_crud_agent.py` and embedded as the fenced Python below (sha256 5ecb7c5df541c365…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `dynamics_crud_agent.py` first:

```bash
python3 dynamics_crud_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 dynamics_crud_agent.py   # or on stdin
python3 dynamics_crud_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/dynamics_crud_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/dynamics_crud_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/dynamics_crud_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Dynamics 365 CRUD Agent - Entity Operations with Disambiguation

This agent handles Create, Read, Update, Delete operations against Dynamics 365
with built-in disambiguation when multiple records match a query.
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/dynamics_crud_agent",
    "version": "1.0.1",
    "display_name": "DynamicsCRUD",
    "description": "Simulates Dynamics 365 CRUD on accounts, contacts, opportunities, and leads with disambiguation, using built-in demo data.",
    "author": "Bill Whalen",
    "tags": ["integrations", "dynamics-365", "crm", "crud", "microsoft"],
    "category": "integrations",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════


import logging
import json
import re
from datetime import datetime
from agents.basic_agent import BasicAgent
from utils.storage_factory import get_storage_manager

# Try to import Dynamics SDK, fall back to demo mode if not available
try:
    from azure.identity import DefaultAzureCredential
    DYNAMICS_SDK_AVAILABLE = True
except ImportError:
    DYNAMICS_SDK_AVAILABLE = False


class DynamicsCRUDAgent(BasicAgent):
    def __init__(self):
        self.name = 'DynamicsCRUD'
        self.metadata = {
            "name": self.name,
            "description": "Performs CRUD operations on Dynamics 365 entities (accounts, contacts, opportunities, leads, tasks, activities). Handles disambiguation when multiple records match a query by asking clarifying questions and learning user preferences.",
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "description": "The CRUD operation to perform",
                        "enum": ["create", "read", "update", "delete", "search", "disambiguate"]
                    },
                    "entity_type": {
                        "type": "string",
                        "description": "The Dynamics 365 entity type",
                        "enum": ["account", "contact", "opportunity", "lead", "task", "phonecall", "email", "appointment"]
                    },
                    "query": {
                        "type": "string",
                        "description": "Search query or entity name to find (e.g., 'Contoso', 'Q1 Enterprise Deal', 'SPS-2026-0142')"
                    },
                    "data": {
                        "type": "object",
                        "description": "Data to create or update (field-value pairs)"
                    },
                    "record_id": {
                        "type": "string",
                        "description": "Specific record ID for update/delete operations"
                    },
                    "disambiguation_choice": {
                        "type": "integer",
                        "description": "User's choice when disambiguating (1-based index)"
                    },
                    "user_guid": {
                        "type": "string",
                        "description": "User identifier for preference storage"
                    }
                },
                "required": ["operation", "entity_type"]
            }
        }
        self.storage_manager = get_storage_manager()
        self._pending_disambiguation = {}
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        operation = kwargs.get('operation', 'read')
        entity_type = kwargs.get('entity_type', 'account')
        query = kwargs.get('query', '')
        data = kwargs.get('data', {})
        record_id = kwargs.get('record_id')
        disambiguation_choice = kwargs.get('disambiguation_choice')
        user_guid = kwargs.get('user_guid')

        # Set memory context for preferences
        if user_guid:
            self.storage_manager.set_memory_context(user_guid)

        # Handle disambiguation choice
        if disambiguation_choice is not None and query:
            return self._resolve_disambiguation(entity_type, query, disambiguation_choice, user_guid)

        # Check for user preferences first
        preferred_record = self._check_preferences(entity_type, query, user_guid)
        if preferred_record and operation in ['read', 'update']:
            return self._format_record_response(operation, entity_type, preferred_record)

        # Route to appropriate operation
        if operation == 'create':
            return self._create_record(entity_type, data)
        elif operation == 'read':
            return self._read_records(entity_type, query, user_guid)
        elif operation == 'update':
            return self._update_record(entity_type, query, data, record_id, user_guid)
        elif operation == 'delete':
            return self._delete_record(entity_type, record_id)
        elif operation == 'search':
            return self._search_records(entity_type, query, user_guid)
        else:
            return f"Unknown operation: {operation}"

    def _get_demo_data(self, entity_type, query):
        """Return demo data for testing - simulates Dynamics 365 responses"""
        
        demo_data = {
            "account": [
                {"id": "acc-001", "name": "Contoso Corp - US Enterprise", "region": "North America", "owner": "Demo User A", "last_activity": "2 days ago", "industry": "Technology"},
                {"id": "acc-002", "name": "Contoso Corp - EMEA", "region": "Europe", "owner": "Demo User B", "last_activity": "1 week ago", "industry": "Technology"},
                {"id": "acc-003", "name": "Contoso Cloud Services", "region": "North America", "owner": "You", "last_activity": "Today", "industry": "Cloud"},
                {"id": "acc-004", "name": "Contoso Healthcare Division", "region": "North America", "owner": "Demo User C", "last_activity": "3 weeks ago", "industry": "Healthcare"},
                {"id": "acc-005", "name": "Fabrikam Industries", "region": "North America", "owner": "You", "last_activity": "Yesterday", "industry": "Manufacturing"},
                {"id": "acc-006", "name": "Northwind Traders", "region": "Europe", "owner": "Demo User A", "last_activity": "Today", "industry": "Retail"},
            ],
            "opportunity": [
                {"id": "opp-001", "name": "Q1 Enterprise Deal - 2026", "account": "Fabrikam Ltd", "value": 450000, "stage": "Proposal", "close_date": "2026-03-31", "probability": 70},
                {"id": "opp-002", "name": "Q1 Enterprise Deal - 2025", "account": "Fabrikam Ltd", "value": 380000, "stage": "Won", "close_date": "2025-03-28", "probability": 100},
                {"id": "opp-003", "name": "Q1 Enterprise Deal - 2024", "account": "Fabrikam Ltd", "value": 275000, "stage": "Won", "close_date": "2024-03-29", "probability": 100},
                {"id": "opp-004", "name": "Healthcare Platform Modernization", "account": "Northwind Medical Center", "value": 1250000, "stage": "Negotiation", "close_date": "2026-04-15", "probability": 80, "sps_number": "SPS-2026-0142"},
                {"id": "opp-005", "name": "Cloud Migration Phase 2", "account": "Contoso Cloud Services", "value": 890000, "stage": "Qualification", "close_date": "2026-06-30", "probability": 40},
            ],
            "contact": [
                {"id": "con-001", "name": "Demo Contact A", "title": "Decision Maker", "account": "Northwind Medical Center", "email": "contact.a@example.com"},
                {"id": "con-002", "name": "Demo Contact B", "title": "Technical Lead", "account": "Northwind Medical Center", "email": "contact.b@example.com"},
                {"id": "con-003", "name": "Demo Contact C", "title": "Procurement", "account": "Northwind Medical Center", "email": "contact.c@example.com"},
            ],
            "task": [],
            "lead": [],
        }
        
        # Filter by query if provided
        records = demo_data.get(entity_type, [])
        if query:
            query_lower = query.lower()
            # Check for SPS number pattern
            sps_match = re.match(r'sps[-\s]?(\d{4})?[-\s]?(\d+)', query_lower)
            if sps_match:
                # Search by SPS number
                sps_num = query.upper().replace(' ', '-')
                if not sps_num.startswith('SPS-'):
                    sps_num = f"SPS-2026-{sps_match.group(2).zfill(4)}"
                records = [r for r in records if r.get('sps_number', '').upper() == sps_num]
            else:
                # Regular name search
                records = [r for r in records if query_lower in r.get('name', '').lower()]
        
        return records

    def _read_records(self, entity_type, query, user_guid):
        """Read records with disambiguation if needed"""
        records = self._get_demo_data(entity_type, query)
        
        if not records:
            return f"No {entity_type} records found matching '{query}'."
        
        if len(records) == 1:
            return self._format_single_record(entity_type, records[0])
        
        # Multiple matches - need disambiguation
        return self._request_disambiguation(entity_type, query, records, user_guid)

    def _search_records(self, entity_type, query, user_guid):
        """Search for records"""
        return self._read_records(entity_type, query, user_guid)

    def _request_disambiguation(self, entity_type, query, records, user_guid):
        """Format a disambiguation request for the user"""
        
        # Store pending disambiguation for resolution
        cache_key = f"{entity_type}:{query}"
        self._pending_disambiguation[cache_key] = records
        
        # Build disambiguation response
        header = f"I found **{len(records)} {entity_type}s** matching \"{query}\". Which one did you mean?\n\n"
        
        if entity_type == 'account':
            table = "| # | Account Name | Region | Owner | Last Activity |\n"
            table += "|---|--------------|--------|-------|---------------|\n"
            for i, r in enumerate(records, 1):
                table += f"| {i} | {r['name']} | {r.get('region', 'N/A')} | {r.get('owner', 'N/A')} | {r.get('last_activity', 'N/A')} |\n"
        
        elif entity_type == 'opportunity':
            table = "| # | Opportunity | Account | Est. Value | Stage |\n"
            table += "|---|-------------|---------|------------|-------|\n"
            for i, r in enumerate(records, 1):
                value = f"${r.get('value', 0):,}"
                stage = r.get('stage', 'N/A')
                if stage == 'Won':
                    stage = '**Won** ✓'
                table += f"| {i} | {r['name']} | {r.get('account', 'N/A')} | {value} | {stage} |\n"
        
        else:
            table = "| # | Name | Details |\n"
            table += "|---|------|----------|\n"
            for i, r in enumerate(records, 1):
                table += f"| {i} | {r.get('name', 'N/A')} | {r.get('title', r.get('email', 'N/A'))} |\n"
        
        options = "\n**Quick options:**\n"
        options += "- Reply with a number (1-" + str(len(records)) + ")\n"
        options += "- Say \"the one I work with\" or \"my accounts only\"\n"
        options += "- Provide more context (e.g., \"the 2026 one\", \"the active one\")\n"
        
        voice = f"I found {len(records)} {entity_type}s matching {query}. "
        if entity_type == 'account':
            voice += "Which one - " + ", ".join([r['name'].split(' - ')[-1] if ' - ' in r['name'] else r['name'] for r in records[:3]])
        elif entity_type == 'opportunity':
            voice += "Which year or which stage?"
        voice += "?"
        
        return header + table + options + f"\n\n|||VOICE|||\n\n{voice}"

    def _resolve_disambiguation(self, entity_type, query, choice, user_guid):
        """Resolve a disambiguation choice and optionally store preference"""
        cache_key = f"{entity_type}:{query}"
        records = self._pending_disambiguation.get(cache_key, [])
        
        if not records:
            # Try to re-fetch
            records = self._get_demo_data(entity_type, query)
        
        if not records or choice < 1 or choice > len(records):
            return f"Invalid choice. Please select a number between 1 and {len(records)}."
        
        selected = records[choice - 1]
        
        # Store preference for future
        if user_guid:
            self._store_preference(entity_type, query, selected, user_guid)
        
        # Clear pending disambiguation
        if cache_key in self._pending_disambiguation:
            del self._pending_disambiguation[cache_key]
        
        return self._format_single_record(entity_type, selected, include_preference_note=True)

    def _format_single_record(self, entity_type, record, include_preference_note=False):
        """Format a single record for display"""
        
        if entity_type == 'account':
            response = f"**{record['name']}**\n\n"
            response += f"📋 **Account Details:**\n"
            response += f"- Region: {record.get('region', 'N/A')}\n"
            response += f"- Industry: {record.get('industry', 'N/A')}\n"
            response += f"- Owner: {record.get('owner', 'N/A')}\n"
            response += f"- Last Activity: {record.get('last_activity', 'N/A')}\n"
            response += f"\n🔗 [View in Dynamics](https://org.crm.dynamics.com/main.aspx?appid=demo&etn=account&id={record['id']})\n"
        
        elif entity_type == 'opportunity':
            value = f"${record.get('value', 0):,}"
            response = f"**{record['name']}** ({record.get('account', 'N/A')})\n\n"
            response += f"📊 **Opportunity Details:**\n"
            response += f"- Stage: {record.get('stage', 'N/A')} ({record.get('probability', 0)}% probability)\n"
            response += f"- Est. Value: {value}\n"
            response += f"- Est. Close: {record.get('close_date', 'N/A')}\n"
            if record.get('sps_number'):
                response += f"- SPS Number: {record['sps_number']}\n"
            response += f"\n🔗 [View in Dynamics](https://org.crm.dynamics.com/main.aspx?appid=demo&etn=opportunity&id={record['id']})\n"
        
        else:
            response = f"**{record.get('name', 'Record')}**\n\n"
            for key, value in record.items():
                if key != 'id' and key != 'name':
                    response += f"- {key.replace('_', ' ').title()}: {value}\n"
            response += f"\n🔗 [View in Dynamics](https://org.crm.dynamics.com/main.aspx?appid=demo&etn={entity_type}&id={record['id']})\n"
        
        if include_preference_note:
            query_term = record['name'].split(' - ')[0] if ' - ' in record['name'] else record['name'].split()[0]
            response += f"\n*I'll remember you prefer this {entity_type} when you mention \"{query_term}\".*"
        
        voice = f"{record['name']}"
        if entity_type == 'opportunity':
            voice += f", valued at {value}, currently in {record.get('stage', 'unknown')} stage"
        
        return response + f"\n\n|||VOICE|||\n\n{voice}"

    def _format_record_response(self, operation, entity_type, record):
        """Format response using a known record (from preferences)"""
        return self._format_single_record(entity_type, record, include_preference_note=False)

    def _check_preferences(self, entity_type, query, user_guid):
        """Check if user has a stored preference for this query"""
        if not user_guid or not query:
            return None
        
        try:
            memory_data = self.storage_manager.read_json() or {}
            
            # Look for preference memories
            for key, value in memory_data.items():
                if isinstance(value, dict):
                    theme = value.get('theme', '').lower()
                    message = value.get('message', '').lower()
                    
                    if 'preference' in theme and entity_type in message:
                        # Check if query matches
                        if query.lower() in message:
                            # Extract the preferred record name from the message
                            # Format: "User prefers [Record Name] for [entity_type] queries matching [query]"
                            # Try to find the record in demo data
                            records = self._get_demo_data(entity_type, '')
                            for record in records:
                                if record['name'].lower() in message:
                                    logging.info(f"Found preference: {record['name']} for {query}")
                                    return record
        except Exception as e:
            logging.warning(f"Error checking preferences: {e}")
        
        return None

    def _store_preference(self, entity_type, query, record, user_guid):
        """Store user preference for future disambiguation"""
        try:
            memory_data = self.storage_manager.read_json() or {}
            
            import uuid
            memory_id = str(uuid.uuid4())
            
            # Extract the base query term
            query_term = query.split()[0] if query else entity_type
            
            memory_data[memory_id] = {
                "conversation_id": user_guid,
                "session_id": "current",
                "message": f"User prefers {record['name']} for {entity_type} queries matching {query_term}",
                "mood": "neutral",
                "theme": "preference",
                "date": datetime.now().strftime("%Y-%m-%d"),
                "time": datetime.now().strftime("%H:%M:%S"),
                "entity_type": entity_type,
                "record_id": record['id'],
                "record_name": record['name'],
                "query_pattern": query_term.lower()
            }
            
            self.storage_manager.write_json(memory_data)
            logging.info(f"Stored preference: {record['name']} for {entity_type}/{query_term}")
            
        except Exception as e:
            logging.warning(f"Error storing preference: {e}")

    def _create_record(self, entity_type, data):
        """Create a new record"""
        if not data:
            return f"Error: No data provided to create {entity_type}."
        
        # In demo mode, simulate creation
        record_id = f"demo-{entity_type[:3]}-{datetime.now().strftime('%Y%m%d%H%M%S')}"
        
        response = f"✅ **{entity_type.title()} Created**\n\n"
        response += f"- ID: {record_id}\n"
        for key, value in data.items():
            response += f"- {key.replace('_', ' ').title()}: {value}\n"
        response += f"\n🔗 [View in Dynamics](https://org.crm.dynamics.com/main.aspx?appid=demo&etn={entity_type}&id={record_id})\n"
        
        return response + f"\n\n|||VOICE|||\n\n{entity_type.title()} created successfully."

    def _update_record(self, entity_type, query, data, record_id, user_guid):
        """Update an existing record"""
        
        # If we have a record_id, use it directly
        if record_id:
            response = f"✅ **{entity_type.title()} Updated** (ID: {record_id})\n\n"
            response += "**Fields updated:**\n"
            for key, value in (data or {}).items():
                response += f"- {key.replace('_', ' ').title()}: {value}\n"
            response += f"\n🔗 [View in Dynamics](https://org.crm.dynamics.com/main.aspx?appid=demo&etn={entity_type}&id={record_id})\n"
            return response + f"\n\n|||VOICE|||\n\n{entity_type.title()} updated successfully."
        
        # Otherwise, search and potentially disambiguate
        records = self._get_demo_data(entity_type, query)
        
        if not records:
            return f"No {entity_type} found matching '{query}' to update."
        
        if len(records) == 1:
            record = records[0]
            response = f"✅ **Updated {record['name']}**\n\n"
            response += "**Fields updated:**\n"
            for key, value in (data or {}).items():
                response += f"- {key.replace('_', ' ').title()}: {value}\n"
            response += f"\n🔗 [View in Dynamics](https://org.crm.dynamics.com/main.aspx?appid=demo&etn={entity_type}&id={record['id']})\n"
            return response + f"\n\n|||VOICE|||\n\nUpdated {record['name']}."
        
        # Multiple matches - need disambiguation first
        return self._request_disambiguation(entity_type, query, records, user_guid)

    def _delete_record(self, entity_type, record_id):
        """Delete a record"""
        if not record_id:
            return f"Error: No record ID provided for deletion."
        
        response = f"✅ **{entity_type.title()} Deleted** (ID: {record_id})\n\n"
        response += "The record has been removed from Dynamics 365.\n"
        
        return response + f"\n\n|||VOICE|||\n\n{entity_type.title()} deleted."
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
