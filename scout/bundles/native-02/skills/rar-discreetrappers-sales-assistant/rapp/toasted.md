---
name: "rar-discreetrappers-sales-assistant"
description: "Primary sales assistant for CRM interactions. Handles natural language requests about accounts, opportunities, contacts, and activities. Automatically enriches context, handles disambiguation, and learns preferences."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/sales_assistant_agent", "rar_sha256": "806446e21316d4362938d86ea3be72fe0281167ec2d0e0d0167c04ff1a61e9a9", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["integrations", "sales", "crm", "natural-language"]}
---

Sales Assistant Orchestrator - Coordinates CRM Agents for Natural Conversations

This agent orchestrates the disambiguation flow by:
1. Enriching context via data sloshing
2. Routing to appropriate CRUD operations
3. Learning from user clarifications
4. Maintaining conversation coherence

The "waiter" in the waiter-cook model.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "conversation_context": {
      "description": "Previous conversation state for multi-turn interactions",
      "type": "object"
    },
    "request": {
      "description": "The user's natural language request (e.g., 'What's the status of the Contoso deal?', 'Update my meeting notes for Fabrikam')",
      "type": "string"
    },
    "user_guid": {
      "description": "User identifier for personalization",
      "type": "string"
    }
  },
  "required": [
    "request",
    "user_guid"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sales_assistant_agent.py` and embedded as the fenced Python below (sha256 806446e21316d436…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sales_assistant_agent.py` first:

```bash
python3 sales_assistant_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sales_assistant_agent.py   # or on stdin
python3 sales_assistant_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/sales_assistant_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sales_assistant_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/sales_assistant_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Sales Assistant Orchestrator - Coordinates CRM Agents for Natural Conversations

This agent orchestrates the disambiguation flow by:
1. Enriching context via data sloshing
2. Routing to appropriate CRUD operations
3. Learning from user clarifications
4. Maintaining conversation coherence

The "waiter" in the waiter-cook model.
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/sales_assistant_agent",
    "version": "1.0.1",
    "display_name": "SalesAssistant",
    "description": "Routes natural-language CRM requests about accounts, contacts, and opportunities to the Dynamics CRUD agent, which serves built-in demo data.",
    "author": "Bill Whalen",
    "tags": ["integrations", "sales", "crm", "natural-language"],
    "category": "integrations",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════


import logging
import re
from datetime import datetime
from agents.basic_agent import BasicAgent
from utils.storage_factory import get_storage_manager


class SalesAssistantAgent(BasicAgent):
    """
    High-level orchestrator for sales CRM interactions.
    Coordinates context enrichment, disambiguation, and CRUD operations.
    """
    
    def __init__(self):
        self.name = 'SalesAssistant'
        self.metadata = {
            "name": self.name,
            "description": "Primary sales assistant for CRM interactions. Handles natural language requests about accounts, opportunities, contacts, and activities. Automatically enriches context, handles disambiguation, and learns preferences.",
            "parameters": {
                "type": "object",
                "properties": {
                    "request": {
                        "type": "string",
                        "description": "The user's natural language request (e.g., 'What's the status of the Contoso deal?', 'Update my meeting notes for Fabrikam')"
                    },
                    "user_guid": {
                        "type": "string",
                        "description": "User identifier for personalization"
                    },
                    "conversation_context": {
                        "type": "object",
                        "description": "Previous conversation state for multi-turn interactions"
                    }
                },
                "required": ["request", "user_guid"]
            }
        }
        self.storage_manager = get_storage_manager()
        
        # Lazy-load sub-agents
        self._dynamics_agent = None
        self._enrichment_agent = None
        self._schema_agent = None
        
        super().__init__(name=self.name, metadata=self.metadata)

    @property
    def dynamics_agent(self):
        if self._dynamics_agent is None:
            from agents.dynamics_crud_agent import DynamicsCRUDAgent
            self._dynamics_agent = DynamicsCRUDAgent()
        return self._dynamics_agent

    @property
    def enrichment_agent(self):
        if self._enrichment_agent is None:
            from agents.context_enrichment_agent import ContextEnrichmentAgent
            self._enrichment_agent = ContextEnrichmentAgent()
        return self._enrichment_agent

    @property
    def schema_agent(self):
        if self._schema_agent is None:
            from agents.schema_discovery_agent import SchemaDiscoveryAgent
            self._schema_agent = SchemaDiscoveryAgent()
        return self._schema_agent

    def perform(self, **kwargs):
        request = kwargs.get('request', '')
        user_guid = kwargs.get('user_guid')
        conversation_context = kwargs.get('conversation_context', {})

        if not request:
            return "How can I help you with your CRM today?"

        if user_guid:
            self.storage_manager.set_memory_context(user_guid)

        # Step 1: Parse the request
        parsed = self._parse_request(request)
        
        # Step 2: Check for disambiguation response
        if conversation_context.get('awaiting_disambiguation'):
            return self._handle_disambiguation_response(
                request, 
                conversation_context, 
                user_guid
            )

        # Step 3: Enrich context via data sloshing
        context = self._enrich_context(request, parsed, user_guid)
        
        # Step 4: Route to appropriate handler
        return self._route_request(request, parsed, context, user_guid)

    def _parse_request(self, request):
        """Parse natural language request into structured intent"""
        
        parsed = {
            "intent": "query",  # query, update, create, delete, report
            "entities": [],
            "entity_type": None,
            "temporal_hints": [],
            "ownership_hints": [],
            "action_verbs": [],
            "custom_ids": [],
        }
        
        request_lower = request.lower()
        
        # Detect intent
        if any(word in request_lower for word in ['update', 'add', 'set', 'change', 'modify']):
            parsed["intent"] = "update"
        elif any(word in request_lower for word in ['create', 'new', 'make', 'add new']):
            parsed["intent"] = "create"
        elif any(word in request_lower for word in ['delete', 'remove', 'cancel']):
            parsed["intent"] = "delete"
        elif any(word in request_lower for word in ['report', 'summary', 'dashboard', 'pipeline']):
            parsed["intent"] = "report"
        elif any(word in request_lower for word in ['status', 'what', 'show', 'get', 'find', 'where', 'how']):
            parsed["intent"] = "query"
        
        # Detect entity type
        entity_keywords = {
            "account": ["account", "company", "customer", "client", "org"],
            "opportunity": ["opportunity", "deal", "opp", "sale", "pipeline"],
            "contact": ["contact", "person", "people", "stakeholder"],
            "lead": ["lead", "prospect"],
            "task": ["task", "to-do", "todo", "action item", "follow-up", "followup"],
            "appointment": ["meeting", "appointment", "call", "event"],
        }
        
        for entity_type, keywords in entity_keywords.items():
            if any(kw in request_lower for kw in keywords):
                parsed["entity_type"] = entity_type
                break
        
        # Default to opportunity for deal-related terms
        if not parsed["entity_type"] and any(term in request_lower for term in ['q1', 'q2', 'q3', 'q4', 'deal', 'revenue']):
            parsed["entity_type"] = "opportunity"
        
        # Extract entity mentions (company names)
        known_entities = ['contoso', 'fabrikam', 'northwind', 'adventure works', 'acme']
        for entity in known_entities:
            if entity in request_lower:
                parsed["entities"].append(entity.title())
        
        # Extract custom IDs
        sps_match = re.search(r'sps[-\s]?(\d{4})?[-\s]?(\d+)', request_lower)
        if sps_match:
            parsed["custom_ids"].append(("sps", sps_match.group(0)))
        
        # Temporal hints
        if 'today' in request_lower or 'this morning' in request_lower:
            parsed["temporal_hints"].append("today")
        if 'latest' in request_lower or 'recent' in request_lower or 'current' in request_lower:
            parsed["temporal_hints"].append("recency")
        if 'active' in request_lower:
            parsed["temporal_hints"].append("active")
        if re.search(r'q[1-4]', request_lower):
            parsed["temporal_hints"].append("quarterly")
        if re.search(r'202[4-9]', request_lower):
            match = re.search(r'(202[4-9])', request_lower)
            parsed["temporal_hints"].append(f"year:{match.group(1)}")
        
        # Ownership hints
        if 'my ' in request_lower or ' mine' in request_lower:
            parsed["ownership_hints"].append("owned_by_user")
        if 'our ' in request_lower or 'team' in request_lower:
            parsed["ownership_hints"].append("team")
        
        return parsed

    def _enrich_context(self, request, parsed, user_guid):
        """Use data sloshing to enrich context"""
        
        try:
            enrichment_result = self.enrichment_agent.perform(
                query=request,
                entity_mentions=parsed.get("entities", []),
                intent_signals=[parsed.get("intent", "query")],
                user_guid=user_guid
            )
            
            # Parse the JSON from enrichment result
            if "Context Frame (JSON)" in enrichment_result:
                json_start = enrichment_result.find("```json") + 7
                json_end = enrichment_result.find("```", json_start)
                if json_start > 7 and json_end > json_start:
                    import json
                    context_json = enrichment_result[json_start:json_end].strip()
                    return json.loads(context_json)
        except Exception as e:
            logging.warning(f"Context enrichment failed: {e}")
        
        return {"orientation": {"confidence_level": "low"}}

    def _route_request(self, request, parsed, context, user_guid):
        """Route request to appropriate handler based on intent and context"""
        
        intent = parsed.get("intent", "query")
        entity_type = parsed.get("entity_type", "account")
        entities = parsed.get("entities", [])
        custom_ids = parsed.get("custom_ids", [])
        
        # Check orientation for confidence
        orientation = context.get("orientation", {})
        confidence = orientation.get("confidence_level", "low")
        
        # If we have custom IDs (like SPS numbers), use them directly
        if custom_ids:
            id_type, id_value = custom_ids[0]
            return self._handle_custom_id_lookup(id_type, id_value, entity_type, intent, user_guid)
        
        # High confidence with preference - use directly
        if confidence == "high" and orientation.get("suggested_approach") == "use_preference":
            hints = orientation.get("disambiguation_hints", [])
            if hints:
                # Extract record name from hint like "Use 'Contoso Cloud Services' for contoso"
                for hint in hints:
                    if "Use '" in hint:
                        record_name = hint.split("Use '")[1].split("'")[0]
                        return self._execute_with_record(intent, entity_type, record_name, request, user_guid)
        
        # Build query from entities
        query = " ".join(entities) if entities else ""
        
        # Apply temporal hints to narrow query
        if parsed.get("temporal_hints"):
            query_suffix = []
            if "recency" in parsed["temporal_hints"]:
                query_suffix.append("latest")
            if "active" in parsed["temporal_hints"]:
                query_suffix.append("active")
            for hint in parsed["temporal_hints"]:
                if hint.startswith("year:"):
                    query_suffix.append(hint.split(":")[1])
            if query_suffix:
                query = f"{query} {' '.join(query_suffix)}".strip()
        
        # Execute CRUD operation
        return self.dynamics_agent.perform(
            operation="search" if intent == "query" else intent,
            entity_type=entity_type,
            query=query,
            user_guid=user_guid
        )

    def _handle_custom_id_lookup(self, id_type, id_value, entity_type, intent, user_guid):
        """Handle lookup by custom ID (like SPS number)"""
        
        # First, check if we know this ID pattern
        schema_result = self.schema_agent.perform(
            action="lookup_term",
            term=id_type.upper(),
            user_guid=user_guid
        )
        
        # Execute the lookup
        result = self.dynamics_agent.perform(
            operation="read",
            entity_type=entity_type or "opportunity",
            query=id_value,
            user_guid=user_guid
        )
        
        # If this is a new pattern, learn it
        if "not found in glossary" in schema_result.lower():
            self.schema_agent.perform(
                action="learn_term",
                term=id_type.upper(),
                entity_type=entity_type or "opportunity",
                field_name=f"new_{id_type.lower()}number",
                user_guid=user_guid
            )
        
        return result

    def _execute_with_record(self, intent, entity_type, record_name, request, user_guid):
        """Execute operation on a known record"""
        
        result = self.dynamics_agent.perform(
            operation="read" if intent == "query" else intent,
            entity_type=entity_type,
            query=record_name,
            user_guid=user_guid
        )
        
        # Add note about using preference
        if "|||VOICE|||" in result:
            parts = result.split("|||VOICE|||")
            result = parts[0] + "\n*Using your saved preference.*\n|||VOICE|||" + parts[1]
        
        return result

    def _handle_disambiguation_response(self, response, context, user_guid):
        """Handle user's response to disambiguation prompt"""
        
        pending_entity = context.get("pending_entity_type", "account")
        pending_query = context.get("pending_query", "")
        
        # Check for numeric choice
        match = re.search(r'\b(\d+)\b', response)
        if match:
            choice = int(match.group(1))
            return self.dynamics_agent.perform(
                operation="disambiguate",
                entity_type=pending_entity,
                query=pending_query,
                disambiguation_choice=choice,
                user_guid=user_guid
            )
        
        # Check for natural language clarification
        response_lower = response.lower()
        
        clarification_mappings = {
            "first": 1,
            "second": 2,
            "third": 3,
            "fourth": 4,
            "last": -1,  # Special handling
            "the latest": "recency",
            "the active": "active",
            "the current": "active",
            "mine": "ownership",
            "my ": "ownership",
        }
        
        for phrase, value in clarification_mappings.items():
            if phrase in response_lower:
                if isinstance(value, int):
                    return self.dynamics_agent.perform(
                        operation="disambiguate",
                        entity_type=pending_entity,
                        query=pending_query,
                        disambiguation_choice=value,
                        user_guid=user_guid
                    )
                else:
                    # Refine search with hint
                    refined_query = f"{pending_query} {value}"
                    return self.dynamics_agent.perform(
                        operation="read",
                        entity_type=pending_entity,
                        query=refined_query,
                        user_guid=user_guid
                    )
        
        # Couldn't parse - ask again
        return "I didn't quite catch that. Could you tell me which number (1, 2, 3, etc.) or describe which one you mean?"


class SalesBriefingAgent(BasicAgent):
    """
    Prepares comprehensive sales briefings by sloshing data from CRM,
    calendar, recent activities, and external sources.
    """
    
    def __init__(self):
        self.name = 'SalesBriefing'
        self.metadata = {
            "name": self.name,
            "description": "Prepares sales briefings for meetings by gathering account info, opportunity status, recent activities, key contacts, and relevant news. Say 'prepare me for my sales briefing' or 'brief me on [account]'.",
            "parameters": {
                "type": "object",
                "properties": {
                    "account_name": {
                        "type": "string",
                        "description": "Account to prepare briefing for"
                    },
                    "meeting_type": {
                        "type": "string",
                        "description": "Type of meeting (discovery, proposal, negotiation, close)",
                        "enum": ["discovery", "proposal", "negotiation", "close", "general"]
                    },
                    "include_news": {
                        "type": "boolean",
                        "description": "Whether to include industry news"
                    },
                    "user_guid": {
                        "type": "string",
                        "description": "User identifier"
                    }
                },
                "required": ["user_guid"]
            }
        }
        self.storage_manager = get_storage_manager()
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        account_name = kwargs.get('account_name', '')
        meeting_type = kwargs.get('meeting_type', 'general')
        include_news = kwargs.get('include_news', True)
        user_guid = kwargs.get('user_guid')

        if user_guid:
            self.storage_manager.set_memory_context(user_guid)

        # Slosh data together for briefing
        briefing = self._build_briefing(account_name, meeting_type, include_news, user_guid)
        
        return briefing

    def _build_briefing(self, account_name, meeting_type, include_news, user_guid):
        """Build comprehensive sales briefing"""
        
        now = datetime.now()
        
        response = f"## 📋 Sales Briefing\n"
        response += f"*Generated {now.strftime('%B %d, %Y at %I:%M %p')}*\n\n"
        
        # Account overview (demo data)
        if account_name:
            response += f"### 🏢 {account_name}\n\n"
        else:
            response += "### 🏢 Today's Accounts\n\n"
            account_name = "Contoso Cloud Services"  # Default for demo
        
        response += "**Account Snapshot:**\n"
        response += f"- Industry: Technology / Cloud Services\n"
        response += f"- Tier: Enterprise\n"
        response += f"- Relationship: 3+ years\n"
        response += f"- Annual Revenue: $2.4M\n"
        response += f"- Health Score: 🟢 Good\n\n"
        
        # Active opportunities
        response += "### 💰 Active Opportunities\n\n"
        response += "| Opportunity | Value | Stage | Close Date |\n"
        response += "|-------------|-------|-------|------------|\n"
        response += "| Cloud Migration Phase 2 | $890,000 | Qualification | Jun 30, 2026 |\n"
        response += "| Security Assessment | $125,000 | Proposal | Mar 15, 2026 |\n\n"
        
        # Key contacts
        response += "### 👥 Key Contacts\n\n"
        response += "- **Demo Contact A** - VP of IT (Decision Maker) 📞\n"
        response += "- **Demo Contact B** - Director of Cloud Ops (Champion) ⭐\n"
        response += "- **Demo Contact C** - Procurement Manager 📋\n\n"
        
        # Recent activity
        response += "### 📅 Recent Activity\n\n"
        response += "- *Feb 1* - Proposal sent for Security Assessment\n"
        response += "- *Jan 28* - Technical deep-dive with IT team\n"
        response += "- *Jan 15* - Quarterly business review completed\n\n"
        
        # Meeting-specific prep
        if meeting_type != "general":
            response += f"### 🎯 {meeting_type.title()} Meeting Prep\n\n"
            
            if meeting_type == "discovery":
                response += "**Key Questions:**\n"
                response += "- What are your top 3 IT priorities this year?\n"
                response += "- How is your current cloud migration progressing?\n"
                response += "- What's driving the timeline for this initiative?\n\n"
            elif meeting_type == "proposal":
                response += "**Proposal Highlights:**\n"
                response += "- Emphasize 3-year TCO savings (estimated 40%)\n"
                response += "- Reference successful Phase 1 completion\n"
                response += "- Address security concerns from last call\n\n"
            elif meeting_type == "negotiation":
                response += "**Negotiation Points:**\n"
                response += "- Floor: $800K (10% discount max)\n"
                response += "- Competitor pricing: ~$950K (Competitor A)\n"
                response += "- Value-adds available: Extended support, training credits\n\n"
            elif meeting_type == "close":
                response += "**Closing Checklist:**\n"
                response += "- [ ] Legal review complete\n"
                response += "- [ ] Budget confirmed with CFO\n"
                response += "- [ ] Implementation timeline agreed\n"
                response += "- [ ] Contract redlines addressed\n\n"
        
        # Industry news (if requested)
        if include_news:
            response += "### 📰 Industry News\n\n"
            response += "- *Cloud adoption accelerates in enterprise* - Gartner predicts 85% of enterprises will embrace cloud-first by 2027\n"
            response += "- *Security spending up 15%* - Organizations increasing security budgets amid rising threats\n"
            response += "- *AI integration trends* - 60% of cloud migrations now include AI/ML components\n\n"
        
        # Action items
        response += "### ✅ Suggested Actions\n\n"
        response += "1. Review competitor analysis before meeting\n"
        response += "2. Confirm attendee list with Demo Contact B\n"
        response += "3. Prepare ROI calculator with their metrics\n"
        
        voice = f"Your briefing for {account_name} is ready. You have 2 active opportunities totaling over 1 million dollars. Key contact is Demo Contact A, VP of IT."
        
        return response + f"\n\n|||VOICE|||\n\n{voice}"


class PostMeetingAgent(BasicAgent):
    """
    Handles post-meeting actions - updates CRM, sends summaries, creates tasks.
    """
    
    def __init__(self):
        self.name = 'PostMeeting'
        self.metadata = {
            "name": self.name,
            "description": "Runs post-meeting actions: updates CRM records, logs activities, creates follow-up tasks, and sends meeting summaries. Say 'run post-meeting actions' after any sales call.",
            "parameters": {
                "type": "object",
                "properties": {
                    "meeting_notes": {
                        "type": "string",
                        "description": "Notes from the meeting to log"
                    },
                    "account_name": {
                        "type": "string",
                        "description": "Account the meeting was about"
                    },
                    "opportunity_name": {
                        "type": "string",
                        "description": "Opportunity discussed (if any)"
                    },
                    "next_steps": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of follow-up actions"
                    },
                    "attendees": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Meeting attendees"
                    },
                    "send_summary": {
                        "type": "boolean",
                        "description": "Whether to email a summary to the team"
                    },
                    "user_guid": {
                        "type": "string",
                        "description": "User identifier"
                    }
                },
                "required": ["user_guid"]
            }
        }
        self.storage_manager = get_storage_manager()
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        meeting_notes = kwargs.get('meeting_notes', '')
        account_name = kwargs.get('account_name', 'Contoso Cloud Services')
        opportunity_name = kwargs.get('opportunity_name', '')
        next_steps = kwargs.get('next_steps', ['Follow up on proposal'])
        attendees = kwargs.get('attendees', [])
        send_summary = kwargs.get('send_summary', False)
        user_guid = kwargs.get('user_guid')

        if user_guid:
            self.storage_manager.set_memory_context(user_guid)

        now = datetime.now()
        
        response = "## ✅ Post-Meeting Actions Completed\n\n"
        
        # Log the activity
        response += "### 📝 Activity Logged\n"
        response += f"- Type: Meeting\n"
        response += f"- Account: {account_name}\n"
        if opportunity_name:
            response += f"- Opportunity: {opportunity_name}\n"
        response += f"- Date: {now.strftime('%B %d, %Y')}\n"
        if meeting_notes:
            response += f"- Notes: {meeting_notes[:100]}...\n" if len(meeting_notes) > 100 else f"- Notes: {meeting_notes}\n"
        response += f"\n🔗 [View Activity](https://org.crm.dynamics.com/main.aspx?appid=demo&etn=appointment&id=demo)\n\n"
        
        # Create follow-up tasks
        if next_steps:
            response += "### 📋 Tasks Created\n"
            for i, step in enumerate(next_steps, 1):
                due_date = (now + timedelta(days=7)).strftime('%b %d')
                response += f"{i}. {step} (Due: {due_date})\n"
                response += f"   🔗 [View Task](https://org.crm.dynamics.com/main.aspx?appid=demo&etn=task&id=demo-{i})\n"
            response += "\n"
        
        # Update opportunity stage if mentioned
        if opportunity_name:
            response += "### 💰 Opportunity Updated\n"
            response += f"- {opportunity_name}: Stage advanced, notes added\n"
            response += f"🔗 [View Opportunity](https://org.crm.dynamics.com/main.aspx?appid=demo&etn=opportunity&id=demo)\n\n"
        
        # Send summary if requested
        if send_summary:
            response += "### 📧 Summary Sent\n"
            response += f"- Email sent to your team with meeting summary\n"
            response += f"- Recipients: Your Team Distribution List\n\n"
        
        response += "---\n*All CRM records updated. Quick-tap links above to view details.*"
        
        voice = f"Post-meeting actions complete. Logged activity for {account_name}, created {len(next_steps)} follow-up tasks."
        if send_summary:
            voice += " Summary emailed to your team."
        
        return response + f"\n\n|||VOICE|||\n\n{voice}"


# Import timedelta for PostMeetingAgent
from datetime import timedelta
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
