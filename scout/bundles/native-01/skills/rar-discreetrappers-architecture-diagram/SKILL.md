---
name: "rar-discreetrappers-architecture-diagram"
description: "Generate professional architecture diagrams.\n\nSupported diagram types:\n- azure: Azure cloud architecture\n- agent_system: AI agent/orchestrator architecture\n- multi_tier: N-tier application architecture\n- microservices: Microservices architecture\n- data_flow: Data pipeline/flow diagram\n- custom: Custom node/connection diagram\n\nOutput formats: png, svg, pdf, mermaid, drawio\n\nActions:\n- create_diagram: Create a diagram from specification\n- diagram_from_agents: Generate diagram from RAPP agent configurations\n- list_node_types: List available node types\n- generate_mermaid: Generate Mermaid.js code\n\nExample:\n{\n  \"action\": \"create_diagram\",\n  \"diagram_type\": \"azure\",\n  \"title\": \"RAPP Architecture\",\n  \"output_format\": \"png\",\n  \"nodes\": [\n    {\"id\": \"user\", \"type\": \"user\", \"label\": \"User\"},\n    {\"id\": \"func\", \"type\": \"function_app\", \"label\": \"Azure Functions\"},\n    {\"id\": \"openai\", \"type\": \"openai\", \"label\": \"Azure OpenAI\"}\n  ],\n  \"connections\": [\n    {\"from\": \"user\", \"to\": \"func\", \"label\": \"HTTP\"},\n    {\"from\": \"func\", \"to\": \"openai\", \"label\": \"API\"}\n  ]\n}"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/architecture_diagram_agent", "rar_sha256": "d5cac1baac38b585dead94b556dd7c6a5feb8772944bca8b6d88be70985161be", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["productivity", "diagrams", "architecture", "visualization", "mermaid"]}
---

# ArchitectureDiagramAgent

Draws a diagram of a computer system from the parts and links you describe.

- **Needs:** the free Python package diagrams and the Graphviz program for PNG, SVG or PDF pictures; Mermaid and draw.io files need neither
- **Keeps:** your drawings, in docs/arch_diagrams inside this skill's folder

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "generate_mermaid", "title": "Corner Bakery phone line", "nodes": [{"id": "caller", "type": "user", "label": "Customer"}, {"id": "line", "type": "openai", "label": "Phone assistant"}, {"id": "orders", "type": "database", "label": "Cake orders"}], "connections": [{"from": "caller", "to": "line", "label": "is my cake ready?"}, {"from": "line", "to": "orders", "label": "looks it up"}]}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `architecture_diagram_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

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

## From its maker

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

## In this folder

`architecture_diagram_agent.py` is `@discreetRappers/architecture_diagram_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
