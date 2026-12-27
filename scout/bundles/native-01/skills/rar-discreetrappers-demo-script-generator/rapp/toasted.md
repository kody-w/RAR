---
name: "rar-discreetrappers-demo-script-generator"
description: "Generates v2.0.0 demo script JSON files for ScriptedDemoAgent. Creates 60-second demos with 6 steps, persona profiles, agent catalogs, and one-pager summaries. Use this to rapidly create polished product demonstrations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/demo_script_generator_agent", "rar_sha256": "1c4123d0d87b13fbc12e728e4b6f0e48d73ab4484ba277c667fecf11f1202f5d", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["productivity", "demos", "generator", "json", "scripted"]}
---

Generates v2.0.0 demo script JSON files for ScriptedDemoAgent. Creates 60-second demos with 6 steps, persona profiles, agent catalogs, and one-pager summaries. Use this to rapidly create polished product demonstrations.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Action to perform: 'generate' creates new demo, 'list_templates' shows available templates, 'preview' shows what would be generated without saving",
      "enum": [
        "generate",
        "list_templates",
        "preview"
      ],
      "type": "string"
    },
    "agents_list": {
      "description": "Comma-separated list of agent names used in the demo. Example: 'OrderTracker,WarrantyLookup,DealerSupport'",
      "type": "string"
    },
    "customer_name": {
      "description": "Name of the customer/company for the demo. Example: 'Atlantic Capital Management'",
      "type": "string"
    },
    "data_sources": {
      "description": "Comma-separated list of data sources. Example: 'Salesforce,SAP ERP,Power BI'",
      "type": "string"
    },
    "industry": {
      "description": "Industry vertical for contextual responses. Examples: 'automotive_aftermarket', 'financial_services', 'healthcare', 'manufacturing', 'retail'",
      "type": "string"
    },
    "persona_context": {
      "description": "Business context for the persona. Example: 'Overseeing compliance for $8B AUM with 5 regulators'",
      "type": "string"
    },
    "persona_name": {
      "description": "Name of the demo persona. Example: 'Margaret Thompson'",
      "type": "string"
    },
    "persona_title": {
      "description": "Title of the demo persona. Example: 'Chief Compliance Officer'",
      "type": "string"
    },
    "problem_statement": {
      "description": "Business problem being solved. Example: 'Manual compliance surveillance of thousands of transactions'",
      "type": "string"
    },
    "roi_metrics": {
      "description": "Key ROI metrics. Example: '60% reduction in support tickets, 85% faster response time'",
      "type": "string"
    },
    "target_audience": {
      "description": "Target audience for the demo. Example: 'compliance_officers', 'dealers_distributors', 'sales_managers'",
      "type": "string"
    },
    "template_type": {
      "description": "Template pattern to use for the demo",
      "enum": [
        "self_service_portal",
        "sales_assistant",
        "customer_service",
        "data_analytics",
        "compliance_monitoring",
        "custom"
      ],
      "type": "string"
    },
    "use_case_description": {
      "description": "Detailed description of the MVP use case including: what it does, who uses it, what systems it integrates with, expected outcomes",
      "type": "string"
    },
    "use_case_name": {
      "description": "Short name for the use case (becomes filename). Example: 'dealer_self_service_portal'",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `demo_script_generator_agent.py` and embedded as the fenced Python below (sha256 1c4123d0d87b13fb…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `demo_script_generator_agent.py` first:

```bash
python3 demo_script_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 demo_script_generator_agent.py   # or on stdin
python3 demo_script_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/demo_script_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/demo_script_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/demo_script_generator_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
import json

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/demo_script_generator_agent",
    "version": "1.0.1",
    "display_name": "DemoScriptGenerator",
    "description": "Generates 60-second persona-driven demo script JSON files for ScriptedDemoAgent, via Azure OpenAI or built-in templates.",
    "author": "Bill Whalen",
    "tags": ["productivity", "demos", "generator", "json", "scripted"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": ["AZURE_OPENAI_API_VERSION", "AZURE_OPENAI_DEPLOYMENT_NAME", "AZURE_OPENAI_ENDPOINT"],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

import logging
from datetime import datetime
from agents.basic_agent import BasicAgent
from utils.storage_factory import get_storage_manager

# Optional: Import OpenAI client for enhanced generation
try:
    from openai import AzureOpenAI
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider
    import os
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    logging.debug("OpenAI not available - will use template-based generation")


class DemoScriptGeneratorAgent(BasicAgent):
    """
    Generates demo script JSON files compatible with ScriptedDemoAgent.

    Takes a use case description and generates a complete conversation flow
    with realistic responses, agent calls, and rich data displays.

    Features:
    - v2.0.0 demo format with 60-second/6-step structure
    - Persona, agents_utilized, design_principles, business_value sections
    - One-pager agent catalog for sales/marketing sharing
    - Markdown tables with source attribution
    - AI-enhanced generation using GPT for creative responses
    - Automatic saving to Azure File Storage demos directory

    v2.0.0 Design Principles:
    - 60-second demos (6 steps, 10 seconds each)
    - 15-20 second wait times between steps
    - Max 150-250 words per response
    - Max 4-5 table rows, 4-6 bullets
    - Source attribution at end of each response
    - Clear call-to-action for flow continuation
    """

    def __init__(self):
        self.name = 'DemoScriptGenerator'
        self.metadata = {
            "name": self.name,
            "description": "Generates v2.0.0 demo script JSON files for ScriptedDemoAgent. Creates 60-second demos with 6 steps, persona profiles, agent catalogs, and one-pager summaries. Use this to rapidly create polished product demonstrations.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "description": "Action to perform: 'generate' creates new demo, 'list_templates' shows available templates, 'preview' shows what would be generated without saving",
                        "enum": ["generate", "list_templates", "preview"]
                    },
                    "use_case_name": {
                        "type": "string",
                        "description": "Short name for the use case (becomes filename). Example: 'dealer_self_service_portal'"
                    },
                    "use_case_description": {
                        "type": "string",
                        "description": "Detailed description of the MVP use case including: what it does, who uses it, what systems it integrates with, expected outcomes"
                    },
                    "customer_name": {
                        "type": "string",
                        "description": "Name of the customer/company for the demo. Example: 'Atlantic Capital Management'"
                    },
                    "industry": {
                        "type": "string",
                        "description": "Industry vertical for contextual responses. Examples: 'automotive_aftermarket', 'financial_services', 'healthcare', 'manufacturing', 'retail'"
                    },
                    "persona_name": {
                        "type": "string",
                        "description": "Name of the demo persona. Example: 'Margaret Thompson'"
                    },
                    "persona_title": {
                        "type": "string",
                        "description": "Title of the demo persona. Example: 'Chief Compliance Officer'"
                    },
                    "persona_context": {
                        "type": "string",
                        "description": "Business context for the persona. Example: 'Overseeing compliance for $8B AUM with 5 regulators'"
                    },
                    "target_audience": {
                        "type": "string",
                        "description": "Target audience for the demo. Example: 'compliance_officers', 'dealers_distributors', 'sales_managers'"
                    },
                    "agents_list": {
                        "type": "string",
                        "description": "Comma-separated list of agent names used in the demo. Example: 'OrderTracker,WarrantyLookup,DealerSupport'"
                    },
                    "data_sources": {
                        "type": "string",
                        "description": "Comma-separated list of data sources. Example: 'Salesforce,SAP ERP,Power BI'"
                    },
                    "problem_statement": {
                        "type": "string",
                        "description": "Business problem being solved. Example: 'Manual compliance surveillance of thousands of transactions'"
                    },
                    "roi_metrics": {
                        "type": "string",
                        "description": "Key ROI metrics. Example: '60% reduction in support tickets, 85% faster response time'"
                    },
                    "template_type": {
                        "type": "string",
                        "description": "Template pattern to use for the demo",
                        "enum": ["self_service_portal", "sales_assistant", "customer_service", "data_analytics", "compliance_monitoring", "custom"]
                    }
                },
                "required": ["action"]
            }
        }
        self.storage_manager = get_storage_manager()
        self.demo_directory = "demos"

        # Initialize OpenAI client if available
        self.openai_client = None
        if OPENAI_AVAILABLE:
            try:
                endpoint = os.environ.get("AZURE_OPENAI_ENDPOINT")
                deployment = os.environ.get("AZURE_OPENAI_DEPLOYMENT_NAME", "gpt-4o")

                if endpoint:
                    token_provider = get_bearer_token_provider(
                        DefaultAzureCredential(),
                        "https://cognitiveservices.azure.com/.default"
                    )
                    self.openai_client = AzureOpenAI(
                        azure_endpoint=endpoint,
                        azure_ad_token_provider=token_provider,
                        api_version=os.environ.get("AZURE_OPENAI_API_VERSION", "2025-01-01-preview")
                    )
                    self.deployment = deployment
                    logging.info("DemoScriptGenerator: OpenAI client initialized for AI-enhanced generation")
            except Exception as e:
                logging.warning(f"DemoScriptGenerator: Could not initialize OpenAI client: {e}")

        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        """Main entry point - routes to appropriate handler based on action."""
        action = kwargs.get('action', 'list_templates')

        try:
            if action == 'list_templates':
                return self.list_templates()
            elif action == 'generate':
                return self.generate_demo_script(**kwargs)
            elif action == 'preview':
                return self.preview_demo_script(**kwargs)
            else:
                return self._format_error(f"Unknown action: {action}")
        except Exception as e:
            logging.error(f"DemoScriptGenerator error: {str(e)}")
            import traceback
            logging.error(traceback.format_exc())
            return self._format_error(f"Error: {str(e)}")

    def list_templates(self):
        """List available demo script templates (v2.0.0 format)."""
        templates = {
            "self_service_portal": {
                "name": "Self-Service Portal Agent",
                "description": "AI-powered portal for customers/dealers with order tracking, warranty lookup, product registration, and analytics",
                "typical_queries": [
                    "What is the status of my order?",
                    "What is my warranty coverage?",
                    "How do I register a product?",
                    "Show me my account analytics"
                ],
                "integrations": ["Salesforce", "SAP ERP", "Analytics Platform"],
                "best_for": "B2B portals, dealer networks, customer support",
                "agents": ["OrderTracker", "WarrantyLookup", "ProductRegistration", "Analytics", "Support"]
            },
            "sales_assistant": {
                "name": "Sales Intelligence Assistant",
                "description": "AI assistant for sales teams with pipeline management, meeting prep, forecasting, and deal coaching",
                "typical_queries": [
                    "What should I focus on today?",
                    "Show me my pipeline",
                    "Prepare me for my Contoso meeting",
                    "What's my forecast?"
                ],
                "integrations": ["CRM", "Analytics", "Email"],
                "best_for": "Sales teams, account management, forecasting",
                "agents": ["Pipeline", "MeetingPrep", "Forecast", "Coaching", "SalesSummary"]
            },
            "customer_service": {
                "name": "Customer Service Agent",
                "description": "AI agent for handling customer inquiries, troubleshooting, case management, and escalations",
                "typical_queries": [
                    "I'm having an issue with my account",
                    "My software keeps crashing",
                    "Create a support case",
                    "I need to speak to a specialist"
                ],
                "integrations": ["Service Cloud", "Knowledge Base", "CRM"],
                "best_for": "Contact centers, support portals, case management",
                "agents": ["CaseLookup", "Troubleshooting", "CaseManagement", "Escalation", "ServiceSummary"]
            },
            "data_analytics": {
                "name": "Analytics & Reporting Agent",
                "description": "AI assistant for dashboards, natural language queries, AI insights, and executive reporting",
                "typical_queries": [
                    "Show me business performance",
                    "Why is East region underperforming?",
                    "What were our top products?",
                    "Give me an executive summary"
                ],
                "integrations": ["Power BI", "Data Warehouse", "CRM"],
                "best_for": "Executives, analysts, business intelligence",
                "agents": ["Dashboard", "Query", "Insights", "Report", "AnalyticsSummary"]
            },
            "compliance_monitoring": {
                "name": "Compliance Monitoring Agent",
                "description": "AI-powered regulatory compliance with surveillance, policy validation, exam readiness, and executive dashboards",
                "typical_queries": [
                    "Run daily compliance surveillance",
                    "Investigate the personal trading alert",
                    "What's our regulatory reporting status?",
                    "How prepared are we for the SEC exam?"
                ],
                "integrations": ["Trade Surveillance", "Regulatory Feeds", "Policy System"],
                "best_for": "Compliance officers, risk managers, financial services",
                "agents": ["Surveillance", "RegulatoryAlert", "PolicyCompliance", "Documentation", "ExamReadiness", "ComplianceSummary"]
            },
            "custom": {
                "name": "Custom Template",
                "description": "AI-generated demo based on your use case description with v2.0.0 format",
                "typical_queries": ["Based on your description"],
                "integrations": ["As specified in data_sources parameter"],
                "best_for": "Unique use cases not covered by other templates",
                "agents": ["Generated based on use case"]
            }
        }

        return json.dumps({
            "status": "success",
            "format_version": "2.0.0",
            "available_templates": templates,
            "usage": "Use action='generate' with template_type, use_case_name, customer_name, industry, and optional persona/business parameters",
            "v2_features": [
                "60-second demos (6 steps)",
                "Persona profiles",
                "agents_utilized with data sources",
                "design_principles section",
                "business_value with ROI",
                "one_pager agent catalog"
            ]
        }, indent=2)

    def preview_demo_script(self, **kwargs):
        """Preview what would be generated without saving."""
        demo_script = self._build_demo_script(**kwargs)
        return json.dumps({
            "status": "preview",
            "message": "This is a preview - use action='generate' to save",
            "demo_script": demo_script
        }, indent=2)

    def generate_demo_script(self, **kwargs):
        """Generate and save a demo script to Azure File Storage."""
        use_case_name = kwargs.get('use_case_name', '')

        if not use_case_name:
            return self._format_error("use_case_name is required for generate action")

        # Build the demo script
        demo_script = self._build_demo_script(**kwargs)

        # Generate filename
        filename = self._sanitize_filename(use_case_name) + ".json"

        # Save to Azure File Storage
        try:
            self.storage_manager.ensure_directory_exists(self.demo_directory)
            content = json.dumps(demo_script, indent=2)
            self.storage_manager.write_file(self.demo_directory, filename, content)

            return json.dumps({
                "status": "success",
                "message": f"Demo script generated and saved successfully",
                "filename": filename,
                "location": f"{self.demo_directory}/{filename}",
                "total_steps": len(demo_script.get('conversation_flow', [])),
                "trigger_phrases": demo_script.get('trigger_phrases', []),
                "usage": f"Use ScriptedDemo agent with demo_name='{use_case_name}' to run this demo"
            }, indent=2)
        except Exception as e:
            return self._format_error(f"Failed to save demo script: {str(e)}")

    def _build_demo_script(self, **kwargs):
        """Build the v2.0.0 demo script JSON structure."""
        use_case_name = kwargs.get('use_case_name', 'custom_demo')
        use_case_description = kwargs.get('use_case_description', '')
        customer_name = kwargs.get('customer_name', 'Acme Corp')
        industry = kwargs.get('industry', 'technology')
        template_type = kwargs.get('template_type', 'custom')

        # v2.0.0 standard: 6 steps, 60 seconds total
        num_steps = 6
        estimated_duration = 60

        # Persona details
        persona_name = kwargs.get('persona_name', 'Alex Johnson')
        persona_title = kwargs.get('persona_title', 'Operations Manager')
        persona_context = kwargs.get('persona_context', f'Managing daily operations at {customer_name}')
        target_audience = kwargs.get('target_audience', 'operations_managers')

        # Business context
        problem_statement = kwargs.get('problem_statement', f'Manual processes and data silos affecting {industry} operations')
        roi_metrics = kwargs.get('roi_metrics', '50% time savings, 30% efficiency improvement')
        data_sources = kwargs.get('data_sources', 'Salesforce,ERP,Analytics Platform')

        # Build v2.0.0 base structure
        use_case_display = use_case_name.replace('_', ' ')
        description_text = use_case_description or f"AI-powered assistant for {use_case_display}"
        demo_script = {
            "demo_name": self._format_demo_name(use_case_name),
            "description": f"1-minute demo: {description_text}",
            "version": "2.0.0",
            "trigger_phrases": self._generate_trigger_phrases(use_case_name, use_case_description),
            "metadata": {
                "category": template_type.replace('_', ' '),
                "industry": industry,
                "max_response_length": "250_words",
                "total_steps": num_steps,
                "estimated_duration_seconds": estimated_duration,
                "target_audience": target_audience
            },
            "persona": {
                "name": persona_name,
                "title": persona_title,
                "company": customer_name,
                "context": persona_context
            },
            "agents_utilized": [],
            "conversation_flow": [],
            "design_principles": {
                "max_response_length": "150-250 words",
                "max_lines": "25-30 lines",
                "max_table_rows": "4-5 rows",
                "max_bullets": "4-6 bullets",
                "sections": "2-3 maximum",
                "visual_elements": "1 status indicator OR 1 table per response",
                "source_attribution": "Compact format at end with Source and Agents",
                "evergreen_language": "Relative timeframes only (today, yesterday, X days)",
                "call_to_action": "Clear next question to continue flow"
            },
            "business_value": {
                "problem": problem_statement,
                "solution": f"AI-powered {template_type.replace('_', ' ')} with natural language interface",
                "roi": roi_metrics,
                "performance": "Real-time data access, automated insights, instant responses"
            },
            "one_pager": {
                "title": f"{self._format_demo_name(use_case_name)} - Agent Catalog",
                "agents": []
            }
        }

        # Generate conversation flow and agents using AI
        # All templates use AI generation - no hardcoded flows
        flow_data = self._generate_demo_flow_with_ai(
            template_type=template_type,
            customer_name=customer_name,
            industry=industry,
            use_case_description=use_case_description,
            data_sources=data_sources,
            kwargs=kwargs
        )

        demo_script["conversation_flow"] = flow_data.get("conversation_flow", [])
        demo_script["agents_utilized"] = flow_data.get("agents_utilized", [])
        demo_script["one_pager"]["agents"] = flow_data.get("one_pager_agents", [])

        return demo_script

    def _generate_self_service_flow(self, customer_name, industry, description, num_steps, include_agent_calls):
        """Generate conversation flow for self-service portal template."""
        steps = []

        # Step 1: Greeting
        steps.append({
            "step_number": 1,
            "description": "User greets the portal assistant",
            "user_message": f"Hello, I need help with my account.",
            "agent_response": self._build_response(
                f"Welcome to the {customer_name} Self-Service Portal! I'm your AI assistant and I can help you with:\n\n"
                f"- **Order Status** - Track your orders in real-time\n"
                f"- **Product Registration** - Register new products for warranty\n"
                f"- **Warranty Coverage** - Check what's covered and file claims\n"
                f"- **Account Analytics** - View your purchase history and insights\n"
                f"- **Support Requests** - Get help with any issues\n\n"
                f"What can I help you with today?",
                include_agent_calls,
                "PortalAssistant",
                "Initializing session"
            ),
            "wait_for_response": True,
            "wait_timeout_seconds": 30
        })

        # Step 2: Order Status Query
        if num_steps >= 2:
            steps.append({
                "step_number": 2,
                "description": "User asks about order status",
                "user_message": "What is the status of my order?",
                "agent_response": self._build_agent_call_response(
                    "OrderTracker",
                    "Looking up your recent orders",
                    {
                        "intro_text": "I found your recent orders. Here's the status:",
                        "format": "order_status",
                        "data": {
                            "orders": [
                                {
                                    "order_id": "ORD-2026-00847",
                                    "date": "2026-01-03",
                                    "status": "Shipped",
                                    "items": "5 items",
                                    "total": "$1,247.50",
                                    "tracking": "1Z999AA10123456784",
                                    "eta": "January 8, 2026"
                                },
                                {
                                    "order_id": "ORD-2026-00812",
                                    "date": "2025-12-28",
                                    "status": "Delivered",
                                    "items": "3 items",
                                    "total": "$523.00",
                                    "delivered_date": "January 2, 2026"
                                }
                            ],
                            "summary": {
                                "total_orders_ytd": 12,
                                "pending_orders": 1,
                                "total_spent_ytd": "$15,847.00"
                            }
                        }
                    }
                ) if include_agent_calls else (
                    "**Your Recent Orders:**\n\n"
                    "| Order # | Date | Status | Items | Total |\n"
                    "|---------|------|--------|-------|-------|\n"
                    "| ORD-2026-00847 | Jan 3 | Shipped | 5 items | $1,247.50 |\n"
                    "| ORD-2026-00812 | Dec 28 | Delivered | 3 items | $523.00 |\n\n"
                    "Your order **ORD-2026-00847** is currently in transit and expected to arrive by **January 8, 2026**.\n\n"
                    "Would you like tracking details or help with anything else?"
                ),
                "wait_for_response": True,
                "wait_timeout_seconds": 45
            })

        # Step 3: Warranty Query
        if num_steps >= 3:
            steps.append({
                "step_number": 3,
                "description": "User asks about warranty coverage",
                "user_message": "What is my warranty coverage?",
                "agent_response": self._build_agent_call_response(
                    "WarrantyChecker",
                    "Checking warranty status for registered products",
                    {
                        "intro_text": "Here's your warranty coverage summary:",
                        "format": "warranty_status",
                        "data": {
                            "products": [
                                {
                                    "product": "Industrial Compressor XR-500",
                                    "serial": "XR500-2024-78456",
                                    "purchase_date": "2024-06-15",
                                    "warranty_expires": "2027-06-15",
                                    "coverage": "Full Parts & Labor",
                                    "status": "Active",
                                    "days_remaining": 891
                                },
                                {
                                    "product": "Pneumatic Tool Set Pro",
                                    "serial": "PTS-2023-12890",
                                    "purchase_date": "2023-08-20",
                                    "warranty_expires": "2025-08-20",
                                    "coverage": "Parts Only",
                                    "status": "Active",
                                    "days_remaining": 226
                                }
                            ],
                            "coverage_summary": {
                                "total_registered": 8,
                                "active_warranties": 6,
                                "expiring_soon": 1,
                                "extended_warranty_eligible": 3
                            }
                        }
                    }
                ) if include_agent_calls else (
                    "**Your Warranty Coverage:**\n\n"
                    "**Active Warranties:**\n\n"
                    "| Product | Coverage | Expires | Status |\n"
                    "|---------|----------|---------|--------|\n"
                    "| Industrial Compressor XR-500 | Full Parts & Labor | Jun 2027 | Active |\n"
                    "| Pneumatic Tool Set Pro | Parts Only | Aug 2025 | Active |\n\n"
                    "**Note:** Your Pneumatic Tool Set Pro warranty expires in 226 days. "
                    "You're eligible for an extended warranty at 15% off.\n\n"
                    "Would you like to extend coverage or file a warranty claim?"
                ),
                "wait_for_response": True,
                "wait_timeout_seconds": 45
            })

        # Step 4: Product Registration
        if num_steps >= 4:
            steps.append({
                "step_number": 4,
                "description": "User wants to register a new product",
                "user_message": "How do I register a new product?",
                "agent_response": (
                    "**Product Registration is easy!** I can help you register right now.\n\n"
                    "**Option 1: Quick Register (Recommended)**\n"
                    "Just tell me:\n"
                    "- Product name or model number\n"
                    "- Serial number (found on the product label)\n"
                    "- Purchase date\n\n"
                    "**Option 2: Scan & Register**\n"
                    "Scan the QR code on your product with your phone camera.\n\n"
                    "**Option 3: Receipt Upload**\n"
                    "Upload a photo of your receipt and I'll extract the details.\n\n"
                    "Which method would you prefer? Or just share the product details and I'll register it for you."
                ),
                "wait_for_response": True,
                "wait_timeout_seconds": 45
            })

        # Step 5: Analytics
        if num_steps >= 5:
            steps.append({
                "step_number": 5,
                "description": "User asks for account analytics",
                "user_message": "Show me my account analytics",
                "agent_response": self._build_agent_call_response(
                    "AnalyticsDashboard",
                    "Generating account analytics",
                    {
                        "intro_text": "Here's your account analytics dashboard:",
                        "format": "analytics_dashboard",
                        "data": {
                            "spending_summary": {
                                "ytd_total": "$15,847.00",
                                "vs_last_year": "+12%",
                                "average_order": "$1,320.58",
                                "orders_this_year": 12
                            },
                            "top_categories": [
                                {"category": "Compressors & Air Tools", "amount": "$6,240.00", "percent": "39%"},
                                {"category": "Automotive Parts", "amount": "$4,890.00", "percent": "31%"},
                                {"category": "Shop Equipment", "amount": "$3,200.00", "percent": "20%"},
                                {"category": "Consumables", "amount": "$1,517.00", "percent": "10%"}
                            ],
                            "savings": {
                                "total_saved": "$2,340.00",
                                "loyalty_points": 15847,
                                "tier": "Gold Partner",
                                "next_tier_in": "$4,153.00"
                            },
                            "insights": [
                                "You've saved 15% compared to retail pricing this year",
                                "Consider bulk ordering consumables - you'd save an additional $180/quarter",
                                "Your most frequent order day is Tuesday"
                            ]
                        }
                    }
                ) if include_agent_calls else (
                    "**Your Account Analytics**\n\n"
                    "**Spending Summary (YTD):**\n"
                    "- Total: $15,847.00 (+12% vs last year)\n"
                    "- Orders: 12\n"
                    "- Avg Order: $1,320.58\n\n"
                    "**Top Categories:**\n"
                    "1. Compressors & Air Tools - $6,240 (39%)\n"
                    "2. Automotive Parts - $4,890 (31%)\n"
                    "3. Shop Equipment - $3,200 (20%)\n\n"
                    "**Savings & Rewards:**\n"
                    "- Total Saved: $2,340.00\n"
                    "- Loyalty Points: 15,847\n"
                    "- Status: Gold Partner\n\n"
                    "Would you like a detailed breakdown or recommendations?"
                ),
                "wait_for_response": True,
                "wait_timeout_seconds": 45
            })

        # Add remaining steps if needed
        if num_steps >= 6:
            steps.append({
                "step_number": 6,
                "description": "User asks a support question",
                "user_message": "I need help with a product issue",
                "agent_response": (
                    "I'm sorry to hear you're having an issue. I'm here to help!\n\n"
                    "**To assist you quickly, please tell me:**\n"
                    "1. Which product is having the issue?\n"
                    "2. What's happening? (not working, damaged, missing parts, etc.)\n"
                    "3. When did the issue start?\n\n"
                    "I can often resolve issues instantly, or I'll create a support ticket and connect you with a specialist.\n\n"
                    "What product needs help?"
                ),
                "wait_for_response": True,
                "wait_timeout_seconds": 45
            })

        # Closing step
        if num_steps >= 7:
            steps.append({
                "step_number": num_steps,
                "description": "User thanks the assistant",
                "user_message": "Thank you, that's all I needed!",
                "agent_response": (
                    f"You're welcome! I'm glad I could help today.\n\n"
                    f"**Quick Recap:**\n"
                    f"- Your order ORD-2026-00847 arrives January 8th\n"
                    f"- All warranties are active\n"
                    f"- You're at Gold Partner status with 15,847 points\n\n"
                    f"Remember, I'm available 24/7 right here in the portal. "
                    f"Just ask if you need anything else!\n\n"
                    f"Have a great day! "
                ),
                "wait_for_response": True,
                "wait_timeout_seconds": 30
            })

        return steps

    def _generate_sales_assistant_flow(self, customer_name, industry, description, num_steps, include_agent_calls):
        """Generate conversation flow for sales assistant template."""
        steps = [
            {
                "step_number": 1,
                "description": "Morning greeting",
                "user_message": "Good morning, what do I need to focus on today?",
                "agent_response": self._build_agent_call_response(
                    "SalesPriority",
                    "Analyzing your priorities",
                    {
                        "intro_text": "Good morning! Here's your priority dashboard:",
                        "format": "priority_dashboard",
                        "data": {
                            "critical_items": [
                                {"icon": "🔴", "title": "Contoso Deal Closing Today", "value": "$450K", "status": "Needs signature", "description": "Contract sent, awaiting CFO signature"},
                                {"icon": "🟡", "title": "Fabrikam Follow-up Overdue", "value": "$280K", "status": "2 days overdue", "description": "POC completed, waiting on budget approval"},
                                {"icon": "🟢", "title": "3 Meetings Today", "value": "", "status": "9am, 11am, 2pm", "description": "Contoso, Northwind, Adventure Works"}
                            ],
                            "overnight_changes": [
                                "Contoso CFO viewed proposal (2:34 AM)",
                                "New lead: Woodgrove Bank - $120K potential",
                                "Fabrikam competitor mentioned Oracle in LinkedIn post"
                            ],
                            "pipeline_summary": {
                                "total_pipeline": "$2.4M",
                                "closing_this_month": "$890K",
                                "at_risk": "$340K (2 deals)"
                            }
                        }
                    }
                ) if include_agent_calls else (
                    "Good morning! Here's what needs your attention:\n\n"
                    "**Critical Today:**\n"
                    "- Contoso $450K deal - Contract awaiting CFO signature\n"
                    "- Fabrikam follow-up is 2 days overdue\n\n"
                    "**3 Meetings:**\n"
                    "- 9:00 AM - Contoso (closing)\n"
                    "- 11:00 AM - Northwind (discovery)\n"
                    "- 2:00 PM - Adventure Works (demo)\n\n"
                    "Want me to prepare you for any of these?"
                ),
                "wait_for_response": True,
                "wait_timeout_seconds": 45
            },
            {
                "step_number": 2,
                "description": "Pipeline request",
                "user_message": "Show me my pipeline",
                "agent_response": self._build_agent_call_response(
                    "SalesPipeline",
                    "Loading pipeline data",
                    {
                        "intro_text": "Here's your current pipeline:",
                        "format": "pipeline_breakdown",
                        "data": {
                            "sectors": [
                                {"name": "Enterprise", "total_value": "$1.2M", "deal_count": 5, "win_rate": "68%", "trend": "↑ 12%"},
                                {"name": "Mid-Market", "total_value": "$890K", "deal_count": 8, "win_rate": "45%", "trend": "↓ 5%"},
                                {"name": "SMB", "total_value": "$310K", "deal_count": 12, "win_rate": "72%", "trend": "→ stable"}
                            ],
                            "pipeline_health_metrics": {
                                "coverage_ratio": "3.2x",
                                "avg_deal_age": "34 days",
                                "conversion_rate": "24%"
                            }
                        }
                    }
                ) if include_agent_calls else "**Your Pipeline:** $2.4M across 25 deals...",
                "wait_for_response": True,
                "wait_timeout_seconds": 45
            }
        ]

        # Add more steps up to num_steps
        additional_steps = [
            ("Which deals are at risk?", "at_risk_analysis"),
            ("Prepare me for my Contoso meeting", "meeting_prep"),
            ("What's my forecast looking like?", "forecast"),
            ("Draft an email to the Fabrikam CFO", "email_draft"),
            ("Show me competitive intel on Oracle", "competitive_intel"),
            ("Thanks, that's helpful!", "closing")
        ]

        for i, (message, step_type) in enumerate(additional_steps):
            if len(steps) >= num_steps:
                break
            steps.append({
                "step_number": len(steps) + 1,
                "description": f"User asks about {step_type}",
                "user_message": message,
                "agent_response": f"[Response for {step_type} would be generated here]",
                "wait_for_response": True,
                "wait_timeout_seconds": 45
            })

        return steps

    def _generate_customer_service_flow(self, customer_name, industry, description, num_steps, include_agent_calls):
        """Generate conversation flow for customer service template."""
        return [
            {
                "step_number": 1,
                "description": "Customer initiates support",
                "user_message": "I have a problem with my recent order",
                "agent_response": (
                    f"I'm sorry to hear you're having trouble. I'm here to help!\n\n"
                    f"I can see your account has one recent order: **ORD-2026-00847** placed on January 3rd.\n\n"
                    f"What's the issue you're experiencing?\n"
                    f"- Item damaged or defective\n"
                    f"- Wrong item received\n"
                    f"- Missing items\n"
                    f"- Shipping/delivery issue\n"
                    f"- Something else\n\n"
                    f"Just describe the problem and I'll help resolve it."
                ),
                "wait_for_response": True,
                "wait_timeout_seconds": 30
            }
        ][:num_steps]

    def _generate_analytics_flow(self, customer_name, industry, description, num_steps, include_agent_calls):
        """Generate conversation flow for analytics template."""
        return [
            {
                "step_number": 1,
                "description": "User asks for report",
                "user_message": "Show me sales performance for last quarter",
                "agent_response": (
                    "**Q4 2025 Sales Performance**\n\n"
                    "| Metric | Value | vs Q3 | vs Target |\n"
                    "|--------|-------|-------|----------|\n"
                    "| Revenue | $4.2M | +15% | 108% |\n"
                    "| Deals Closed | 47 | +8 | 112% |\n"
                    "| Avg Deal Size | $89K | +12% | 96% |\n"
                    "| Win Rate | 34% | +5% | 113% |\n\n"
                    "**Top Performers:**\n"
                    "1. Sarah Chen - $1.2M (142% of target)\n"
                    "2. Mike Johnson - $890K (118% of target)\n"
                    "3. Lisa Park - $720K (108% of target)"
                ),
                "wait_for_response": True,
                "wait_timeout_seconds": 45
            }
        ][:num_steps]

    def _generate_generic_flow(self, customer_name, industry, description, num_steps, include_agent_calls):
        """Generate a generic conversation flow."""
        steps = []
        for i in range(num_steps):
            steps.append({
                "step_number": i + 1,
                "description": f"Step {i + 1} of demo",
                "user_message": f"[User message {i + 1}]",
                "agent_response": f"[AI response for step {i + 1}. Customize based on: {description[:100]}...]",
                "wait_for_response": True,
                "wait_timeout_seconds": 45
            })
        return steps

    def _generate_ai_enhanced_flow(self, customer_name, industry, description, num_steps, include_agent_calls):
        """Use GPT to generate creative conversation flow based on use case description."""
        if not self.openai_client:
            return self._generate_generic_flow(customer_name, industry, description, num_steps, include_agent_calls)

        try:
            prompt = f"""Generate a demo conversation flow for a product demonstration.

USE CASE: {description}

CUSTOMER: {customer_name}
INDUSTRY: {industry}
NUMBER OF STEPS: {num_steps}

Generate a realistic conversation flow where a user interacts with an AI assistant. Each step should include:
1. A natural user message (question or request)
2. A helpful, detailed AI response with specific data/examples

Return JSON array with this structure:
[
  {{
    "step_number": 1,
    "description": "Brief description of this step",
    "user_message": "What the user says",
    "agent_response": "Detailed AI response with markdown formatting, tables, bullet points as appropriate"
  }}
]

Make responses specific to the {industry} industry and include realistic data, metrics, and examples.
Include concrete numbers, dates, and details to make the demo feel real."""

            response = self.openai_client.chat.completions.create(
                model=self.deployment,
                messages=[
                    {"role": "system", "content": "You are a demo script writer. Generate realistic conversation flows for product demonstrations. Always return valid JSON."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=4000
            )

            content = response.choices[0].message.content
            # Extract JSON from response
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]

            steps = json.loads(content)

            # Add standard fields
            for step in steps:
                step["wait_for_response"] = True
                step["wait_timeout_seconds"] = 45

            return steps

        except Exception as e:
            logging.error(f"AI generation failed: {e}")
            return self._generate_generic_flow(customer_name, industry, description, num_steps, include_agent_calls)

    # ==================== AI-Powered Demo Flow Generator ====================

    def _generate_demo_flow_with_ai(self, template_type, customer_name, industry, use_case_description, data_sources, kwargs):
        """
        Generate demo flow using AI for all template types.
        No hardcoded flows - everything is dynamically generated.
        """
        if not self.openai_client:
            logging.warning("OpenAI client not available - returning minimal fallback")
            return self._get_fallback_flow(customer_name, industry, data_sources)

        # Get template hints based on template_type
        template_hints = self._get_template_hints(template_type)

        sources_list = [s.strip() for s in data_sources.split(',')] if data_sources else ['System 1', 'System 2', 'System 3']
        agents_list = kwargs.get('agents_list', template_hints.get('default_agents', 'AssistantAgent,AnalyticsAgent,SupportAgent'))

        try:
            prompt = f"""Generate a v2.0.0 demo conversation flow for a 1-minute product demonstration.

TEMPLATE TYPE: {template_type}
USE CASE: {use_case_description or template_hints.get('description', f'AI-powered {template_type} solution')}
CUSTOMER: {customer_name}
INDUSTRY: {industry}
DATA SOURCES: {', '.join(sources_list)}
SUGGESTED AGENTS: {agents_list}

TEMPLATE CONTEXT:
{template_hints.get('context', 'General AI assistant demo')}

TYPICAL USER QUERIES FOR THIS TEMPLATE:
{chr(10).join('- ' + q for q in template_hints.get('typical_queries', ['Help me with my tasks']))}

REQUIREMENTS:
- Exactly 6 steps (60-second demo, 10 seconds per step)
- Each response: 150-250 words max
- Tables: max 4-5 rows per table
- Bullets: max 4-6 per response
- 2-3 sections maximum per response
- Each response ends with "Source: [data sources]\\nAgents: [agent name]"
- Each response ends with a clear call-to-action question
- Use relative timeframes (today, yesterday, X days ago) - NEVER use specific dates
- Use markdown tables for data display
- Include realistic, specific metrics and data for {industry}
- First response should be a greeting/overview
- Last response should be an executive summary

Return JSON with this exact structure:
{{
  "conversation_flow": [
    {{
      "step_number": 1,
      "user_message": "Natural user message that flows logically",
      "agent_response": "Response with tables, bullets, source attribution, and call-to-action",
      "wait_timeout_seconds": 15,
      "description": "Brief step description"
    }}
  ],
  "agents_utilized": [
    {{
      "agent_name": "AgentName",
      "description": "What the agent does",
      "inputs": ["input1", "input2"],
      "outputs": ["output1", "output2"],
      "data_sources": ["Source1", "Source2"],
      "used_in_steps": [1, 2]
    }}
  ],
  "one_pager_agents": [
    {{
      "agent_name": "Agent Name (display name)",
      "industry": "{industry}",
      "use_case_descriptions": "Use case 1; Use case 2; Use case 3",
      "key_outcomes": "Outcome 1; Outcome 2; Outcome 3",
      "key_value": "Value 1; Value 2; Value 3",
      "target_personas": "Persona 1 - context; Persona 2 - context",
      "what_it_does": "Function 1; Function 2; Function 3",
      "data_sources": "Source 1 - description; Source 2 - description"
    }}
  ]
}}

Make it specific to {industry} with realistic data, metrics, and examples. Generate 4-6 agents for the agents_utilized and one_pager_agents arrays."""

            response = self.openai_client.chat.completions.create(
                model=self.deployment,
                messages=[
                    {"role": "system", "content": "You are an expert demo script writer for enterprise AI solutions. Generate v2.0.0 format demos with rich markdown tables, source attribution, and clear call-to-actions. Always return valid JSON. Create engaging, realistic demos that showcase AI capabilities."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=8000
            )

            content = response.choices[0].message.content

            # Extract JSON from response
            if "```json" in content:
                content = content.split("```json")[1].split("```")[0]
            elif "```" in content:
                content = content.split("```")[1].split("```")[0]

            result = json.loads(content)

            logging.info(f"AI generated demo flow with {len(result.get('conversation_flow', []))} steps")
            return result

        except Exception as e:
            logging.error(f"AI demo flow generation failed: {e}")
            import traceback
            logging.error(traceback.format_exc())
            return self._get_fallback_flow(customer_name, industry, data_sources)

    def _get_template_hints(self, template_type):
        """Get hints and context for different template types to guide AI generation."""
        hints = {
            "self_service_portal": {
                "description": "AI-powered self-service portal for customers/dealers with instant answers",
                "context": "B2B portal where dealers or customers can check orders, warranties, register products, view analytics, and get support without calling.",
                "typical_queries": [
                    "Check on my recent orders and warranty coverage",
                    "Show me tracking details for my shipment",
                    "What is my warranty coverage?",
                    "How do I register a new product?",
                    "Show me my account analytics",
                    "I have an issue with a product"
                ],
                "default_agents": "OrderTrackerAgent,WarrantyLookupAgent,ProductRegistrationAgent,AnalyticsAgent,SupportAgent"
            },
            "sales_assistant": {
                "description": "AI sales intelligence assistant with pipeline, forecasting, and coaching",
                "context": "Sales rep assistant that provides pipeline visibility, meeting prep, forecasts, deal coaching, and daily priorities.",
                "typical_queries": [
                    "What should I focus on today?",
                    "Show me my pipeline breakdown",
                    "Prepare me for my customer meeting",
                    "What's my forecast for this quarter?",
                    "Give me coaching on closing this deal",
                    "Summarize my action items for today"
                ],
                "default_agents": "PipelineAgent,MeetingPrepAgent,ForecastAgent,CoachingAgent,SalesSummaryAgent"
            },
            "customer_service": {
                "description": "AI customer service agent with troubleshooting and case management",
                "context": "Support agent that identifies customers, diagnoses issues, provides solutions, creates cases, and handles escalations.",
                "typical_queries": [
                    "I'm having an issue with my account",
                    "My software keeps crashing",
                    "How do I fix this problem?",
                    "Create a support case for me",
                    "Can I speak to a specialist?",
                    "Thanks for your help"
                ],
                "default_agents": "CaseLookupAgent,TroubleshootingAgent,CaseManagementAgent,EscalationAgent,ServiceSummaryAgent"
            },
            "data_analytics": {
                "description": "AI analytics assistant with dashboards, queries, and insights",
                "context": "Analytics assistant that shows dashboards, answers data questions in natural language, detects anomalies, and creates reports.",
                "typical_queries": [
                    "Show me business performance last quarter",
                    "Why is this region underperforming?",
                    "What were our top products by growth?",
                    "Show me AI insights on trends",
                    "Create a weekly report with these metrics",
                    "Give me an executive summary for the board"
                ],
                "default_agents": "DashboardAgent,QueryAgent,InsightsAgent,ReportAgent,AnalyticsSummaryAgent"
            },
            "compliance_monitoring": {
                "description": "AI compliance monitoring with surveillance and regulatory tracking",
                "context": "Compliance assistant that monitors trading activity, tracks regulatory changes, validates policies, assesses exam readiness, and generates compliance dashboards.",
                "typical_queries": [
                    "Run daily compliance surveillance",
                    "Show me details on this alert",
                    "What documentation do we need?",
                    "What's our regulatory reporting status?",
                    "How prepared are we for the exam?",
                    "Give me the executive compliance summary"
                ],
                "default_agents": "SurveillanceAgent,RegulatoryAlertAgent,PolicyComplianceAgent,DocumentationAgent,ExamReadinessAgent,ComplianceSummaryAgent"
            },
            "custom": {
                "description": "Custom AI assistant based on provided description",
                "context": "Flexible AI assistant that adapts to the specific use case described.",
                "typical_queries": [
                    "Help me get started",
                    "Show me an overview",
                    "What needs my attention?",
                    "Help me with this task",
                    "Complete this action",
                    "Summarize what we did"
                ],
                "default_agents": "AssistantAgent,AnalyticsAgent,TaskAgent,SupportAgent,SummaryAgent"
            }
        }
        return hints.get(template_type, hints["custom"])

    def _get_fallback_flow(self, customer_name, industry, data_sources):
        """Minimal fallback when AI generation is unavailable."""
        sources_list = [s.strip() for s in data_sources.split(',')] if data_sources else ['System']

        return {
            "conversation_flow": [
                {
                    "step_number": 1,
                    "user_message": "Hello, I need help.",
                    "agent_response": f"Welcome to {customer_name}! I'm your AI assistant.\n\n**I can help with:**\n- Information retrieval\n- Task completion\n- Analytics and insights\n\nWhat would you like to do?\n\nSource: [{sources_list[0]}]\nAgents: AssistantAgent",
                    "wait_timeout_seconds": 15,
                    "description": "Initial greeting"
                },
                {
                    "step_number": 2,
                    "user_message": "Show me an overview.",
                    "agent_response": f"Here's your overview:\n\n| Metric | Value | Status |\n|--------|-------|--------|\n| Active | 24 | Normal |\n| Pending | 8 | Review |\n| Complete | 156 | Good |\n\nSource: [{sources_list[0]}]\nAgents: AssistantAgent\n\nWhat would you like to explore?",
                    "wait_timeout_seconds": 15,
                    "description": "Overview"
                },
                {
                    "step_number": 3,
                    "user_message": "What needs attention?",
                    "agent_response": "Priority items:\n\n| Priority | Item | Action |\n|----------|------|--------|\n| High | Review | Approval needed |\n| High | Update | Info required |\n| Medium | Follow-up | Schedule |\n\nSource: [Task System]\nAgents: AssistantAgent\n\nWant help with any item?",
                    "wait_timeout_seconds": 15,
                    "description": "Priorities"
                },
                {
                    "step_number": 4,
                    "user_message": "Help with the first item.",
                    "agent_response": "**Review Details:**\n\n| Field | Value |\n|-------|-------|\n| Type | Approval |\n| Status | Pending |\n| Requestor | Team |\n\nReady to approve?\n\nSource: [Approval System]\nAgents: AssistantAgent",
                    "wait_timeout_seconds": 15,
                    "description": "Task detail"
                },
                {
                    "step_number": 5,
                    "user_message": "Yes, approve it.",
                    "agent_response": "**Approved!**\n\n| Detail | Value |\n|--------|-------|\n| Status | Complete |\n| Time | Just now |\n\nAnything else?\n\nSource: [System]\nAgents: AssistantAgent",
                    "wait_timeout_seconds": 15,
                    "description": "Completion"
                },
                {
                    "step_number": 6,
                    "user_message": "That's all, thanks!",
                    "agent_response": "**Summary:**\n\n| Activity | Result |\n|----------|--------|\n| Reviewed | 1 |\n| Approved | 1 |\n\nHave a great day!\n\nSource: [All Systems]\nAgents: AssistantAgent",
                    "wait_timeout_seconds": 20,
                    "description": "Summary"
                }
            ],
            "agents_utilized": [
                {
                    "agent_name": "AssistantAgent",
                    "description": "General AI assistant",
                    "inputs": ["query", "context"],
                    "outputs": ["response", "actions"],
                    "data_sources": sources_list,
                    "used_in_steps": [1, 2, 3, 4, 5, 6]
                }
            ],
            "one_pager_agents": [
                {
                    "agent_name": "AI Assistant",
                    "industry": industry,
                    "use_case_descriptions": "Answer questions; Complete tasks; Provide insights",
                    "key_outcomes": "Faster responses; Better productivity; Improved experience",
                    "key_value": "24/7 availability; Instant answers; Consistent quality",
                    "target_personas": "All users - General assistance",
                    "what_it_does": "Query answering; Task execution; Information retrieval",
                    "data_sources": "; ".join([f"{s} - Business data" for s in sources_list])
                }
            ]
        }

    # ==================== End AI-Powered Demo Flow Generator ====================

    def _build_response(self, text, include_agent_calls, agent_name, description):
        """Build a response, optionally wrapping in agent_call format."""
        if include_agent_calls:
            return [
                {"type": "text", "content": text},
                {"type": "agent_call", "agent": agent_name, "description": description}
            ]
        return text

    def _build_agent_call_response(self, agent_name, description, display_result):
        """Build an agent_call response with display_result."""
        return [
            {
                "type": "agent_call",
                "agent": agent_name,
                "description": description,
                "display_result": display_result
            }
        ]

    def _generate_trigger_phrases(self, use_case_name, description):
        """Generate trigger phrases for the demo."""
        phrases = [
            f"Show me the {use_case_name.replace('_', ' ')} demo",
            f"Run {use_case_name.replace('_', ' ')} demonstration",
            f"Demo {use_case_name.replace('_', ' ')}"
        ]

        # Add description-based triggers
        if description:
            words = description.split()[:10]
            if len(words) >= 5:
                phrases.append(" ".join(words[:5]))

        return phrases

    def _format_demo_name(self, use_case_name):
        """Format use case name into display name."""
        return use_case_name.replace('_', ' ').title()

    def _sanitize_filename(self, name):
        """Sanitize name for use as filename."""
        import re
        # Replace spaces and special chars with underscores
        sanitized = re.sub(r'[^a-zA-Z0-9_]', '_', name.lower())
        # Remove consecutive underscores
        sanitized = re.sub(r'_+', '_', sanitized)
        return sanitized.strip('_')

    def _format_error(self, message):
        """Format error response."""
        return json.dumps({
            "status": "error",
            "error": message,
            "usage": "Use action='list_templates' to see available options"
        }, indent=2)
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
