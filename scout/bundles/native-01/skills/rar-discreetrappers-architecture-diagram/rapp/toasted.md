---
name: "rar-discreetrappers-architecture-diagram"
description: "Generate professional architecture diagrams.\n\nSupported diagram types:\n- azure: Azure cloud architecture\n- agent_system: AI agent/orchestrator architecture\n- multi_tier: N-tier application architecture\n- microservices: Microservices architecture\n- data_flow: Data pipeline/flow diagram\n- custom: Custom node/connection diagram\n\nOutput formats: png, svg, pdf, mermaid, drawio\n\nActions:\n- create_diagram: Create a diagram from specification\n- diagram_from_agents: Generate diagram from RAPP agent configurations\n- list_node_types: List available node types\n- generate_mermaid: Generate Mermaid.js code\n\nExample:\n{\n  \"action\": \"create_diagram\",\n  \"diagram_type\": \"azure\",\n  \"title\": \"RAPP Architecture\",\n  \"output_format\": \"png\",\n  \"nodes\": [\n    {\"id\": \"user\", \"type\": \"user\", \"label\": \"User\"},\n    {\"id\": \"func\", \"type\": \"function_app\", \"label\": \"Azure Functions\"},\n    {\"id\": \"openai\", \"type\": \"openai\", \"label\": \"Azure OpenAI\"}\n  ],\n  \"connections\": [\n    {\"from\": \"user\", \"to\": \"func\", \"label\": \"HTTP\"},\n    {\"from\": \"func\", \"to\": \"openai\", \"label\": \"API\"}\n  ]\n}"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/architecture_diagram_agent", "rar_sha256": "d5cac1baac38b585dead94b556dd7c6a5feb8772944bca8b6d88be70985161be", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["productivity", "diagrams", "architecture", "visualization", "mermaid"]}
---

Architecture Diagram Agent
Purpose: Generate professional architecture diagrams for system documentation

Supported diagram types:
- Cloud architecture (Azure, AWS, GCP, On-premise)
- Multi-tier/N-tier architecture
- Microservices architecture
- Data flow diagrams
- Agent/AI system architecture
- Network topology

Output formats:
- PNG (default)
- SVG (for web/scalable)
- PDF (for documents)
- Mermaid (text-based, for markdown)
- Draw.io XML (for Visio compatibility)

Dependencies:
- diagrams: Python library for cloud architecture diagrams
- graphviz: Graph visualization (required by diagrams)

Usage:
1. Simple: action="create_diagram", diagram_type="azure", title="My Architecture"
2. Custom: action="create_diagram", nodes=[...], connections=[...], clusters=[...]
3. From agent config: action="diagram_from_agents", agents=[...]

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "enum": [
        "create_diagram",
        "diagram_from_agents",
        "list_node_types",
        "generate_mermaid"
      ],
      "type": "string"
    },
    "agents": {
      "description": "Agent configurations for diagram_from_agents",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "clusters": {
      "items": {
        "properties": {
          "id": {
            "type": "string"
          },
          "label": {
            "type": "string"
          },
          "nodes": {
            "items": {
              "type": "string"
            },
            "type": "array"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "connections": {
      "items": {
        "properties": {
          "from": {
            "type": "string"
          },
          "label": {
            "type": "string"
          },
          "style": {
            "type": "string"
          },
          "to": {
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "customer": {
      "description": "Customer name - creates a subfolder in arch_diagrams for this customer",
      "type": "string"
    },
    "diagram_type": {
      "enum": [
        "azure",
        "agent_system",
        "multi_tier",
        "microservices",
        "data_flow",
        "custom"
      ],
      "type": "string"
    },
    "nodes": {
      "items": {
        "properties": {
          "cluster": {
            "type": "string"
          },
          "id": {
            "type": "string"
          },
          "label": {
            "type": "string"
          },
          "type": {
            "type": "string"
          }
        },
        "type": "object"
      },
      "type": "array"
    },
    "output_dir": {
      "type": "string"
    },
    "output_filename": {
      "type": "string"
    },
    "output_format": {
      "enum": [
        "png",
        "svg",
        "pdf",
        "mermaid",
        "drawio"
      ],
      "type": "string"
    },
    "style": {
      "enum": [
        "default",
        "dark",
        "minimal"
      ],
      "type": "string"
    },
    "title": {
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `architecture_diagram_agent.py` and embedded as the fenced Python below (sha256 d5cac1baac38b585…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `architecture_diagram_agent.py` first:

```bash
python3 architecture_diagram_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 architecture_diagram_agent.py   # or on stdin
python3 architecture_diagram_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/architecture_diagram_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/architecture_diagram_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/architecture_diagram_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Architecture Diagram Agent
Purpose: Generate professional architecture diagrams for system documentation

Supported diagram types:
- Cloud architecture (Azure, AWS, GCP, On-premise)
- Multi-tier/N-tier architecture
- Microservices architecture
- Data flow diagrams
- Agent/AI system architecture
- Network topology

Output formats:
- PNG (default)
- SVG (for web/scalable)
- PDF (for documents)
- Mermaid (text-based, for markdown)
- Draw.io XML (for Visio compatibility)

Dependencies:
- diagrams: Python library for cloud architecture diagrams
- graphviz: Graph visualization (required by diagrams)

Usage:
1. Simple: action="create_diagram", diagram_type="azure", title="My Architecture"
2. Custom: action="create_diagram", nodes=[...], connections=[...], clusters=[...]
3. From agent config: action="diagram_from_agents", agents=[...]
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/architecture_diagram_agent",
    "version": "1.0.1",
    "display_name": "ArchitectureDiagramAgent",
    "description": "Generates architecture diagrams as PNG, SVG, PDF, Mermaid, or Draw.io XML from node/connection configs via the diagrams+graphviz library.",
    "author": "Bill Whalen",
    "tags": ["productivity", "diagrams", "architecture", "visualization", "mermaid"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════


import json
import logging
import os
import tempfile
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple
from agents.basic_agent import BasicAgent

# Check for diagrams library and set up Graphviz path
DIAGRAMS_AVAILABLE = False
DIAGRAMS_IMPORT_ERROR = ""

# Ensure Graphviz is on PATH for Windows
import platform
if platform.system() == "Windows":
    graphviz_paths = [
        r"C:\Program Files\Graphviz\bin",
        r"C:\Program Files (x86)\Graphviz\bin",
    ]
    for gv_path in graphviz_paths:
        if os.path.exists(gv_path) and gv_path not in os.environ.get("PATH", ""):
            os.environ["PATH"] = gv_path + os.pathsep + os.environ.get("PATH", "")
            break

try:
    from diagrams import Diagram, Cluster, Edge
    from diagrams.azure.compute import FunctionApps, VM, ContainerInstances, KubernetesServices
    from diagrams.azure.database import CosmosDb, SQLDatabases, CacheForRedis, DatabaseForPostgresqlServers
    from diagrams.azure.integration import LogicApps, ServiceBus, APIManagement
    from diagrams.azure.ml import CognitiveServices, MachineLearningServiceWorkspaces, BotServices
    from diagrams.azure.network import LoadBalancers, VirtualNetworks, ApplicationGateway, CDNProfiles, Firewall
    from diagrams.azure.security import KeyVaults, ApplicationSecurityGroups
    from diagrams.azure.storage import StorageAccounts, BlobStorage, DataLakeStorage
    from diagrams.azure.web import AppServices, AppServicePlans
    from diagrams.azure.analytics import AnalysisServices, DataFactories, Databricks
    from diagrams.onprem.client import Users, Client
    from diagrams.onprem.compute import Server
    from diagrams.onprem.network import Internet
    from diagrams.programming.language import Python
    from diagrams.generic.compute import Rack
    from diagrams.generic.database import SQL
    from diagrams.generic.storage import Storage
    from diagrams.saas.chat import Slack, Teams
    DIAGRAMS_AVAILABLE = True
except ImportError as e:
    DIAGRAMS_IMPORT_ERROR = str(e)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ArchitectureDiagramAgent(BasicAgent):
    """
    Agent for generating professional architecture diagrams.
    Supports Azure, AWS, GCP, and custom architectures.
    """

    # Node type mappings for Azure
    AZURE_NODES = {
        "function": "FunctionApps",
        "function_app": "FunctionApps",
        "functions": "FunctionApps",
        "vm": "VM",
        "container": "ContainerInstances",
        "aks": "KubernetesServices",
        "kubernetes": "KubernetesServices",
        "app_service": "AppServices",
        "web_app": "AppServices",
        "cosmos": "CosmosDb",
        "cosmosdb": "CosmosDb",
        "sql": "SQLDatabases",
        "postgres": "DatabaseForPostgresqlServers",
        "redis": "CacheForRedis",
        "blob": "BlobStorage",
        "storage": "StorageAccounts",
        "datalake": "DataLakeStorage",
        "logic_app": "LogicApps",
        "service_bus": "ServiceBus",
        "apim": "APIManagement",
        "api_management": "APIManagement",
        "cognitive": "CognitiveServices",
        "openai": "CognitiveServices",
        "ai": "CognitiveServices",
        "bot": "BotServices",
        "ml": "MachineLearningServiceWorkspaces",
        "databricks": "Databricks",
        "data_factory": "DataFactories",
        "load_balancer": "LoadBalancers",
        "vnet": "VirtualNetworks",
        "app_gateway": "ApplicationGateway",
        "cdn": "CDNProfiles",
        "firewall": "Firewall",
        "key_vault": "KeyVaults",
        "security": "ApplicationSecurityGroups",
    }

    # Generic node types
    GENERIC_NODES = {
        "user": "Users",
        "users": "Users",
        "client": "Client",
        "internet": "Internet",
        "teams": "Teams",
        "slack": "Slack",
        "server": "Server",
        "database": "SQL",
        "storage": "Storage",
        "compute": "Rack",
        "python": "Python",
        "agent": "Rack",
    }

    # Diagram styles - Professional Visio-quality settings
    STYLES = {
        "default": {
            "graph_attr": {
                "fontsize": "16",
                "fontname": "Segoe UI",
                "bgcolor": "white",
                "pad": "1.0",
                "splines": "spline",
                "nodesep": "1.2",
                "ranksep": "1.5",
                "dpi": "300",
                "overlap": "false",
            },
            "node_attr": {
                "fontsize": "13",
                "fontname": "Segoe UI",
            },
            "edge_attr": {
                "fontsize": "11",
                "fontname": "Segoe UI",
                "color": "#666666",
                "penwidth": "1.5",
            }
        },
        "professional": {
            "graph_attr": {
                "fontsize": "18",
                "fontname": "Segoe UI Semibold",
                "bgcolor": "white",
                "pad": "1.5",
                "splines": "spline",
                "nodesep": "1.5",
                "ranksep": "2.0",
                "dpi": "300",
                "overlap": "false",
                "sep": "+25,25",
            },
            "node_attr": {
                "fontsize": "14",
                "fontname": "Segoe UI",
            },
            "edge_attr": {
                "fontsize": "12",
                "fontname": "Segoe UI",
                "color": "#0078D4",
                "penwidth": "2.0",
            }
        },
        "microsoft": {
            "graph_attr": {
                "fontsize": "18",
                "fontname": "Segoe UI Semibold",
                "bgcolor": "#FAFAFA",
                "pad": "1.5",
                "splines": "spline",
                "nodesep": "1.8",
                "ranksep": "2.5",
                "dpi": "300",
                "overlap": "false",
                "sep": "+30,30",
                "esep": "+15,15",
            },
            "node_attr": {
                "fontsize": "14",
                "fontname": "Segoe UI",
            },
            "edge_attr": {
                "fontsize": "12",
                "fontname": "Segoe UI",
                "color": "#0078D4",
                "penwidth": "2.0",
                "arrowsize": "1.0",
            }
        },
        "enterprise": {
            "graph_attr": {
                "fontsize": "20",
                "fontname": "Segoe UI Semibold",
                "bgcolor": "white",
                "pad": "2.0",
                "splines": "spline",
                "nodesep": "2.0",
                "ranksep": "3.0",
                "dpi": "300",
                "overlap": "false",
                "sep": "+40,40",
                "esep": "+20,20",
                "concentrate": "false",
            },
            "node_attr": {
                "fontsize": "15",
                "fontname": "Segoe UI",
                "margin": "0.3,0.2",
            },
            "edge_attr": {
                "fontsize": "13",
                "fontname": "Segoe UI",
                "color": "#0078D4",
                "penwidth": "2.5",
                "arrowsize": "1.2",
                "labeldistance": "3.0",
                "labelangle": "25",
            }
        },
        "dark": {
            "graph_attr": {
                "fontsize": "16",
                "fontname": "Segoe UI",
                "bgcolor": "#1a1a2e",
                "fontcolor": "white",
                "pad": "1.0",
                "dpi": "300",
                "overlap": "false",
                "nodesep": "1.5",
                "ranksep": "2.0",
            },
            "node_attr": {
                "fontsize": "13",
                "fontname": "Segoe UI",
                "fontcolor": "white",
            },
            "edge_attr": {
                "fontsize": "11",
                "fontname": "Segoe UI",
                "fontcolor": "white",
                "color": "#00BCF2",
                "penwidth": "1.5",
            }
        },
        "minimal": {
            "graph_attr": {
                "fontsize": "14",
                "fontname": "Segoe UI Light",
                "bgcolor": "white",
                "pad": "0.8",
                "splines": "polyline",
                "nodesep": "1.0",
                "ranksep": "1.2",
                "dpi": "300",
                "overlap": "false",
            },
            "node_attr": {
                "fontsize": "12",
                "fontname": "Segoe UI Light",
            },
            "edge_attr": {
                "fontsize": "10",
                "fontname": "Segoe UI Light",
                "color": "#999999",
                "penwidth": "1.0",
            }
        }
    }

    def __init__(self):
        self.name = 'ArchitectureDiagramAgent'
        self.metadata = {
            "name": self.name,
            "description": """Generate professional architecture diagrams.

Supported diagram types:
- azure: Azure cloud architecture
- agent_system: AI agent/orchestrator architecture
- multi_tier: N-tier application architecture
- microservices: Microservices architecture
- data_flow: Data pipeline/flow diagram
- custom: Custom node/connection diagram

Output formats: png, svg, pdf, mermaid, drawio

Actions:
- create_diagram: Create a diagram from specification
- diagram_from_agents: Generate diagram from RAPP agent configurations
- list_node_types: List available node types
- generate_mermaid: Generate Mermaid.js code

Example:
{
  "action": "create_diagram",
  "diagram_type": "azure",
  "title": "RAPP Architecture",
  "output_format": "png",
  "nodes": [
    {"id": "user", "type": "user", "label": "User"},
    {"id": "func", "type": "function_app", "label": "Azure Functions"},
    {"id": "openai", "type": "openai", "label": "Azure OpenAI"}
  ],
  "connections": [
    {"from": "user", "to": "func", "label": "HTTP"},
    {"from": "func", "to": "openai", "label": "API"}
  ]
}""",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["create_diagram", "diagram_from_agents", "list_node_types", "generate_mermaid"]
                    },
                    "diagram_type": {
                        "type": "string",
                        "enum": ["azure", "agent_system", "multi_tier", "microservices", "data_flow", "custom"]
                    },
                    "title": {"type": "string"},
                    "output_format": {
                        "type": "string",
                        "enum": ["png", "svg", "pdf", "mermaid", "drawio"]
                    },
                    "style": {
                        "type": "string",
                        "enum": ["default", "dark", "minimal"]
                    },
                    "nodes": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string"},
                                "type": {"type": "string"},
                                "label": {"type": "string"},
                                "cluster": {"type": "string"}
                            }
                        }
                    },
                    "connections": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "from": {"type": "string"},
                                "to": {"type": "string"},
                                "label": {"type": "string"},
                                "style": {"type": "string"}
                            }
                        }
                    },
                    "clusters": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "id": {"type": "string"},
                                "label": {"type": "string"},
                                "nodes": {
                                    "type": "array",
                                    "items": {"type": "string"}
                                }
                            }
                        }
                    },
                    "agents": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Agent configurations for diagram_from_agents"
                    },
                    "customer": {
                        "type": "string",
                        "description": "Customer name - creates a subfolder in arch_diagrams for this customer"
                    },
                    "output_filename": {"type": "string"},
                    "output_dir": {"type": "string"}
                },
                "required": ["action"]
            }
        }
        super().__init__(self.name, self.metadata)
        self.base_path = self._find_base_path()

    def _find_base_path(self) -> str:
        """Find the base path for the RAPP project."""
        possible_paths = [
            os.getcwd(),
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        ]
        for path in possible_paths:
            if os.path.exists(os.path.join(path, "agents")):
                return path
        return os.getcwd()

    def perform(self, **kwargs) -> str:
        """Execute the requested action."""
        action = kwargs.get('action', 'create_diagram')

        try:
            if action == 'list_node_types':
                return self._list_node_types()
            elif action == 'generate_mermaid':
                return self._generate_mermaid(**kwargs)
            elif action == 'diagram_from_agents':
                return self._diagram_from_agents(**kwargs)
            elif action == 'create_diagram':
                output_format = kwargs.get('output_format', 'png')
                if output_format == 'mermaid':
                    return self._generate_mermaid(**kwargs)
                elif output_format == 'drawio':
                    return self._generate_drawio(**kwargs)
                else:
                    return self._create_diagram(**kwargs)
            else:
                return json.dumps({
                    "status": "error",
                    "error": f"Unknown action: {action}",
                    "available_actions": ["create_diagram", "diagram_from_agents", "list_node_types", "generate_mermaid"]
                })
        except Exception as e:
            logger.error(f"Diagram generation error: {e}")
            import traceback
            return json.dumps({
                "status": "error",
                "error": str(e),
                "traceback": traceback.format_exc()
            })

    def _list_node_types(self) -> str:
        """List available node types."""
        return json.dumps({
            "status": "success",
            "azure_nodes": list(self.AZURE_NODES.keys()),
            "generic_nodes": list(self.GENERIC_NODES.keys()),
            "note": "Use these type values in the 'type' field of node definitions"
        }, indent=2)

    def _create_diagram(self, **kwargs) -> str:
        """Create a diagram using the diagrams library."""
        if not DIAGRAMS_AVAILABLE:
            return json.dumps({
                "status": "error",
                "error": f"diagrams library not available: {DIAGRAMS_IMPORT_ERROR}",
                "suggestion": "Install with: pip install diagrams",
                "fallback": "Use output_format='mermaid' for text-based diagrams"
            })

        title = kwargs.get('title', 'Architecture Diagram')
        diagram_type = kwargs.get('diagram_type', 'custom')
        output_format = kwargs.get('output_format', 'png')
        output_filename = kwargs.get('output_filename', 'architecture_diagram')
        customer = kwargs.get('customer', '')
        style = kwargs.get('style', 'professional')  # Default to professional style
        nodes = kwargs.get('nodes', [])
        connections = kwargs.get('connections', [])
        clusters = kwargs.get('clusters', [])

        # Build output directory - create customer subfolder if specified
        base_output_dir = kwargs.get('output_dir', os.path.join(self.base_path, 'docs', 'arch_diagrams'))
        if customer:
            # Sanitize customer name for folder (lowercase, replace spaces with underscores)
            customer_folder = customer.lower().replace(' ', '_').replace('-', '_')
            customer_folder = ''.join(c for c in customer_folder if c.isalnum() or c == '_')
            output_dir = os.path.join(base_output_dir, customer_folder)
        else:
            output_dir = base_output_dir

        # Ensure output directory exists
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # Clean filename (remove extension if present)
        if output_filename.endswith(('.png', '.svg', '.pdf')):
            output_filename = output_filename.rsplit('.', 1)[0]

        # Use temp directory for rendering to avoid path issues with spaces/OneDrive
        import shutil
        temp_dir = tempfile.mkdtemp()
        temp_output_path = os.path.join(temp_dir, output_filename)
        final_output_dir = output_dir
        final_output_path = os.path.join(final_output_dir, f"{output_filename}.{output_format}")

        # Get style configuration
        style_config = self.STYLES.get(style, self.STYLES["professional"])

        try:
            with Diagram(
                title,
                filename=temp_output_path,
                outformat=output_format,
                show=False,
                graph_attr=style_config["graph_attr"],
                node_attr=style_config.get("node_attr", {}),
                edge_attr=style_config.get("edge_attr", {})
            ):
                # Create node objects
                node_objects = {}

                # Handle clusters
                cluster_objects = {}
                for cluster in clusters:
                    cluster_id = cluster.get('id', cluster.get('label', 'Cluster'))
                    cluster_label = cluster.get('label', cluster_id)
                    cluster_objects[cluster_id] = {"label": cluster_label, "nodes": cluster.get('nodes', [])}

                # Create nodes within clusters first
                for cluster_id, cluster_info in cluster_objects.items():
                    with Cluster(cluster_info["label"]):
                        for node in nodes:
                            if node.get('cluster') == cluster_id:
                                node_obj = self._create_node(node)
                                if node_obj:
                                    node_objects[node['id']] = node_obj

                # Create standalone nodes
                for node in nodes:
                    if node['id'] not in node_objects:
                        node_obj = self._create_node(node)
                        if node_obj:
                            node_objects[node['id']] = node_obj

                # Create connections
                for conn in connections:
                    from_id = conn.get('from')
                    to_id = conn.get('to')
                    label = conn.get('label', '')
                    
                    if from_id in node_objects and to_id in node_objects:
                        if label:
                            node_objects[from_id] >> Edge(label=label) >> node_objects[to_id]
                        else:
                            node_objects[from_id] >> node_objects[to_id]

            # Move file from temp to final location
            temp_file = f"{temp_output_path}.{output_format}"
            if os.path.exists(temp_file):
                shutil.copy2(temp_file, final_output_path)
                # Clean up temp directory
                shutil.rmtree(temp_dir, ignore_errors=True)
            
            return json.dumps({
                "status": "success",
                "filename": f"{output_filename}.{output_format}",
                "path": final_output_path,
                "diagram_type": diagram_type,
                "style": style,
                "node_count": len(nodes),
                "connection_count": len(connections),
                "note": "Professional Visio-quality diagram with Azure icons"
            }, indent=2)

        except Exception as e:
            logger.error(f"Diagram creation failed: {e}")
            # Clean up temp directory
            if 'temp_dir' in locals():
                shutil.rmtree(temp_dir, ignore_errors=True)
            # Fallback to mermaid
            return self._generate_mermaid(**kwargs)

    def _create_node(self, node: Dict) -> Any:
        """Create a diagram node based on type."""
        node_type = node.get('type', 'server').lower()
        label = node.get('label', node.get('id', 'Node'))

        # Try Azure nodes first
        if node_type in self.AZURE_NODES:
            node_class_name = self.AZURE_NODES[node_type]
            # Get the class from the appropriate module
            if node_class_name == "FunctionApps":
                return FunctionApps(label)
            elif node_class_name == "VM":
                return VM(label)
            elif node_class_name == "ContainerInstances":
                return ContainerInstances(label)
            elif node_class_name == "KubernetesServices":
                return KubernetesServices(label)
            elif node_class_name == "AppServices":
                return AppServices(label)
            elif node_class_name == "CosmosDb":
                return CosmosDb(label)
            elif node_class_name == "SQLDatabases":
                return SQLDatabases(label)
            elif node_class_name == "DatabaseForPostgresqlServers":
                return DatabaseForPostgresqlServers(label)
            elif node_class_name == "CacheForRedis":
                return CacheForRedis(label)
            elif node_class_name == "BlobStorage":
                return BlobStorage(label)
            elif node_class_name == "StorageAccounts":
                return StorageAccounts(label)
            elif node_class_name == "DataLakeStorage":
                return DataLakeStorage(label)
            elif node_class_name == "LogicApps":
                return LogicApps(label)
            elif node_class_name == "ServiceBus":
                return ServiceBus(label)
            elif node_class_name == "APIManagement":
                return APIManagement(label)
            elif node_class_name == "CognitiveServices":
                return CognitiveServices(label)
            elif node_class_name == "BotServices":
                return BotServices(label)
            elif node_class_name == "MachineLearningServiceWorkspaces":
                return MachineLearningServiceWorkspaces(label)
            elif node_class_name == "Databricks":
                return Databricks(label)
            elif node_class_name == "DataFactories":
                return DataFactories(label)
            elif node_class_name == "LoadBalancers":
                return LoadBalancers(label)
            elif node_class_name == "VirtualNetworks":
                return VirtualNetworks(label)
            elif node_class_name == "ApplicationGateway":
                return ApplicationGateway(label)
            elif node_class_name == "CDNProfiles":
                return CDNProfiles(label)
            elif node_class_name == "Firewall":
                return Firewall(label)
            elif node_class_name == "KeyVaults":
                return KeyVaults(label)
            elif node_class_name == "ApplicationSecurityGroups":
                return ApplicationSecurityGroups(label)

        # Try generic nodes
        if node_type in self.GENERIC_NODES:
            node_class_name = self.GENERIC_NODES[node_type]
            if node_class_name == "Users":
                return Users(label)
            elif node_class_name == "Client":
                return Client(label)
            elif node_class_name == "Internet":
                return Internet(label)
            elif node_class_name == "Teams":
                return Teams(label)
            elif node_class_name == "Slack":
                return Slack(label)
            elif node_class_name == "Server":
                return Server(label)
            elif node_class_name == "SQL":
                return SQL(label)
            elif node_class_name == "Storage":
                return Storage(label)
            elif node_class_name == "Rack":
                return Rack(label)
            elif node_class_name == "Python":
                return Python(label)

        # Default to Server
        return Server(label)

    def _generate_mermaid(self, **kwargs) -> str:
        """Generate Mermaid.js diagram code."""
        title = kwargs.get('title', 'Architecture Diagram')
        diagram_type = kwargs.get('diagram_type', 'custom')
        nodes = kwargs.get('nodes', [])
        connections = kwargs.get('connections', [])
        clusters = kwargs.get('clusters', [])
        output_filename = kwargs.get('output_filename', 'architecture_diagram')
        customer = kwargs.get('customer', '')

        # Build output directory - create customer subfolder if specified
        base_output_dir = kwargs.get('output_dir', os.path.join(self.base_path, 'docs', 'arch_diagrams'))
        if customer:
            customer_folder = customer.lower().replace(' ', '_').replace('-', '_')
            customer_folder = ''.join(c for c in customer_folder if c.isalnum() or c == '_')
            output_dir = os.path.join(base_output_dir, customer_folder)
        else:
            output_dir = base_output_dir

        # Build mermaid code
        lines = ["```mermaid", "flowchart TB"]
        
        # Add title as comment
        lines.append(f"    %% {title}")
        lines.append("")

        # Group nodes by cluster
        cluster_nodes = {}
        standalone_nodes = []
        
        for node in nodes:
            cluster_id = node.get('cluster')
            if cluster_id:
                if cluster_id not in cluster_nodes:
                    cluster_nodes[cluster_id] = []
                cluster_nodes[cluster_id].append(node)
            else:
                standalone_nodes.append(node)

        # Add clusters
        for cluster in clusters:
            cluster_id = cluster.get('id', '')
            cluster_label = cluster.get('label', cluster_id)
            lines.append(f"    subgraph {cluster_id}[{cluster_label}]")
            
            # Add nodes in this cluster
            for node in cluster_nodes.get(cluster_id, []):
                node_id = node.get('id', '')
                label = node.get('label', node_id)
                shape = self._get_mermaid_shape(node.get('type', 'server'))
                lines.append(f"        {node_id}{shape[0]}{label}{shape[1]}")
            
            lines.append("    end")
            lines.append("")

        # Add standalone nodes
        for node in standalone_nodes:
            node_id = node.get('id', '')
            label = node.get('label', node_id)
            shape = self._get_mermaid_shape(node.get('type', 'server'))
            lines.append(f"    {node_id}{shape[0]}{label}{shape[1]}")

        lines.append("")

        # Add connections
        for conn in connections:
            from_id = conn.get('from', '')
            to_id = conn.get('to', '')
            label = conn.get('label', '')
            style = conn.get('style', 'arrow')
            
            arrow = self._get_mermaid_arrow(style)
            if label:
                lines.append(f"    {from_id} {arrow}|{label}| {to_id}")
            else:
                lines.append(f"    {from_id} {arrow} {to_id}")

        lines.append("```")

        mermaid_code = "\n".join(lines)

        # Save to file if requested
        if output_dir:
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)
            
            md_path = os.path.join(output_dir, f"{output_filename}.md")
            with open(md_path, 'w', encoding='utf-8') as f:
                f.write(f"# {title}\n\n")
                f.write(mermaid_code)

            return json.dumps({
                "status": "success",
                "format": "mermaid",
                "filename": f"{output_filename}.md",
                "path": md_path,
                "mermaid_code": mermaid_code
            }, indent=2)

        return json.dumps({
            "status": "success",
            "format": "mermaid",
            "mermaid_code": mermaid_code
        }, indent=2)

    def _get_mermaid_shape(self, node_type: str) -> Tuple[str, str]:
        """Get Mermaid shape markers for a node type."""
        shapes = {
            "user": ["((", "))"],       # Circle
            "users": ["((", "))"],
            "database": ["[(", ")]"],   # Cylinder
            "sql": ["[(", ")]"],
            "cosmos": ["[(", ")]"],
            "cosmosdb": ["[(", ")]"],
            "storage": ["[(", ")]"],
            "blob": ["[(", ")]"],
            "function": ["[/", "\\]"],  # Trapezoid
            "function_app": ["[/", "\\]"],
            "openai": ["{{", "}}"],     # Hexagon
            "cognitive": ["{{", "}}"],
            "ml": ["{{", "}}"],
            "agent": [">", "]"],        # Flag
            "server": ["[", "]"],       # Rectangle
            "default": ["[", "]"],
        }
        return shapes.get(node_type.lower(), shapes["default"])

    def _get_mermaid_arrow(self, style: str) -> str:
        """Get Mermaid arrow style."""
        arrows = {
            "arrow": "-->",
            "dotted": "-.->",
            "thick": "==>",
            "bidirectional": "<-->",
        }
        return arrows.get(style, "-->")

    def _generate_drawio(self, **kwargs) -> str:
        """Generate Draw.io XML (compatible with Visio import)."""
        title = kwargs.get('title', 'Architecture Diagram')
        nodes = kwargs.get('nodes', [])
        connections = kwargs.get('connections', [])
        output_filename = kwargs.get('output_filename', 'architecture_diagram')
        customer = kwargs.get('customer', '')

        # Build output directory - create customer subfolder if specified
        base_output_dir = kwargs.get('output_dir', os.path.join(self.base_path, 'docs', 'arch_diagrams'))
        if customer:
            customer_folder = customer.lower().replace(' ', '_').replace('-', '_')
            customer_folder = ''.join(c for c in customer_folder if c.isalnum() or c == '_')
            output_dir = os.path.join(base_output_dir, customer_folder)
        else:
            output_dir = base_output_dir

        # Draw.io XML structure
        xml_parts = [
            '<?xml version="1.0" encoding="UTF-8"?>',
            '<mxfile host="app.diagrams.net">',
            '  <diagram name="Page-1">',
            '    <mxGraphModel dx="1000" dy="600" grid="1" gridSize="10">',
            '      <root>',
            '        <mxCell id="0"/>',
            '        <mxCell id="1" parent="0"/>',
        ]

        # Add nodes
        x, y = 100, 100
        node_positions = {}
        
        for i, node in enumerate(nodes):
            node_id = node.get('id', f'node_{i}')
            label = node.get('label', node_id)
            node_type = node.get('type', 'server')
            
            # Calculate position (simple grid layout)
            pos_x = 100 + (i % 4) * 200
            pos_y = 100 + (i // 4) * 150
            node_positions[node_id] = (pos_x, pos_y)
            
            # Get shape style based on type
            style = self._get_drawio_style(node_type)
            
            xml_parts.append(f'        <mxCell id="{node_id}" value="{label}" style="{style}" vertex="1" parent="1">')
            xml_parts.append(f'          <mxGeometry x="{pos_x}" y="{pos_y}" width="120" height="60" as="geometry"/>')
            xml_parts.append('        </mxCell>')

        # Add connections
        for i, conn in enumerate(connections):
            from_id = conn.get('from', '')
            to_id = conn.get('to', '')
            label = conn.get('label', '')
            edge_id = f'edge_{i}'
            
            xml_parts.append(f'        <mxCell id="{edge_id}" value="{label}" style="edgeStyle=orthogonalEdgeStyle;rounded=0;orthogonalLoop=1;jettySize=auto;html=1;" edge="1" source="{from_id}" target="{to_id}" parent="1">')
            xml_parts.append('          <mxGeometry relative="1" as="geometry"/>')
            xml_parts.append('        </mxCell>')

        xml_parts.extend([
            '      </root>',
            '    </mxGraphModel>',
            '  </diagram>',
            '</mxfile>',
        ])

        xml_content = '\n'.join(xml_parts)

        # Save to file
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        xml_path = os.path.join(output_dir, f"{output_filename}.drawio")
        with open(xml_path, 'w', encoding='utf-8') as f:
            f.write(xml_content)

        return json.dumps({
            "status": "success",
            "format": "drawio",
            "filename": f"{output_filename}.drawio",
            "path": xml_path,
            "note": "Open with draw.io or import into Visio"
        }, indent=2)

    def _get_drawio_style(self, node_type: str) -> str:
        """Get Draw.io style for a node type."""
        styles = {
            "user": "shape=ellipse;whiteSpace=wrap;html=1;fillColor=#dae8fc;strokeColor=#6c8ebf;",
            "database": "shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;backgroundOutline=1;fillColor=#f5f5f5;strokeColor=#666666;",
            "function": "shape=step;perimeter=stepPerimeter;whiteSpace=wrap;html=1;fixedSize=1;fillColor=#fff2cc;strokeColor=#d6b656;",
            "openai": "shape=hexagon;perimeter=hexagonPerimeter2;whiteSpace=wrap;html=1;fixedSize=1;fillColor=#d5e8d4;strokeColor=#82b366;",
            "agent": "shape=process;whiteSpace=wrap;html=1;backgroundOutline=1;fillColor=#e1d5e7;strokeColor=#9673a6;",
            "server": "rounded=0;whiteSpace=wrap;html=1;fillColor=#f8cecc;strokeColor=#b85450;",
        }
        return styles.get(node_type.lower(), styles["server"])

    def _diagram_from_agents(self, **kwargs) -> str:
        """Generate diagram from RAPP agent configurations."""
        agents = kwargs.get('agents', [])
        title = kwargs.get('title', 'RAPP Agent Architecture')
        output_format = kwargs.get('output_format', 'png')

        if not agents:
            # Try to load agents from the agents directory
            agents = self._discover_agents()

        # Build nodes and connections from agent configs
        nodes = []
        connections = []

        # Add user node
        nodes.append({"id": "user", "type": "user", "label": "User"})

        # Add RAPP core
        nodes.append({"id": "rapp_core", "type": "function_app", "label": "RAPP Core\n(Azure Functions)", "cluster": "azure"})
        connections.append({"from": "user", "to": "rapp_core", "label": "HTTP"})

        # Add OpenAI
        nodes.append({"id": "openai", "type": "openai", "label": "Azure OpenAI", "cluster": "azure"})
        connections.append({"from": "rapp_core", "to": "openai", "label": "API"})

        # Add agents
        for i, agent in enumerate(agents):
            agent_id = f"agent_{i}"
            agent_name = agent.get('name', agent.get('id', f'Agent {i+1}'))
            nodes.append({
                "id": agent_id,
                "type": "agent",
                "label": agent_name,
                "cluster": "agents"
            })
            connections.append({"from": "rapp_core", "to": agent_id, "label": ""})

        # Define clusters
        clusters = [
            {"id": "azure", "label": "Azure Cloud"},
            {"id": "agents", "label": "RAPP Agents"}
        ]

        # Create the diagram
        return self._create_diagram(
            title=title,
            nodes=nodes,
            connections=connections,
            clusters=clusters,
            output_format=output_format,
            **kwargs
        )

    def _discover_agents(self) -> List[Dict]:
        """Discover agents from the agents directory."""
        agents = []
        agents_dir = os.path.join(self.base_path, 'agents')
        
        if os.path.exists(agents_dir):
            for filename in os.listdir(agents_dir):
                if filename.endswith('_agent.py') and not filename.startswith('__'):
                    agent_name = filename.replace('_agent.py', '').replace('_', ' ').title()
                    agents.append({"name": agent_name, "file": filename})

        return agents[:10]  # Limit to 10 agents for readability
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
