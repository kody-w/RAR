---
name: "rar-discreetrappers-agent-generator"
description: "Generates complete agent configurations from natural language descriptions with optional Copilot Studio deployment."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/agent_generator_agent", "rar_sha256": "396da3af57b237a0b36dcca2adb1520220be5b65813dd89d09ae59d3d26a9aa2", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["pipeline", "generator", "scaffolding", "auto-generate"]}
---

Agent Generator - A Meta-Agent that Creates Other Agents

This is the most powerful agent in RAPP - it can generate new agents
from natural language descriptions, complete with:
- JSON configuration files
- Python implementation code
- Actions and parameters
- Demo conversations
- System prompts

Usage:
    generator = AgentGeneratorAgent()
    result = generator.perform(
        action="generate_agent",
        agent_description="An agent that tracks project milestones",
        agent_name="Project Tracker",
        category="productivity"
    )

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "The agent generation action to perform",
      "enum": [
        "generate_agent",
        "list_templates",
        "enhance_agent",
        "generate_code",
        "validate_agent",
        "preview_agent",
        "list_deployment_channels",
        "generate_copilot_studio"
      ],
      "type": "string"
    },
    "agent_description": {
      "description": "Natural language description of the agent to create",
      "type": "string"
    },
    "agent_name": {
      "description": "Name for the new agent",
      "type": "string"
    },
    "capabilities": {
      "description": "List of specific capabilities",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "category": {
      "description": "Category for the agent",
      "type": "string"
    },
    "copilot_studio_options": {
      "description": "Options for Copilot Studio deployment",
      "properties": {
        "channels": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "deploy_immediately": {
          "default": false,
          "type": "boolean"
        },
        "enable_knowledge": {
          "default": true,
          "type": "boolean"
        },
        "enable_web_browsing": {
          "default": true,
          "type": "boolean"
        }
      },
      "type": "object"
    },
    "deployment_channel": {
      "default": "rapp",
      "description": "Deployment channel: 'rapp' (default), 'copilot_studio', or 'both'",
      "enum": [
        "rapp",
        "copilot_studio",
        "both"
      ],
      "type": "string"
    },
    "generate_python": {
      "default": false,
      "description": "Whether to also generate Python code",
      "type": "boolean"
    },
    "integrations": {
      "description": "External systems to integrate with",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "save_files": {
      "default": true,
      "description": "Whether to save generated files to disk",
      "type": "boolean"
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `agent_generator_agent.py` and embedded as the fenced Python below (sha256 396da3af57b237a0…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `agent_generator_agent.py` first:

```bash
python3 agent_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 agent_generator_agent.py   # or on stdin
python3 agent_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/agent_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/agent_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/agent_generator_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent Generator - A Meta-Agent that Creates Other Agents

This is the most powerful agent in RAPP - it can generate new agents
from natural language descriptions, complete with:
- JSON configuration files
- Python implementation code
- Actions and parameters
- Demo conversations
- System prompts

Usage:
    generator = AgentGeneratorAgent()
    result = generator.perform(
        action="generate_agent",
        agent_description="An agent that tracks project milestones",
        agent_name="Project Tracker",
        category="productivity"
    )
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/agent_generator_agent",
    "version": "1.0.1",
    "display_name": "AgentGenerator",
    "description": "Generates new RAPP agent JSON configs, Python code, and Copilot Studio assets from natural-language descriptions.",
    "author": "Bill Whalen",
    "tags": ["pipeline", "generator", "scaffolding", "auto-generate"],
    "category": "pipeline",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════


import json
import os
import re
import logging
from datetime import datetime
from typing import Optional, List, Dict, Any
from agents.basic_agent import BasicAgent

logger = logging.getLogger(__name__)

# Font Awesome icons by category
CATEGORY_ICONS = {
    "productivity": "fa-tasks",
    "sales": "fa-chart-line",
    "support": "fa-headset",
    "data": "fa-database",
    "automation": "fa-robot",
    "integration": "fa-plug",
    "finops": "fa-dollar-sign",
    "devops": "fa-code-branch",
    "hr": "fa-users",
    "legal": "fa-gavel",
    "marketing": "fa-bullhorn",
    "customer-success": "fa-heart",
    "meta": "fa-wand-magic-sparkles",
    "ai": "fa-brain",
    "security": "fa-shield-alt",
    "analytics": "fa-chart-bar",
    "communication": "fa-comments",
    "scheduling": "fa-calendar-alt",
    "document": "fa-file-alt",
    "knowledge": "fa-book",
    "search": "fa-search",
    "monitoring": "fa-eye",
    "notification": "fa-bell",
    "workflow": "fa-project-diagram",
}

# Common action patterns by category
ACTION_PATTERNS = {
    "crud": ["create", "read", "update", "delete", "list", "search"],
    "integration": ["connect", "fetch", "sync", "push", "authenticate", "disconnect"],
    "analysis": ["analyze", "summarize", "compare", "trend", "forecast", "report"],
    "workflow": ["start", "next_step", "approve", "reject", "complete", "rollback"],
    "monitoring": ["check_status", "get_metrics", "set_alert", "get_history", "health_check"],
    "communication": ["send", "receive", "draft", "schedule", "archive", "search"],
}


# Deployment channels
DEPLOYMENT_CHANNELS = {
    "rapp": {
        "name": "RAPP Function App",
        "description": "Default RAPP deployment via Azure Functions",
        "generates": ["json_config", "python_code"]
    },
    "copilot_studio": {
        "name": "Microsoft Copilot Studio",
        "description": "Native Copilot Studio agent with generative AI",
        "generates": ["mcs_solution", "yaml_topics", "power_automate_flows"]
    },
    "both": {
        "name": "RAPP + Copilot Studio",
        "description": "Generate both RAPP assets and Copilot Studio templates",
        "generates": ["json_config", "python_code", "mcs_solution"]
    }
}


class AgentGeneratorAgent(BasicAgent):
    """Meta-agent that generates other agents from natural language descriptions.
    
    Supports multiple deployment channels:
    - RAPP Function App (default): JSON config + Python implementation
    - Copilot Studio: Native MCS solution with generative AI
    - Both: Generate assets for both platforms
    """
    
    def __init__(self):
        self.name = "AgentGenerator"
        self.metadata = {
            "name": self.name,
            "description": "Generates complete agent configurations from natural language descriptions with optional Copilot Studio deployment.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["generate_agent", "list_templates", "enhance_agent", 
                                "generate_code", "validate_agent", "preview_agent",
                                "list_deployment_channels", "generate_copilot_studio"],
                        "description": "The agent generation action to perform"
                    },
                    "agent_description": {
                        "type": "string",
                        "description": "Natural language description of the agent to create"
                    },
                    "agent_name": {
                        "type": "string",
                        "description": "Name for the new agent"
                    },
                    "category": {
                        "type": "string",
                        "description": "Category for the agent"
                    },
                    "capabilities": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of specific capabilities"
                    },
                    "integrations": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "External systems to integrate with"
                    },
                    "generate_python": {
                        "type": "boolean",
                        "description": "Whether to also generate Python code",
                        "default": False
                    },
                    "save_files": {
                        "type": "boolean",
                        "description": "Whether to save generated files to disk",
                        "default": True
                    },
                    "deployment_channel": {
                        "type": "string",
                        "enum": ["rapp", "copilot_studio", "both"],
                        "description": "Deployment channel: 'rapp' (default), 'copilot_studio', or 'both'",
                        "default": "rapp"
                    },
                    "copilot_studio_options": {
                        "type": "object",
                        "description": "Options for Copilot Studio deployment",
                        "properties": {
                            "enable_web_browsing": {"type": "boolean", "default": True},
                            "enable_knowledge": {"type": "boolean", "default": True},
                            "channels": {"type": "array", "items": {"type": "string"}},
                            "deploy_immediately": {"type": "boolean", "default": False}
                        }
                    }
                },
                "required": ["action"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)
        
        # Paths for saving generated agents
        self.base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.demos_path = os.path.join(self.base_path, "demos")
        self.agents_path = os.path.join(self.base_path, "agents")
        self.transpiled_path = os.path.join(self.base_path, "transpiled", "copilot_studio_native")
    
    def perform(self, **kwargs) -> str:
        """Route to appropriate action handler."""
        action = kwargs.get("action", "generate_agent")
        
        actions = {
            "generate_agent": self._generate_agent,
            "list_templates": self._list_templates,
            "enhance_agent": self._enhance_agent,
            "generate_code": self._generate_code,
            "validate_agent": self._validate_agent,
            "preview_agent": self._preview_agent,
            "list_deployment_channels": self._list_deployment_channels,
            "generate_copilot_studio": self._generate_copilot_studio_from_existing,
        }
        
        if action not in actions:
            return f"❌ Unknown action: {action}. Available: {', '.join(actions.keys())}"
        
        try:
            return actions[action](**kwargs)
        except Exception as e:
            logger.error(f"Error in AgentGenerator.{action}: {e}")
            return f"❌ Error generating agent: {str(e)}"
    
    def _generate_agent(self, **kwargs) -> str:
        """Generate a complete agent configuration from description.
        
        Supports multiple deployment channels:
        - 'rapp' (default): JSON config + optional Python code for RAPP Function App
        - 'copilot_studio': Native MCS solution for Microsoft Copilot Studio
        - 'both': Generate assets for both platforms
        """
        description = kwargs.get("agent_description", "")
        name = kwargs.get("agent_name", "")
        category = kwargs.get("category", "productivity")
        capabilities = kwargs.get("capabilities", [])
        integrations = kwargs.get("integrations", [])
        generate_python = kwargs.get("generate_python", False)
        save_files = kwargs.get("save_files", True)
        deployment_channel = kwargs.get("deployment_channel", "rapp")
        copilot_studio_options = kwargs.get("copilot_studio_options", {})
        
        if not description and not name:
            return "❌ Please provide an agent_description or agent_name"
        
        # Infer name from description if not provided
        if not name:
            name = self._infer_name(description)
        
        # Infer capabilities from description if not provided
        if not capabilities:
            capabilities = self._infer_capabilities(description, category)
        
        # Generate the agent ID
        agent_id = self._to_snake_case(name) + "_agent"
        
        # Generate the configuration
        config = self._build_agent_config(
            agent_id=agent_id,
            name=name,
            description=description,
            category=category,
            capabilities=capabilities,
            integrations=integrations
        )
        
        output = [f"🪄 **Generated Agent: {name}**\n"]
        output.append(f"📦 **Deployment Channel:** {DEPLOYMENT_CHANNELS.get(deployment_channel, {}).get('name', deployment_channel)}\n")
        
        # =====================================================================
        # RAPP ASSETS (JSON + Python)
        # =====================================================================
        if deployment_channel in ["rapp", "both"]:
            output.append("**RAPP Assets:**")
            
            # Save JSON config
            if save_files:
                json_path = os.path.join(self.demos_path, f"{agent_id}.json")
                try:
                    with open(json_path, 'w', encoding='utf-8') as f:
                        json.dump(config, f, indent=2)
                    output.append(f"  ✅ Saved: `demos/{agent_id}.json`")
                except Exception as e:
                    output.append(f"  ⚠️ Could not save JSON: {e}")
            
            # Generate Python code if requested
            if generate_python:
                python_code = self._generate_python_code(config)
                if save_files:
                    py_path = os.path.join(self.agents_path, f"{agent_id}.py")
                    try:
                        with open(py_path, 'w', encoding='utf-8') as f:
                            f.write(python_code)
                        output.append(f"  ✅ Saved: `agents/{agent_id}.py`")
                    except Exception as e:
                        output.append(f"  ⚠️ Could not save Python: {e}")
        
        # =====================================================================
        # COPILOT STUDIO ASSETS
        # =====================================================================
        if deployment_channel in ["copilot_studio", "both"]:
            output.append("\n**Copilot Studio Assets:**")
            
            try:
                cs_result = self._generate_copilot_studio_assets(
                    config=config,
                    agent_id=agent_id,
                    name=name,
                    save_files=save_files,
                    options=copilot_studio_options
                )
                output.extend(cs_result)
            except Exception as e:
                output.append(f"  ⚠️ Could not generate Copilot Studio assets: {e}")
                logger.error(f"Copilot Studio generation error: {e}")
        
        # Summary
        output.append(f"\n**Configuration Summary:**")
        output.append(f"- **ID:** {agent_id}")
        output.append(f"- **Category:** {category}")
        output.append(f"- **Icon:** {config['agent']['icon']}")
        output.append(f"- **Actions:** {len(config['actions'])}")
        
        output.append(f"\n**Actions:**")
        for action in config['actions']:
            output.append(f"  • `{action['name']}` - {action['description']}")
        
        if not save_files:
            output.append(f"\n**Preview (not saved):**")
            output.append(f"```json\n{json.dumps(config, indent=2)[:1000]}...\n```")
        
        output.append(f"\n🚀 Agent ready! Restart the function app to activate.")
        
        return "\n".join(output)
    
    def _build_agent_config(self, agent_id: str, name: str, description: str,
                           category: str, capabilities: List[str], 
                           integrations: List[str]) -> Dict[str, Any]:
        """Build the complete agent configuration dictionary."""
        
        # Get appropriate icon
        icon = CATEGORY_ICONS.get(category, "fa-cube")
        
        # Build actions from capabilities
        actions = []
        parameters_properties = {
            "action": {
                "type": "string",
                "enum": capabilities,
                "description": f"The {name} action to perform"
            }
        }
        
        for cap in capabilities:
            action = self._build_action(cap, name, description)
            actions.append(action)
            
            # Add any specific parameters for this action
            for param in action.get("parameters", []):
                if param != "action" and param not in parameters_properties:
                    parameters_properties[param] = {
                        "type": "string",
                        "description": f"The {param.replace('_', ' ')} for this operation"
                    }
        
        # Build demo conversation
        demo_conversation = self._build_demo_conversation(name, capabilities, description)
        
        # Build system prompt
        system_prompt = self._build_system_prompt(name, description, capabilities)
        
        # Build use cases
        use_cases = self._build_use_cases(name, capabilities)
        
        config = {
            "agent": {
                "id": agent_id,
                "name": name,
                "version": "1.0.0",
                "category": category,
                "icon": icon,
                "description": description or f"AI-powered {name} for automated operations.",
                "tokens": 500 + (len(capabilities) * 100),
                "author": "RAPP Agent Generator",
                "created": datetime.now().strftime("%Y-%m-%d"),
                "updated": datetime.now().strftime("%Y-%m-%d")
            },
            "metadata": {
                "name": self._to_pascal_case(name),
                "description": f"{name} with AI-powered automation.",
                "parameters": {
                    "type": "object",
                    "properties": parameters_properties,
                    "required": ["action"]
                }
            },
            "actions": actions,
            "useCases": use_cases,
            "demoConversation": demo_conversation,
            "systemPrompt": system_prompt
        }
        
        if integrations:
            config["integrations"] = integrations
        
        return config
    
    def _build_action(self, capability: str, agent_name: str, description: str) -> Dict[str, Any]:
        """Build a single action definition."""
        # Infer parameters based on action name
        params = self._infer_action_parameters(capability)
        
        # Build example
        example_input = {"action": capability}
        for param in params:
            example_input[param] = f"<{param}>"
        
        example_output = self._generate_example_output(capability, agent_name)
        
        return {
            "name": capability,
            "description": self._action_to_description(capability),
            "parameters": params,
            "example": {
                "input": example_input,
                "output": example_output
            }
        }
    
    def _infer_action_parameters(self, action: str) -> List[str]:
        """Infer likely parameters for an action."""
        common_params = {
            "create": ["name", "data"],
            "read": ["id"],
            "update": ["id", "data"],
            "delete": ["id"],
            "list": [],
            "search": ["query"],
            "get": ["id"],
            "set": ["key", "value"],
            "send": ["recipient", "message"],
            "fetch": ["source"],
            "sync": ["target"],
            "analyze": ["data"],
            "report": ["period"],
            "export": ["format"],
            "import": ["source"],
            "connect": ["endpoint"],
            "authenticate": ["credentials"],
        }
        
        # Check for exact match
        for key, params in common_params.items():
            if key in action.lower():
                return params
        
        return []
    
    def _action_to_description(self, action: str) -> str:
        """Convert action name to human-readable description."""
        # Replace underscores with spaces and capitalize
        words = action.replace("_", " ").split()
        
        # Common verb mappings
        verb_map = {
            "get": "Retrieve",
            "set": "Configure",
            "create": "Create a new",
            "delete": "Remove",
            "update": "Modify",
            "list": "List all",
            "search": "Search for",
            "send": "Send",
            "fetch": "Fetch",
            "sync": "Synchronize",
            "analyze": "Analyze",
            "report": "Generate report for",
            "export": "Export",
            "import": "Import",
            "check": "Check",
            "validate": "Validate",
        }
        
        if words and words[0].lower() in verb_map:
            words[0] = verb_map[words[0].lower()]
        
        return " ".join(words)
    
    def _generate_example_output(self, action: str, agent_name: str) -> str:
        """Generate a realistic example output for an action."""
        templates = {
            "create": f"✅ Created successfully. ID: {{id}}",
            "read": f"**{{name}}**\nStatus: Active\nCreated: 2026-01-16",
            "update": f"✅ Updated successfully.",
            "delete": f"✅ Deleted successfully.",
            "list": f"Found 5 items:\n1. Item A\n2. Item B\n3. Item C\n4. Item D\n5. Item E",
            "search": f"**Search Results:**\n\n1. **Match 1** (95% relevance)\n2. **Match 2** (87% relevance)",
            "get": f"**Details:**\n- Name: Example\n- Status: Active\n- Last Updated: Today",
            "analyze": f"**Analysis Complete:**\n\n📊 Key Insights:\n- Metric A: 85%\n- Metric B: +12% growth\n- Recommendation: Continue current approach",
            "report": f"**Report Generated:**\n\n📈 Summary for the period:\n- Total: 1,234\n- Average: 45.6\n- Trend: Positive",
            "send": f"✅ Sent successfully to recipient.",
            "check": f"**Status Check:**\n\n✅ All systems operational\n⏱️ Response time: 45ms",
        }
        
        for key, template in templates.items():
            if key in action.lower():
                return template
        
        return f"✅ {self._action_to_description(action)} completed successfully."
    
    def _build_demo_conversation(self, name: str, capabilities: List[str], 
                                 description: str) -> List[Dict[str, str]]:
        """Build a demo conversation showing the agent in action."""
        conversation = []
        
        # Opening user message
        if capabilities:
            first_action = capabilities[0]
            conversation.append({
                "role": "user",
                "content": f"Can you help me with {first_action.replace('_', ' ')}?"
            })
            
            conversation.append({
                "role": "agent",
                "content": f"Of course! I'm the **{name}** and I can help you with that.\n\n"
                          f"To {first_action.replace('_', ' ')}, I'll need a bit more information. "
                          f"What specifically would you like me to work with?\n\n"
                          f"I can also help with:\n" + 
                          "\n".join([f"• {c.replace('_', ' ').title()}" for c in capabilities[1:4]])
            })
        
        # Add a follow-up showing capability
        if len(capabilities) > 1:
            conversation.append({
                "role": "user",
                "content": "Show me what you found"
            })
            
            conversation.append({
                "role": "agent",
                "content": f"**{name} Results:**\n\n"
                          f"Here's what I found:\n\n"
                          f"1. **Item Alpha** - High priority\n"
                          f"2. **Item Beta** - Medium priority\n"
                          f"3. **Item Gamma** - Low priority\n\n"
                          f"Would you like me to take action on any of these?"
            })
        
        return conversation
    
    def _build_system_prompt(self, name: str, description: str, 
                            capabilities: List[str]) -> str:
        """Build an optimized system prompt for the agent."""
        cap_list = "\n".join([f"- {c.replace('_', ' ').title()}" for c in capabilities])
        
        return f"""You are the {name} - an AI assistant specialized in {description or 'automated operations'}.

**Your Capabilities:**
{cap_list}

**Guidelines:**
1. Always confirm actions before making changes
2. Provide clear, structured responses
3. Offer relevant suggestions proactively
4. Handle errors gracefully with helpful messages
5. Maintain context across the conversation

**Response Format:**
- Use **bold** for important information
- Use bullet points for lists
- Include relevant emojis for visual clarity
- Provide actionable next steps when appropriate"""
    
    def _build_use_cases(self, name: str, capabilities: List[str]) -> List[str]:
        """Build a list of use cases for the agent."""
        use_cases = []
        
        for cap in capabilities[:6]:
            readable = cap.replace("_", " ").title()
            use_cases.append(f"Automated {readable}")
        
        use_cases.extend([
            f"Streamline {name.lower()} operations",
            f"Reduce manual work through automation",
            f"Get instant insights and reports"
        ])
        
        return use_cases[:8]
    
    def _infer_name(self, description: str) -> str:
        """Infer an agent name from the description."""
        # Remove common words and extract key nouns
        stop_words = {'a', 'an', 'the', 'that', 'which', 'for', 'and', 'or', 
                      'to', 'with', 'in', 'on', 'is', 'are', 'can', 'help',
                      'helps', 'agent', 'bot', 'assistant'}
        
        words = description.lower().split()
        key_words = [w for w in words if w not in stop_words and len(w) > 2]
        
        if len(key_words) >= 2:
            return " ".join(key_words[:3]).title()
        elif key_words:
            return key_words[0].title() + " Manager"
        else:
            return "Custom Agent"
    
    def _infer_capabilities(self, description: str, category: str) -> List[str]:
        """Infer capabilities from description and category."""
        capabilities = []
        description_lower = description.lower()
        
        # Keywords to capability mapping
        keyword_caps = {
            "track": "track_status",
            "monitor": "monitor",
            "alert": "send_alert",
            "report": "generate_report",
            "analyze": "analyze_data",
            "search": "search",
            "create": "create",
            "manage": "manage",
            "send": "send",
            "fetch": "fetch_data",
            "sync": "sync",
            "schedule": "schedule",
            "notify": "notify",
            "export": "export",
            "import": "import_data",
            "approve": "approve",
            "reject": "reject",
            "review": "review",
            "summarize": "summarize",
            "list": "list_items",
            "get": "get_details",
            "update": "update",
            "delete": "delete",
        }
        
        for keyword, cap in keyword_caps.items():
            if keyword in description_lower:
                capabilities.append(cap)
        
        # Add default capabilities based on category
        category_defaults = {
            "productivity": ["create", "list_items", "update", "get_status"],
            "sales": ["get_pipeline", "update_deal", "forecast", "generate_report"],
            "support": ["create_ticket", "assign", "resolve", "escalate"],
            "data": ["query", "analyze", "export", "visualize"],
            "automation": ["start_workflow", "check_status", "complete", "retry"],
            "monitoring": ["check_health", "get_metrics", "set_alert", "get_logs"],
        }
        
        if not capabilities and category in category_defaults:
            capabilities = category_defaults[category]
        
        # Ensure at least some default capabilities
        if not capabilities:
            capabilities = ["get_info", "list_items", "search", "generate_report"]
        
        return capabilities[:8]  # Limit to 8 capabilities
    
    def _generate_python_code(self, config: Dict[str, Any]) -> str:
        """Generate Python implementation code for the agent."""
        agent_id = config["agent"]["id"]
        class_name = self._to_pascal_case(config["agent"]["name"]) + "Agent"
        name = config["metadata"]["name"]
        description = config["metadata"]["description"]
        actions = config["actions"]
        
        # Build action enum
        action_names = [a["name"] for a in actions]
        
        # Build method implementations
        methods = []
        for action in actions:
            method_name = action["name"]
            method_desc = action["description"]
            params = action.get("parameters", [])
            
            param_str = ", ".join([f"{p}: str = None" for p in params])
            param_doc = "\n".join([f"            {p}: The {p.replace('_', ' ')}" for p in params])
            
            method = f'''
    def {method_name}(self, {param_str}) -> str:
        """
        {method_desc}
        
        Args:
{param_doc if param_doc else '            None required'}
        
        Returns:
            str: Result of the operation
        """
        # TODO: Implement {method_name} logic
        return "✅ {method_desc} completed successfully."
'''
            methods.append(method)
        
        # Build the perform method routing
        routing_cases = "\n".join([
            f'            "{a["name"]}": self.{a["name"]},'
            for a in actions
        ])
        
        code = f'''"""
{config["agent"]["name"]} - Auto-generated by Agent Generator

{config["agent"]["description"]}

Generated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}
"""

import logging
from typing import Optional, List, Dict, Any
from agents.basic_agent import BasicAgent

logger = logging.getLogger(__name__)


class {class_name}(BasicAgent):
    """
    {description}
    
    Actions:
{chr(10).join(["    - " + a["name"] + ": " + a["description"] for a in actions])}
    """
    
    def __init__(self):
        self.name = "{name}"
        self.metadata = {{
            "name": self.name,
            "description": "{description}",
            "parameters": {{
                "type": "object",
                "properties": {{
                    "action": {{
                        "type": "string",
                        "enum": {json.dumps(action_names)},
                        "description": "The action to perform"
                    }},
                    # Add other parameters as needed
                }},
                "required": ["action"]
            }}
        }}
        super().__init__(name=self.name, metadata=self.metadata)
    
    def perform(self, **kwargs) -> str:
        """Route to appropriate action handler."""
        action = kwargs.get("action")
        
        actions = {{
{routing_cases}
        }}
        
        if action not in actions:
            return f"❌ Unknown action: {{action}}. Available: {{', '.join(actions.keys())}}"
        
        try:
            # Extract parameters and pass to handler
            handler = actions[action]
            return handler(**{{k: v for k, v in kwargs.items() if k != "action"}})
        except Exception as e:
            logger.error(f"Error in {class_name}.{{action}}: {{e}}")
            return f"❌ Error: {{str(e)}}"
{"".join(methods)}

# Allow direct execution for testing
if __name__ == "__main__":
    agent = {class_name}()
    print(f"{{agent.name}} initialized with actions: {action_names}")
'''
        
        return code
    
    def _list_templates(self, **kwargs) -> str:
        """List available agent templates and patterns."""
        output = ["**🎨 Available Agent Templates:**\n"]
        
        templates = [
            ("CRUD Agent", "crud", "Create, Read, Update, Delete operations for any data type"),
            ("Integration Agent", "integration", "Connect to external APIs and sync data"),
            ("Analysis Agent", "analysis", "Process, analyze, and report on data"),
            ("Workflow Agent", "workflow", "Multi-step process automation with approvals"),
            ("Monitoring Agent", "monitoring", "Track health, metrics, and alerts"),
            ("Communication Agent", "communication", "Send, receive, and manage messages"),
        ]
        
        for name, pattern, desc in templates:
            actions = ACTION_PATTERNS.get(pattern, [])
            output.append(f"**{name}** (`{pattern}`)")
            output.append(f"  {desc}")
            output.append(f"  Actions: {', '.join(actions)}\n")
        
        output.append("\n**To use a template:**")
        output.append('`generate_agent` with category matching the template pattern')
        
        return "\n".join(output)
    
    def _enhance_agent(self, **kwargs) -> str:
        """Add capabilities to an existing agent."""
        agent_name = kwargs.get("agent_name", "")
        capabilities = kwargs.get("capabilities", [])
        
        if not agent_name:
            return "❌ Please provide agent_name to enhance"
        
        if not capabilities:
            return "❌ Please provide capabilities to add"
        
        # Try to find the agent
        agent_file = os.path.join(self.demos_path, f"{agent_name}.json")
        if not os.path.exists(agent_file):
            agent_file = os.path.join(self.demos_path, f"{agent_name}_agent.json")
        
        if not os.path.exists(agent_file):
            return f"❌ Agent not found: {agent_name}"
        
        # Load and enhance
        with open(agent_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        # Add new actions
        existing_actions = [a["name"] for a in config.get("actions", [])]
        added = []
        
        for cap in capabilities:
            if cap not in existing_actions:
                action = self._build_action(cap, config["agent"]["name"], "")
                config["actions"].append(action)
                added.append(cap)
                
                # Update enum
                if "enum" in config["metadata"]["parameters"]["properties"].get("action", {}):
                    config["metadata"]["parameters"]["properties"]["action"]["enum"].append(cap)
        
        # Save updated config
        config["agent"]["updated"] = datetime.now().strftime("%Y-%m-%d")
        
        with open(agent_file, 'w', encoding='utf-8') as f:
            json.dump(config, f, indent=2)
        
        if added:
            return f"✅ Enhanced `{agent_name}`\n\n**Added Actions:**\n" + \
                   "\n".join([f"• `{a}`" for a in added])
        else:
            return f"ℹ️ All capabilities already exist in `{agent_name}`"
    
    def _generate_code(self, **kwargs) -> str:
        """Generate Python code for an existing agent config."""
        agent_name = kwargs.get("agent_name", "")
        
        if not agent_name:
            return "❌ Please provide agent_name"
        
        # Find the agent config
        agent_file = os.path.join(self.demos_path, f"{agent_name}.json")
        if not os.path.exists(agent_file):
            agent_file = os.path.join(self.demos_path, f"{agent_name}_agent.json")
        
        if not os.path.exists(agent_file):
            return f"❌ Agent config not found: {agent_name}"
        
        with open(agent_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        # Generate code
        code = self._generate_python_code(config)
        
        # Save
        py_file = os.path.join(self.agents_path, f"{config['agent']['id']}.py")
        with open(py_file, 'w', encoding='utf-8') as f:
            f.write(code)
        
        return f"✅ Generated: `agents/{config['agent']['id']}.py`\n\n" + \
               f"**Class:** `{self._to_pascal_case(config['agent']['name'])}Agent`\n" + \
               f"**Methods:** {len(config['actions'])}\n\n" + \
               f"Restart the function app to activate."
    
    def _validate_agent(self, **kwargs) -> str:
        """Validate an agent configuration for completeness."""
        agent_name = kwargs.get("agent_name", "")
        
        if not agent_name:
            return "❌ Please provide agent_name"
        
        # Find the agent
        agent_file = os.path.join(self.demos_path, f"{agent_name}.json")
        if not os.path.exists(agent_file):
            agent_file = os.path.join(self.demos_path, f"{agent_name}_agent.json")
        
        if not os.path.exists(agent_file):
            return f"❌ Agent not found: {agent_name}"
        
        with open(agent_file, 'r', encoding='utf-8') as f:
            config = json.load(f)
        
        # Validation checks
        checks = []
        score = 0
        max_score = 100
        
        # Required fields
        if "agent" in config and all(k in config["agent"] for k in ["id", "name", "description"]):
            checks.append("✅ Agent metadata complete")
            score += 20
        else:
            checks.append("❌ Missing agent metadata")
        
        if "metadata" in config and "parameters" in config["metadata"]:
            checks.append("✅ Parameters defined")
            score += 15
        else:
            checks.append("❌ Missing parameters")
        
        actions = config.get("actions", [])
        if actions:
            checks.append(f"✅ Actions defined ({len(actions)})")
            score += 20
            
            # Check action completeness
            complete_actions = sum(1 for a in actions if "example" in a)
            if complete_actions == len(actions):
                checks.append("✅ All actions have examples")
                score += 10
            else:
                checks.append(f"⚠️ {len(actions) - complete_actions} actions missing examples")
        else:
            checks.append("❌ No actions defined")
        
        if config.get("demoConversation"):
            checks.append("✅ Demo conversation included")
            score += 15
        else:
            checks.append("⚠️ Missing demo conversation")
        
        if config.get("useCases"):
            checks.append("✅ Use cases documented")
            score += 10
        else:
            checks.append("⚠️ Missing use cases")
        
        if config.get("systemPrompt"):
            checks.append("✅ System prompt defined")
            score += 10
        else:
            checks.append("⚠️ Missing system prompt")
        
        return f"**Validation: {agent_name}**\n\n" + \
               "\n".join(checks) + \
               f"\n\n**Score: {score}/{max_score}**"
    
    def _preview_agent(self, **kwargs) -> str:
        """Preview agent generation without saving."""
        kwargs["save_files"] = False
        return self._generate_agent(**kwargs)
    
    # =========================================================================
    # COPILOT STUDIO INTEGRATION
    # =========================================================================
    
    def _list_deployment_channels(self, **kwargs) -> str:
        """List available deployment channels."""
        output = ["**Available Deployment Channels:**\n"]
        
        for channel_id, channel_info in DEPLOYMENT_CHANNELS.items():
            output.append(f"### {channel_info['name']} (`{channel_id}`)")
            output.append(f"_{channel_info['description']}_\n")
            output.append("**Generates:**")
            for asset in channel_info['generates']:
                output.append(f"  • {asset.replace('_', ' ').title()}")
            output.append("")
        
        output.append("**Usage:**")
        output.append("```")
        output.append('generator.perform(action="generate_agent", deployment_channel="copilot_studio", ...)')
        output.append("```")
        
        return "\n".join(output)
    
    def _generate_copilot_studio_assets(
        self, 
        config: Dict[str, Any], 
        agent_id: str, 
        name: str,
        save_files: bool = True,
        options: Dict = None
    ) -> List[str]:
        """Generate Copilot Studio MCS solution from agent config.
        
        Uses the MCSGenerator utility to create properly formatted assets
        with correct AI settings for generative capabilities.
        """
        from utils.mcs_generator import MCSGenerator
        
        options = options or {}
        output = []
        
        # Create output directory
        output_dir = os.path.join(self.transpiled_path, agent_id)
        if save_files:
            os.makedirs(output_dir, exist_ok=True)
        
        # Extract instructions from config
        instructions = config.get("systemPrompt", "")
        if not instructions:
            # Build instructions from description and capabilities
            instructions = self._build_copilot_studio_instructions(config)
        
        # Build conversation starters from demo conversation
        conversation_starters = []
        demo = config.get("demoConversation", [])
        for msg in demo:
            if msg.get("role") == "user":
                conversation_starters.append({
                    "title": msg.get("content", "")[:50],
                    "text": msg.get("content", "")
                })
        
        # Generate MCS files
        generator = MCSGenerator()
        
        # Generate agent.mcs.yml (GPT component with instructions)
        agent_yaml = generator.generate_agent_yaml(
            name=name,
            instructions=instructions,
            conversation_starters=conversation_starters[:6],  # Max 6 starters
            web_browsing=options.get("enable_web_browsing", True),
            code_interpreter=False
        )
        
        if save_files:
            agent_yaml_path = os.path.join(output_dir, "agent.mcs.yml")
            with open(agent_yaml_path, 'w', encoding='utf-8') as f:
                f.write(agent_yaml)
            output.append(f"  ✅ Saved: `transpiled/copilot_studio_native/{agent_id}/agent.mcs.yml`")
        
        # Generate settings.mcs.yml (with correct AI settings)
        schema_name = generator.generate_schema_name(name)
        settings_yaml = generator.generate_settings_yaml(
            name=name,
            schema_name=schema_name,
            auth_mode="Integrated",
            channels=options.get("channels", ["MsTeams"])
        )
        
        if save_files:
            settings_yaml_path = os.path.join(output_dir, "settings.mcs.yml")
            with open(settings_yaml_path, 'w', encoding='utf-8') as f:
                f.write(settings_yaml)
            output.append(f"  ✅ Saved: `transpiled/copilot_studio_native/{agent_id}/settings.mcs.yml`")
        
        # Generate botdefinition.json (full solution with AI settings)
        bot_definition = generator.generate_bot_definition(
            name=name,
            schema_name=schema_name,
            instructions=instructions,
            conversation_starters=conversation_starters[:6]
        )
        
        if save_files:
            bot_def_path = os.path.join(output_dir, "botdefinition.json")
            with open(bot_def_path, 'w', encoding='utf-8') as f:
                json.dump(bot_definition, f, indent=2)
            output.append(f"  ✅ Saved: `transpiled/copilot_studio_native/{agent_id}/botdefinition.json`")
        
        # Generate README for deployment instructions
        if save_files:
            readme = self._generate_copilot_studio_readme(name, agent_id, schema_name)
            readme_path = os.path.join(output_dir, "README.md")
            with open(readme_path, 'w', encoding='utf-8') as f:
                f.write(readme)
            output.append(f"  ✅ Saved: `transpiled/copilot_studio_native/{agent_id}/README.md`")
        
        output.append(f"\n  📋 **Next Steps for Copilot Studio:**")
        output.append(f"  1. Import the solution via Copilot Studio UI or Power Platform CLI")
        output.append(f"  2. Or use the transpiler to deploy: `transpiler.perform(action='deploy', agent_name='{agent_id}')`")
        
        return output
    
    def _build_copilot_studio_instructions(self, config: Dict[str, Any]) -> str:
        """Build instructions for Copilot Studio from agent config."""
        agent_info = config.get("agent", {})
        actions = config.get("actions", [])
        
        lines = [
            f"You are {agent_info.get('name', 'an AI assistant')}.",
            "",
            agent_info.get('description', ''),
            "",
            "## Your Capabilities",
            ""
        ]
        
        for action in actions:
            lines.append(f"- **{action.get('name', 'Unknown')}**: {action.get('description', '')}")
        
        lines.extend([
            "",
            "## Response Guidelines",
            "- Provide detailed, actionable responses",
            "- Use specific examples and data when available",
            "- Ask clarifying questions if the request is ambiguous",
            "- Always provide confidence levels for your recommendations"
        ])
        
        return "\n".join(lines)
    
    def _generate_copilot_studio_readme(self, name: str, agent_id: str, schema_name: str) -> str:
        """Generate README with deployment instructions."""
        return f'''# {name} - Copilot Studio Deployment

This folder contains the Copilot Studio solution files for **{name}**.

## Files

| File | Description |
|------|-------------|
| `agent.mcs.yml` | GPT component with AI instructions |
| `settings.mcs.yml` | Agent settings with AI configuration |
| `botdefinition.json` | Complete solution definition |

## AI Settings

This agent is configured with the following critical AI settings:

```yaml
aISettings:
  useModelKnowledge: true          # REQUIRED for generative AI
  isSemanticSearchEnabled: true
  generativeAnswersEnabled: true
  boostedConversationsEnabled: true
```

These settings ensure the agent can handle queries that don\'t exactly match topic triggers.

## Deployment Options

### Option 1: Copilot Studio UI

1. Go to [Copilot Studio](https://copilotstudio.microsoft.com/)
2. Create a new agent
3. Configure instructions from `agent.mcs.yml`
4. Enable generative AI in Settings → Generative AI

### Option 2: Power Platform CLI

```bash
pac solution import --path ./solution.zip
```

### Option 3: Programmatic Deployment

```python
from utils.copilot_studio_api import CopilotStudioClient

client = CopilotStudioClient(environment_url="https://yourorg.crm.dynamics.com")
client.authenticate()

# Deploy the agent
result = client.deploy_transpiled_agent(
    agent_manifest={{...}},
    topics=[]
)
```

## Schema Name

`{schema_name}`

---
*Generated by RAPP Agent Generator with Copilot Studio support*
'''
    
    def _generate_copilot_studio_from_existing(self, **kwargs) -> str:
        """Generate Copilot Studio assets from an existing RAPP agent."""
        agent_name = kwargs.get("agent_name")
        if not agent_name:
            return "❌ Please provide agent_name"
        
        # Load existing agent config
        agent_id = self._to_snake_case(agent_name) + "_agent"
        json_path = os.path.join(self.demos_path, f"{agent_id}.json")
        
        if not os.path.exists(json_path):
            # Try without _agent suffix
            json_path = os.path.join(self.demos_path, f"{self._to_snake_case(agent_name)}.json")
        
        if not os.path.exists(json_path):
            return f"❌ Could not find agent config at: {json_path}"
        
        try:
            with open(json_path, 'r', encoding='utf-8') as f:
                config = json.load(f)
        except Exception as e:
            return f"❌ Error loading agent config: {e}"
        
        # Generate Copilot Studio assets
        output = [f"🔄 **Generating Copilot Studio assets for: {agent_name}**\n"]
        
        try:
            cs_result = self._generate_copilot_studio_assets(
                config=config,
                agent_id=agent_id,
                name=config.get("agent", {}).get("name", agent_name),
                save_files=kwargs.get("save_files", True),
                options=kwargs.get("copilot_studio_options", {})
            )
            output.extend(cs_result)
        except Exception as e:
            output.append(f"❌ Error: {e}")
        
        return "\n".join(output)
    
    # Utility methods
    def _to_snake_case(self, name: str) -> str:
        """Convert name to snake_case."""
        # Remove special characters
        name = re.sub(r'[^\w\s]', '', name)
        # Replace spaces with underscores and lowercase
        return re.sub(r'\s+', '_', name.strip().lower())
    
    def _to_pascal_case(self, name: str) -> str:
        """Convert name to PascalCase."""
        # Remove special characters
        name = re.sub(r'[^\w\s]', '', name)
        # Capitalize each word and join
        return ''.join(word.capitalize() for word in name.split())


# Convenience function
def generate_agent(description: str, name: str = None, **kwargs) -> str:
    """Quick function to generate an agent."""
    generator = AgentGeneratorAgent()
    return generator.perform(
        action="generate_agent",
        agent_description=description,
        agent_name=name,
        **kwargs
    )


# CLI for testing
if __name__ == "__main__":
    generator = AgentGeneratorAgent()
    
    print("=" * 60)
    print("AGENT GENERATOR - Test Run")
    print("=" * 60)
    
    # Test generation
    result = generator.perform(
        action="generate_agent",
        agent_description="An agent that tracks customer feedback and sentiment across support channels",
        agent_name="Customer Feedback Tracker",
        category="customer-success",
        capabilities=["collect_feedback", "analyze_sentiment", "generate_report", "route_to_team"],
        generate_python=True,
        save_files=False  # Preview only
    )
    
    print(result)
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
