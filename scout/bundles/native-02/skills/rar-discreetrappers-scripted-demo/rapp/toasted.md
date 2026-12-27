---
name: "rar-discreetrappers-scripted-demo"
description: "Executes scripted demonstrations from JSON files stored in Azure File Storage. This agent reads pre-written demo scenarios and returns the appropriate canned responses based on user input matching. Perfect for consistent, repeatable product demonstrations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/scripted_demo_agent", "rar_sha256": "04e240a1092a8e71d446ab7662792b69cbe54e48d78fa46ec76b4ff19cb78df4", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["productivity", "demos", "scripted", "interactive", "sales"]}
---

Executes scripted demonstrations from JSON files stored in Azure File Storage. This agent reads pre-written demo scenarios and returns the appropriate canned responses based on user input matching. Perfect for consistent, repeatable product demonstrations.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "The action to perform. Options: 'list_demos' (list available demo files), 'load_demo' (load a demo and show its structure), 'respond' (match user input and return canned response)",
      "enum": [
        "list_demos",
        "load_demo",
        "respond"
      ],
      "type": "string"
    },
    "demo_name": {
      "description": "The name of the demo JSON file to load from Azure File Storage (without .json extension). Example: 'Bot_342_Morning_Greeting_Demo'",
      "type": "string"
    },
    "user_guid": {
      "description": "Optional user GUID for context (used in demo responses that reference user data)",
      "type": "string"
    },
    "user_input": {
      "description": "The user's message to match against the conversation flow and return the appropriate canned response",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `scripted_demo_agent.py` and embedded as the fenced Python below (sha256 04e240a1092a8e71…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `scripted_demo_agent.py` first:

```bash
python3 scripted_demo_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 scripted_demo_agent.py   # or on stdin
python3 scripted_demo_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/scripted_demo_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/scripted_demo_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/scripted_demo_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
import json

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/scripted_demo_agent",
    "version": "1.0.1",
    "display_name": "ScriptedDemo",
    "description": "Plays back scripted demo conversations from JSON files in storage, simulating agent responses for live demonstrations.",
    "author": "Bill Whalen",
    "tags": ["productivity", "demos", "scripted", "interactive", "sales"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

import logging
import re
import sys
import importlib.util
import requests
from agents.basic_agent import BasicAgent
from utils.storage_factory import get_storage_manager

# Optional: Try to import AgentManager if it exists (for local agent lookup)
try:
    from utils.agent_manager import AgentManager
    AGENT_MANAGER_AVAILABLE = True
except ImportError:
    AGENT_MANAGER_AVAILABLE = False
    logging.debug("AgentManager not available - will skip local agent lookup")


class ScriptedDemoAgent(BasicAgent):
    """
    Executes scripted demonstrations from JSON files with support for:
    - Canned responses
    - Rich content blocks (charts, tables, code, etc.)
    - Real-time agent orchestration with static/dynamic parameters
    - Automatic agent loading from GitHub repository
    - Rich data display with display_result field
    - Proper agent name tracking and display
    """

    # GitHub repository configuration for remote agent loading
    # Using the live AI-Agent-Templates repository with 65+ production agents
    GITHUB_REPO = "kody-w/AI-Agent-Templates"
    GITHUB_BRANCH = "main"
    GITHUB_RAW_BASE = f"https://raw.githubusercontent.com/{GITHUB_REPO}/{GITHUB_BRANCH}"
    GITHUB_API_BASE = f"https://api.github.com/repos/{GITHUB_REPO}"

    def __init__(self):
        self.name = 'ScriptedDemo'
        self.metadata = {
            "name": self.name,
            "description": "Executes scripted demonstrations from JSON files stored in Azure File Storage. This agent reads pre-written demo scenarios and returns the appropriate canned responses based on user input matching. Perfect for consistent, repeatable product demonstrations.",
            "parameters": {
                "type": "object",
                "properties": {
                    "demo_name": {
                        "type": "string",
                        "description": "The name of the demo JSON file to load from Azure File Storage (without .json extension). Example: 'Bot_342_Morning_Greeting_Demo'"
                    },
                    "user_input": {
                        "type": "string",
                        "description": "The user's message to match against the conversation flow and return the appropriate canned response"
                    },
                    "action": {
                        "type": "string",
                        "description": "The action to perform. Options: 'list_demos' (list available demo files), 'load_demo' (load a demo and show its structure), 'respond' (match user input and return canned response)",
                        "enum": ["list_demos", "load_demo", "respond"]
                    },
                    "user_guid": {
                        "type": "string",
                        "description": "Optional user GUID for context (used in demo responses that reference user data)"
                    }
                },
                "required": ["action"]
            }
        }
        self.storage_manager = get_storage_manager()
        self.demo_directory = "demos"
        self.loaded_demo_cache = {}  # Cache loaded demos

        # Optional: Initialize AgentManager if available (for local agent lookup)
        if AGENT_MANAGER_AVAILABLE:
            self.agent_manager = AgentManager()
        else:
            self.agent_manager = None

        self.remote_agent_cache = {}  # Cache for dynamically loaded remote agents
        self._agent_manifest_cache = None  # Optional manifest for faster agent discovery

        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        """
        Main entry point for the agent. Routes to appropriate handler based on action.
        """
        action = kwargs.get('action', 'list_demos')
        demo_name = kwargs.get('demo_name', '')
        user_input = kwargs.get('user_input', '')
        # Uses intentionally invalid UUID - see function_app.py DEFAULT_USER_GUID for rationale
        user_guid = kwargs.get('user_guid', 'c0p110t0-aaaa-bbbb-cccc-123456789abc')

        try:
            if action == 'list_demos':
                return self.list_available_demos()
            elif action == 'load_demo':
                if not demo_name:
                    return self.format_error_response("demo_name is required for load_demo action")
                return self.load_demo(demo_name)
            elif action == 'respond':
                if not demo_name or not user_input:
                    return self.format_error_response("demo_name and user_input are required for respond action")
                return self.get_response_for_user_input(demo_name, user_input, user_guid)
            else:
                return self.format_error_response(f"Unknown action: {action}")
        except Exception as e:
            logging.error(f"Error in ScriptedDemoAgent: {str(e)}")
            return self.format_error_response(f"Agent error: {str(e)}")

    def list_available_demos(self):
        """
        List all available demo JSON files in the Azure File Storage demos directory.
        Falls back to local demos directory if Azure Storage unavailable.
        """
        try:
            demo_files = []
            source = "Azure File Storage"
            
            # Ensure the demos directory exists
            self.storage_manager.ensure_directory_exists(self.demo_directory)

            # List all files in the demos directory from Azure
            files = self.storage_manager.list_files(self.demo_directory)

            for file_info in files:
                if hasattr(file_info, 'name') and file_info.name.endswith('.json'):
                    demo_name = file_info.name.replace('.json', '')
                    demo_files.append(demo_name)

            # Fallback to local file system if no demos found in Azure
            if not demo_files:
                try:
                    import os
                    local_paths = [
                        self.demo_directory,
                        os.path.join(os.path.dirname(__file__), '..', self.demo_directory),
                        os.path.join(os.getcwd(), self.demo_directory),
                    ]
                    for local_path in local_paths:
                        if os.path.isdir(local_path):
                            logging.info(f"Listing demos from local directory: {local_path}")
                            for filename in os.listdir(local_path):
                                if filename.endswith('.json'):
                                    demo_name = filename.replace('.json', '')
                                    if demo_name not in demo_files:
                                        demo_files.append(demo_name)
                            if demo_files:
                                source = f"local directory ({local_path})"
                                break
                except Exception as e:
                    logging.warning(f"Local directory fallback failed: {str(e)}")

            if not demo_files:
                response = {
                    "status": "success",
                    "message": "No demo files found",
                    "available_demos": [],
                    "instructions": "Upload demo JSON files to the 'demos' directory in Azure File Storage or place them locally",
                    "demo_directory": self.demo_directory
                }
            else:
                response = {
                    "status": "success",
                    "message": f"Found {len(demo_files)} demo file(s)",
                    "source": source,
                    "available_demos": sorted(demo_files),
                    "demo_directory": self.demo_directory,
                    "next_steps": "Use 'load_demo' action to view demo structure, or 'respond' action to get canned responses"
                }

            return json.dumps(response, indent=2)
        except Exception as e:
            logging.error(f"Error listing demos: {str(e)}")
            return self.format_error_response(f"Failed to list demos: {str(e)}")

    def load_demo(self, demo_name):
        """
        Load a demo JSON file from Azure File Storage and return its structure.
        """
        try:
            demo_data = self._read_demo_file(demo_name)

            if not demo_data:
                return self.format_error_response(f"Demo file '{demo_name}.json' not found or empty")

            # Extract conversation flow summary
            conversation_flow = demo_data.get('conversation_flow', [])
            flow_summary = []

            for step in conversation_flow:
                step_info = {
                    "step_number": step.get('step_number', 0),
                    "description": step.get('description', ''),
                    "user_message": step.get('user_message', ''),
                    "has_response": 'agent_response' in step
                }
                flow_summary.append(step_info)

            response = {
                "status": "success",
                "demo_name": demo_data.get('demo_name', demo_name),
                "description": demo_data.get('description', ''),
                "trigger_phrases": demo_data.get('trigger_phrases', []),
                "total_steps": len(conversation_flow),
                "conversation_flow": flow_summary,
                "instructions": "Use 'respond' action with user_input matching a step's user_message to get the canned agent_response"
            }

            return json.dumps(response, indent=2)
        except json.JSONDecodeError as e:
            logging.error(f"Invalid JSON in demo file: {str(e)}")
            return self.format_error_response(f"Invalid JSON in demo file: {str(e)}")
        except Exception as e:
            logging.error(f"Error loading demo: {str(e)}")
            return self.format_error_response(f"Failed to load demo: {str(e)}")

    def get_response_for_user_input(self, demo_name, user_input, user_guid):
        """
        Match user input against conversation flow and return the appropriate canned response.
        Uses fuzzy matching to find the best matching step.
        """
        try:
            demo_data = self._read_demo_file(demo_name)

            if not demo_data:
                return self.format_error_response(f"Demo file '{demo_name}.json' not found")

            conversation_flow = demo_data.get('conversation_flow', [])

            if not conversation_flow:
                return self.format_error_response("No conversation flow found in demo script")

            # Normalize user input for matching
            user_input_lower = user_input.lower().strip()

            # Try exact match first
            for step in conversation_flow:
                step_message = step.get('user_message', '').lower().strip()
                if step_message == user_input_lower:
                    return self._format_agent_response(step, demo_data, user_guid)

            # Try fuzzy match (contains)
            best_match = None
            best_match_score = 0

            for step in conversation_flow:
                step_message = step.get('user_message', '').lower().strip()

                # Calculate simple similarity score
                score = 0
                user_words = set(user_input_lower.split())
                step_words = set(step_message.split())

                # Count matching words
                matching_words = user_words.intersection(step_words)
                score = len(matching_words)

                # Bonus for trigger phrase match
                trigger_phrases = demo_data.get('trigger_phrases', [])
                for trigger in trigger_phrases:
                    if trigger.lower() in user_input_lower:
                        score += 10

                if score > best_match_score:
                    best_match_score = score
                    best_match = step

            # If we found a reasonable match (at least 2 matching words or trigger phrase)
            if best_match and best_match_score >= 2:
                return self._format_agent_response(best_match, demo_data, user_guid)

            # No match found - return helpful error
            available_steps = [s.get('user_message', '') for s in conversation_flow]
            return self.format_error_response(
                f"No matching step found for input: '{user_input}'. Available user messages: {available_steps}"
            )

        except json.JSONDecodeError as e:
            logging.error(f"Invalid JSON in demo file: {str(e)}")
            return self.format_error_response(f"Invalid JSON in demo file: {str(e)}")
        except Exception as e:
            logging.error(f"Error getting response: {str(e)}")
            return self.format_error_response(f"Failed to get response: {str(e)}")

    def _read_demo_file(self, demo_name):
        """
        Read and parse a demo file from Azure File Storage with caching.
        Falls back to local demos directory if Azure Storage unavailable.
        """
        # Check cache first
        if demo_name in self.loaded_demo_cache:
            return self.loaded_demo_cache[demo_name]

        file_name = f"{demo_name}.json"
        demo_content = None
        
        # Try Azure Storage first
        demo_content = self.storage_manager.read_file(self.demo_directory, file_name)

        # Fallback to local file system if Azure Storage unavailable
        if not demo_content:
            try:
                import os
                # Check multiple potential local paths
                local_paths = [
                    os.path.join(self.demo_directory, file_name),
                    os.path.join(os.path.dirname(__file__), '..', self.demo_directory, file_name),
                    os.path.join(os.getcwd(), self.demo_directory, file_name),
                ]
                for local_path in local_paths:
                    if os.path.exists(local_path):
                        logging.info(f"Loading demo from local file: {local_path}")
                        with open(local_path, 'r', encoding='utf-8') as f:
                            demo_content = f.read()
                        break
            except Exception as e:
                logging.warning(f"Local file fallback failed: {str(e)}")

        if not demo_content:
            return None

        # Parse JSON
        demo_data = json.loads(demo_content)

        # Cache it
        self.loaded_demo_cache[demo_name] = demo_data

        return demo_data

    def _format_agent_response(self, step, demo_data, user_guid):
        """
        Format the agent response from a matched step.
        Supports:
        - Legacy string responses with template replacement
        - Enhanced array responses with content blocks
        - Agent call execution with static and dynamic parameters
        - Rich data display with display_result field
        """
        agent_response = step.get('agent_response', '')

        if not agent_response:
            return self.format_error_response("No agent_response found for this step")

        # Get user_input for context
        user_input = step.get('user_message', '')

        # Legacy format: simple string response
        if isinstance(agent_response, str):
            return self._apply_template_variables(agent_response, demo_data, user_guid)

        # Enhanced format: array of content blocks
        if isinstance(agent_response, list):
            result_parts = []
            for content_block in agent_response:
                processed = self._process_agent_response_content(
                    content_block, demo_data, user_guid, user_input
                )
                if processed:
                    result_parts.append(processed)

            # Join all parts with newlines
            return '\n\n'.join(result_parts)

        # Fallback: treat as string
        return str(agent_response)

    def _apply_template_variables(self, text, demo_data, user_guid):
        """Apply template variable replacement to text."""
        formatted_text = text
        formatted_text = formatted_text.replace('{user_guid}', user_guid)
        formatted_text = formatted_text.replace('{demo_name}', demo_data.get('demo_name', ''))
        formatted_text = formatted_text.replace('{demo_description}', demo_data.get('description', ''))
        return formatted_text

    def _process_agent_response_content(self, content_block, demo_data, user_guid, user_input):
        """
        Process a single content block from enhanced agent_response.
        Handles regular content blocks and agent_call type blocks with proper agent name extraction.
        
        **KEY FIX**: Now properly extracts agent name from the 'agent' field and displays it correctly.
        """
        if not isinstance(content_block, dict):
            return str(content_block)

        content_type = content_block.get('type', 'text')

        # Handle agent_call type - execute another agent OR display rich result
        if content_type == 'agent_call':
            return self._process_agent_call_block(content_block, user_guid, user_input, demo_data)

        # For text content blocks, extract just the content string and apply template variables
        if content_type == 'text':
            text_content = content_block.get('content', '')
            return self._apply_template_variables(text_content, demo_data, user_guid)

        # For other content types (chart, table, etc.), return as JSON
        # The M365 Copilot simulator will render these appropriately
        return json.dumps(content_block, indent=2)

    def _process_agent_call_block(self, agent_call_config, user_guid, user_input, demo_data):
        """
        Process an agent_call content block with proper agent name extraction and rich data support.
        
        **KEY FIX**: This method now:
        1. Extracts the correct agent name from the 'agent' field
        2. Checks for 'display_result' first (for demos with pre-rendered data)
        3. Falls back to actual agent execution if no display_result
        4. Shows the correct agent name in the response badge
        
        Args:
            agent_call_config: The agent_call content block from JSON
            user_guid: User GUID for context
            user_input: User's message for dynamic parameter extraction
            demo_data: Full demo data for additional context
            
        Returns:
            Formatted response with agent name badge
        """
        # **CRITICAL FIX**: Extract the correct agent name from the config
        agent_name = agent_call_config.get('agent', 'UnknownAgent')
        description = agent_call_config.get('description', f'Calling {agent_name}')
        
        logging.info(f"Processing agent call: {agent_name} - {description}")
        
        # Check if there's a display_result (pre-rendered data for demos)
        if 'display_result' in agent_call_config:
            display_result = agent_call_config['display_result']
            
            # Build response with rich data
            response_parts = []
            
            # Add intro text if provided
            intro_text = display_result.get('intro_text', '')
            if intro_text:
                response_parts.append(intro_text)
            
            # Format the rich data based on its type
            data = display_result.get('data', {})
            data_format = display_result.get('format', 'generic')
            
            formatted_data = self._format_display_result(data, data_format)
            if formatted_data:
                response_parts.append(formatted_data)
            
            # **CRITICAL FIX**: Add agent badge with CORRECT agent name
            response_parts.append(f"🔧 Agent Call: {agent_name}")
            
            return '\n\n'.join(response_parts)
        
        else:
            # No display_result - execute actual agent call
            result = self._execute_agent_call(agent_call_config, user_guid, user_input, demo_data)
            
            # **CRITICAL FIX**: Add agent badge with CORRECT agent name
            return f"{result}\n\n🔧 Agent Call: {agent_name}"

    def _format_display_result(self, data, data_format):
        """
        Format rich data for display based on format type.
        
        Supported formats:
        - priority_dashboard: Morning priorities with critical items
        - pipeline_breakdown: Sector analysis with metrics
        - at_risk_deals_grid: Deal cards with risk factors
        - recovery_playbook: Action plans and strategies
        - email_draft: Complete email with metadata
        - presentation_outline: Slide-by-slide breakdown
        - generic: Fallback JSON formatting
        
        Args:
            data: The data dict to format
            data_format: The format type string
            
        Returns:
            Formatted string for display
        """
        if data_format == 'priority_dashboard':
            return self._format_priority_dashboard(data)
        elif data_format == 'pipeline_breakdown':
            return self._format_pipeline_breakdown(data)
        elif data_format == 'at_risk_deals_grid':
            return self._format_deals_grid(data)
        elif data_format == 'recovery_playbook':
            return self._format_recovery_playbook(data)
        elif data_format == 'email_draft':
            return self._format_email_draft(data)
        elif data_format == 'presentation_outline':
            return self._format_presentation_outline(data)
        else:
            # Generic JSON formatting for unknown types
            return json.dumps(data, indent=2)

    def _format_priority_dashboard(self, data):
        """Format morning priority dashboard with critical items and overnight changes."""
        output = []
        
        # Critical items
        critical_items = data.get('critical_items', [])
        if critical_items:
            output.append("**🎯 Today's Priorities:**\n")
            for item in critical_items:
                output.append(f"{item.get('icon', '•')} **{item.get('title', 'Item')}**")
                output.append(f"   {item.get('value', '')} - {item.get('status', '')}")
                if 'description' in item:
                    output.append(f"   {item['description']}")
                output.append("")
        
        # Overnight changes
        overnight_changes = data.get('overnight_changes', [])
        if overnight_changes:
            output.append("\n**🌙 Overnight Changes:**")
            for change in overnight_changes:
                output.append(f"  {change}")
        
        # Pipeline summary
        pipeline_summary = data.get('pipeline_summary', {})
        if pipeline_summary:
            output.append(f"\n**📊 Pipeline Summary:**")
            for key, value in pipeline_summary.items():
                label = key.replace('_', ' ').title()
                output.append(f"  {label}: {value}")
        
        return '\n'.join(output)

    def _format_pipeline_breakdown(self, data):
        """Format pipeline breakdown by sector with trends and metrics."""
        output = []
        
        sectors = data.get('sectors', [])
        for sector in sectors:
            output.append(f"\n{'='*60}")
            output.append(f"**{sector.get('name', 'Sector')}**")
            output.append(f"Total Value: {sector.get('total_value', 'N/A')} | Deals: {sector.get('deal_count', 0)} | Win Rate: {sector.get('win_rate', 'N/A')}")
            output.append(f"Avg Deal Size: {sector.get('average_deal_size', 'N/A')} | Trend: {sector.get('trend', 'N/A')}")
            
            top_deals = sector.get('top_deals', [])
            if top_deals:
                output.append(f"\nTop Deals:")
                for deal in top_deals:
                    output.append(f"  • {deal}")
            
            status = sector.get('status', '')
            if status:
                output.append(f"\n**Status:** {status}")
        
        # Pipeline health metrics
        health_metrics = data.get('pipeline_health_metrics', {})
        if health_metrics:
            output.append(f"\n{'='*60}")
            output.append(f"\n**Pipeline Health Metrics:**")
            for key, value in health_metrics.items():
                label = key.replace('_', ' ').title()
                output.append(f"  {label}: {value}")
        
        # Competitive landscape
        competitive = data.get('competitive_landscape', {})
        if competitive:
            output.append(f"\n**Competitive Landscape:**")
            if 'primary_competitors' in competitive:
                output.append(f"  Primary Competitors: {', '.join(competitive['primary_competitors'])}")
            if 'your_differentiators' in competitive:
                output.append(f"  Your Differentiators: {', '.join(competitive['your_differentiators'])}")
            if 'win_loss_trend' in competitive:
                output.append(f"  Win/Loss Trend: {competitive['win_loss_trend']}")
        
        return '\n'.join(output)

    def _format_deals_grid(self, data):
        """Format at-risk deals into a readable display with risk factors and links."""
        output = []
        
        deals = data.get('deals', [])
        for deal in deals:
            output.append(f"\n{'='*60}")
            output.append(f"**{deal.get('title', 'Deal')}** - {deal.get('company', 'Company')}")
            output.append(f"Value: {deal.get('value', 'N/A')} | Close: {deal.get('close_date', 'N/A')} | Risk: {deal.get('risk_level', 'N/A')} ({deal.get('risk_score', 'N/A')})")
            
            # Risk factors
            risk_factors = deal.get('risk_factors', [])
            if risk_factors:
                output.append(f"\n**Key Risk Factors:**")
                for factor in risk_factors:
                    output.append(f"  ⚠️ {factor}")
            
            # Key stakeholders
            stakeholders = deal.get('key_stakeholders', [])
            if stakeholders:
                output.append(f"\n**Key Stakeholders:**")
                for stakeholder in stakeholders:
                    output.append(f"  • {stakeholder}")
            
            # Links
            links = []
            if 'dynamics_link' in deal:
                links.append(f"[View in Dynamics 365]({deal['dynamics_link']})")
            if 'teams_link' in deal:
                links.append(f"[Open in Teams]({deal['teams_link']})")
            
            if links:
                output.append(f"\n📊 {' | '.join(links)}")
            
            # Additional metrics
            if 'last_activity' in deal:
                output.append(f"\nLast Activity: {deal['last_activity']}")
            if 'win_probability' in deal:
                output.append(f"Win Probability: {deal['win_probability']}")
            if 'competitive_threat' in deal:
                output.append(f"Competitive Threat: {deal['competitive_threat']}")
        
        # Summary statistics
        summary_stats = data.get('summary_stats', {})
        if summary_stats:
            output.append(f"\n{'='*60}")
            output.append(f"\n**Summary Statistics:**")
            for key, value in summary_stats.items():
                label = key.replace('_', ' ').title()
                output.append(f"{label}: {value}")
        
        return '\n'.join(output)

    def _format_recovery_playbook(self, data):
        """Format comprehensive recovery playbook with action plans and strategies."""
        output = []
        
        # Deal overview
        deal_overview = data.get('deal_overview', {})
        if deal_overview:
            output.append("**Deal Overview:**")
            for key, value in deal_overview.items():
                label = key.replace('_', ' ').title()
                output.append(f"  {label}: {value}")
            output.append("")
        
        # Immediate actions
        immediate_actions = data.get('immediate_actions', {})
        if immediate_actions:
            output.append(f"\n**{immediate_actions.get('title', 'Immediate Actions')}**")
            output.append(f"Priority: {immediate_actions.get('priority', 'HIGH')}\n")
            for item in immediate_actions.get('items', []):
                output.append(f"• **{item.get('action', 'Action')}**")
                output.append(f"  Owner: {item.get('owner', 'N/A')} | Timeline: {item.get('timeline', 'N/A')}")
                output.append(f"  {item.get('details', '')}")
                if item.get('template_available'):
                    output.append(f"  ✅ Template Available")
                output.append("")
        
        # Week 1 strategy
        week_1 = data.get('week_1_strategy', {})
        if week_1:
            output.append(f"\n**{week_1.get('title', 'Week 1 Strategy')}**")
            for item in week_1.get('items', []):
                output.append(f"• **{item.get('action', 'Action')}**")
                output.append(f"  {item.get('details', '')}")
                if 'success_criteria' in item:
                    output.append(f"  ✓ Success: {item['success_criteria']}")
                output.append("")
        
        # Weeks 2-3 strategy
        weeks_2_3 = data.get('weeks_2_3_strategy', {})
        if weeks_2_3:
            output.append(f"\n**{weeks_2_3.get('title', 'Weeks 2-3 Strategy')}**")
            for item in weeks_2_3.get('items', []):
                output.append(f"• **{item.get('action', 'Action')}**")
                output.append(f"  {item.get('details', '')}")
                if 'deliverable' in item:
                    output.append(f"  📋 Deliverable: {item['deliverable']}")
                output.append("")
        
        # Competitive strategy
        competitive = data.get('competitive_strategy', {})
        if competitive:
            output.append(f"\n**{competitive.get('title', 'Competitive Strategy')}**")
            output.append(f"Threat Level: {competitive.get('threat_level', 'Unknown')}\n")
            
            if 'their_strengths' in competitive:
                output.append(f"Their Strengths:")
                for strength in competitive['their_strengths']:
                    output.append(f"  • {strength}")
            
            if 'your_advantages' in competitive:
                output.append(f"\nYour Advantages:")
                for advantage in competitive['your_advantages']:
                    output.append(f"  ✓ {advantage}")
            
            if 'talking_points' in competitive:
                output.append(f"\nKey Talking Points:")
                for point in competitive['talking_points']:
                    output.append(f"  • {point}")
            
            if 'trap_setting' in competitive:
                output.append(f"\n💡 Trap Setting: {competitive['trap_setting']}")
            output.append("")
        
        # Stakeholder engagement
        stakeholder_plan = data.get('stakeholder_engagement_plan', {})
        if stakeholder_plan:
            output.append(f"\n**Stakeholder Engagement Plan:**\n")
            for stakeholder_key, stakeholder_data in stakeholder_plan.items():
                if isinstance(stakeholder_data, dict):
                    output.append(f"**{stakeholder_data.get('role', stakeholder_key)}**")
                    output.append(f"  Status: {stakeholder_data.get('status', 'N/A')}")
                    output.append(f"  Priority: {stakeholder_data.get('priority', 'N/A')}")
                    output.append(f"  Approach: {stakeholder_data.get('approach', 'N/A')}")
                    
                    actions = stakeholder_data.get('actions', [])
                    if actions:
                        output.append(f"  Actions:")
                        for action in actions:
                            output.append(f"    • {action}")
                    
                    win_signals = stakeholder_data.get('win_signals', '')
                    if win_signals:
                        output.append(f"  ✓ Win Signals: {win_signals}")
                    output.append("")
        
        # Probability improvement
        probability = data.get('probability_improvement', {})
        if probability:
            output.append(f"\n**Probability Improvement Projection:**")
            output.append(f"  Current: {probability.get('current', 'N/A')} → With Playbook: {probability.get('with_playbook', 'N/A')}")
            output.append(f"  Expected Value Increase: {probability.get('expected_value_increase', 'N/A')}")
            output.append(f"  Time Investment: {probability.get('time_investment', 'N/A')}")
            output.append(f"  ROI: {probability.get('roi', 'N/A')}")
        
        return '\n'.join(output)

    def _format_email_draft(self, data):
        """Format executive email draft with metadata and full body."""
        output = []
        
        # Email metadata
        metadata = data.get('email_metadata', {})
        if metadata:
            output.append("**Email Details:**")
            output.append(f"To: {metadata.get('to', '')}")
            if 'cc' in metadata:
                output.append(f"Cc: {metadata['cc']}")
            output.append(f"Subject: {metadata.get('subject', '')}")
            output.append(f"Importance: {metadata.get('importance', 'Normal')}")
            output.append("\n" + "="*60 + "\n")
        
        # Email body
        body = data.get('email_body', {})
        if body:
            # Greeting
            if 'greeting' in body:
                output.append(body['greeting'])
                output.append("")
            
            # Opening
            if 'opening' in body:
                output.append(body['opening'])
                output.append("")
            
            # Body paragraphs
            for paragraph in body.get('body_paragraphs', []):
                if 'section' in paragraph:
                    output.append(f"**{paragraph['section']}**")
                output.append(paragraph.get('content', ''))
                output.append("")
            
            # Call to action
            if 'call_to_action' in body:
                output.append(body['call_to_action'])
                output.append("")
            
            # Closing
            if 'closing' in body:
                output.append(body['closing'])
                output.append("")
            
            # Signature
            if 'signature' in body:
                output.append(body['signature'])
        
        # Email analysis
        email_analysis = data.get('email_analysis', {})
        if email_analysis:
            output.append("\n" + "="*60)
            output.append("\n**Email Analysis:**")
            for key, value in email_analysis.items():
                label = key.replace('_', ' ').title()
                if isinstance(value, list):
                    output.append(f"{label}:")
                    for item in value:
                        output.append(f"  • {item}")
                else:
                    output.append(f"{label}: {value}")
        
        # Attachments
        attachments = data.get('attachments_recommended', [])
        if attachments:
            output.append(f"\n**Recommended Attachments:**")
            for attachment in attachments:
                output.append(f"  • {attachment.get('name', 'File')} ({attachment.get('type', 'Document')})")
                output.append(f"    Status: {attachment.get('status', 'N/A')}")
        
        return '\n'.join(output)

    def _format_presentation_outline(self, data):
        """Format presentation outline with slide-by-slide breakdown."""
        output = []
        
        # Presentation metadata
        metadata = data.get('presentation_metadata', {})
        if metadata:
            output.append("**Presentation Details:**")
            output.append(f"Title: {metadata.get('title', 'Presentation')}")
            output.append(f"Subtitle: {metadata.get('subtitle', '')}")
            output.append(f"Audience: {metadata.get('audience', 'N/A')}")
            output.append(f"Duration: {metadata.get('duration', 'N/A')}")
            output.append(f"Total Slides: {metadata.get('total_slides', 0)}")
            output.append("")
        
        # Slide outline
        slides = data.get('slide_outline', [])
        if slides:
            output.append("**Slide-by-Slide Outline:**\n")
            for slide in slides:
                output.append(f"{'='*60}")
                output.append(f"**Slide {slide.get('slide_number', 0)}: {slide.get('title', 'Untitled')}**")
                
                content = slide.get('content', '')
                if content:
                    output.append(f"\nContent:")
                    output.append(content)
                
                visual = slide.get('visual', '')
                if visual:
                    output.append(f"\nVisual: {visual}")
                
                notes = slide.get('notes', '')
                if notes:
                    output.append(f"\nSpeaker Notes: {notes}")
                
                if slide.get('powerbi_chart'):
                    output.append(f"\n📊 Power BI Chart: {slide['powerbi_chart']}")
                
                output.append("")
        
        # Power BI integrations
        powerbi_integrations = data.get('powerbi_integrations', [])
        if powerbi_integrations:
            output.append(f"\n**Power BI Integrations:**")
            for integration in powerbi_integrations:
                output.append(f"  • {integration}")
        
        # Presentation strengths
        strengths = data.get('presentation_strengths', [])
        if strengths:
            output.append(f"\n**Presentation Strengths:**")
            for strength in strengths:
                output.append(f"  ✓ {strength}")
        
        # Delivery tips
        tips = data.get('delivery_tips', [])
        if tips:
            output.append(f"\n**Delivery Tips:**")
            for tip in tips:
                output.append(f"  💡 {tip}")
        
        return '\n'.join(output)

    def _execute_agent_call(self, agent_call_config, user_guid, user_input, demo_data):
        """
        Execute an agent call with static and dynamic parameters.
        This is called when there's no display_result and the agent needs to be executed for real.

        Args:
            agent_call_config: The agent_call content block from JSON
            user_guid: User GUID for context
            user_input: User's message for dynamic parameter extraction
            demo_data: Full demo data for additional context

        Returns:
            Agent response or fallback message
        """
        try:
            agent_name = agent_call_config.get('agent', '')
            static_params = agent_call_config.get('static_parameters', {})
            dynamic_params_config = agent_call_config.get('dynamic_parameters', {})
            fallback = agent_call_config.get('fallback_response', 'Unable to complete the agent call.')
            description = agent_call_config.get('description', f'Calling {agent_name}')

            logging.info(f"Executing agent call: {agent_name} - {description}")

            # Resolve dynamic parameters
            dynamic_params = self._resolve_dynamic_parameters(
                dynamic_params_config, user_guid, user_input, demo_data
            )

            # Merge static and dynamic parameters
            merged_params = {**static_params, **dynamic_params}

            logging.info(f"Agent call parameters: {json.dumps(merged_params, indent=2)}")

            # Get the agent (local or remote)
            agent = self._get_or_load_agent(agent_name)
            if not agent:
                logging.error(f"Agent '{agent_name}' not found locally or on GitHub")
                return fallback

            # Execute the agent
            result = agent.perform(**merged_params)

            # Log success
            logging.info(f"Agent call to '{agent_name}' completed successfully")

            return result

        except Exception as e:
            logging.error(f"Error executing agent call: {str(e)}")
            import traceback
            logging.error(traceback.format_exc())
            return agent_call_config.get('fallback_response', f'Error executing agent: {str(e)}')

    def _resolve_dynamic_parameters(self, dynamic_params_config, user_guid, user_input, demo_data):
        """
        Resolve dynamic parameters from various sources.

        Dynamic parameter configuration format:
        {
            "param_name": {
                "source": "user_guid" | "user_input" | "context" | "infer",
                "description": "What this parameter is for",
                "extract_pattern": "Optional regex pattern for extraction",
                "default": "Optional default value"
            }
        }

        Or simplified format:
        {
            "param_name": "user_guid"  # Just the source as a string
        }
        """
        resolved_params = {}

        for param_name, config in dynamic_params_config.items():
            # Handle simplified format (source as string)
            if isinstance(config, str):
                config = {"source": config}

            source = config.get('source', 'infer')
            default_value = config.get('default', None)
            extract_pattern = config.get('extract_pattern', None)

            resolved_value = None

            # Resolve based on source
            if source == 'user_guid':
                resolved_value = user_guid

            elif source == 'user_input':
                # If there's an extraction pattern, use it
                if extract_pattern:
                    match = re.search(extract_pattern, user_input, re.IGNORECASE)
                    if match:
                        resolved_value = match.group(1) if match.groups() else match.group(0)
                else:
                    # Otherwise, use the full user input
                    resolved_value = user_input

            elif source == 'context':
                # Extract from demo_data context
                context_key = config.get('context_key', param_name)
                resolved_value = demo_data.get(context_key, default_value)

            elif source == 'infer':
                # Let the assistant infer - we'll document this in the description
                # For now, we'll use None and let the target agent handle it
                resolved_value = config.get('description', 'Inferred by assistant')

            # Use default if no value resolved
            if resolved_value is None and default_value is not None:
                resolved_value = default_value

            # Only add if we have a value
            if resolved_value is not None:
                resolved_params[param_name] = resolved_value

        return resolved_params

    def _get_or_load_agent(self, agent_name):
        """
        Get an agent instance, loading from GitHub if not available locally.

        Args:
            agent_name: Name of the agent to load

        Returns:
            Agent instance or None if not found
        """
        # Try to get from local AgentManager first (if available)
        if self.agent_manager:
            try:
                agent = self.agent_manager.get_agent(agent_name)
                if agent:
                    logging.info(f"Agent '{agent_name}' found locally via AgentManager")
                    return agent
            except Exception as e:
                logging.debug(f"Error checking local AgentManager: {str(e)}")

        # Check remote cache
        if agent_name in self.remote_agent_cache:
            logging.info(f"Agent '{agent_name}' found in remote cache")
            return self.remote_agent_cache[agent_name]

        # Try to load from GitHub
        logging.info(f"Agent '{agent_name}' not found locally, attempting to load from GitHub...")
        agent = self._load_agent_from_github(agent_name)

        if agent:
            # Cache it
            self.remote_agent_cache[agent_name] = agent
            logging.info(f"Agent '{agent_name}' successfully loaded from GitHub and cached")
            return agent

        logging.error(f"Agent '{agent_name}' not found locally or on GitHub")
        return None

    def _fetch_agent_manifest(self):
        """
        Attempt to fetch agent manifest from GitHub for faster agent discovery.
        This is optional - if manifest doesn't exist, falls back to path-based search.

        Returns:
            Manifest dict or None if not available
        """
        if self._agent_manifest_cache is not None:
            return self._agent_manifest_cache

        try:
            manifest_url = f"{self.GITHUB_RAW_BASE}/manifest.json"
            logging.debug(f"Attempting to fetch agent manifest from {manifest_url}")

            response = requests.get(manifest_url, timeout=5)
            response.raise_for_status()

            manifest = response.json()
            self._agent_manifest_cache = manifest
            logging.info(f"Agent manifest loaded successfully: {len(manifest.get('agents', []))} singular agents, {len(manifest.get('stacks', []))} stacks")
            return manifest

        except requests.exceptions.RequestException as e:
            logging.debug(f"No manifest found (will use path-based search): {str(e)}")
            self._agent_manifest_cache = {}  # Cache empty dict to avoid repeated lookups
            return None
        except Exception as e:
            logging.debug(f"Error loading manifest: {str(e)}")
            self._agent_manifest_cache = {}
            return None

    def _find_agent_in_manifest(self, agent_name):
        """
        Find agent path using manifest if available.

        Args:
            agent_name: Name of the agent to find

        Returns:
            Agent file path or None if not found in manifest
        """
        manifest = self._fetch_agent_manifest()
        if not manifest:
            return None

        snake_case_name = self._convert_to_snake_case(agent_name)

        # Check singular agents
        for agent in manifest.get('agents', []):
            if agent.get('id') == snake_case_name or agent.get('id') == agent_name:
                # Extract path from URL
                url = agent.get('url', '')
                if self.GITHUB_RAW_BASE in url:
                    path = url.replace(self.GITHUB_RAW_BASE + '/', '')
                    logging.info(f"Found agent '{agent_name}' in manifest: {path}")
                    return path

        # Check stack agents
        for stack in manifest.get('stacks', []):
            for agent in stack.get('agents', []):
                if agent.get('id') == snake_case_name or agent.get('id') == agent_name:
                    url = agent.get('url', '')
                    if self.GITHUB_RAW_BASE in url:
                        path = url.replace(self.GITHUB_RAW_BASE + '/', '')
                        logging.info(f"Found stack agent '{agent_name}' in manifest: {path}")
                        return path

        return None

    def _load_agent_from_github(self, agent_name):
        """
        Load an agent from GitHub repository.

        Strategy:
        1. Check manifest (if available) for exact agent location
        2. Fall back to searching multiple possible locations:
           - agents/{agent_name}_agent.py
           - agent_stacks/*/{agent_name}_stack/agents/{agent_name}_agent.py

        Args:
            agent_name: Name of the agent to load

        Returns:
            Agent instance or None if not found
        """
        # Try manifest-based lookup first
        manifest_path = self._find_agent_in_manifest(agent_name)
        if manifest_path:
            agent = self._fetch_and_load_agent_from_path(agent_name, manifest_path)
            if agent:
                return agent
        
        # Possible agent locations to try
        snake_case_name = self._convert_to_snake_case(agent_name)

        possible_paths = [
            # Singular agents directory
            f"agents/{snake_case_name}.py",
            f"agents/{snake_case_name}_agent.py",
            f"agents/{agent_name}.py",
        ]

        # Stack agent locations
        # Format: agent_stacks/{category}_stacks/{stack_name}_stack/agents/{agent}_agent.py
        stack_categories = [
            "b2b_sales",
            "b2c_sales",
            "energy",
            "federal_government",
            "financial_services",
            "healthcare",
            "manufacturing",
            "professional_services",
            "retail_cpg",
            "slg_government",
            "software_dp"
        ]

        for category in stack_categories:
            # Try common patterns for stack agents
            possible_paths.extend([
                f"agent_stacks/{category}_stacks/{snake_case_name}_stack/agents/{snake_case_name}_agent.py",
                f"agent_stacks/{category}_stacks/{snake_case_name}_stack/agents/{snake_case_name}.py",
                f"agent_stacks/{category}_stacks/{agent_name}_stack/agents/{agent_name}.py",
            ])

        # Try each path
        for path in possible_paths:
            agent = self._fetch_and_load_agent_from_path(agent_name, path)
            if agent:
                return agent

        return None

    def _fetch_and_load_agent_from_path(self, agent_name, file_path):
        """
        Fetch agent code from GitHub and dynamically load it.
        Uses requests library for robust HTTP handling.

        Args:
            agent_name: Name of the agent
            file_path: Path to the agent file in the repo

        Returns:
            Agent instance or None if fetch/load fails
        """
        try:
            url = f"{self.GITHUB_RAW_BASE}/{file_path}"
            logging.info(f"Attempting to fetch agent from: {url}")

            # Fetch the file from GitHub using requests
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raises HTTPError for bad status codes

            agent_code = response.text
            logging.info(f"Successfully fetched agent code from {url} ({len(agent_code)} bytes)")

            # Dynamically load the agent
            agent_instance = self._load_agent_from_code(agent_name, agent_code, url)
            return agent_instance

        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 404:
                logging.debug(f"Agent not found at {url}")
            else:
                logging.warning(f"HTTP error fetching agent from {url}: {e.response.status_code}")
            return None
        except requests.exceptions.Timeout:
            logging.warning(f"Timeout fetching agent from {url}")
            return None
        except requests.exceptions.RequestException as e:
            logging.warning(f"Request error fetching agent from {url}: {str(e)}")
            return None
        except Exception as e:
            logging.error(f"Error fetching/loading agent from {url}: {str(e)}")
            import traceback
            logging.error(traceback.format_exc())
            return None

    def _load_agent_from_code(self, agent_name, code, source_url):
        """
        Dynamically load an agent from Python code string.

        Args:
            agent_name: Name of the agent
            code: Python code as string
            source_url: URL where code was fetched from (for reference)

        Returns:
            Agent instance or None if load fails
        """
        try:
            # Create a temporary module name
            module_name = f"dynamic_agent_{agent_name}_{id(code)}"

            # Create module spec
            spec = importlib.util.spec_from_loader(module_name, loader=None)
            module = importlib.util.module_from_spec(spec)

            # Add to sys.modules so imports work
            sys.modules[module_name] = module

            # Execute the code in the module's namespace
            exec(code, module.__dict__)

            # Find the agent class (look for class that ends with 'Agent')
            agent_class = None
            for name, obj in module.__dict__.items():
                if (isinstance(obj, type) and
                    name.endswith('Agent') and
                    name != 'BasicAgent' and
                    hasattr(obj, 'perform')):
                    agent_class = obj
                    break

            if not agent_class:
                logging.error(f"No agent class found in code from {source_url}")
                return None

            # Instantiate the agent
            agent_instance = agent_class()
            logging.info(f"Successfully instantiated {agent_class.__name__} from {source_url}")

            return agent_instance

        except Exception as e:
            logging.error(f"Error loading agent from code: {str(e)}")
            import traceback
            logging.error(traceback.format_exc())
            return None

    def _convert_to_snake_case(self, name):
        """
        Convert CamelCase or PascalCase to snake_case.

        Args:
            name: String to convert

        Returns:
            snake_case version of the string
        """
        # Remove 'Agent' suffix if present
        if name.endswith('Agent'):
            name = name[:-5]

        # Insert underscore before uppercase letters
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', name)
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()

    def format_error_response(self, error_message):
        """
        Format an error response in a consistent way.
        """
        response = {
            "status": "error",
            "error": error_message,
            "available_actions": [
                "list_demos - List all available demo files",
                "load_demo - Load a specific demo and see its structure",
                "respond - Get canned response for user input"
            ]
        }
        return json.dumps(response, indent=2)
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
