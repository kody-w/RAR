---
name: "rar-kody-w-github-agent-library"
description: "Comprehensive manager for the GitHub Agent Template Library at kody-w/AI-Agent-Templates. Discovers, searches, installs, and manages 65+ pre-built agents from the public repository. Also creates GUID-based agent groups for custom deployments. All agents are downloaded from GitHub raw URLs and automatically integrated into your system."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/github_agent_library_agent", "rar_sha256": "b9bd6d0f87082877c37cca17be3a1d5ba873dcf736ce9805538eb8affcfadbab", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["core", "package-manager", "install", "discovery"]}
---

Comprehensive manager for the GitHub Agent Template Library at kody-w/AI-Agent-Templates. Discovers, searches, installs, and manages 65+ pre-built agents from the public repository. Also creates GUID-based agent groups for custom deployments. All agents are downloaded from GitHub raw URLs and automatically integrated into your system.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Action to perform: 'discover' (browse ALL 65+ available agents with no parameters needed), 'search' (find specific agents - REQUIRES search_query parameter with keyword like 'email' or 'sales'), 'install' (download and install an agent - REQUIRES agent_id from search/discover results, NEVER guess the agent_id), 'list_installed' (show installed GitHub agents - no parameters), 'update' (update an agent - REQUIRES agent_id), 'remove' (uninstall agent - REQUIRES agent_id), 'get_info' (detailed agent info - REQUIRES agent_id), 'sync_manifest' (refresh catalogue from GitHub - no parameters), 'create_group' (create a GUID-based agent group - REQUIRES agent_ids list), 'list_groups' (show all GUID-based agent groups - no parameters), 'get_group_info' (get details about a specific GUID group - REQUIRES guid parameter). CRITICAL: Before calling 'install', you MUST call 'search' or 'discover' first to get the exact agent_id.",
      "enum": [
        "discover",
        "search",
        "install",
        "list_installed",
        "update",
        "remove",
        "get_info",
        "sync_manifest",
        "create_group",
        "list_groups",
        "get_group_info"
      ],
      "type": "string"
    },
    "agent_id": {
      "description": "REQUIRED for install/update/remove/get_info actions. The unique identifier of the agent (e.g., 'deal_progression_agent', 'email_agent'). CRITICAL: Get this EXACT value from discover or search results first. Do NOT guess or make up agent IDs - they must come from the GitHub library. If you don't have the exact agent_id from a prior search/discover, you MUST search first before attempting to install.",
      "type": "string"
    },
    "agent_ids": {
      "description": "REQUIRED for create_group action: List of agent IDs to fetch from GitHub and group together. Example: ['deal_progression_agent', 'email_agent', 'sales_forecast_agent']. These must be valid agent IDs from the kody-w/AI-Agent-Templates repository.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "category": {
      "description": "OPTIONAL: Additional filter to narrow results by industry vertical. Only use if user specifically mentions an industry. Available industries: b2b_sales, b2c_sales, energy, federal_government, financial_services, general, healthcare, manufacturing, professional_services, retail_cpg, slg_government, software_dp",
      "enum": [
        "b2b_sales",
        "b2c_sales",
        "energy",
        "federal_government",
        "financial_services",
        "general",
        "healthcare",
        "manufacturing",
        "professional_services",
        "retail_cpg",
        "slg_government",
        "software_dp"
      ],
      "type": "string"
    },
    "force": {
      "description": "OPTIONAL: Set to true to reinstall an agent even if it already exists. Default is false. Use when updating/fixing an installed agent.",
      "type": "boolean"
    },
    "group_name": {
      "description": "OPTIONAL for create_group action: A friendly name for the agent group (e.g., 'Sales Team Agents'). This is stored with the GUID for reference.",
      "type": "string"
    },
    "guid": {
      "description": "REQUIRED for get_group_info action: The GUID of the agent group to retrieve information about.",
      "type": "string"
    },
    "search_query": {
      "description": "REQUIRED for search action: Keyword to search for in agent names, descriptions, and features. Examples: 'email', 'sales', 'manufacturing', 'automation'. Use broad terms for better results.",
      "type": "string"
    },
    "stack_path": {
      "description": "OPTIONAL: Only needed when installing a stack agent. Path format: 'industry_stacks/stack_name' (e.g., 'b2b_sales_stacks/deal_progression_stack'). This is provided in search results for stack agents. Leave empty for singular agents.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `github_agent_library_agent.py` and embedded as the fenced Python below (sha256 b9bd6d0f87082877…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `github_agent_library_agent.py` first:

```bash
python3 github_agent_library_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 github_agent_library_agent.py   # or on stdin
python3 github_agent_library_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/github_agent_library_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/github_agent_library_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/github_agent_library_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
from agents.basic_agent import BasicAgent

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/github_agent_library_agent",
    "version": "1.0.1",
    "display_name": "GitHubAgentLibrary",
    "description": "Browses, searches, and installs agents from the kody-w/AI-Agent-Templates GitHub repo into local agent storage.",
    "author": "Kody Wildfeuer",
    "tags": ["core", "package-manager", "install", "discovery"],
    "category": "core",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

from utils.storage_factory import get_storage_manager
import logging
import requests
import json
import re
import uuid
from datetime import datetime

class GitHubAgentLibraryManager(BasicAgent):
    """
    Comprehensive GitHub Agent Library Manager.
    Manages integration with the GitHub Agent Template Library at kody-w/AI-Agent-Templates.
    Handles both individual agent operations (discover, search, install) and GUID-based agent groups.
    """
    
    # GitHub repository configuration
    GITHUB_REPO = "kody-w/AI-Agent-Templates"
    GITHUB_BRANCH = "main"
    GITHUB_RAW_BASE = f"https://raw.githubusercontent.com/{GITHUB_REPO}/{GITHUB_BRANCH}"
    GITHUB_API_BASE = f"https://api.github.com/repos/{GITHUB_REPO}"
    
    def __init__(self):
        self.name = 'GitHubAgentLibrary'
        self.metadata = {
            "name": self.name,
            "description": "Comprehensive manager for the GitHub Agent Template Library at kody-w/AI-Agent-Templates. Discovers, searches, installs, and manages 65+ pre-built agents from the public repository. Also creates GUID-based agent groups for custom deployments. All agents are downloaded from GitHub raw URLs and automatically integrated into your system.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "description": "Action to perform: 'discover' (browse ALL 65+ available agents with no parameters needed), 'search' (find specific agents - REQUIRES search_query parameter with keyword like 'email' or 'sales'), 'install' (download and install an agent - REQUIRES agent_id from search/discover results, NEVER guess the agent_id), 'list_installed' (show installed GitHub agents - no parameters), 'update' (update an agent - REQUIRES agent_id), 'remove' (uninstall agent - REQUIRES agent_id), 'get_info' (detailed agent info - REQUIRES agent_id), 'sync_manifest' (refresh catalogue from GitHub - no parameters), 'create_group' (create a GUID-based agent group - REQUIRES agent_ids list), 'list_groups' (show all GUID-based agent groups - no parameters), 'get_group_info' (get details about a specific GUID group - REQUIRES guid parameter). CRITICAL: Before calling 'install', you MUST call 'search' or 'discover' first to get the exact agent_id.",
                        "enum": ["discover", "search", "install", "list_installed", "update", "remove", "get_info", "sync_manifest", "create_group", "list_groups", "get_group_info"]
                    },
                    "agent_id": {
                        "type": "string",
                        "description": "REQUIRED for install/update/remove/get_info actions. The unique identifier of the agent (e.g., 'deal_progression_agent', 'email_agent'). CRITICAL: Get this EXACT value from discover or search results first. Do NOT guess or make up agent IDs - they must come from the GitHub library. If you don't have the exact agent_id from a prior search/discover, you MUST search first before attempting to install."
                    },
                    "agent_ids": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "REQUIRED for create_group action: List of agent IDs to fetch from GitHub and group together. Example: ['deal_progression_agent', 'email_agent', 'sales_forecast_agent']. These must be valid agent IDs from the kody-w/AI-Agent-Templates repository."
                    },
                    "group_name": {
                        "type": "string",
                        "description": "OPTIONAL for create_group action: A friendly name for the agent group (e.g., 'Sales Team Agents'). This is stored with the GUID for reference."
                    },
                    "guid": {
                        "type": "string",
                        "description": "REQUIRED for get_group_info action: The GUID of the agent group to retrieve information about."
                    },
                    "stack_path": {
                        "type": "string",
                        "description": "OPTIONAL: Only needed when installing a stack agent. Path format: 'industry_stacks/stack_name' (e.g., 'b2b_sales_stacks/deal_progression_stack'). This is provided in search results for stack agents. Leave empty for singular agents."
                    },
                    "search_query": {
                        "type": "string",
                        "description": "REQUIRED for search action: Keyword to search for in agent names, descriptions, and features. Examples: 'email', 'sales', 'manufacturing', 'automation'. Use broad terms for better results."
                    },
                    "category": {
                        "type": "string",
                        "description": "OPTIONAL: Additional filter to narrow results by industry vertical. Only use if user specifically mentions an industry. Available industries: b2b_sales, b2c_sales, energy, federal_government, financial_services, general, healthcare, manufacturing, professional_services, retail_cpg, slg_government, software_dp",
                        "enum": ["b2b_sales", "b2c_sales", "energy", "federal_government", 
                                "financial_services", "general", "healthcare", "manufacturing",
                                "professional_services", "retail_cpg", "slg_government", "software_dp"]
                    },
                    "force": {
                        "type": "boolean",
                        "description": "OPTIONAL: Set to true to reinstall an agent even if it already exists. Default is false. Use when updating/fixing an installed agent."
                    }
                },
                "required": ["action"]
            },
            "examples": {
                "discover_all": {
                    "description": "Browse all available agents in the library",
                    "parameters": {"action": "discover"}
                },
                "search_by_keyword": {
                    "description": "Find agents related to email",
                    "parameters": {"action": "search", "search_query": "email"}
                },
                "search_by_industry": {
                    "description": "Find manufacturing agents",
                    "parameters": {"action": "search", "search_query": "manufacturing", "category": "manufacturing"}
                },
                "search_before_install_workflow": {
                    "description": "CORRECT WORKFLOW: First search for 'maintenance' agents, then use the agent_id from results to install",
                    "steps": [
                        {"step": 1, "action": "search", "parameters": {"action": "search", "search_query": "maintenance"}},
                        {"step": 2, "action": "install", "parameters": {"action": "install", "agent_id": "asset_maintenance_forecast_agent"}, "note": "Use exact agent_id from step 1 results"}
                    ]
                },
                "install_agent": {
                    "description": "Install agent AFTER getting exact agent_id from search",
                    "parameters": {"action": "install", "agent_id": "deal_progression_agent"}
                },
                "get_agent_details": {
                    "description": "Get detailed information about an agent",
                    "parameters": {"action": "get_info", "agent_id": "email_agent"}
                },
                "list_installed": {
                    "description": "Show all installed GitHub agents",
                    "parameters": {"action": "list_installed"}
                },
                "create_agent_group": {
                    "description": "Create a GUID-based group of agents for custom deployment",
                    "parameters": {
                        "action": "create_group",
                        "agent_ids": ["deal_progression_agent", "email_agent", "sales_forecast_agent"],
                        "group_name": "Sales Team Agents"
                    }
                },
                "list_groups": {
                    "description": "Show all created GUID-based agent groups",
                    "parameters": {"action": "list_groups"}
                },
                "get_group_details": {
                    "description": "Get detailed information about a specific agent group",
                    "parameters": {"action": "get_group_info", "guid": "550e8400-e29b-41d4-a716-446655440000"}
                }
            }
        }
        self.storage_manager = get_storage_manager()
        super().__init__(name=self.name, metadata=self.metadata)
        
        # Cache for manifest
        self._manifest_cache = None
        self._manifest_last_fetch = None
    
    def perform(self, **kwargs):
        action = kwargs.get('action')
        
        try:
            if action == 'discover':
                return self._discover_agents(kwargs)
            elif action == 'search':
                return self._search_agents(kwargs)
            elif action == 'install':
                return self._install_agent(kwargs)
            elif action == 'list_installed':
                return self._list_installed_agents()
            elif action == 'update':
                return self._update_agent(kwargs)
            elif action == 'remove':
                return self._remove_agent(kwargs)
            elif action == 'get_info':
                return self._get_agent_info(kwargs)
            elif action == 'sync_manifest':
                return self._sync_manifest()
            elif action == 'create_group':
                return self._create_agent_group(kwargs)
            elif action == 'list_groups':
                return self._list_agent_groups()
            elif action == 'get_group_info':
                return self._get_group_info(kwargs)
            else:
                return f"Error: Unknown action '{action}'"
        except Exception as e:
            logging.error(f"Error in GitHubAgentLibrary: {str(e)}")
            return f"Error: {str(e)}"
    
    def _fetch_manifest(self, force_refresh=False):
        """Fetch the manifest.json from GitHub"""
        # Check cache (refresh every 5 minutes)
        if not force_refresh and self._manifest_cache and self._manifest_last_fetch:
            if (datetime.now() - self._manifest_last_fetch).seconds < 300:
                return self._manifest_cache
        
        try:
            manifest_url = f"{self.GITHUB_RAW_BASE}/manifest.json"
            response = requests.get(manifest_url, timeout=10)
            response.raise_for_status()
            
            manifest = response.json()
            self._manifest_cache = manifest
            self._manifest_last_fetch = datetime.now()
            
            return manifest
        except Exception as e:
            logging.error(f"Error fetching manifest: {str(e)}")
            return None
    
    def _discover_agents(self, params):
        """Discover all available agents in the GitHub library"""
        manifest = self._fetch_manifest()
        
        if not manifest:
            return "Error: Unable to fetch agent library manifest"
        
        category = params.get('category')
        
        # Get singular agents
        singular_agents = manifest.get('agents', [])
        
        # Get stack agents
        stacks = manifest.get('stacks', [])
        
        # Filter by category if provided
        if category:
            category_key = f"{category}_stacks"
            stacks = [s for s in stacks if s.get('path', '').startswith(category_key)]
        
        # Count total agents
        total_singular = len(singular_agents)
        total_stack_agents = sum(len(stack.get('agents', [])) for stack in stacks)
        
        response = f"🔍 GitHub Agent Library Discovery\n\n"
        response += f"**Repository:** {self.GITHUB_REPO}\n"
        response += f"**Total Agents Available:** {total_singular + total_stack_agents}\n"
        response += f"  • Singular Agents: {total_singular}\n"
        response += f"  • Stack Agents: {total_stack_agents}\n\n"
        
        # Show singular agents
        if singular_agents:
            response += f"## 📦 Singular Agents ({len(singular_agents)})\n\n"
            for i, agent in enumerate(singular_agents[:10], 1):  # Show first 10
                response += f"{i}. **{agent['name']}** ({agent['id']})\n"
                response += f"   {agent.get('icon', '🤖')} {agent.get('description', 'No description')[:100]}\n"
                response += f"   Install: `agent_id='{agent['id']}'`\n\n"
            
            if len(singular_agents) > 10:
                response += f"   ... and {len(singular_agents) - 10} more singular agents\n\n"
        
        # Show stack agents by industry
        if stacks:
            response += f"## 🏢 Agent Stacks ({len(stacks)} stacks)\n\n"
            for stack in stacks[:5]:  # Show first 5 stacks
                response += f"### {stack['name']}\n"
                response += f"**Industry:** {stack.get('industry', 'General')}\n"
                response += f"**Path:** {stack.get('path', 'N/A')}\n"
                response += f"**Agents in Stack:** {len(stack.get('agents', []))}\n\n"
                
                for agent in stack.get('agents', [])[:3]:  # Show first 3 agents per stack
                    response += f"  • **{agent['name']}** ({agent['id']})\n"
                    response += f"    {agent.get('description', 'No description')[:80]}\n"
                    response += f"    Install: `agent_id='{agent['id']}', stack_path='{stack.get('path', '')}'`\n\n"
                
                if len(stack.get('agents', [])) > 3:
                    response += f"    ... and {len(stack.get('agents', [])) - 3} more agents in this stack\n\n"
            
            if len(stacks) > 5:
                response += f"... and {len(stacks) - 5} more stacks\n\n"
        
        response += f"\n💡 **Tips:**\n"
        response += f"• Use `action='search', search_query='keyword'` to find specific agents\n"
        response += f"• Use `action='install', agent_id='exact_id'` to install an agent\n"
        response += f"• Use `action='create_group', agent_ids=['id1', 'id2']` to create a GUID-based group\n"
        
        return response
    
    def _search_agents(self, params):
        """Search for agents by keyword"""
        search_query = params.get('search_query', '').lower()
        category = params.get('category')
        
        if not search_query:
            return "Error: search_query is required for search action"
        
        manifest = self._fetch_manifest()
        if not manifest:
            return "Error: Unable to fetch agent library manifest"
        
        results = []
        
        # Search singular agents
        for agent in manifest.get('agents', []):
            if self._matches_search(agent, search_query):
                results.append({
                    'agent': agent,
                    'type': 'singular',
                    'relevance': self._calculate_relevance(agent, search_query)
                })
        
        # Search stack agents
        for stack in manifest.get('stacks', []):
            # Filter by category if provided
            if category:
                category_key = f"{category}_stacks"
                if not stack.get('path', '').startswith(category_key):
                    continue
            
            for agent in stack.get('agents', []):
                if self._matches_search(agent, search_query):
                    results.append({
                        'agent': agent,
                        'type': 'stack',
                        'stack_name': stack['name'],
                        'stack_path': stack.get('path', ''),
                        'stack_industry': stack.get('industry', 'General'),
                        'relevance': self._calculate_relevance(agent, search_query)
                    })
        
        # Sort by relevance
        results.sort(key=lambda x: x['relevance'], reverse=True)
        
        if not results:
            response = f"❌ No agents found matching '{search_query}'\n\n"
            response += f"💡 Try:\n"
            response += f"• Using broader search terms\n"
            response += f"• Using `action='discover'` to browse all agents\n"
            response += f"• Checking the repository directly: {self.GITHUB_REPO}\n"
            return response
        
        response = f"🔍 Search Results for '{search_query}' ({len(results)} found)\n\n"
        
        for i, result in enumerate(results[:15], 1):  # Show top 15 results
            agent = result['agent']
            response += f"{i}. **{agent['name']}**\n"
            response += f"   • ID: `{agent['id']}`\n"
            response += f"   • Type: {result['type']}\n"
            
            if result['type'] == 'stack':
                response += f"   • Stack: {result['stack_name']} ({result['stack_industry']})\n"
                response += f"   • Stack Path: `{result['stack_path']}`\n"
            
            response += f"   • Description: {agent.get('description', 'No description')[:120]}\n"
            response += f"   • Size: {agent.get('size_formatted', 'Unknown')}\n"
            
            if agent.get('features'):
                response += f"   • Features: {', '.join(agent['features'][:3])}\n"
            
            response += f"\n   **Install Command:**\n"
            response += f"   `action='install', agent_id='{agent['id']}'"
            if result['type'] == 'stack':
                response += f", stack_path='{result['stack_path']}'"
            response += f"`\n\n"
        
        if len(results) > 15:
            response += f"... and {len(results) - 15} more results. Refine your search for more specific results.\n"
        
        return response
    
    def _matches_search(self, agent, search_query):
        """Check if agent matches search query"""
        searchable_text = f"{agent.get('name', '')} {agent.get('id', '')} {agent.get('description', '')} {' '.join(agent.get('features', []))}"
        return search_query in searchable_text.lower()
    
    def _calculate_relevance(self, agent, search_query):
        """Calculate relevance score for search results"""
        score = 0
        
        # Name match (highest priority)
        if search_query in agent.get('name', '').lower():
            score += 10
        
        # ID match
        if search_query in agent.get('id', '').lower():
            score += 8
        
        # Description match
        if search_query in agent.get('description', '').lower():
            score += 5
        
        # Features match
        for feature in agent.get('features', []):
            if search_query in feature.lower():
                score += 3
        
        return score
    
    def _install_agent(self, params):
        """Install an agent from GitHub"""
        agent_id = params.get('agent_id')
        stack_path = params.get('stack_path')
        force = params.get('force', False)
        
        if not agent_id:
            return "Error: agent_id is required"
        
        # Fetch manifest
        manifest = self._fetch_manifest()
        if not manifest:
            return "Error: Unable to fetch agent library manifest"
        
        # Find agent in manifest
        agent_info = None
        source_type = 'singular'
        
        # Check singular agents
        for agent in manifest.get('agents', []):
            if agent['id'] == agent_id:
                agent_info = agent
                break
        
        # Check stack agents
        if not agent_info:
            for stack in manifest.get('stacks', []):
                for agent in stack.get('agents', []):
                    if agent['id'] == agent_id:
                        agent_info = agent
                        source_type = 'stack'
                        agent_info['stack_info'] = {
                            'name': stack['name'],
                            'path': stack.get('path', ''),
                            'industry': stack.get('industry', 'General')
                        }
                        break
                if agent_info:
                    break
        
        if not agent_info:
            # Provide helpful error with search suggestion
            search_term = agent_id.replace('_agent', '').replace('_', ' ')
            return f"""Error: Agent '{agent_id}' not found in GitHub library.

❌ The agent_id you provided doesn't exist in the repository.

💡 **What to do:**
1. Use `action='search', search_query='{search_term}'` to find the correct agent_id
2. Use `action='discover'` to browse all available agents
3. Make sure you're using the exact agent_id from search results

⚠️ **Important:** Never guess or make up agent IDs. Always get them from search/discover results first."""
        
        # Check if already installed (unless force=True)
        if not force:
            log_data = self.storage_manager.read_file('agent_catalogue', 'installation_log.json')
            if log_data:
                installations = json.loads(log_data)
                if any(a['agent_id'] == agent_id for a in installations.get('installations', [])):
                    return f"""⚠️ Agent '{agent_info['name']}' is already installed.

**Options:**
1. Use `action='update', agent_id='{agent_id}'` to reinstall/update
2. Use `force=True` to force reinstall
3. Use `action='list_installed'` to see all installed agents"""
        
        # Download agent code
        try:
            response = requests.get(agent_info['url'], timeout=10)
            response.raise_for_status()
            agent_code = response.text
        except Exception as e:
            logging.error(f"Error fetching agent {agent_id}: {str(e)}")
            return f"Error: Failed to download agent from GitHub: {str(e)}"
        
        # Store in Azure File Storage
        try:
            success = self.storage_manager.write_file('agents', agent_info['filename'], agent_code)
            if not success:
                return "Error: Failed to write agent to Azure storage"
        except Exception as e:
            logging.error(f"Error storing agent {agent_id}: {str(e)}")
            return f"Error: Failed to save agent to storage: {str(e)}"
        
        # Update installation log
        try:
            log_data = self.storage_manager.read_file('agent_catalogue', 'installation_log.json')
            
            if log_data:
                installations = json.loads(log_data)
            else:
                installations = {'installations': []}
            
            # Remove old entry if exists (for updates)
            installations['installations'] = [
                a for a in installations['installations'] if a['agent_id'] != agent_id
            ]
            
            # Add new entry
            installation_record = {
                'agent_id': agent_id,
                'agent_name': agent_info['name'],
                'filename': agent_info['filename'],
                'installed_at': datetime.now().isoformat(),
                'source': 'github_library',
                'type': source_type,
                'size': agent_info.get('size_formatted', 'Unknown'),
                'github_url': agent_info['url']
            }
            
            if source_type == 'stack' and agent_info.get('stack_info'):
                installation_record['stack'] = agent_info['stack_info']
            
            installations['installations'].append(installation_record)
            
            self.storage_manager.write_file(
                'agent_catalogue',
                'installation_log.json',
                json.dumps(installations, indent=2)
            )
        except Exception as e:
            logging.error(f"Error updating installation log: {str(e)}")
            # Don't fail the installation if logging fails
        
        # Format success response
        response = f"✅ Successfully installed: **{agent_info['name']}**\n\n"
        response += f"**Details:**\n"
        response += f"• ID: {agent_id}\n"
        response += f"• Filename: {agent_info['filename']}\n"
        response += f"• Type: {source_type}\n"
        response += f"• Size: {agent_info.get('size_formatted', 'Unknown')}\n"
        
        if source_type == 'stack' and agent_info.get('stack_info'):
            response += f"• Stack: {agent_info['stack_info']['name']}\n"
            response += f"• Industry: {agent_info['stack_info']['industry']}\n"
        
        response += f"\n**Features:**\n"
        for feature in agent_info.get('features', [])[:5]:
            response += f"• {feature}\n"
        
        response += f"\n**Status:**\n"
        response += f"• Downloaded from GitHub: ✅\n"
        response += f"• Saved to Azure storage: ✅\n"
        response += f"• Installation logged: ✅\n"
        response += f"• Ready to use: ✅\n"
        
        return response
    
    def _list_installed_agents(self):
        """List all installed GitHub agents"""
        try:
            log_data = self.storage_manager.read_file('agent_catalogue', 'installation_log.json')
            
            if not log_data:
                return "No agents have been installed from the GitHub library yet."
            
            installations = json.loads(log_data)
            installed_agents = installations.get('installations', [])
            
            if not installed_agents:
                return "No agents have been installed from the GitHub library yet."
            
            # Format response
            response = f"📦 Installed GitHub Library Agents ({len(installed_agents)}):\n\n"
            
            for i, agent in enumerate(installed_agents, 1):
                response += f"{i}. **{agent['agent_name']}**\n"
                response += f"   • ID: {agent['agent_id']}\n"
                response += f"   • Filename: {agent['filename']}\n"
                response += f"   • Type: {agent.get('type', 'singular')}\n"
                response += f"   • Installed: {agent['installed_at']}\n"
                response += f"   • Size: {agent.get('size', 'Unknown')}\n"
                
                if agent.get('stack'):
                    response += f"   • Stack: {agent['stack']['name']}\n"
                
                response += "\n"
            
            response += f"\n**Management Commands:**\n"
            response += f"• Update: `action='update', agent_id='agent_id'`\n"
            response += f"• Remove: `action='remove', agent_id='agent_id'`\n"
            response += f"• Details: `action='get_info', agent_id='agent_id'`\n"
            
            return response
        except Exception as e:
            logging.error(f"Error listing installed agents: {str(e)}")
            return f"Error: {str(e)}"
    
    def _update_agent(self, params):
        """Update an installed agent to the latest version"""
        agent_id = params.get('agent_id')
        
        if not agent_id:
            return "Error: agent_id is required"
        
        # Force reinstall
        params['force'] = True
        return self._install_agent(params)
    
    def _remove_agent(self, params):
        """Remove an installed agent"""
        agent_id = params.get('agent_id')
        
        if not agent_id:
            return "Error: agent_id is required"
        
        # Find agent in installation log
        try:
            log_data = self.storage_manager.read_file('agent_catalogue', 'installation_log.json')
            if not log_data:
                return f"Error: Agent '{agent_id}' not found in installation log"
            
            installations = json.loads(log_data)
            agent_entry = next((a for a in installations['installations'] if a['agent_id'] == agent_id), None)
            
            if not agent_entry:
                return f"Error: Agent '{agent_id}' not found in installation log"
            
            filename = agent_entry['filename']
            
            # Remove from storage (note: Azure File Storage doesn't have a delete method in the provided code)
            # We'll mark it as removed in the log instead
            
            # Remove from installation log
            installations['installations'] = [a for a in installations['installations'] if a['agent_id'] != agent_id]
            
            self.storage_manager.write_file(
                'agent_catalogue',
                'installation_log.json',
                json.dumps(installations, indent=2)
            )
            
            return f"✅ Agent '{agent_entry['agent_name']}' has been removed from the installation log.\n\nNote: The file may still exist in storage until manually deleted."
            
        except Exception as e:
            logging.error(f"Error removing agent: {str(e)}")
            return f"Error: {str(e)}"
    
    def _get_agent_info(self, params):
        """Get detailed information about an agent"""
        agent_id = params.get('agent_id')
        
        if not agent_id:
            return "Error: agent_id is required"
        
        manifest = self._fetch_manifest()
        if not manifest:
            return "Error: Unable to fetch agent library manifest"
        
        # Find agent in manifest
        agent_info = None
        
        # Check singular agents
        for agent in manifest.get('agents', []):
            if agent['id'] == agent_id:
                agent_info = agent
                break
        
        # Check stack agents
        if not agent_info:
            for stack in manifest.get('stacks', []):
                for agent in stack.get('agents', []):
                    if agent['id'] == agent_id:
                        agent_info = agent
                        agent_info['stack_info'] = {
                            'name': stack['name'],
                            'industry': stack.get('industry', 'General'),
                            'path': stack.get('path', '')
                        }
                        break
                if agent_info:
                    break
        
        if not agent_info:
            # Try to suggest a search
            search_term = agent_id.replace('_agent', '').replace('_', ' ')
            return f"""Error: Agent '{agent_id}' not found in library.

💡 Try searching to find the correct agent_id:
   action='search', search_query='{search_term}'

The search will show available agents and their exact IDs."""
        
        # Format detailed info
        response = f"📋 Agent Information: {agent_info['name']}\n\n"
        response += f"**Basic Info:**\n"
        response += f"• ID: {agent_info['id']}\n"
        response += f"• Filename: {agent_info['filename']}\n"
        response += f"• Type: {agent_info.get('type', 'singular')}\n"
        response += f"• Size: {agent_info.get('size_formatted', 'Unknown')}\n"
        response += f"• Icon: {agent_info.get('icon', '🤖')}\n\n"
        
        response += f"**Description:**\n{agent_info.get('description', 'No description available')}\n\n"
        
        if agent_info.get('features'):
            response += f"**Features:**\n"
            for feature in agent_info['features']:
                response += f"• {feature}\n"
            response += "\n"
        
        if agent_info.get('stack_info'):
            response += f"**Stack Information:**\n"
            response += f"• Stack: {agent_info['stack_info']['name']}\n"
            response += f"• Industry: {agent_info['stack_info']['industry']}\n"
            response += f"• Path: {agent_info['stack_info']['path']}\n\n"
        
        response += f"**Installation:**\n"
        response += f"To install: `action='install', agent_id='{agent_id}'"
        if agent_info.get('stack_info'):
            response += f", stack_path='{agent_info['stack_info']['path']}'"
        response += "`\n"
        
        return response
    
    def _sync_manifest(self):
        """Force sync/refresh the manifest from GitHub"""
        manifest = self._fetch_manifest(force_refresh=True)
        
        if not manifest:
            return "Error: Unable to sync manifest from GitHub"
        
        return f"""✅ Manifest synced successfully

**Library Stats:**
• Singular Agents: {len(manifest.get('agents', []))}
• Agent Stacks: {len(manifest.get('stacks', []))}
• Last Generated: {manifest.get('generated', 'Unknown')}
• Repository: {self.GITHUB_REPO}

The local cache has been refreshed with the latest agent library data."""
    
    # ===========================
    # GUID-BASED AGENT GROUP METHODS
    # ===========================
    
    def _create_agent_group(self, params):
        """
        Create a GUID-based agent group by downloading specific agents from GitHub.
        This allows creating custom agent deployments with a unique GUID.
        """
        agent_ids = params.get('agent_ids', [])
        group_name = params.get('group_name', 'Unnamed Agent Group')
        
        if not agent_ids or not isinstance(agent_ids, list):
            return "Error: agent_ids is required and must be a list of agent IDs"
        
        if len(agent_ids) == 0:
            return "Error: agent_ids list cannot be empty"
        
        try:
            # Fetch manifest from GitHub
            manifest = self._fetch_manifest()
            if not manifest:
                return "Error: Unable to fetch agent library manifest from GitHub"
            
            # Validate and download each agent
            downloaded_agents = []
            errors = []
            
            for agent_id in agent_ids:
                result = self._download_agent_for_group(agent_id, manifest)
                if result['success']:
                    downloaded_agents.append(result['filename'])
                else:
                    errors.append(f"❌ {agent_id}: {result['error']}")
            
            if not downloaded_agents:
                error_msg = "Error: No agents were successfully downloaded\n\n"
                error_msg += "\n".join(errors)
                error_msg += "\n\n💡 Use `action='search', search_query='keyword'` to find valid agent IDs"
                return error_msg
            
            # Generate new GUID for this agent group
            new_guid = str(uuid.uuid4())
            
            # Create agent config for this GUID
            config_result = self._create_agent_config(new_guid, downloaded_agents, group_name, agent_ids)
            
            if not config_result:
                return "Error: Failed to create agent configuration"
            
            # Format response
            response = f"✅ Successfully created agent group!\n\n"
            response += f"**Group Details:**\n"
            response += f"• Name: {group_name}\n"
            response += f"• GUID: `{new_guid}`\n"
            response += f"• Agents Downloaded: {len(downloaded_agents)}\n"
            response += f"• Total Requested: {len(agent_ids)}\n\n"
            
            response += f"**Downloaded Agents:**\n"
            for filename in downloaded_agents:
                response += f"• {filename}\n"
            
            if errors:
                response += f"\n**Warnings:**\n"
                response += "\n".join(errors)
            
            response += f"\n\n**How to Use This Group:**\n"
            response += f"1. Include this GUID in your API requests: `user_guid: '{new_guid}'`\n"
            response += f"2. Only the agents in this group will be loaded from Azure storage\n"
            response += f"3. All local agents will still be available\n"
            response += f"4. Use `action='get_group_info', guid='{new_guid}'` to view group details later\n\n"
            response += f"💡 This GUID is now stored in Azure storage at: `agent_config/{new_guid}/`\n"
            
            return response
            
        except Exception as e:
            logging.error(f"Error in create_agent_group: {str(e)}")
            return f"Error: {str(e)}"
    
    def _download_agent_for_group(self, agent_id, manifest):
        """Download a single agent from GitHub for a group"""
        # Find agent in manifest
        agent_info = None
        
        # Check singular agents
        for agent in manifest.get('agents', []):
            if agent['id'] == agent_id:
                agent_info = agent
                break
        
        # Check stack agents
        if not agent_info:
            for stack in manifest.get('stacks', []):
                for agent in stack.get('agents', []):
                    if agent['id'] == agent_id:
                        agent_info = agent
                        break
                if agent_info:
                    break
        
        if not agent_info:
            return {
                'success': False,
                'error': f"Agent ID '{agent_id}' not found in GitHub library"
            }
        
        # Download agent code
        try:
            response = requests.get(agent_info['url'], timeout=10)
            response.raise_for_status()
            agent_code = response.text
        except Exception as e:
            logging.error(f"Error fetching agent {agent_id}: {str(e)}")
            return {
                'success': False,
                'error': f"Failed to download from GitHub: {str(e)}"
            }
        
        # Store in Azure File Storage
        try:
            success = self.storage_manager.write_file('agents', agent_info['filename'], agent_code)
            if not success:
                return {
                    'success': False,
                    'error': 'Failed to write to Azure storage'
                }
            
            return {
                'success': True,
                'filename': agent_info['filename'],
                'agent_info': agent_info
            }
        except Exception as e:
            logging.error(f"Error storing agent {agent_id}: {str(e)}")
            return {
                'success': False,
                'error': f"Failed to save to storage: {str(e)}"
            }
    
    def _create_agent_config(self, guid, agent_filenames, group_name, agent_ids):
        """Create the agent configuration file for the GUID"""
        try:
            # Create the config directory path
            config_path = f"agent_config/{guid}"
            
            # Create the enabled agents list (just the filenames)
            enabled_agents_json = json.dumps(agent_filenames, indent=2)
            
            # Create metadata file
            metadata = {
                "guid": guid,
                "group_name": group_name,
                "created_at": datetime.now().isoformat(),
                "agent_ids": agent_ids,
                "agent_filenames": agent_filenames,
                "agent_count": len(agent_filenames),
                "source": "github_library"
            }
            metadata_json = json.dumps(metadata, indent=2)
            
            # Write both files to Azure storage
            success1 = self.storage_manager.write_file(config_path, 'enabled_agents.json', enabled_agents_json)
            success2 = self.storage_manager.write_file(config_path, 'metadata.json', metadata_json)
            
            return success1 and success2
        except Exception as e:
            logging.error(f"Error creating agent config: {str(e)}")
            return False
    
    def _list_agent_groups(self):
        """List all GUID-based agent groups"""
        try:
            # This would need to list all subdirectories under agent_config
            # Since we don't have a list_directories method, we'll need to track groups differently
            # For now, return a message about the limitation
            
            response = f"📦 GUID-Based Agent Groups\n\n"
            response += f"**Note:** To view a specific group's details, use:\n"
            response += f"`action='get_group_info', guid='your-guid-here'`\n\n"
            response += f"**How Groups Work:**\n"
            response += f"• Each group has a unique GUID that loads specific agents\n"
            response += f"• Groups are stored in Azure at: `agent_config/<guid>/`\n"
            response += f"• Include the GUID in API requests to use that group\n\n"
            response += f"**Available Actions:**\n"
            response += f"• Create: `action='create_group', agent_ids=['id1', 'id2'], group_name='Name'`\n"
            response += f"• View: `action='get_group_info', guid='guid-value'`\n"
            
            return response
            
        except Exception as e:
            logging.error(f"Error listing agent groups: {str(e)}")
            return f"Error: {str(e)}"
    
    def _get_group_info(self, params):
        """Get detailed information about a GUID-based agent group"""
        guid = params.get('guid')
        
        if not guid:
            return "Error: guid parameter is required"
        
        try:
            # Read the metadata file for this GUID
            config_path = f"agent_config/{guid}"
            metadata_json = self.storage_manager.read_file(config_path, 'metadata.json')
            
            if not metadata_json:
                return f"Error: Agent group with GUID '{guid}' not found"
            
            metadata = json.loads(metadata_json)
            
            # Read the enabled agents list
            enabled_agents_json = self.storage_manager.read_file(config_path, 'enabled_agents.json')
            enabled_agents = json.loads(enabled_agents_json) if enabled_agents_json else []
            
            # Format response
            response = f"📋 Agent Group Details\n\n"
            response += f"**Group Information:**\n"
            response += f"• Name: {metadata.get('group_name', 'Unnamed')}\n"
            response += f"• GUID: `{metadata.get('guid', guid)}`\n"
            response += f"• Created: {metadata.get('created_at', 'Unknown')}\n"
            response += f"• Agent Count: {metadata.get('agent_count', len(enabled_agents))}\n"
            response += f"• Source: {metadata.get('source', 'Unknown')}\n\n"
            
            response += f"**Agent IDs:**\n"
            for agent_id in metadata.get('agent_ids', []):
                response += f"• {agent_id}\n"
            response += "\n"
            
            response += f"**Agent Files:**\n"
            for filename in metadata.get('agent_filenames', enabled_agents):
                response += f"• {filename}\n"
            response += "\n"
            
            response += f"**Usage:**\n"
            response += f"Include this GUID in your API requests:\n"
            response += f"`user_guid: '{guid}'`\n\n"
            response += f"**Storage Location:**\n"
            response += f"`agent_config/{guid}/`\n"
            
            return response
            
        except Exception as e:
            logging.error(f"Error getting group info: {str(e)}")
            return f"Error: {str(e)}"
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/+28aY+sRrYu/FdK+4vdF7chmRIsXekyQzIkSTKfc2Qxz5DMkK3+75esqr293e5unyPd99tbslQQGbFixYonnvWs2o7825dgnvJu+PLLF7mL9zenqOM0mZPhy09f4mSMhuIxFV17fMx0zWNI8qQdiyV5a4I2yJLhLe2GtylP3oRiEufwjcqSdnozk+ZRB1PyphThEAz7WzC9VYf1v64gJf31vc9fv/YZf35jizHqlmQYf3obk2CI8uR4KtpxCur6eAra+HO68Q3HgLfDi7+Gc1FPb8HL0viWDl3z7sRjDusiehuSRzcWUzfsP79R9di9RUPymulNsCT2r2EwJvHH0Lds6ObH+L6IaB6nw0ycPOpub152X4Prr3MEQ/IWd2tbd0F8DH+f8nPNQ7C+WYYyvjt6RLNrgqmIDt/3YxFTkg3H3PHrsXvbu3l4G/dxSpqfjwAnW3AEIRm//PIf//XTl+J4/vLL375EdTAeTV8+zL9H6zOO6kfQj5F10GZHl8d+7F17vD+S4VhEczTFSfr2+fbjmNTpT2//639VazBk419++c/27fMniF67+va/3z4++jlLph9/+Gj84S+/dfvtaRr274a/for0m5X//fZD/LmHP/xDr9fPkEzz0L69vPn5168df/0I7I+fvv1+VFL/3voHLP7U9ke3/5HlT5j9qenPfh+2/3um62Kcvo5L4j+d4ffdvy7iT+aYH/GBrj+1/dHtf+L8kDTHLv2p4Y9u/xPDB9KOVabdn5p+dXy3+979v4mTvY1+PbiiSJNx+nO4fN/7zyL9wSG/vjPGn1r+7Pzh/vuQ/wFkPkjpv4eX72b4U6y8Avre878f/9+6/yv/x+Rf20n/8ws3DN3wy5vVVu1Bnl+9+eFvHw9//+E/v/w2Otmi5DG9ce+/Xt2C8e0frdddlhVt9nPysvvj1wkOcn37I1v+8va3cRp+TP7y9//88g9+/8HB33p++fvBxMcpHOZ3F8f/P/P9f5H5DmePcCZffmnnuv7pSxs0yT/NeK/UFgzHp9MRpFdyfAzdkd2mInl/+4DR6+n3WoX6wNkx72cq/OW7DPX2Yzh065i8UYryHtZgCYo6COvk65LXYsrf2mPwt6nf2iQ5Vv+Xn77lorcf0+JY9fhIoiI9Qv859K9vBnezJIO7f+7or/0hpvbfTH0Yr5J97Yb4rS6q5O2HpDkc+OHt2IsfxuDQAz+85vmamd5+/Br99zB/Nh/Pnzv53YyfdPm5SR/zg1/XfYBjnOvpgJXG2Zzxls3JOL6D5+uw16z/kLTefhzzbn371vB157+t9ndRehn4zEhvP348/Fs/X/0/E83Rv/22tH/X/1v+OOKSTEfcvkH61fqvRv0+Mbz9OCTpEY78LQqOGbsjFL/D9T9Z1u/o/+3Hj9e34F8crH/mxvj2iu23GH+y/GeAX8v+V2f0n3jzD1T+9uPR8PYRjuMwht18MMRv0HwZ/qNf2XwA5ZvZv/z8xhiSKTGU8ssbnRxnJnl7neSDbH+D4k+vY/ymWnfz/bPfzsILub+dr7QYxul1+F5evQB26Nxo+haId+XbzodY/Y8vXwcdTR+2vnyw72H9nSW+B+PR8IGp4+EDNcfDVzi8DHy/x8f791v21dhHSD/H/RbBL4f8nvbHi4MO5j/W/MoCX/39I718xpB9p89P/8AP38APz8Cvfn2mvINSzSMQB8YPOngr4sPysTXHoezS347g24/Jz9nPx/bGSVD/ejBddmB0PEZ/pPkj/B9M8fn6uy0T3kNdjG+cSzHm2xLUXzH97fwfvn7E+CsTfGzUkYW6N+1qfhLC0asJDlI6wPLhlMS+IHg4ub81R6Z4i7om+S3xfJ6Y+oOuf36T0neMxEcdMb3lwZEv/wiAj9HBkc6Kbz59o6nvMPbp7Qecwg9MBtORQY59OGB5AOwz9i9E/cvtG/9k/76Hyedu/XKk72PKY29+C8ExW5pML3e+I4oXIX8MnLpjx/Nk+PnQL+9F3S9v//Hf3MefPln/19cCo+Crqvvhv94xc+Sp97CHyWtTi/g7l75twr9UGN8LgtfJOmL3Ho4/BOuzIRiGYH+9H7yYZMeoP8buqpvSVXtBjorj4tUY1McW1a/UdsSoPUwcfPYVYeFLCcSH/0cKXF55++CNn9+u7aEQ5mNlh0A9fg3fqOpdOrwkyOvIvFLH18GHIvmWpD/bDgnwy1sIh7++B++n4zH6+pi0yZDtPx0bFifDsQXZC1jty+7RVrRBGxVH6zHxcsiQo3/2GhDUP73lx4ZNeXRInp9ewmtODzzMrxj9dIC1Sz928XdDh3fS/TV6HF3GOvvdVGOXTodqTn6NH99R3jeXj7ZvPr9//nL6ePij16/GP7j9TmLvfh9Pvzl+vPzO85eC+meuv5PoV99f7Pk7518N33n/z+jxQGuU/Dt83JP3JHAo6eT1e0j+IF2SJWlfGCgObqiPYxjvB1McJ++ljJM0OBD0djBaGhxVxs9v1oGX9RDhb+9EezgBpsX24oF3mHzVJ++Gv+ODsOvqJGhfDn/Q/YfU/Fde/2tGoI7jViRtfAD0ZeKb/P8+63/l7/trS49aIGg+yoLxxdXmi52P/w6xPRyOvsvAdwZ9ZeeXtUOTJEPSRsk/pbNXuv4TJvt9Tvvmufl1kt/lmq+09ULwsbAleddPw0vBv0qvl4b4p358r2r/xJ9P/v7qh/ypeY85vzL7R+n24dArqseB+s7eZwWUHrsxD69y6ZNaj3P/KZm/Uufr4XeofzV8LUiOVPSBnkP2HyL6IKrmo/AJk2n6TRf/89VOQVT9+gim/N8h/Z3PPiqED4h+4vEdnW/vNj6B+aYfpt4+4vzLS1h90Nuv731G8GO6VyR++Aamb3zxtdMfssp7+/cQOz5civi99PpDyn/ty28OHUFVkleWfiXV/ePTw+u5DoavHf4Ylr+/qKOfiwPGL0L7LMJ+44guLJNoeoXvlYU+/i75ty+HzAyOgxt8VnGvLh9xPITDX4/cP0/g6WfoRUvB5x8Hj8/+z2dqy47TMoeff+74FBufnT4GjHkAY/jrwJNhjMdQSpwhAibO5wg5R1FwOocJEpxiLAyIMxJH6RnBo4QkIAxDiCQkgjSN0iAOg/Cd+eaD2n49hE5TvJwIIyg94eSJSJOEDGEYwSEigVKExM9pgCcInMQEBEHfDa2Ojf1c2YeTr5gd1fuLfJP3Y/y5wL99CXH06Cmio0R9/DAgAJEwIoW76y6g1MEkxVB0xRv12WIbCEe53q6d+/i4CE59b3yawmn62XQrRRCqoXKyhZwvFabtchvuFffouVMqIxi7wAYg6bvYtgqmktATeUpMcRqWa9ggU1bq8QMCUr1FZsS9KmnqnF1CAM96mQHu1clJFdH5RCe6cfVAdUWzJyCimbOajU5svOKN6KxsFzR2WW4s45xXuPXRp/oJrHmuviLdzbSAK+gorgf5wFTVoVSbT70TG2MBqD0d2S23DEV1Lpnu0MwShVvSTcMJNu8S/cyh9MHvz0GOlLNqZNoYjhVoStIzXz3lhC30TAlMczONrIBZ/CyYyN0oFmSBpeX2LB1X9su4VKo9JSXnslVJqkAJOmshJo3tE8rIEYS1mUQ5wXLPtL+WhxvPOqtqZOe5pEjxYNAE6UwAz4pJXZ1SmdBXwmQ29iQHWz4oJbUiIchhMIST1axoC1xGCG1cF3iC17tPRxRO4LfUD6vrs0yp25O1MmyyChrhh2eNtQp3u7hElsfPs+AXfkDT3AjB2/WJomLuktqZlEF+t89rBJHaxnPnu8TDyoKGihZPF1gDJ7aIe0KDxjZWoG20SiYgnPIIKn/1DAKJsOaEcld7WRVJR2YZG+uIt4idg+bnVClApqPKWpckrGgCS/EEkLb+vrs35bRkKgW13BHlGPOJG74CwhqBVtnVi1yTXDAbHfpYNcst/G0rRxTq1Ow8e6Mb2WNTrM7NfCoOQ2Y1shYQO6L4QtTJ9mSCRxkxBfXc3Y0l8+dNfFq3eXXieBX8elpaEEhAB1QhxypmkZAEpk+YiNki5aJCPgYW3aoRY+dU4CUGgSUEGLAwCfaEpnoJ1eIJIHSzg+7CCtgJCOSnc3OhiPtSFQfpPGri6fnUCWzR2G/7s+/TTqHTOYBD1SqO2sxeo4yL4nIawSTExREXTJM5o1IkJmZCW2cfJtH5qd7OgJatKT8RCGbq8ZmpM9wU2JFur0KSlKgywpY1qJGMzuoKwutJSjFcmtmuLvfwMXN7faIA0xJpQnhSao5XmYALSfaEGp8F83gTwir0LyxHXrUuR9m5TSmOxXAa3S5Ut9ByTlUlwNyoLPUlK80gmx85mRQZmdFXi5LkooD95zLLj+RBiNjWEGns+JeiXVg+bwXrmVISFUusTiiELXJVSjDxNaW6lFZUosqYNosvZ4racmalWT09c3JX0mkJXm8QyF5SGruuO30/n3SgOFmS2qYqek6k9VI1AlTCgge0kpFIoGHNeIBvIyJ2PUyQ0jpjUzSwMr3IhrHo2d4STrEYcXR+jm5X17CmLF1/Jw6O0esYlEo+v8Nmf95JSjTc5SSDtvzYL56TrIHYoKjQVeRBVqfyJqujXVyOMcoYLnwiQ/omKae5vYEbURWwKytIEXV2b+lcpx1kQV+kNZ+MGOyuHQ9WFYsw4cgNXq2GoO26ApBnqgwr45nWWd0TJp4S9zvFMes5khHU2WtyLT32AJZ17eUudgBRzmI4SCcgLXkoUmOUhW4PXFkSvx/rVrI018Wf++npwl4+JCpUJGkOWJ1q9FAiYieAnBWTSMWcgKNsMQ8N6prq6UEk4nMjCbqBXZSO/RDC9TbDwMXMMJpOnuUiw1zG+k6TYTdNwoS8y+7CEyBRD4QG8JLQqeNRepuTNnVLFetSrYx0aoJRhRhWKaOnJ4z7yN1jREnYu8tKOoheSJaXOWqpp3rqz3Gkik+KzSBIvyRgoFdz5iEjD7iGwmpdexGzwInSotRHL7kX+3MbqvuZ02/KngApohMHvW+wxegHUTagy8FFJAwrdKFig2+ZR1G54wRq5fN+wW89RyfbpAq9SXrKKCVZ1JsCU0t6GeVN6axiHFglP45cnSAicWE07uaoFQPQHsTUnagu0+7EzAljyAZHjJmPcOOhnYXgvtJlc6OCfBow86YlY41HW0VkTor1bkJVspw8VbcbCPnmFFBvbzqJTMNFockb1+HGIm87xdEGTJgExRRKFYw9ZHA1aDUP1fRXX20n6UzDO6NmWYN6D0W4qCzl7WNHmahGIwpC4+twpa7Zk+OK0XleHrvQGZp9yjcoBRdH6QCd5Yia8Tb2sR4RrSkWyHtiqRBT6BZK80/QmoxyV6yYrq0ThYr2Jqo1ol7oIJz0e6YB99hbjfzOWfcevaEA0CeBDs7eY0ev1zZ/EmddCNtO6Ha0Dm3WSrRVoyL5TMJ0p7U8UdXQSlg90PpObTCUPNZBIXayeLbQrp0OdaWcHZWcwgHuOYRNLmjmWkyWX8TkBpbWaZ/C7aRNUaW4tQrQIp1mjSpLjM8ycFVcA6+Jr7hPMgvCt/tzPQs3V8hrFm66oNjghZGeJplVPP30JVrsh+Og6Q1DiWcdu4yZbNgK1VD9uYhvWGNQAqzDN73syGu5oZFON5v5bEchNYNuLWE3EmQKHfJUR5mFtgkbWHlM24qUQFhNnTZi551dYAkx2WDTy3PEChvCedBkLzE5EPSC7Fcr2UdFRXAbwC2rbaIHopXMFHyKBrwCf9BM3w9L5thXOL4OMiGIS9X44GxcLlu0dUmlFjc7ziw6Ht0xJl2rMZhTx3nrldJDlrndGYKDnyh3vjFoRUCSPNJo2mYAvcIeUahethFk3uCUeHE2GKWofLjej0wTEY/JuqpIiGprpJtTG0q8Et67MVt5Z3wYFyGrEwHXMyB1vd43ZMjJbhmP8iltX0QW4VzqchmmjJ0KlYvcIg9np6nBZ2KtVnyr8vI8G8w2lZJeTCjd6/QNPRuhcBGC592Bs15tvXrkDjWoOVTpCW5TBCw4utJ4HtuDOwPjMcrnsszpm1TndTn0+KWafQdSd4gqRlmmmJGbN7liqGsEGLcuRA3Wqq+zd1GvHA9Qw0jwEOXngdjG8H26+XcexQ1sUimt99G08kdW68OrIDJVBDKNx98ZMg1HdYSdp5ezwR0DSgEmQ719QIeUzVGCCECastaV1qKgZPt9ubhxAHfp5NV6JdEZTUWKdyPbWeD1yFuYBSjuWd89Wta1uCzTYkbTV1dvm+3SkqktXU/jGBBy1Je1R1TPTYpWmZ7t5epXF9y6oH1/6zVsbUI9fTQgt+8MAagZoMKK6tlYNZqId2E74q4VOX5TiFJq5ECQE8E3bqaAi0zbQ6vHFo02NfNKt9gjmH0PubRq7p1NNujP3ISHg6Qu1E1vxV0q8oMG7C6j1aFhrNQosMuuxChz6sfuzjssG9SzoGlHutYv+L1tgL6BTqhg1FyXLfcZY5lKyQeLtpReiciS7jeDvO8VNWLcTmIOtW6HdpPXNRgMptYFmpgwKkfrigmzET3qki70btPlvOoMOQIZfAlu5lkvUFYktkY6uE+qtpMUXaiVLqBD2hJFqzb4BZLjxl4gZ+QgROqcC3k3Wp1w8X5y3EsL3eFm5Q6xSZyzizOC5qGlqngPnmu6RvgDIB5FiwEjrWiM+iBYBMNL1ENvypOQ0IIVpasX0Ajqm6EIXEWTzWVRFi2EZdW07hRtpCYijkIaHgLoAQNugeeM78cCqtV39wnSl6x0UsWug63NnsED6XBASjxOx3sza5KkEQc16J986a1PYwL5UhcXfD+yNz3TmdOfaFGYe0kXksrJk+JyC3QtFFlP1q5O0/b3C83paDNtwK06qrNYX2O0Nm19gyxx2dTyItlFxjnlCTaG0TKZRr2GHHaoUmq7L8TOyobmi3dx3DFUwGdQX0WvJWCR5Y7SATnr88Tnxr1LR1/1PXUjS0hJ3T5iWhYRudw3cf2Y57m18HH6zD3dp1xgOg5V+5XcN022N3u7WDJ7luJrcBea4CmqZWkmGa6rNFVFFoYZPHfwkXonDpZw0wK/+K7LpRTceuu9xBZtm4Y4alDkenHuhMKaJhgqz8RXxEcvM92W8zGodsB9J+M11dkR0DMzJRPniWIEkCzKiHkZKY2gDh3ij9XOrShYtcBfj8SqV9ZJzD01NHNmLkj+mctIQNSFnVqDosqonljb1B21Z2ZWlzTYEShlH66W4IW4zFct9Iwq5a7hcNvWQo5fJ6hmU0EBaxxV9t18PKuLTBvycAgu7i6f71V/JTMefNbDZt3lMDKz0G2bXXoEYrniW5z1jpCgkb9KO+Z6EathwTWHH/UyC8u9olnKv8IriUcRjlRlclObEuoeC3pIL/SYrKn8qru60X0W6SlXz1bMeyaRn9GtsQnhcFk3Cfpmc4kinxhR4x6dZQ6UhLSlYc5Yiz0Drdhb35uCQORuxhlL9CoLEVRWqci78/ZGUtGU1FZWSKlXXX0uuWqO9bzt/hwvOT7s4XmiPSZ7VpCS8Zei1KztdoZQlVFWajtV+LSDKbaAhHae4OdCPGtSjefz9EyOcSzoAbDZIsNJ14caBDecmF0kNA4qIE+kG/c9bstnmqxPvKicAMhpTpsCiNdauD4VP8WUq7+3yOJg7Up1LJCZjgKto3Gqrw8mn5FDU/b3AkHgWK2wAYU5BzW4QDoJ86Au1a5bzQVclQBBUKaMfdSXXXzjJ9pd6IoR3UdMhOxwown16fO819I4L+WkBEVQ369qIgmDdgk7Hj+Sb8wkhrr0G6OG07jxmsU4p5EQIt7d+1VYffNIW/UmT2ZITad5YOK7LonXjfVpvl+hW723IT0wxenmZ7ETIJRL55PDDvGw5Q8XCB3VGBGOzuUdiSgl6U/a/Cyi1ZkAzqAQ1Ewx874zSOcOJoxesE3BDAx70tqh+Th3NBZ0vu32I4cQdExt8sRwoIZY57MK30WyJA15q/qbnyBRxei3NrtfVU/rJUPqeJehk/MGnkJxU5xr02Bu30IFxZdr/mBsviaCvWpYkLv5C6uKPu7ekirO+fLEnkThwrdYNVhnu7UWIyWuVXgZ77hSi5kjp5fzoPGCTO5hTkWnXFbyOwTJ13K06euVR+25V8uxLbpaVC8ymT7GjQSOEuCJaqp4B3LgOZ/jRXsyRmlbCh1IZ1TjxEG4nE30KGhdzZ234HLFbZuvIqZT5n5kbqTfSQK/YQ2Dhwo4nadl0BGVQpiS3yxTelY9qDRRc9FuxAAUfPEooSS3NwOsYBmxiVmv611mlm0InzFDsaeYDi+P/mRrldTv/HlWQlVRkZrp9Z6AXaFwKSwLn3xm3aLn/ZBYnorIOh432KO+S1p0ER7EIUvuywYxFH6yeIuglpUbVMd++DgiOkHhFFR9uvT5DepaaJaFfK3PZmKwRxFgwzEAc94+rLTaRJKs66LHAoCx6yf1NNpWFlJ9A2d35wwjTAAnXmM4++E0xnWNAkDaQPLExbiatUJZLMzd7japoo48D7fxzlJk4/uZfMbqkoyAiG77vSjFrMUnGZMkgBSZsYad1DCfc20HpQtj2mw3pDXVPRRoCaAUuCtCJYR3LXZncCnVm9YkASCcwFiL936DT2DbEhGk9fh0TjfgHMJEgnuCDC3RaWS852ltbdJE69s6WbPV3rgHdJ+Pyr6zsmswBiRAuhPctb3CWX7dq4cqvIQ1UnryJduP+qcwSfh0lAwHn1nxPFh3FFEGHlzKOgTJA+PnYXGTDeLddMtasPNM6HYoNHVcfa/jCAWMAS3uz6npZwkIG+1R2Idkfz7HbHx5KMuKj/lVahcmwgdlssyWR+j7ElodQgks+DjYaq98XFZQnbqxVBkVLUgQAwhO8QyOE+pnt3gkytsGAc9YH88NOdX2gaC6F0PO7ZcbhJzddXie52pwx6atnAyEuZ1NerqhUZeW8kf+tCJRgoeJ3Azf805+0WfeVePup8bCEefCccZdFcE5RKyKiRihesAWKTX3sQ6np3okZ3mAQuRJdFFcA0CAs5YSsbUeupapBcQyLaFxlPG3yrOJWjcosm3HKG8p7HrKvNzWHLu7NxCBmKeOSWwK3mPOvl28CyAv/XKfjnKtmKfzLDbMYrTR0CO0S0T9fT/Zz3y2o3WRg4YEMMEMQ8wEoVCUEPwaxHpD85KRENG+roOMKWJZuLex4ltSAZhwPAddgyt3jaDE1HOPvGpeZ3df+syAxsel9Z6SmIB317er+wWLbeAiI0NR2RL8uIBiCj73YxsU4VpBrhCsfPrshbTSRgRfDDfPXMhF6Sm8FAs8m1qMuJj+OJuFNUZHVgzs82oeskDSUq+j9zCKhFU+ZZbJM1NHELMXjTxxnmOV7Bq5WspEzVW3KoJlv2ewK+o6Mp+Oyg2741Zx7wVVXzscZpRzePUG3JjEu+Pa/ZMQJvxKqhcVVZykkeysYXn7SIDTWdRv4wC7gGKhOf4gqMvqP55RwROnNrc7fJ0J3s4ulDz1N3Tn0N3iSLzhl+WMmVFNa97AchJBkfETu5QaemQrM0oCbuabmK5wPHC11FRmy0ihkRfuqh2scIHfuiGKQrw19CPucudC8VHYk2NjYsBCFo0Fz+msecvSYUt4RduaOD+B8TKDnitao4ZuKSI/OthWWzkHKG6EL50Gn+Xi6WEWf0JMiCkQsRSVskFGgxq3qCA1D44nnO+o9nrkk2ANEQ46XddB70nd5vNL5iSUpsKlQRFheEh53qeDNd51+PxwaISundN8yd0QA5seR134JGXMsTA6g0gXJKj1qlinWBzkjDErD15ND8La0h7ihzNNXUsAnjU1D1KFuRilaAse4ZPXS8H57JOTA+cqPlW6tav9eOjP5C4Y50q8TmoVToaRk2TbsUWbWDesVvq1JAg18HL5HtV4SK+lfBSN157fhYhTHje3T/BNE26eMSQQWkjmqyZCls0E94taw+d5uapOUG10DIBKLO/V+Bw8uMQUa1g5k51C4wbSvsKBdRxMwGNnQk+qrPoAVp9h5iEfvKfl9LVkhMWpEMoH5K9bz5yBA7HjCRgy24A32uB8tDS2VfJWtYKSIrPYKybm4RVzSjbQ1Djf9X4rn8QlTGgfpCuFe9RRibEAK9l4llW23HXMUQhbXIMgiOyLY3XNKOh6XdaCSa4JxnLamdpY+nZCax7CEsnI+UOv6AbthtIpiMR+WmD3jPtQiJLNfQPI6uGgMdoTpFQlOAQ9KM9k17SGq6crN3FAxDhz1NyBxdwOtaPv03J5an0lufrgb9Ep7YK2ES8zLc9eCF9oD8/uvDq0ze1ecJcbT/suwtlQSngYkh217nTJ/E1ypQkraNRuhz6pWatf5s3X62dwKeX6NBUDFmjapVSnzmmx4aisXTm+O6H8GLz0vrJXMlCn092O4hHqwOCs6KFSLr3so/TDsLPFW17/L01sPwdLvPrDflInk0wwShju2hLJtESfSGztRBayGOUWmffTsJ4yMKZOdXGFta1fVzPSMxI7+aZaGw9fbGsqaA9SMELDh2Ytg5eDKIWnpSzhkqQWpt2LbbDxEFufpIjZmtKWne1G2EwjrOXtV8pCSyd6FF2l1GSF0abbPKQnSgPdMAgBIA+jM7Eq/VikXbGiOwGFfSxX0Q1RWIaTPAO1M2SuD/HyhAo3gAy6hTb6KXHC5s9hLJZ8k0CN54ImerfZLVCFGCdT31AgA3cvl6tLN9tguRYXNjBBAWORPpsuhM41MAqa2TUbJWrAvSJci2rpfCYI05CXhqYonn16SlIzLo5aRH8dBepGLB2zLAI2b3u21N5lFMpmy+Z6GWevBMbbmChJMhS8MNVhkd/8ToSTgRCPwhaxNLcY8xKXKLtkda5AOFblGXzzoaDTe/kBFlRsQnVlQHVnGYxzGWqK9oio5pFZVoZeHZAB3ibPLOsTu4o5mTxwZWQJza+XS8OzI9N3BVIaHT4pfpUlXe2S0iVqGTezmufE2mOdkWj4ULLdqiSUueZCKdjdooRzLbB4the1M1ynGdLhq40ZFS46OVCfUBcYTMnWQTUBYinPcXwCAQIEQR9MO33i4mckRB6GoUHkQUGP0VmyZMOonh4N7jS1kZCOu/CIaGuoTXjlqEhExUNJkvQjessNCfTDQyqGfhDYXMSsy1FpxV1eFrJwJYi68xlwgAcH25CtOaZvWQvvXYXl2qR+7ByXSjDFUIChjDphnKGznOCTgZxnH0VuU8KngXJxd97gIniKqOHmqETV4YKyFVOM2RGgybNUcwO1x/HcC+TCFKsaBkiLtsrFXsNbHp7t5+kBD/Iy+PqD6L1uuQlybHjnvFg3xB2GsGk6aGz4E3AJWB7FtT3Sn0rjn3EBgNBzp3KnBuEJ9swsmeY0yL1QVcYlOz4gK5NjRUU78TlICQXs8q202IENp2BVRNMu54Em6qrmKnbyrFd2SgBUJ1KdVmoe1gkqxLkzb4C3+TYEvllTSVK60AUpPCRGfGdkuIkd8PvU0TQaDcmjv1uC+giNGq1pD5rxGw0WbX3hBTAzKJ6Ze57v0AXUAum+eeEpKYTZMg2evSu9i8+6glpgV+WwuFOPDKnTatjQM3i3RcIOz5fyKg1c1ZSCN1pHBshG1KEIfqEZ8RGp4ykvlnt1LWR7JR8biZ4456QBXXwHYmIgKcwB8RLHbUyMtka5Bq5XXxJMjTMyYWvjfi4Xi8mjCyUudXifZeAQ4JG+JLaoV82KmWxLphz8VNPgsfWC5wcSLLY6enBV7l1Z3K4x+bxDxnbCnIcrae56aBh2rZ/hXpo8QW/Mhdm7tlnx6thNIq2y2hFM/NDeNPdMybrkRlHxAdDG7yXDk/r18miB2M1O69ThCzTDuif04v0h2AQr9JJakEhtGeF05y59XPdjtI7DteoDZT1FIHAt3RZcEUed56aV5oC8Z94k6/cC6+lovyZrkvV5SWlGRqy+fpeSU9+T1XA/qYAJgks6GsqN2563/anJhtm6gVFsTZb0V9pcLZpAQ3mlNsnuOiTt4RI3VtntLZ/D2BSrOS31g9saPbc4vhr1E1OrDBlHLhbUTh0cMk3WeRTvc773y9DRFYbUId9ph9Qq60eESgdbn2+rhE8WfsIocFh8P4GTC3xLSFZqVyCOz4IuXHePnlDaQ2hHtfMwZtd+9/InIh3pxztfGtTM7bo+VZfwcVsin9QuIhWxeYdMBb5jhuo+mRBlD7WHiwjq22kVGxJnIExFoBpOlgS5Cc+jXki5Njxlkb8Lbn/DSDjzaoF53PKUgC2I6h9dl0W5dQVBTw/omz30d206jUf525u4DZ6MGyIQ4LbZwlHNc8IJ9tV+7U5QfQvt+mZ6at9hHRIeKSI8yaMFG5UvFhduwj35fgNmOBcNq8mZM6bSMMUa9LMmB4snS/TZCt5NvfEzc9LD2rSGMBgCiNhOEb6OJw57LgEM0Kvuzkm1t8K+tV3UF15FI7klQIiV6gku+Ng6UyeUGPEbTlzMUyPRlkY4UIZV/XM4qGNZejrTiBMk6k8QRbN2CHMfxBecBydfYG5qo++nC4mdW1OErmd78EEJiGIG5FvNCrP4Nji3hlKKXujDOEBUrmRsp+hFayp9oFCbi/VIMqRqfUeKKES2Te809MEEQXBdxEh1DmyBVzlGTx8yHpBIFnOktI5WS1K0UWrGo6DXKZZl2NJwKrt1Dh0wd4TpDyfMWcpP41W5QslVkbQrddE3QWXmki2lIXN1BZP9PUuHUOROJsIoS2LEBAM5t7QXlNq8Ynq0x07iySMUz0o0nSaUhHb0lrLahpxVcEYZzwSvcnZRtAVTSoWaMQba78wtZoeQhxXioWjV/QwW1SYaXgrJic0TXCDQMujj8MAaBjg0F9RcoghCkT3LplbPwBp+eHQXIKaxkSOLmbO+6MNw9txJPJeT1qQm5sYxdGg9GONjnhyceNde+ktR2LP2MPk28Kz5cj+FSIEoF+ucump/HKm7hrioCUjlsonNYDFl42AWFAanPHpo/EOLu8YzkZUYXdRzClpkbToovQT2HpshbhM0hgl3HtM0dKGpEGmrf/g3HTqS5zyveuoCXibsFiVLtPwQlhLzJLmIYqG/xBqGplFOl04vIwSIV3Yebx7Vz1fqLvYninaQ0RtmCgPRwrHkDFx4X3g+VKevIK0JUr/J5CfyMG7hrZjDxp8gRLacTJ4CAc+1UsBDKOuf68kQNWbM7p4OK3Zlmrpo38fcXBxNkVX4sT4uiRjPR3mvPNYqPAB7euLsEyg7d64zhD8K5nCXnbw/wacQXrEChpZOJc0gQNKEn8BAPLPBad80R2uxCLa5UXFns+3zlKF0xxYOzx1WHohK9p64yzhpMmV+NhHTchTtS+9PuHZIuVIYgv1gQyqir41T4Rg7LOLsPsoe5SbOct3TjuLmRCjWfoSx4qrzusKtYAcSqD/LUmJCdgQESjf9UXBUKoXBFJT49lZzMY4DGBXrLEYkY5eIT/JM+BuZtiUOh1fxsiO0wEV9D8YFAJ4CMJ3odUu8CzzFEjo5jl6dkVugsKatAiOaM9K5elX5qsDrQMCpVLygh3rOwoACemnq2Avs8UflG5eLg92MiQgb2erSIk8oG2QdU9cbT3nYfTyJD4cS6uR5vVdL17PIinAXoAtnV/DJkL83+dxnwE5nJg9U+AiSDERPsRgCJ3jH+UcmVDcUujVEcTVbI3DvfqqTj3pElRmc75wM3cvnkMNaJE20sbNPH8x49yKCjeHwqLndKhlp1BO8WPXttihSWW4mHZWHnAImVvJh1KGfaW4zQU117JxcN54Hx6Q+gX3VZroM5CyAKreE2El/Ne3AkfoWzFn7LkZxlPOEYYyqGau2b8wHubCWuMVYX4K5bfWQak6H9L6u0S6XXo+X1Hy1vVuT2hhtlQjrebwutEWR6ZDXhuQ2hzs/gIMbkS7QXJ7bOY5JmT49ZQKSSZvGYcKDTo6Ul/16rURFdTGRLqvdRMYBYFsOJJ8DmU6n297YEgSMm66vC52pOYn2iLfybOTV2JBYrVPeLTA7cs66qsqdjhwtU6HJ72BybYRL0CZqzyb7QJR4Fffx/S53QNbcxtOSBENdBkjhnzZyPT0EVMSCSqI3szrgZaGXoRhMrc8CLLCZQTqKmELh2aDwnfocxtRN2+P0/rzqQn2jjSnS4ttum0+gq3NDGNDkfOprChLWaaOvykgGt6Y4Uo4vtUzgOdqyq1VeqmoeXZWJiA8h1+Nwvvoc0O1zfshG426V0WnM6wTS1x5PjWD0lMKjuIc2hewDTfFQG1ZeQe+OVvSGOPDz07ap+mkgqOu4ZDUOJWwbBcnTTNTx2o2XjWMl7om4ggURX6Q5N+TJZlTVT6g42ltxYkioE2moi5ub3E87EyF+h3LpNjMsHT2rmCilc1SHblo7lfhkOTN7pAO1mOf+UV5AQHKhE+5RB0WvsHJK0JjVMKqjIbxbSJV73I7T7Ntb6G1TTJYRQnI8u9fAg1G0R6sO1QSWXAPadAOQu0+C9XNBIed+xa7bKiIPM1Rp2d3Lspc6s9Y7ebq4asyeljSd2E28tvh5Np+khQIpwOLXCFM0bLfI4hxOIBJN1yjAKr93cnOqKzKuUWCJ6RmYlXYTmqsFeP613jztKMSTRwoGT3RJBXkx5VTHCcDlbfaUO9fGZ3KNBuTwnl4oi2z7hnzYyPpYLLIfJsvrAiXh6WKl+3PEZWePUUy2xxDgAjvD3vKTOioLGSIlCp/JzBFP9bk1wkSfkPa2cLgd36auA0jlyUZNNMnqfrng9+KMM/f4UfIk4IDpIDsDpxmxmcTCHTkxdRUgNyzty2DsDBcCayy0iDgkrEHelgFd7KuKlRHW0GdnGp6oWzlxeoWgBAm7rJFBnWfBG51AinuuPamK2iiV73oZj63xXE70U7crA1bkCT+5EuliUtTeTerh5bWdCw+lc/YTJJeCvoIUx+dRcB1J0dyCQ1khD1jbTpplMZpPC+PMae6R/kjnXtwAlw2Hh4Q+Sr/jVKJODtko4dA8aEGUpTGIDHkMYyqZXPpRGpDsVpWnO6fotsE1AMdngskLiVrrVO0wcS6WPs4ccM9n+/S8XTgU71YDo277vtq93shpl1NNdJt1FTNhIQt4SKMCJdRtumJWOqofImvenbaWbioPc4kto0vwLPsLKGsGS5Swb52MtXkIbX5uMESGJGWzXWXjfF/djEqImR0Wa8zUKL3U2QWNgIiRryYe85Svo+uzCJu1hlr8UVsRsbHmtbgI2VwnMkhIGoXtzIJVcQxSxO12pu8yXbNbg8m3QE2r7bmo7YyDYX3pu4ouXc7kngIT6BdqsTAjnpu5aJZdkdg+7PV+dTRyN/f8MYEslECk4p9hKZoj+DL5BL2i0FHYsZzSAGygOueUGKTq2YN+17cCXtvaGXXT9BTEHkFpidOa19iD04sdRhBO2+AwjhBXZfQO8rSSxg5+Q85l5k5G3FyDYIQuHegJR0kuBWbJ2kGSNZsmnxp6eu7Bo2dNtdB9wIaeLCOL1qhs+U4/xInsAm70mKv6RPhHiBuTATV2fDp3FHnBIt8YKoOGZa8JMO0pkHCln91H9bCZ0IGBMNbkLa/ZCn+2A9A/4iWV2JObDUflTYRbCkIwY84533j2QnX6A0Sj+R7xMouarsT3CZNRfAlZCSaew5uHSh5QU/WUZLbLxL3KdbcHCuQy64+OGMAy3vS1XU00NkSAKEq8yxFs516W6NGMMlwnI8ClJEtMhNuSd4V8/aPyliv+9cifwVz7reVEVZME7DUusctjRrjVmcV4mc3LBFAUkXFccZTlWRcKEAvSwE3IKRocV4p6v/1VJ5935P/1TYifH6/bY//vLkJ83FnoluR18yx53fR4XdH65X2uX/69G//105chKg4nPm50jPWcfV6H+LjP8deP4R+XI/5af7vr//EFAb9GXTsl2/T12wGmIHt9Rc6XqHu/3vYIouoY+Nfm27fh/HZj+Ost0ncXXl+s8HHF5HDj59OXv/9fFOJrB+1IAAA= -->
