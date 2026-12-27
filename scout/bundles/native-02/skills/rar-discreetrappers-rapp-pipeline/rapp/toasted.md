---
name: "rar-discreetrappers-rapp-pipeline"
description: "Unified RAPP Pipeline agent for building AI agents from discovery to deployment.\n\nRECOMMENDED: Use 'auto_process' with a project_id - just drop files into Azure storage and the agent handles everything automatically, generating professional PDF reports.\n\nAll actions:\n- AUTO: auto_process (scans inputs, processes, generates reports), generate_report\n- Discovery: prepare_discovery_call, process_transcript, generate_discovery_summary\n- MVP: generate_mvp_poke, prioritize_features, define_scope, estimate_timeline, generate_full_mvp_document\n- Code: generate_agent_code, generate_agent_metadata, generate_agent_tests, generate_deployment_config, review_code\n- Quality Gates: execute_quality_gate (gate: QG1-QG6)\n- Pipeline: get_step_guidance, get_pipeline_status, recommend_next_action, get_step_checklist, validate_step_completion"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/rapp_pipeline_agent", "rar_sha256": "a5dc861857f4108578603c1ce6a547ee766c55cd2eb8b0bd5f6cfd1378954089", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "Bill Whalen", "tags": ["pipeline", "rapp", "transcript-to-agent", "code-gen", "quality-gates"]}
---

RAPP Agent - Unified AI Agent Production Pipeline
Purpose: Single agent for ALL RAPP Pipeline operations from discovery to deployment

This unified agent consolidates all RAPP functionality:
- AUTO-PROCESS: Drop files into Azure storage, agent automatically processes and generates reports
- Discovery: Prepare calls, process transcripts, validate discovery (QG1)
- MVP: Generate proposals, prioritize features, define scope, estimate timeline
- Code: Generate agents, metadata, tests, deployment configs, review code (QG3)
- Quality Gates: Execute QG1-QG6 validations
- Pipeline: Track progress, get guidance, recommend next steps
- REPORTS: Generate professional Microsoft-style PDF reports for any step

AUTOMATED WORKFLOW:
1. Create project folder: rapp_projects/{project_id}/
2. Drop inputs into: rapp_projects/{project_id}/inputs/
   - discovery_transcript.txt - Call transcript
   - customer_feedback.txt - Customer responses
   - code_to_review.py - Code for QG3
   - deployment_metrics.json - Metrics for QG6
3. Call auto_process with project_id
4. Reports generated in: rapp_projects/{project_id}/outputs/

Use this agent for ANY RAPP Pipeline task - it handles all 14 steps.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "The RAPP operation to perform. Use 'transcript_to_agent' for fastest transcript-to-deployable-agent workflow. Use 'auto_process' for full pipeline with PDF reports.",
      "enum": [
        "transcript_to_agent",
        "auto_process",
        "generate_report",
        "prepare_discovery_call",
        "process_transcript",
        "generate_discovery_summary",
        "generate_mvp_poke",
        "prioritize_features",
        "define_scope",
        "estimate_timeline",
        "generate_full_mvp_document",
        "generate_agent_code",
        "generate_agent_metadata",
        "generate_agent_tests",
        "generate_deployment_config",
        "review_code",
        "execute_quality_gate",
        "get_step_guidance",
        "get_pipeline_status",
        "recommend_next_action",
        "get_step_checklist",
        "validate_step_completion"
      ],
      "type": "string"
    },
    "agent_description": {
      "description": "Description of agent capabilities",
      "type": "string"
    },
    "agent_name": {
      "description": "Name for generated agent (e.g., 'InventoryOptimizer')",
      "type": "string"
    },
    "agent_priority": {
      "description": "Which agent to prioritize from transcript (e.g., 'contract', 'chargeback', 'social_media')",
      "type": "string"
    },
    "constraints": {
      "description": "Timeline, budget, or technical constraints",
      "type": "object"
    },
    "customer_name": {
      "description": "Customer/company name",
      "type": "string"
    },
    "data_sources": {
      "description": "Data sources for agent integration",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "deploy_to_storage": {
      "description": "If true, automatically upload generated agent to Azure File Storage agents/ folder (for transcript_to_agent action)",
      "type": "boolean"
    },
    "discovery_data": {
      "description": "Structured discovery data from transcript processing",
      "type": "object"
    },
    "existing_code": {
      "description": "Existing code for review or test generation",
      "type": "string"
    },
    "features": {
      "description": "List of features/capabilities",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "gate": {
      "description": "Quality gate to execute (required for execute_quality_gate action)",
      "enum": [
        "QG1",
        "QG2",
        "QG3",
        "QG4",
        "QG5",
        "QG6"
      ],
      "type": "string"
    },
    "industry": {
      "description": "Customer industry (e.g., retail, healthcare, manufacturing)",
      "type": "string"
    },
    "input_data": {
      "description": "Input data for quality gate validation or other operations",
      "type": "object"
    },
    "problem_statement": {
      "description": "Validated problem statement",
      "type": "string"
    },
    "project_data": {
      "description": "Current project progress data",
      "type": "object"
    },
    "project_id": {
      "description": "Project ID for storing results",
      "type": "string"
    },
    "project_name": {
      "description": "Project name",
      "type": "string"
    },
    "report_type": {
      "description": "Type of report to generate (for generate_report action)",
      "enum": [
        "discovery",
        "qg1",
        "qg2",
        "qg3",
        "qg4",
        "qg5",
        "qg6",
        "mvp",
        "code",
        "deployment",
        "demo",
        "executive_summary",
        "full_pipeline"
      ],
      "type": "string"
    },
    "step": {
      "description": "Pipeline step number (1-14) for guidance/checklist/validation actions",
      "maximum": 14,
      "minimum": 1,
      "type": "integer"
    },
    "transcript": {
      "description": "Discovery call transcript to process",
      "type": "string"
    },
    "user_guid": {
      "description": "User GUID for project data access",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `rapp_pipeline_agent.py` and embedded as the fenced Python below (sha256 a5dc861857f41085…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `rapp_pipeline_agent.py` first:

```bash
python3 rapp_pipeline_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 rapp_pipeline_agent.py   # or on stdin
python3 rapp_pipeline_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/rapp_pipeline_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/rapp_pipeline_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/rapp_pipeline_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
RAPP Agent - Unified AI Agent Production Pipeline
Purpose: Single agent for ALL RAPP Pipeline operations from discovery to deployment

This unified agent consolidates all RAPP functionality:
- AUTO-PROCESS: Drop files into Azure storage, agent automatically processes and generates reports
- Discovery: Prepare calls, process transcripts, validate discovery (QG1)
- MVP: Generate proposals, prioritize features, define scope, estimate timeline
- Code: Generate agents, metadata, tests, deployment configs, review code (QG3)
- Quality Gates: Execute QG1-QG6 validations
- Pipeline: Track progress, get guidance, recommend next steps
- REPORTS: Generate professional Microsoft-style PDF reports for any step

AUTOMATED WORKFLOW:
1. Create project folder: rapp_projects/{project_id}/
2. Drop inputs into: rapp_projects/{project_id}/inputs/
   - discovery_transcript.txt - Call transcript
   - customer_feedback.txt - Customer responses
   - code_to_review.py - Code for QG3
   - deployment_metrics.json - Metrics for QG6
3. Call auto_process with project_id
4. Reports generated in: rapp_projects/{project_id}/outputs/

Use this agent for ANY RAPP Pipeline task - it handles all 14 steps.
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/rapp_pipeline_agent",
    "version": "1.0.2",
    "display_name": "RAPP",
    "description": "Runs the full RAPP pipeline \u2014 discovery, MVP, code gen, quality gates QG1-QG6, PDF reports \u2014 using Azure OpenAI and Azure File Storage.",
    "author": "Bill Whalen",
    "tags": ["pipeline", "rapp", "transcript-to-agent", "code-gen", "quality-gates"],
    "category": "pipeline",
    "quality_tier": "community",
    "requires_env": ["AZURE_OPENAI_API_VERSION", "AZURE_OPENAI_DEPLOYMENT_NAME", "AZURE_OPENAI_ENDPOINT"],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════


import json
import logging
import os
import re
from datetime import datetime
from typing import Dict, Any, List, Optional, Tuple
from agents.basic_agent import BasicAgent
from utils.storage_factory import get_storage_manager

try:
    from openai import AzureOpenAI
    from azure.identity import DefaultAzureCredential, get_bearer_token_provider
    AZURE_OPENAI_AVAILABLE = True
    AZURE_OPENAI_IMPORT_ERROR = None
except ImportError as e:
    AzureOpenAI = None
    DefaultAzureCredential = None
    get_bearer_token_provider = None
    AZURE_OPENAI_AVAILABLE = False
    AZURE_OPENAI_IMPORT_ERROR = str(e)

# Import report generator (optional - handles import errors gracefully)
try:
    from utils.rapp_report_generator import RAPPReportGenerator, generate_rapp_report
    REPORT_GENERATOR_AVAILABLE = True
except Exception:
    # Catches ImportError, NameError, and other module-level errors
    REPORT_GENERATOR_AVAILABLE = False

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def parse_llm_json_response(response_text: str, fallback_key: str = "raw_response") -> dict:
    """Parse JSON from LLM response, handling markdown code blocks."""
    try:
        text = response_text
        if '```json' in text:
            text = text.split('```json')[-1].split('```')[0]
        elif '```' in text:
            parts = text.split('```')
            if len(parts) >= 2:
                text = parts[1]
        json_start = text.find('{')
        json_end = text.rfind('}') + 1
        if json_start >= 0 and json_end > json_start:
            return json.loads(text[json_start:json_end])
        return {fallback_key: response_text}
    except json.JSONDecodeError:
        return {fallback_key: response_text}


class RAPPAgent(BasicAgent):
    """
    Unified RAPP Pipeline Agent - handles ALL pipeline operations.

    This is the ONLY agent needed for RAPP Pipeline work. Use this agent for:
    - Discovery call preparation and transcript processing
    - MVP document generation and scope definition
    - Agent code generation and review
    - Quality gate validations (QG1-QG6)
    - Pipeline orchestration and progress tracking

    DO NOT use individual RAPP agents - use this unified agent instead.
    """

    # Pipeline step definitions
    PIPELINE_STEPS = {
        1: {"name": "Discovery Call", "type": "manual"},
        2: {"name": "Transcript Analysis", "type": "audit", "gate": "QG1"},
        3: {"name": "Generate MVP Poke", "type": "manual"},
        4: {"name": "Customer Validation", "type": "audit", "gate": "QG2"},
        5: {"name": "Generate Agent Code", "type": "manual"},
        6: {"name": "Code Quality Review", "type": "audit", "gate": "QG3"},
        7: {"name": "Deploy Prototype", "type": "manual"},
        8: {"name": "Demo Review", "type": "audit", "gate": "QG4"},
        9: {"name": "Generate Video Demo", "type": "manual"},
        10: {"name": "Final Demo Review", "type": "audit", "gate": "QG5"},
        11: {"name": "Iteration Loop", "type": "manual"},
        12: {"name": "Production Deployment", "type": "manual"},
        13: {"name": "Post-Deployment Audit", "type": "audit", "gate": "QG6"},
        14: {"name": "Scale & Maintain", "type": "manual"}
    }

    # Quality gate configurations
    GATE_CONFIGS = {
        "QG1": {"name": "Transcript Validation", "step": 2, "decisions": ["PASS", "CLARIFY", "FAIL"]},
        "QG2": {"name": "Customer Validation", "step": 4, "decisions": ["PROCEED", "REVISE", "HOLD"]},
        "QG3": {"name": "Code Quality Review", "step": 6, "decisions": ["PASS", "FIX_REQUIRED", "FAIL"]},
        "QG4": {"name": "Demo Review", "step": 8, "decisions": ["PASS", "POLISH", "FAIL"]},
        "QG5": {"name": "Final Demo Review", "step": 10, "decisions": ["APPROVE", "MINOR_REVISIONS", "MAJOR_REVISIONS", "REJECT"]},
        "QG6": {"name": "Post-Deployment Audit", "step": 13, "decisions": ["GREEN", "YELLOW", "RED"]}
    }

    # Input file patterns for auto-detection
    INPUT_PATTERNS = {
        "discovery_transcript": ["transcript", "discovery", "call_notes", "meeting_notes"],
        "customer_feedback": ["feedback", "customer_response", "validation", "approval"],
        "code_to_review": [".py"],
        "requirements": ["requirements", "mvp_requirements", "features"],
        "demo_notes": ["demo", "presentation", "video_script"],
        "deployment_metrics": ["metrics", "telemetry", "usage", "health"],
    }

    # Report types for each step
    STEP_REPORTS = {
        1: "discovery",
        2: "qg1",
        3: "mvp",
        4: "qg2",
        5: "code",
        6: "qg3",
        7: "deployment",
        8: "qg4",
        9: "demo",
        10: "qg5",
        11: "iteration",
        12: "production",
        13: "qg6",
        14: "maintenance"
    }

    def __init__(self):
        self.name = 'RAPP'
        self.metadata = {
            "name": self.name,
            "description": """Unified RAPP Pipeline agent for building AI agents from discovery to deployment.

RECOMMENDED: Use 'auto_process' with a project_id - just drop files into Azure storage and the agent handles everything automatically, generating professional PDF reports.

All actions:
- AUTO: auto_process (scans inputs, processes, generates reports), generate_report
- Discovery: prepare_discovery_call, process_transcript, generate_discovery_summary
- MVP: generate_mvp_poke, prioritize_features, define_scope, estimate_timeline, generate_full_mvp_document
- Code: generate_agent_code, generate_agent_metadata, generate_agent_tests, generate_deployment_config, review_code
- Quality Gates: execute_quality_gate (gate: QG1-QG6)
- Pipeline: get_step_guidance, get_pipeline_status, recommend_next_action, get_step_checklist, validate_step_completion""",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "description": "The RAPP operation to perform. Use 'transcript_to_agent' for fastest transcript-to-deployable-agent workflow. Use 'auto_process' for full pipeline with PDF reports.",
                        "enum": [
                            "transcript_to_agent",
                            "auto_process",
                            "generate_report",
                            "prepare_discovery_call",
                            "process_transcript",
                            "generate_discovery_summary",
                            "generate_mvp_poke",
                            "prioritize_features",
                            "define_scope",
                            "estimate_timeline",
                            "generate_full_mvp_document",
                            "generate_agent_code",
                            "generate_agent_metadata",
                            "generate_agent_tests",
                            "generate_deployment_config",
                            "review_code",
                            "execute_quality_gate",
                            "get_step_guidance",
                            "get_pipeline_status",
                            "recommend_next_action",
                            "get_step_checklist",
                            "validate_step_completion"
                        ]
                    },
                    "report_type": {
                        "type": "string",
                        "description": "Type of report to generate (for generate_report action)",
                        "enum": ["discovery", "qg1", "qg2", "qg3", "qg4", "qg5", "qg6", "mvp", "code", "deployment", "demo", "executive_summary", "full_pipeline"]
                    },
                    "gate": {
                        "type": "string",
                        "description": "Quality gate to execute (required for execute_quality_gate action)",
                        "enum": ["QG1", "QG2", "QG3", "QG4", "QG5", "QG6"]
                    },
                    "step": {
                        "type": "integer",
                        "description": "Pipeline step number (1-14) for guidance/checklist/validation actions",
                        "minimum": 1,
                        "maximum": 14
                    },
                    "customer_name": {
                        "type": "string",
                        "description": "Customer/company name"
                    },
                    "project_name": {
                        "type": "string",
                        "description": "Project name"
                    },
                    "industry": {
                        "type": "string",
                        "description": "Customer industry (e.g., retail, healthcare, manufacturing)"
                    },
                    "transcript": {
                        "type": "string",
                        "description": "Discovery call transcript to process"
                    },
                    "problem_statement": {
                        "type": "string",
                        "description": "Validated problem statement"
                    },
                    "discovery_data": {
                        "type": "object",
                        "description": "Structured discovery data from transcript processing"
                    },
                    "input_data": {
                        "type": "object",
                        "description": "Input data for quality gate validation or other operations"
                    },
                    "agent_name": {
                        "type": "string",
                        "description": "Name for generated agent (e.g., 'InventoryOptimizer')"
                    },
                    "agent_description": {
                        "type": "string",
                        "description": "Description of agent capabilities"
                    },
                    "features": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "List of features/capabilities"
                    },
                    "data_sources": {
                        "type": "array",
                        "items": {"type": "object"},
                        "description": "Data sources for agent integration"
                    },
                    "existing_code": {
                        "type": "string",
                        "description": "Existing code for review or test generation"
                    },
                    "constraints": {
                        "type": "object",
                        "description": "Timeline, budget, or technical constraints"
                    },
                    "project_data": {
                        "type": "object",
                        "description": "Current project progress data"
                    },
                    "project_id": {
                        "type": "string",
                        "description": "Project ID for storing results"
                    },
                    "user_guid": {
                        "type": "string",
                        "description": "User GUID for project data access"
                    },
                    "deploy_to_storage": {
                        "type": "boolean",
                        "description": "If true, automatically upload generated agent to Azure File Storage agents/ folder (for transcript_to_agent action)"
                    },
                    "agent_priority": {
                        "type": "string",
                        "description": "Which agent to prioritize from transcript (e.g., 'contract', 'chargeback', 'social_media')"
                    }
                },
                "required": ["action"]
            }
        }
        self.storage_manager = get_storage_manager()
        super().__init__(name=self.name, metadata=self.metadata)

    def _get_openai_client(self):
        """Initialize Azure OpenAI client with Entra ID authentication."""
        if not AZURE_OPENAI_AVAILABLE:
            raise RuntimeError(
                "Azure OpenAI support is unavailable. Install openai and "
                f"azure-identity ({AZURE_OPENAI_IMPORT_ERROR})."
            )
        token_provider = get_bearer_token_provider(
            DefaultAzureCredential(),
            "https://cognitiveservices.azure.com/.default"
        )
        return AzureOpenAI(
            azure_endpoint=os.environ.get('AZURE_OPENAI_ENDPOINT'),
            azure_ad_token_provider=token_provider,
            api_version=os.environ.get('AZURE_OPENAI_API_VERSION', '2025-01-01-preview')
        )

    def perform(self, **kwargs):
        """Execute RAPP Pipeline operations."""
        action = kwargs.get('action')
        if not action:
            return json.dumps({"status": "error", "error": "Action is required"})

        try:
            # FAST-PATH: Transcript to agent in one step
            if action == 'transcript_to_agent':
                return self._transcript_to_agent(kwargs)

            # AUTO-PROCESS actions (recommended entry points)
            elif action == 'auto_process':
                return self._auto_process(kwargs)
            elif action == 'generate_report':
                return self._generate_report(kwargs)

            # Discovery actions
            elif action == 'prepare_discovery_call':
                return self._prepare_discovery_call(kwargs)
            elif action == 'process_transcript':
                return self._process_transcript(kwargs)
            elif action == 'generate_discovery_summary':
                return self._generate_discovery_summary(kwargs)

            # MVP actions
            elif action == 'generate_mvp_poke':
                return self._generate_mvp_poke(kwargs)
            elif action == 'prioritize_features':
                return self._prioritize_features(kwargs)
            elif action == 'define_scope':
                return self._define_scope(kwargs)
            elif action == 'estimate_timeline':
                return self._estimate_timeline(kwargs)
            elif action == 'generate_full_mvp_document':
                return self._generate_full_mvp_document(kwargs)

            # Code actions
            elif action == 'generate_agent_code':
                return self._generate_agent_code(kwargs)
            elif action == 'generate_agent_metadata':
                return self._generate_agent_metadata(kwargs)
            elif action == 'generate_agent_tests':
                return self._generate_agent_tests(kwargs)
            elif action == 'generate_deployment_config':
                return self._generate_deployment_config(kwargs)
            elif action == 'review_code':
                return self._review_code(kwargs)

            # Quality gate actions
            elif action == 'execute_quality_gate':
                return self._execute_quality_gate(kwargs)

            # Pipeline orchestration actions
            elif action == 'get_step_guidance':
                return self._get_step_guidance(kwargs)
            elif action == 'get_pipeline_status':
                return self._get_pipeline_status(kwargs)
            elif action == 'recommend_next_action':
                return self._recommend_next_action(kwargs)
            elif action == 'get_step_checklist':
                return self._get_step_checklist(kwargs)
            elif action == 'validate_step_completion':
                return self._validate_step_completion(kwargs)

            else:
                return json.dumps({"status": "error", "error": f"Unknown action: {action}"})

        except Exception as e:
            logger.error(f"Error in RAPP agent: {str(e)}", exc_info=True)
            return json.dumps({"status": "error", "error": str(e), "agent": self.name})

    # =========================================================================
    # DISCOVERY METHODS
    # =========================================================================

    def _prepare_discovery_call(self, kwargs):
        """Generate discovery call preparation guide and questions."""
        customer_name = kwargs.get('customer_name', 'Customer')
        industry = kwargs.get('industry', 'technology')
        existing_context = kwargs.get('discovery_data', {})

        client = self._get_openai_client()
        prompt = f"""You are a discovery call facilitator for an AI agent development project.

CUSTOMER CONTEXT:
- Company: {customer_name}
- Industry: {industry}
{f"- Existing Notes: {json.dumps(existing_context)}" if existing_context else ""}

Generate a comprehensive discovery call preparation guide including:

1. RESEARCH CHECKLIST (before the call)
- Industry-specific pain points to investigate
- Common AI use cases in this industry
- Competitor analysis points

2. DISCOVERY QUESTIONS (prioritized)
- Opening rapport-building questions
- Problem identification questions
- Data source exploration questions
- Stakeholder mapping questions
- Success criteria questions
- Timeline and budget questions

3. RED FLAGS TO WATCH FOR
- Signs the project may not be a good fit
- Scope creep indicators
- Unrealistic expectations

4. IDEAL OUTCOMES
- What a successful discovery call produces
- Key artifacts to capture

Format as a structured guide that can be used during the call."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        return json.dumps({
            "status": "success",
            "action": "prepare_discovery_call",
            "customer_name": customer_name,
            "industry": industry,
            "discovery_guide": response.choices[0].message.content,
            "generated_at": datetime.now().isoformat()
        })

    def _process_transcript(self, kwargs):
        """Process discovery call transcript and extract structured data."""
        customer_name = kwargs.get('customer_name', 'Customer')
        transcript = kwargs.get('transcript', '')
        project_id = kwargs.get('project_id')
        user_guid = kwargs.get('user_guid', 'default')

        if not transcript:
            return json.dumps({"status": "error", "error": "Transcript is required"})

        client = self._get_openai_client()
        prompt = f"""Analyze this discovery call transcript and extract structured data.

CUSTOMER: {customer_name}

TRANSCRIPT:
{transcript}

Extract the following in JSON format:

{{
  "callMetadata": {{
    "estimatedDuration": "estimated based on content",
    "participants": [{{"name": "", "role": "", "company": ""}}]
  }},
  "businessContext": {{
    "industry": "",
    "companySize": "small/medium/large/enterprise",
    "currentSystems": [],
    "technicalMaturity": "low/medium/high"
  }},
  "problemStatements": [
    {{
      "problem": "clear problem description",
      "verbatimQuote": "exact quote from customer if available",
      "category": "EFFICIENCY|ACCURACY|COST|COMPLIANCE|GROWTH",
      "severity": "LOW|MEDIUM|HIGH|CRITICAL",
      "currentProcess": "how they handle this today",
      "businessImpact": "quantified if possible"
    }}
  ],
  "dataSources": [
    {{
      "systemName": "",
      "dataType": "API|Database|File|Manual|SaaS",
      "accessLevel": "Full|Partial|Unknown|Blocked",
      "dataVolume": "estimated volume",
      "integrationComplexity": "LOW|MEDIUM|HIGH"
    }}
  ],
  "stakeholders": [
    {{
      "name": "",
      "role": "",
      "influenceLevel": "DECISION_MAKER|INFLUENCER|USER|TECHNICAL|BLOCKER",
      "concerns": [],
      "enthusiasm": "LOW|MEDIUM|HIGH"
    }}
  ],
  "successCriteria": [
    {{"metric": "", "currentValue": "", "targetValue": "", "measurementMethod": ""}}
  ],
  "timeline": {{
    "urgency": "LOW|MEDIUM|HIGH|CRITICAL",
    "targetLaunchDate": "",
    "budgetCycle": "",
    "keyMilestones": []
  }},
  "suggestedAgents": ["list of AI agent types that could address the problems"],
  "riskFactors": [{{"risk": "", "likelihood": "LOW|MEDIUM|HIGH", "mitigation": ""}}],
  "nextSteps": []
}}

Also provide:
1. A 3-paragraph executive summary
2. Recommended MVP scope
3. Confidence score (1-10) for data completeness"""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        result = response.choices[0].message.content
        extracted_data = parse_llm_json_response(result, "raw_analysis")

        # Store discovery data if project_id provided
        stored = False
        if project_id:
            stored = self._store_discovery_data(project_id, extracted_data, user_guid)

        return json.dumps({
            "status": "success",
            "action": "process_transcript",
            "customer_name": customer_name,
            "extracted_data": extracted_data,
            "full_analysis": result,
            "stored_for_qg1": stored,
            "project_id": project_id,
            "processed_at": datetime.now().isoformat()
        })

    def _store_discovery_data(self, project_id: str, discovery_data: dict, user_guid: str = "default"):
        """Store discovery data to project storage."""
        try:
            directory = f"project_tracker/{user_guid}"
            self.storage_manager.write_file(
                directory,
                f"discovery_{project_id}.json",
                json.dumps(discovery_data, indent=2)
            )
            return True
        except Exception as e:
            logger.warning(f"Could not store discovery data: {e}")
            return False

    def _generate_discovery_summary(self, kwargs):
        """Generate executive summary from discovery data."""
        customer_name = kwargs.get('customer_name', 'Customer')
        discovery_data = kwargs.get('discovery_data', {})

        client = self._get_openai_client()
        prompt = f"""Generate a concise executive summary for this AI agent project.

CUSTOMER: {customer_name}
DISCOVERY DATA:
{json.dumps(discovery_data, indent=2)}

Create:
1. ONE-PARAGRAPH EXECUTIVE SUMMARY (max 100 words)
2. THREE KEY TAKEAWAYS (bullet points)
3. RECOMMENDED NEXT STEP
4. RISK ASSESSMENT (one sentence)

Format for easy reading by executives."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        return json.dumps({
            "status": "success",
            "action": "generate_discovery_summary",
            "customer_name": customer_name,
            "executive_summary": response.choices[0].message.content,
            "generated_at": datetime.now().isoformat()
        })

    # =========================================================================
    # MVP GENERATION METHODS
    # =========================================================================

    def _generate_mvp_poke(self, kwargs):
        """Generate a lightweight MVP Poke proposal."""
        customer_name = kwargs.get('customer_name', 'Customer')
        project_name = kwargs.get('project_name', 'AI Agent')
        discovery_data = kwargs.get('discovery_data', {})
        problem_statement = kwargs.get('problem_statement', '')
        project_id = kwargs.get('project_id')
        user_guid = kwargs.get('user_guid', 'default')

        client = self._get_openai_client()
        prompt = f"""Generate a lightweight MVP "Poke" document for an AI agent project.

CUSTOMER: {customer_name}
PROJECT: {project_name}
PROBLEM: {problem_statement}

DISCOVERY DATA:
{json.dumps(discovery_data, indent=2)}

Create a concise MVP Poke with:
1. EXECUTIVE SUMMARY (2-3 sentences)
2. PROBLEM STATEMENT with Current State, Impact, Root Cause
3. PROPOSED SOLUTION with Agent Name and Core Capability
4. MVP FEATURES table (P0, P1, P2 priorities)
5. OUT OF SCOPE items (Phase 2)
6. DATA REQUIREMENTS table
7. SUCCESS METRICS table
8. TECHNICAL APPROACH (brief)
9. RISKS AND MITIGATIONS table
10. TIMELINE ESTIMATE
11. APPROVAL SECTION

Format as clean Markdown suitable for customer presentation.

Return JSON:
{{
  "status": "success",
  "document": "full markdown document",
  "features": {{"p0": [], "p1": [], "p2": []}},
  "outOfScope": [],
  "successMetrics": [{{"metric": "", "current": "", "target": ""}}],
  "estimatedDays": 0
}}"""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        result = response.choices[0].message.content
        parsed = parse_llm_json_response(result, "document")
        parsed["customer_name"] = customer_name
        parsed["project_name"] = project_name
        parsed["generated_at"] = datetime.now().isoformat()
        parsed["status"] = "success"
        parsed["action"] = "generate_mvp_poke"

        if project_id:
            self._update_project_with_mvp(project_id, parsed, user_guid)
            parsed["project_updated"] = True

        return json.dumps(parsed)

    def _update_project_with_mvp(self, project_id: str, mvp_data: dict, user_guid: str = "default"):
        """Update project with MVP document."""
        try:
            directory = f"project_tracker/{user_guid}"
            project_file = f"project_{project_id}.json"
            project_content = self.storage_manager.read_file(directory, project_file)
            if project_content:
                project = json.loads(project_content)
                project["mvp_document"] = mvp_data
                project["updated_at"] = datetime.now().isoformat()
                self.storage_manager.write_file(directory, project_file, json.dumps(project, indent=2))
                return True
            return False
        except Exception as e:
            logger.warning(f"Could not update project with MVP: {e}")
            return False

    def _prioritize_features(self, kwargs):
        """Prioritize features using P0/P1/P2 method."""
        discovery_data = kwargs.get('discovery_data', {})
        features = kwargs.get('features', [])
        constraints = kwargs.get('constraints', {})

        client = self._get_openai_client()
        prompt = f"""Prioritize AI agent features for MVP development.

DISCOVERY DATA:
{json.dumps(discovery_data, indent=2)}

SUGGESTED FEATURES: {json.dumps(features) if features else 'Derive from discovery'}

CONSTRAINTS:
{json.dumps(constraints, indent=2) if constraints else 'None specified'}

Prioritize using P0/P1/P2 framework:
- P0: MUST have for MVP (blocks launch if missing)
- P1: SHOULD have (significant value, low risk)
- P2: COULD have (nice-to-have, defer if needed)
- DEFERRED: Phase 2 or later

Return JSON:
{{
  "features": [
    {{"name": "", "description": "", "priority": "P0|P1|P2|DEFERRED", "effort": "S|M|L", "businessValue": 0, "technicalRisk": "LOW|MEDIUM|HIGH", "rationale": ""}}
  ],
  "mvpCoreFeatures": [],
  "deferredFeatures": [],
  "totalEffort": "S|M|L|XL"
}}"""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        parsed = parse_llm_json_response(response.choices[0].message.content, "raw_analysis")
        parsed["status"] = "success"
        parsed["action"] = "prioritize_features"
        parsed["analyzed_at"] = datetime.now().isoformat()
        return json.dumps(parsed)

    def _define_scope(self, kwargs):
        """Define clear scope boundaries for MVP."""
        customer_name = kwargs.get('customer_name', 'Customer')
        discovery_data = kwargs.get('discovery_data', {})
        problem_statement = kwargs.get('problem_statement', '')

        client = self._get_openai_client()
        prompt = f"""Define clear scope boundaries for this AI agent MVP.

CUSTOMER: {customer_name}
PROBLEM: {problem_statement}
DISCOVERY DATA:
{json.dumps(discovery_data, indent=2)}

Create explicit scope definition with:
1. IN SCOPE (What we WILL build)
2. OUT OF SCOPE (What we WON'T build in MVP)
3. ASSUMPTIONS
4. DEPENDENCIES
5. CONSTRAINTS
6. SCOPE CREEP INDICATORS

Return JSON:
{{
  "scope": {{
    "inScope": [{{"item": "", "description": "", "priority": "P0|P1|P2"}}],
    "outOfScope": [{{"item": "", "reason": "", "phase": "2|3|future"}}],
    "assumptions": [{{"category": "TECHNICAL|BUSINESS|DATA", "assumption": ""}}],
    "dependencies": [{{"type": "SYSTEM|STAKEHOLDER|DATA", "dependency": "", "risk": "LOW|MEDIUM|HIGH"}}],
    "constraints": [],
    "scopeCreepIndicators": []
  }},
  "scopeStatement": "One paragraph scope statement"
}}"""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        parsed = parse_llm_json_response(response.choices[0].message.content, "raw_scope")
        parsed["status"] = "success"
        parsed["action"] = "define_scope"
        parsed["customer_name"] = customer_name
        parsed["defined_at"] = datetime.now().isoformat()
        return json.dumps(parsed)

    def _estimate_timeline(self, kwargs):
        """Estimate MVP development timeline."""
        discovery_data = kwargs.get('discovery_data', {})
        constraints = kwargs.get('constraints', {})

        client = self._get_openai_client()
        prompt = f"""Estimate MVP development timeline for this AI agent project.

DISCOVERY DATA:
{json.dumps(discovery_data, indent=2)}

CONSTRAINTS:
{json.dumps(constraints, indent=2) if constraints else 'None specified'}

Provide realistic timeline with phases, milestones, and risk buffers.

Return JSON:
{{
  "timeline": {{
    "phases": [{{"name": "", "estimatedDays": 0, "dependencies": [], "deliverables": []}}],
    "totalDays": 0,
    "milestones": [{{"name": "", "targetDay": 0, "description": ""}}],
    "criticalPath": [],
    "riskBuffer": {{"days": 0, "reason": ""}}
  }},
  "confidenceLevel": "LOW|MEDIUM|HIGH"
}}"""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        parsed = parse_llm_json_response(response.choices[0].message.content, "raw_estimate")
        parsed["status"] = "success"
        parsed["action"] = "estimate_timeline"
        parsed["estimated_at"] = datetime.now().isoformat()
        return json.dumps(parsed)

    def _generate_full_mvp_document(self, kwargs):
        """Generate a complete MVP Poke document ready for customer presentation."""
        customer_name = kwargs.get('customer_name', 'Customer')
        project_name = kwargs.get('project_name', 'AI Agent MVP')
        discovery_data = kwargs.get('discovery_data', {})
        problem_statement = kwargs.get('problem_statement', '')

        client = self._get_openai_client()
        prompt = f"""Generate a complete, professional MVP Poke document.

CUSTOMER: {customer_name}
PROJECT: {project_name}
PROBLEM: {problem_statement}

DISCOVERY DATA:
{json.dumps(discovery_data, indent=2)}

Create a comprehensive document in clean Markdown with:
- Executive Summary
- Problem Statement (Current State, Impact, Root Cause)
- Proposed Solution (Agent Name, Core Capability, How It Works)
- MVP Features (P0/P1/P2 priority table)
- Out of Scope (Phase 2+)
- Data Requirements table
- Integration Points
- Success Metrics table
- Technical Approach
- Assumptions & Dependencies
- Risks & Mitigations table
- Timeline
- Investment & ROI
- Approval section with signature lines

End with scope lock notice."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        return json.dumps({
            "status": "success",
            "action": "generate_full_mvp_document",
            "customer_name": customer_name,
            "project_name": project_name,
            "document": response.choices[0].message.content,
            "format": "markdown",
            "ready_for_customer": True,
            "generated_at": datetime.now().isoformat()
        })

    # =========================================================================
    # CODE GENERATION METHODS
    # =========================================================================

    def _generate_agent_code(self, kwargs):
        """Generate complete Python agent code."""
        agent_name = kwargs.get('agent_name', 'CustomAgent')
        agent_description = kwargs.get('agent_description', 'A custom AI agent')
        features = kwargs.get('features', [])
        data_sources = kwargs.get('data_sources', [])
        customer_name = kwargs.get('customer_name', 'Customer')
        project_id = kwargs.get('project_id')
        user_guid = kwargs.get('user_guid', 'default')

        # Create class name
        class_name = ''.join(word.capitalize() for word in agent_name.replace('-', '_').replace(' ', '_').split('_'))
        if not class_name.endswith('Agent'):
            class_name += 'Agent'
        snake_name = agent_name.lower().replace('-', '_').replace(' ', '_')
        if not snake_name.endswith('_agent'):
            snake_name += '_agent'

        client = self._get_openai_client()
        prompt = f"""Generate a complete, production-ready Python agent following the BasicAgent pattern.

AGENT SPECIFICATIONS:
- Agent Name: {agent_name}
- Class Name: {class_name}
- Description: {agent_description}
- Features: {json.dumps(features)}
- Data Sources: {json.dumps(data_sources)}
- Customer: {customer_name}

REQUIREMENTS:
1. Follow the BasicAgent pattern exactly
2. Include complete JSON Schema metadata for all parameters
3. The perform() method must return JSON string (never dict or exception)
4. Wrap all external calls in try/except
5. Use logging, not print statements
6. No hardcoded credentials - use os.environ
7. Include usage example in __main__
8. Include comprehensive docstrings
9. Handle all edge cases gracefully

Generate the complete Python code."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        code = response.choices[0].message.content
        if '```python' in code:
            code_start = code.find('```python') + 9
            code_end = code.rfind('```')
            if code_end > code_start:
                code = code[code_start:code_end].strip()

        result = {
            "status": "success",
            "action": "generate_agent_code",
            "agent_name": agent_name,
            "class_name": class_name,
            "file_name": f"{snake_name}.py",
            "code": code,
            "features_implemented": features,
            "generated_at": datetime.now().isoformat()
        }

        if project_id:
            self._update_project_with_code(project_id, result, user_guid)
            result["project_updated"] = True

        return json.dumps(result)

    def _update_project_with_code(self, project_id: str, code_data: dict, user_guid: str = "default"):
        """Update project with generated code."""
        try:
            directory = f"project_tracker/{user_guid}"
            project_file = f"project_{project_id}.json"
            project_content = self.storage_manager.read_file(directory, project_file)
            if project_content:
                project = json.loads(project_content)
                project["generated_code"] = code_data
                project["updated_at"] = datetime.now().isoformat()
                self.storage_manager.write_file(directory, project_file, json.dumps(project, indent=2))
                return True
            return False
        except Exception as e:
            logger.warning(f"Could not update project with code: {e}")
            return False

    def _generate_agent_metadata(self, kwargs):
        """Generate metadata schema for an agent."""
        agent_name = kwargs.get('agent_name', 'CustomAgent')
        agent_description = kwargs.get('agent_description', 'A custom AI agent')
        features = kwargs.get('features', [])

        client = self._get_openai_client()
        prompt = f"""Generate a complete JSON Schema metadata definition for an AI agent.

AGENT: {agent_name}
DESCRIPTION: {agent_description}
FEATURES: {json.dumps(features)}

Create a complete metadata object with name, description, and parameters schema.

Return valid JSON:
{{
  "name": "{agent_name}",
  "description": "...",
  "parameters": {{"type": "object", "properties": {{}}, "required": []}}
}}"""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        parsed = parse_llm_json_response(response.choices[0].message.content, "raw_metadata")
        return json.dumps({
            "status": "success",
            "action": "generate_agent_metadata",
            "agent_name": agent_name,
            "metadata": parsed,
            "generated_at": datetime.now().isoformat()
        })

    def _generate_agent_tests(self, kwargs):
        """Generate unit test stubs for an agent."""
        agent_name = kwargs.get('agent_name', 'CustomAgent')
        existing_code = kwargs.get('existing_code', '')
        features = kwargs.get('features', [])

        class_name = ''.join(word.capitalize() for word in agent_name.replace('-', '_').replace(' ', '_').split('_'))
        if not class_name.endswith('Agent'):
            class_name += 'Agent'
        snake_name = agent_name.lower().replace('-', '_').replace(' ', '_')
        if not snake_name.endswith('_agent'):
            snake_name += '_agent'

        client = self._get_openai_client()
        prompt = f"""Generate comprehensive pytest unit tests for this agent.

AGENT: {agent_name}
CLASS: {class_name}
FEATURES: {json.dumps(features)}
{f'CODE:{chr(10)}{existing_code}' if existing_code else ''}

Generate pytest-style tests covering initialization, metadata validation, perform() with valid/invalid inputs, error handling, and edge cases. Use mocking appropriately."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        test_code = response.choices[0].message.content
        if '```python' in test_code:
            code_start = test_code.find('```python') + 9
            code_end = test_code.rfind('```')
            if code_end > code_start:
                test_code = test_code[code_start:code_end].strip()

        return json.dumps({
            "status": "success",
            "action": "generate_agent_tests",
            "agent_name": agent_name,
            "test_file_name": f"test_{snake_name}.py",
            "test_code": test_code,
            "generated_at": datetime.now().isoformat()
        })

    def _generate_deployment_config(self, kwargs):
        """Generate deployment configuration."""
        agent_name = kwargs.get('agent_name', 'CustomAgent')
        customer_name = kwargs.get('customer_name', 'Customer')
        snake_name = agent_name.lower().replace('-', '_').replace(' ', '_')

        deployment_config = {
            "agent_name": agent_name,
            "file_name": f"{snake_name}_agent.py",
            "deployment_steps": [
                {"step": 1, "action": "Upload agent to Azure File Storage", "command": f"az storage file upload --share-name agents --source {snake_name}_agent.py"},
                {"step": 2, "action": "Verify agent loads", "command": "func start --verbose"},
                {"step": 3, "action": "Test agent endpoint", "command": f'curl -X POST http://localhost:7071/api/businessinsightbot_function -H "Content-Type: application/json" -d \'{{"user_input": "test {agent_name}"}}\''},
                {"step": 4, "action": "Deploy to Azure", "command": "func azure functionapp publish <FUNCTION_APP_NAME> --build remote"}
            ],
            "environment_variables": ["AZURE_OPENAI_API_KEY", "AZURE_OPENAI_ENDPOINT", "AZURE_OPENAI_DEPLOYMENT_NAME", "AZURE_OPENAI_API_VERSION"],
            "azure_file_storage_path": f"agents/{snake_name}_agent.py"
        }

        return json.dumps({
            "status": "success",
            "action": "generate_deployment_config",
            "agent_name": agent_name,
            "customer_name": customer_name,
            "deployment_config": deployment_config,
            "generated_at": datetime.now().isoformat()
        })

    def _review_code(self, kwargs):
        """Review existing code for issues."""
        existing_code = kwargs.get('existing_code', '')
        agent_name = kwargs.get('agent_name', 'Agent')

        if not existing_code:
            return json.dumps({"status": "error", "error": "No code provided for review"})

        client = self._get_openai_client()
        prompt = f"""Review this Python agent code for quality and security.

AGENT: {agent_name}
CODE:
```python
{existing_code}
```

Review for:
1. PATTERN VALIDATION - BasicAgent pattern, metadata schema, perform() returns JSON
2. SECURITY AUDIT - No hardcoded creds, input validation, injection vulnerabilities
3. LOGIC CORRECTNESS - Error handling, edge cases
4. CODE QUALITY - Naming, logging, complexity

Return JSON:
{{
  "overallScore": 0,
  "passesReview": true|false,
  "categories": {{
    "patternValidation": {{"score": 0, "passed": true|false, "issues": []}},
    "securityAudit": {{"score": 0, "passed": true|false, "issues": []}},
    "logicCorrectness": {{"score": 0, "passed": true|false, "issues": []}},
    "codeQuality": {{"score": 0, "passed": true|false, "issues": []}}
  }},
  "criticalIssues": [],
  "fixes": [{{"location": "", "issue": "", "fix": ""}}]
}}"""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        parsed = parse_llm_json_response(response.choices[0].message.content, "raw_review")
        parsed["status"] = "success"
        parsed["action"] = "review_code"
        parsed["agent_name"] = agent_name
        parsed["reviewed_at"] = datetime.now().isoformat()
        return json.dumps(parsed)

    # =========================================================================
    # QUALITY GATE METHODS
    # =========================================================================

    def _execute_quality_gate(self, kwargs):
        """Execute a quality gate validation."""
        gate = kwargs.get('gate')
        if not gate:
            return json.dumps({"status": "error", "error": "Gate identifier (QG1-QG6) is required"})
        if gate not in self.GATE_CONFIGS:
            return json.dumps({"status": "error", "error": f"Invalid gate: {gate}. Use QG1-QG6."})

        input_data = kwargs.get('input_data') or kwargs.get('discovery_data', {})
        customer_name = kwargs.get('customer_name', 'Customer')
        project_name = kwargs.get('project_name', 'Project')
        project_id = kwargs.get('project_id')
        user_guid = kwargs.get('user_guid', 'default')

        # Retrieve discovery data from storage if needed
        if not input_data and project_id:
            input_data = self._get_discovery_data_from_storage(project_id, user_guid)

        client = self._get_openai_client()

        if gate == "QG1":
            result = self._execute_qg1(client, input_data, customer_name)
        elif gate == "QG2":
            result = self._execute_qg2(client, input_data, customer_name, project_name)
        elif gate == "QG3":
            result = self._execute_qg3(client, input_data, customer_name, project_name)
        elif gate == "QG4":
            result = self._execute_qg4(client, input_data, customer_name, project_name)
        elif gate == "QG5":
            result = self._execute_qg5(client, input_data, customer_name, project_name)
        elif gate == "QG6":
            result = self._execute_qg6(client, input_data, customer_name, project_name)

        # Store result in project
        if project_id:
            try:
                parsed_result = json.loads(result)
                self._update_project_with_qg_result(project_id, gate, parsed_result, user_guid)
            except json.JSONDecodeError:
                pass

        return result

    def _get_discovery_data_from_storage(self, project_id: str, user_guid: str) -> dict:
        """Retrieve discovery data from storage."""
        try:
            directory = f"project_tracker/{user_guid}"
            content = self.storage_manager.read_file(directory, f"discovery_{project_id}.json")
            if content:
                return json.loads(content)
            return {}
        except Exception:
            return {}

    def _update_project_with_qg_result(self, project_id: str, gate: str, qg_result: dict, user_guid: str):
        """Update project with quality gate result."""
        try:
            directory = f"project_tracker/{user_guid}"
            project_file = f"project_{project_id}.json"
            content = self.storage_manager.read_file(directory, project_file)
            if content:
                project = json.loads(content)
                if "qg_results" not in project:
                    project["qg_results"] = {}
                project["qg_results"][gate] = qg_result
                project["updated_at"] = datetime.now().isoformat()
                self.storage_manager.write_file(directory, project_file, json.dumps(project, indent=2))
        except Exception as e:
            logger.warning(f"Could not update project with QG result: {e}")

    def _execute_qg1(self, client, input_data, customer_name):
        """QG1: Transcript/Discovery Validation."""
        prompt = f"""You are Quality Gate #1 (QG1) - Transcript Validation.

CUSTOMER: {customer_name}
DISCOVERY DATA:
{json.dumps(input_data, indent=2)}

Score each criterion 1-10:
1. PROBLEM CLARITY: Is the problem specific, measurable, with quantified pain points?
2. DATA AVAILABILITY: Are data sources identified with feasible access?
3. STAKEHOLDER ALIGNMENT: Clear decision-maker? Agreement on problem?
4. SUCCESS CRITERIA: Metrics defined with realistic targets?
5. SCOPE BOUNDARIES: MVP scope appropriate? Clear exclusions?

DECISION: Average >= 8: PASS, 6-7: CLARIFY, < 6: FAIL

Return ONLY valid JSON with gate, gateName, decision, overallScore, scores, validatedProblemStatement, strengths, concerns, clarifyingQuestions, recommendations, nextStep."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )
        return self._parse_gate_response(response.choices[0].message.content, "QG1")

    def _execute_qg2(self, client, input_data, customer_name, project_name):
        """QG2: Customer Validation (Scope Lock)."""
        prompt = f"""You are Quality Gate #2 (QG2) - Customer Validation.

CUSTOMER: {customer_name}
PROJECT: {project_name}
MVP PROPOSAL & FEEDBACK:
{json.dumps(input_data, indent=2)}

Validate: SCOPE AGREEMENT, DATA ACCESS, STAKEHOLDER BUY-IN, TIMELINE ACCEPTANCE
DECISION: All confirmed: PROCEED (SCOPE LOCKED), Minor issues: REVISE, Major: HOLD

Return ONLY valid JSON with gate, gateName, decision, scopeLocked, scores, lockedFeatures, deferredToPhase2, concerns, nextStep."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )
        return self._parse_gate_response(response.choices[0].message.content, "QG2")

    def _execute_qg3(self, client, input_data, customer_name, project_name):
        """QG3: Code Quality Review."""
        prompt = f"""You are Quality Gate #3 (QG3) - Code Quality Review.

CUSTOMER: {customer_name}
PROJECT: {project_name}
CODE & SPECIFICATION:
{json.dumps(input_data, indent=2)}

Review: PATTERN VALIDATION, SECURITY AUDIT, LOGIC CORRECTNESS, INTEGRATION COMPATIBILITY, CODE QUALITY
DECISION: All pass: PASS, Fixable: FIX_REQUIRED, Major problems: FAIL

Return ONLY valid JSON with gate, gateName, decision, securityScore, scores, criticalIssues, fixes, nextStep."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )
        return self._parse_gate_response(response.choices[0].message.content, "QG3")

    def _execute_qg4(self, client, input_data, customer_name, project_name):
        """QG4: Demo Review (Waiter Pattern)."""
        prompt = f"""You are Quality Gate #4 (QG4) - Demo Review using "Waiter Pattern".

CUSTOMER: {customer_name}
PROJECT: {project_name}
DEMO DATA:
{json.dumps(input_data, indent=2)}

Waiter Pattern: "Would you confidently serve this to the customer?"
Score 1-10: RESPONSE QUALITY, CONVERSATION FLOW, VISUAL PRESENTATION, BUSINESS VALUE, EDGE CASES
DECISION: Average >= 8: PASS, 6-7: POLISH, < 6: FAIL

Return ONLY valid JSON with gate, gateName, decision, waiterScore, scores, strengths, polishItems, blockers, nextStep."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )
        return self._parse_gate_response(response.choices[0].message.content, "QG4")

    def _execute_qg5(self, client, input_data, customer_name, project_name):
        """QG5: Final Demo Review (Executive Readiness)."""
        prompt = f"""You are Quality Gate #5 (QG5) - Final Demo Review for Executive Presentation.

CUSTOMER: {customer_name}
PROJECT: {project_name}
DEMO DATA:
{json.dumps(input_data, indent=2)}

Score 1-10: OPENING HOOK, PROBLEM ILLUSTRATION, SOLUTION WOW, METRICS CLARITY, INDUSTRY ACCURACY, CLOSING STRENGTH, TECHNICAL POLISH, MVP ALIGNMENT
DECISION: >= 8.5: APPROVE, 7-8.4: MINOR_REVISIONS, 5-6.9: MAJOR_REVISIONS, < 5: REJECT

Return ONLY valid JSON with gate, gateName, decision, executiveReadinessScore, scores, feedback, strengths, approvalReady, nextStep."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )
        return self._parse_gate_response(response.choices[0].message.content, "QG5")

    def _execute_qg6(self, client, input_data, customer_name, project_name):
        """QG6: Post-Deployment Audit."""
        prompt = f"""You are Quality Gate #6 (QG6) - Post-Deployment Audit.

CUSTOMER: {customer_name}
PROJECT: {project_name}
DEPLOYMENT METRICS:
{json.dumps(input_data, indent=2)}

Score: SYSTEM HEALTH (25%), USAGE ADOPTION (25%), BUSINESS VALUE (30%), CUSTOMER SATISFACTION (20%)
STATUS: GREEN (all meeting targets), YELLOW (some below but trending up), RED (critical failing)

Return ONLY valid JSON with gate, gateName, decision, auditDate, scores, roiValidation, recommendations, optimizations, nextAuditDate."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )
        return self._parse_gate_response(response.choices[0].message.content, "QG6")

    def _parse_gate_response(self, response_text, gate):
        """Parse and validate gate response."""
        parsed = parse_llm_json_response(response_text, "raw_response")
        parsed["status"] = "success"
        parsed["gate"] = gate
        parsed["evaluatedAt"] = datetime.now().isoformat()
        return json.dumps(parsed)

    # =========================================================================
    # PIPELINE ORCHESTRATION METHODS
    # =========================================================================

    def _get_step_guidance(self, kwargs):
        """Get detailed guidance for a specific pipeline step."""
        step = kwargs.get('step', 1)
        customer_name = kwargs.get('customer_name', 'Customer')
        project_name = kwargs.get('project_name', 'Project')
        project_data = kwargs.get('project_data', {})

        if step not in self.PIPELINE_STEPS:
            return json.dumps({"status": "error", "error": f"Invalid step: {step}. Use 1-14."})

        step_info = self.PIPELINE_STEPS[step]
        client = self._get_openai_client()

        prompt = f"""Provide detailed guidance for RAPP Pipeline Step {step}: {step_info['name']}

CUSTOMER: {customer_name}
PROJECT: {project_name}
STEP TYPE: {step_info['type']}

CURRENT PROJECT DATA:
{json.dumps(project_data, indent=2) if project_data else 'No data yet'}

Provide:
1. STEP OVERVIEW - Purpose and objectives
2. INPUTS REQUIRED - What you need before starting
3. KEY ACTIVITIES - Specific tasks and best practices
4. OUTPUTS EXPECTED - Deliverables and quality criteria
5. COMMON PITFALLS - What to avoid
6. RAPP AGENT ACTIONS - Which action to use (e.g., process_transcript, execute_quality_gate with gate=QG1)
7. SUCCESS CRITERIA - How to know you're done"""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        return json.dumps({
            "status": "success",
            "action": "get_step_guidance",
            "step": step,
            "step_name": step_info['name'],
            "step_type": step_info['type'],
            "guidance": response.choices[0].message.content,
            "related_gate": step_info.get('gate'),
            "generated_at": datetime.now().isoformat()
        })

    def _get_pipeline_status(self, kwargs):
        """Get overall pipeline status for a project."""
        project_data = kwargs.get('project_data', {})
        customer_name = kwargs.get('customer_name', 'Customer')
        project_name = kwargs.get('project_name', 'Project')

        completed_steps = project_data.get('completed_steps', [])
        current_step = project_data.get('current_step', 1)
        step_decisions = project_data.get('step_decisions', {})

        progress_percent = len(completed_steps) / 14 * 100

        # Build step status
        step_status = []
        for step_id, step_info in self.PIPELINE_STEPS.items():
            status = "completed" if step_id in completed_steps else "pending"
            if step_id == current_step:
                status = "in_progress"
            if str(step_id) in step_decisions:
                status = f"{status} ({step_decisions[str(step_id)]})"
            step_status.append({
                "step": step_id,
                "name": step_info['name'],
                "type": step_info['type'],
                "status": status
            })

        return json.dumps({
            "status": "success",
            "action": "get_pipeline_status",
            "customer_name": customer_name,
            "project_name": project_name,
            "progress_percent": round(progress_percent, 1),
            "current_step": current_step,
            "current_step_name": self.PIPELINE_STEPS[current_step]['name'],
            "completed_count": len(completed_steps),
            "total_steps": 14,
            "step_status": step_status,
            "generated_at": datetime.now().isoformat()
        })

    def _recommend_next_action(self, kwargs):
        """Recommend the next action based on current state."""
        project_data = kwargs.get('project_data', {})
        current_step = project_data.get('current_step', 1)
        step_decisions = project_data.get('step_decisions', {})

        step_info = self.PIPELINE_STEPS[current_step]
        client = self._get_openai_client()

        prompt = f"""Based on current RAPP Pipeline state, recommend the best next action.

CURRENT STEP: {current_step} - {step_info['name']} ({step_info['type']})
STEP DECISIONS: {json.dumps(step_decisions, indent=2)}

Provide:
1. IMMEDIATE NEXT ACTION - What to do now
2. RAPP AGENT ACTION - The exact action to call (e.g., process_transcript, execute_quality_gate)
3. REQUIRED INPUTS - What parameters are needed
4. BLOCKERS - Any issues to resolve first

Return JSON:
{{
  "recommended_action": "description",
  "rapp_action": "action name from RAPP agent",
  "required_parameters": {{}},
  "blockers": [],
  "priority": "HIGH|MEDIUM|LOW",
  "rationale": "why this is recommended"
}}"""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        parsed = parse_llm_json_response(response.choices[0].message.content, "raw_recommendation")
        parsed["status"] = "success"
        parsed["action"] = "recommend_next_action"
        parsed["current_step"] = current_step
        parsed["current_step_name"] = step_info['name']
        parsed["generated_at"] = datetime.now().isoformat()
        return json.dumps(parsed)

    def _get_step_checklist(self, kwargs):
        """Get the completion checklist for a step."""
        step = kwargs.get('step', 1)

        if step not in self.PIPELINE_STEPS:
            return json.dumps({"status": "error", "error": f"Invalid step: {step}"})

        step_info = self.PIPELINE_STEPS[step]

        checklists = {
            1: ["Scheduled discovery call", "Prepared questions", "Recorded call", "Captured problem statements", "Identified data sources", "Mapped stakeholders", "Documented success criteria"],
            2: ["Reviewed transcript clarity", "Verified data access", "Confirmed stakeholder alignment", "Validated measurable criteria", "Assessed MVP scope", "Made PASS/FAIL/CLARIFY decision"],
            3: ["Created executive summary", "Defined MVP features (P0/P1/P2)", "Listed out-of-scope items", "Documented data requirements", "Set success metrics", "Added approval section"],
            4: ["Presented MVP to customer", "Received feature approval", "Confirmed out-of-scope accepted", "Got decision-maker sign-off", "LOCKED scope"],
            5: ["Generated BasicAgent code", "Defined metadata schema", "Implemented perform() method", "Added input validation", "Integrated Azure OpenAI", "Added error handling", "No hardcoded credentials"],
            6: ["Validated pattern compliance", "Completed security audit", "Verified logic matches MVP", "Checked Azure integration", "Made PASS/FIX/FAIL decision"],
            7: ["Validated Azure infrastructure", "Deployed Function App", "Uploaded agent code", "Configured environment", "Tested endpoint"],
            8: ["Tested all MVP features", "Verified response quality", "Checked conversation flow", "Applied waiter pattern", "Made PASS/POLISH/FAIL decision"],
            9: ["Created narrative arc", "Wrote narration script", "Designed demo steps", "Included metrics", "Generated demo JSON"],
            10: ["Reviewed opening hook", "Validated problem illustration", "Confirmed wow moment", "Checked metrics", "Made APPROVE/REVISE/REJECT decision"],
            11: ["Collected feedback", "Classified items (bug/polish/feature/creep)", "Deferred scope creep", "Created iteration plan"],
            12: ["Completed security hardening", "Deployed production infra", "Configured Key Vault", "Set up monitoring", "Created documentation"],
            13: ["Collected health metrics", "Analyzed usage patterns", "Measured business value", "Gathered customer feedback", "Generated audit report"],
            14: ["Reviewed audit results", "Prioritized optimization backlog", "Identified scaling opportunities", "Documented lessons learned"]
        }

        return json.dumps({
            "status": "success",
            "action": "get_step_checklist",
            "step": step,
            "step_name": step_info['name'],
            "step_type": step_info['type'],
            "checklist": checklists.get(step, []),
            "generated_at": datetime.now().isoformat()
        })

    def _validate_step_completion(self, kwargs):
        """Validate if a step is ready for completion."""
        step = kwargs.get('step', 1)
        project_data = kwargs.get('project_data', {})

        if step not in self.PIPELINE_STEPS:
            return json.dumps({"status": "error", "error": f"Invalid step: {step}"})

        step_info = self.PIPELINE_STEPS[step]
        step_checklists = project_data.get('step_checklists', {})
        step_decisions = project_data.get('step_decisions', {})

        checklist_data = step_checklists.get(str(step), {})
        checklist_complete = all(checklist_data.values()) if checklist_data else False

        gate_decision = step_decisions.get(str(step))
        gate_passed = gate_decision in ['PASS', 'PROCEED', 'APPROVE', 'GREEN'] if gate_decision else None

        if step_info['type'] == 'audit':
            is_valid = checklist_complete and gate_decision is not None
            can_proceed = gate_passed
        else:
            is_valid = checklist_complete
            can_proceed = is_valid

        return json.dumps({
            "status": "success",
            "action": "validate_step_completion",
            "step": step,
            "step_name": step_info['name'],
            "step_type": step_info['type'],
            "validation": {
                "checklist_complete": checklist_complete,
                "gate_decision": gate_decision,
                "gate_passed": gate_passed,
                "is_valid": is_valid,
                "can_proceed": can_proceed
            },
            "next_step": step + 1 if can_proceed and step < 14 else None,
            "message": f"Step {step} {'ready to proceed' if can_proceed else 'not yet complete'}",
            "generated_at": datetime.now().isoformat()
        })

    # =========================================================================
    # AUTO-PROCESS AND REPORT GENERATION METHODS
    # =========================================================================

    def _auto_process(self, kwargs):
        """
        Automatically process a project based on available inputs.

        Scans the project folder for input files, determines the appropriate
        pipeline step, processes the inputs, and generates professional PDF reports.

        Folder structure expected:
            rapp_projects/{project_id}/
                inputs/
                    discovery_transcript.txt
                    customer_feedback.txt
                    code_to_review.py
                    etc.
                outputs/
                    (reports generated here)
                project_state.json
        """
        project_id = kwargs.get('project_id')
        customer_name = kwargs.get('customer_name', 'Customer')
        project_name = kwargs.get('project_name', 'AI Agent Project')
        user_guid = kwargs.get('user_guid', 'default')

        if not project_id:
            return json.dumps({"status": "error", "error": "project_id is required for auto_process"})

        try:
            # Scan inputs
            inputs = self._scan_project_inputs(project_id, user_guid)
            if not inputs['files']:
                return json.dumps({
                    "status": "error",
                    "error": "No input files found",
                    "expected_location": f"rapp_projects/{project_id}/inputs/",
                    "supported_files": list(self.INPUT_PATTERNS.keys())
                })

            # Load or create project state
            project_state = self._load_project_state(project_id, user_guid)
            project_state['customer_name'] = customer_name
            project_state['project_name'] = project_name

            # Determine what to process based on inputs and current state
            actions_taken = []
            reports_generated = []

            # Process discovery transcript if present
            if inputs.get('discovery_transcript'):
                logger.info(f"Processing discovery transcript for project {project_id}")
                transcript_content = inputs['discovery_transcript']['content']

                # Process transcript
                result = json.loads(self._process_transcript({
                    'customer_name': customer_name,
                    'transcript': transcript_content,
                    'project_id': project_id,
                    'user_guid': user_guid
                }))

                if result.get('status') == 'success':
                    actions_taken.append("Processed discovery transcript")
                    project_state['discovery_data'] = result.get('extracted_data', {})
                    project_state['current_step'] = 2

                    # Generate discovery report
                    report_path = self._generate_and_save_report(
                        "discovery", result, customer_name, project_name, project_id, user_guid
                    )
                    if report_path:
                        reports_generated.append({"type": "discovery", "path": report_path})

                    # Execute QG1
                    qg1_result = json.loads(self._execute_quality_gate({
                        'gate': 'QG1',
                        'customer_name': customer_name,
                        'project_name': project_name,
                        'input_data': result.get('extracted_data', {}),
                        'project_id': project_id,
                        'user_guid': user_guid
                    }))

                    if qg1_result.get('status') == 'success':
                        actions_taken.append(f"Executed QG1: {qg1_result.get('decision', 'N/A')}")
                        project_state['qg1_result'] = qg1_result
                        if qg1_result.get('decision') == 'PASS':
                            project_state['completed_steps'] = project_state.get('completed_steps', []) + [1, 2]
                            project_state['current_step'] = 3

                        # Generate QG1 report
                        report_path = self._generate_and_save_report(
                            "qg1", qg1_result, customer_name, project_name, project_id, user_guid
                        )
                        if report_path:
                            reports_generated.append({"type": "qg1", "path": report_path})

            # Process customer feedback for QG2 if present
            if inputs.get('customer_feedback') and project_state.get('current_step', 1) >= 3:
                logger.info(f"Processing customer feedback for project {project_id}")
                feedback_content = inputs['customer_feedback']['content']

                # First generate MVP if not done
                if not project_state.get('mvp_document'):
                    mvp_result = json.loads(self._generate_full_mvp_document({
                        'customer_name': customer_name,
                        'project_name': project_name,
                        'discovery_data': project_state.get('discovery_data', {}),
                        'problem_statement': project_state.get('discovery_data', {}).get('problemStatements', [{}])[0].get('problem', '')
                    }))

                    if mvp_result.get('status') == 'success':
                        actions_taken.append("Generated MVP document")
                        project_state['mvp_document'] = mvp_result

                        report_path = self._generate_and_save_report(
                            "mvp", mvp_result, customer_name, project_name, project_id, user_guid
                        )
                        if report_path:
                            reports_generated.append({"type": "mvp", "path": report_path})

                # Execute QG2 with customer feedback
                qg2_input = {
                    'mvp_document': project_state.get('mvp_document', {}),
                    'customer_feedback': feedback_content
                }
                qg2_result = json.loads(self._execute_quality_gate({
                    'gate': 'QG2',
                    'customer_name': customer_name,
                    'project_name': project_name,
                    'input_data': qg2_input,
                    'project_id': project_id,
                    'user_guid': user_guid
                }))

                if qg2_result.get('status') == 'success':
                    actions_taken.append(f"Executed QG2: {qg2_result.get('decision', 'N/A')}")
                    project_state['qg2_result'] = qg2_result
                    if qg2_result.get('decision') == 'PROCEED':
                        project_state['scope_locked'] = True
                        project_state['completed_steps'] = list(set(project_state.get('completed_steps', []) + [3, 4]))
                        project_state['current_step'] = 5

                    report_path = self._generate_and_save_report(
                        "qg2", qg2_result, customer_name, project_name, project_id, user_guid
                    )
                    if report_path:
                        reports_generated.append({"type": "qg2", "path": report_path})

            # Process code for review if present
            if inputs.get('code_to_review') and project_state.get('current_step', 1) >= 5:
                logger.info(f"Processing code review for project {project_id}")
                code_content = inputs['code_to_review']['content']

                # First generate agent code if not done
                if not project_state.get('generated_code'):
                    discovery_data = project_state.get('discovery_data', {})
                    suggested_agents = discovery_data.get('suggestedAgents', ['CustomAgent'])
                    agent_name = suggested_agents[0] if suggested_agents else 'CustomAgent'

                    code_result = json.loads(self._generate_agent_code({
                        'agent_name': agent_name,
                        'agent_description': project_state.get('mvp_document', {}).get('document', '')[:500],
                        'features': [p.get('problem', '') for p in discovery_data.get('problemStatements', [])],
                        'customer_name': customer_name,
                        'project_id': project_id,
                        'user_guid': user_guid
                    }))

                    if code_result.get('status') == 'success':
                        actions_taken.append("Generated agent code")
                        project_state['generated_code'] = code_result

                        report_path = self._generate_and_save_report(
                            "code", code_result, customer_name, project_name, project_id, user_guid
                        )
                        if report_path:
                            reports_generated.append({"type": "code", "path": report_path})

                # Execute QG3 code review
                qg3_result = json.loads(self._execute_quality_gate({
                    'gate': 'QG3',
                    'customer_name': customer_name,
                    'project_name': project_name,
                    'input_data': {
                        'code': code_content,
                        'features': project_state.get('mvp_document', {}).get('features', {})
                    },
                    'project_id': project_id,
                    'user_guid': user_guid
                }))

                if qg3_result.get('status') == 'success':
                    actions_taken.append(f"Executed QG3: {qg3_result.get('decision', 'N/A')}")
                    project_state['qg3_result'] = qg3_result
                    if qg3_result.get('decision') == 'PASS':
                        project_state['completed_steps'] = list(set(project_state.get('completed_steps', []) + [5, 6]))
                        project_state['current_step'] = 7

                    report_path = self._generate_and_save_report(
                        "qg3", qg3_result, customer_name, project_name, project_id, user_guid
                    )
                    if report_path:
                        reports_generated.append({"type": "qg3", "path": report_path})

            # Process deployment metrics for QG6 if present
            if inputs.get('deployment_metrics') and project_state.get('current_step', 1) >= 12:
                logger.info(f"Processing deployment metrics for project {project_id}")
                try:
                    metrics_content = json.loads(inputs['deployment_metrics']['content'])
                except json.JSONDecodeError:
                    metrics_content = {"raw_metrics": inputs['deployment_metrics']['content']}

                qg6_result = json.loads(self._execute_quality_gate({
                    'gate': 'QG6',
                    'customer_name': customer_name,
                    'project_name': project_name,
                    'input_data': metrics_content,
                    'project_id': project_id,
                    'user_guid': user_guid
                }))

                if qg6_result.get('status') == 'success':
                    actions_taken.append(f"Executed QG6: {qg6_result.get('decision', 'N/A')}")
                    project_state['qg6_result'] = qg6_result
                    project_state['completed_steps'] = list(set(project_state.get('completed_steps', []) + [13]))
                    project_state['current_step'] = 14

                    report_path = self._generate_and_save_report(
                        "qg6", qg6_result, customer_name, project_name, project_id, user_guid
                    )
                    if report_path:
                        reports_generated.append({"type": "qg6", "path": report_path})

            # Generate executive summary report
            exec_summary = self._generate_executive_summary_data(project_state, customer_name, project_name)
            report_path = self._generate_and_save_report(
                "executive_summary", exec_summary, customer_name, project_name, project_id, user_guid
            )
            if report_path:
                reports_generated.append({"type": "executive_summary", "path": report_path})

            # Save project state
            self._save_project_state(project_id, project_state, user_guid)

            return json.dumps({
                "status": "success",
                "action": "auto_process",
                "project_id": project_id,
                "customer_name": customer_name,
                "project_name": project_name,
                "inputs_detected": list(inputs['files'].keys()),
                "actions_taken": actions_taken,
                "reports_generated": reports_generated,
                "current_step": project_state.get('current_step', 1),
                "completed_steps": project_state.get('completed_steps', []),
                "progress_percent": len(project_state.get('completed_steps', [])) / 14 * 100,
                "processed_at": datetime.now().isoformat()
            })

        except Exception as e:
            logger.error(f"Error in auto_process: {str(e)}", exc_info=True)
            return json.dumps({
                "status": "error",
                "error": str(e),
                "project_id": project_id
            })

    def _scan_project_inputs(self, project_id: str, user_guid: str) -> Dict[str, Any]:
        """Scan project inputs folder for files."""
        inputs = {'files': {}}
        input_directory = f"rapp_projects/{project_id}/inputs"

        try:
            files = self.storage_manager.list_files(input_directory)
            if not files:
                return inputs

            for file_info in files:
                filename = file_info.name if hasattr(file_info, 'name') else str(file_info)
                filename_lower = filename.lower()

                # Determine file type
                file_type = None
                for input_type, patterns in self.INPUT_PATTERNS.items():
                    for pattern in patterns:
                        if pattern in filename_lower:
                            file_type = input_type
                            break
                    if file_type:
                        break

                if file_type:
                    content = self.storage_manager.read_file(input_directory, filename)
                    if content:
                        inputs['files'][filename] = {
                            'type': file_type,
                            'size': len(content)
                        }
                        inputs[file_type] = {
                            'filename': filename,
                            'content': content
                        }

        except Exception as e:
            logger.warning(f"Error scanning inputs for project {project_id}: {e}")

        return inputs

    def _load_project_state(self, project_id: str, user_guid: str) -> Dict[str, Any]:
        """Load or create project state."""
        state_directory = f"rapp_projects/{project_id}"
        state_file = "project_state.json"

        try:
            content = self.storage_manager.read_file(state_directory, state_file)
            if content:
                return json.loads(content)
        except Exception:
            pass

        return {
            'project_id': project_id,
            'current_step': 1,
            'completed_steps': [],
            'created_at': datetime.now().isoformat()
        }

    def _save_project_state(self, project_id: str, state: Dict[str, Any], user_guid: str):
        """Save project state."""
        state_directory = f"rapp_projects/{project_id}"
        state_file = "project_state.json"
        state['updated_at'] = datetime.now().isoformat()

        try:
            self.storage_manager.write_file(state_directory, state_file, json.dumps(state, indent=2))
        except Exception as e:
            logger.warning(f"Could not save project state: {e}")

    def _generate_and_save_report(
        self,
        report_type: str,
        data: Dict[str, Any],
        customer_name: str,
        project_name: str,
        project_id: str,
        user_guid: str
    ) -> Optional[str]:
        """Generate a PDF report and save it to the outputs folder."""
        if not REPORT_GENERATOR_AVAILABLE:
            logger.warning("Report generator not available. Install reportlab.")
            return None

        try:
            generator = RAPPReportGenerator()
            pdf_bytes = generator.generate_report(
                report_type=report_type,
                data=data,
                customer_name=customer_name,
                project_name=project_name
            )

            # Generate filename with timestamp
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"{report_type}_report_{timestamp}.pdf"
            output_directory = f"rapp_projects/{project_id}/outputs"

            # Save to storage
            self.storage_manager.write_file(output_directory, filename, pdf_bytes)
            logger.info(f"Generated report: {output_directory}/{filename}")

            return f"{output_directory}/{filename}"

        except Exception as e:
            logger.error(f"Error generating report: {e}")
            return None

    def _generate_executive_summary_data(
        self,
        project_state: Dict[str, Any],
        customer_name: str,
        project_name: str
    ) -> Dict[str, Any]:
        """Generate data for executive summary report."""
        completed_steps = project_state.get('completed_steps', [])
        current_step = project_state.get('current_step', 1)

        qg_decisions = []
        for gate in ['qg1', 'qg2', 'qg3', 'qg4', 'qg5', 'qg6']:
            result = project_state.get(f'{gate}_result', {})
            if result.get('decision'):
                qg_decisions.append(f"{gate.upper()}: {result['decision']}")

        return {
            'summary': f"RAPP Pipeline progress for {project_name} ({customer_name}). "
                      f"Currently at Step {current_step} ({self.PIPELINE_STEPS[current_step]['name']}). "
                      f"Completed {len(completed_steps)} of 14 steps.",
            'metrics': {
                'progress_percent': round(len(completed_steps) / 14 * 100, 1),
                'completed_steps': len(completed_steps),
                'current_step': current_step
            },
            'progress_percent': round(len(completed_steps) / 14 * 100, 1),
            'current_step': current_step,
            'current_step_name': self.PIPELINE_STEPS[current_step]['name'],
            'quality_gate_decisions': qg_decisions,
            'scope_locked': project_state.get('scope_locked', False),
            'discovery_data': project_state.get('discovery_data', {}),
            'generated_at': datetime.now().isoformat()
        }

    def _generate_report(self, kwargs):
        """Generate a professional PDF report for a specific report type."""
        report_type = kwargs.get('report_type')
        customer_name = kwargs.get('customer_name', 'Customer')
        project_name = kwargs.get('project_name', 'AI Agent Project')
        project_id = kwargs.get('project_id')
        user_guid = kwargs.get('user_guid', 'default')
        data = kwargs.get('input_data') or kwargs.get('data', {})

        if not report_type:
            return json.dumps({"status": "error", "error": "report_type is required"})

        if not REPORT_GENERATOR_AVAILABLE:
            return json.dumps({
                "status": "error",
                "error": "Report generator not available. Install reportlab: pip install reportlab"
            })

        try:
            generator = RAPPReportGenerator()
            pdf_bytes = generator.generate_report(
                report_type=report_type,
                data=data,
                customer_name=customer_name,
                project_name=project_name
            )

            # Save if project_id provided
            output_path = None
            if project_id:
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                filename = f"{report_type}_report_{timestamp}.pdf"
                output_directory = f"rapp_projects/{project_id}/outputs"
                self.storage_manager.write_file(output_directory, filename, pdf_bytes)
                output_path = f"{output_directory}/{filename}"

            return json.dumps({
                "status": "success",
                "action": "generate_report",
                "report_type": report_type,
                "customer_name": customer_name,
                "project_name": project_name,
                "output_path": output_path,
                "pdf_size_bytes": len(pdf_bytes),
                "generated_at": datetime.now().isoformat()
            })

        except Exception as e:
            logger.error(f"Error generating report: {e}", exc_info=True)
            return json.dumps({
                "status": "error",
                "error": str(e)
            })

    # =========================================================================
    # TRANSCRIPT TO AGENT - FAST PATH FOR QUICK ITERATION
    # =========================================================================

    def _transcript_to_agent(self, kwargs):
        """
        FASTEST PATH: Transcript → Deployable Agent + Demo in one step.

        This method:
        1. Reads transcript from Azure storage or inline
        2. Analyzes transcript to extract agent requirements
        3. Generates complete agent Python code (BasicAgent pattern)
        4. Generates demo JSON for ScriptedDemoAgent
        5. Auto-deploys both to agents/ and demos/ folders

        User workflow:
        1. Drop transcript in rapp_projects/{project_id}/inputs/ OR pass inline
        2. Call this action
        3. Agent and demo are ready to use immediately

        Args:
            project_id: Project ID (reads transcript from rapp_projects/{project_id}/inputs/)
            transcript: Inline transcript text (alternative to project_id)
            customer_name: Customer/company name
            agent_priority: Which agent to prioritize (e.g., 'contract', 'chargeback')
            deploy_to_storage: If True, auto-deploy to agents/ and demos/ folders
            user_guid: User GUID for storage access
        """
        project_id = kwargs.get('project_id')
        transcript = kwargs.get('transcript', '')
        customer_name = kwargs.get('customer_name', 'Customer')
        agent_priority = kwargs.get('agent_priority', '')
        deploy_to_storage = kwargs.get('deploy_to_storage', True)
        user_guid = kwargs.get('user_guid', 'default')

        try:
            # Step 1: Get transcript content
            if not transcript and project_id:
                transcript = self._get_transcript_from_storage(project_id, user_guid)

            if not transcript:
                return json.dumps({
                    "status": "error",
                    "error": "No transcript provided. Either pass 'transcript' parameter or ensure transcript file exists in rapp_projects/{project_id}/inputs/",
                    "expected_patterns": self.INPUT_PATTERNS.get('discovery_transcript', [])
                })

            # Step 2: Analyze transcript to extract agent requirements
            logger.info(f"Analyzing transcript for {customer_name}...")
            agent_spec = self._analyze_transcript_for_agent(transcript, customer_name, agent_priority)

            if agent_spec.get('status') == 'error':
                return json.dumps(agent_spec)

            # Step 3: Generate complete agent Python code
            logger.info(f"Generating agent code for {agent_spec.get('agent_name')}...")
            agent_code = self._generate_complete_agent_code(agent_spec, customer_name)

            # Step 4: Generate demo JSON
            logger.info(f"Generating demo JSON...")
            demo_json = self._generate_demo_json(agent_spec, customer_name)

            # Step 5: Generate HTML tester
            logger.info(f"Generating HTML tester...")
            html_tester = self._generate_agent_tester_html(agent_spec, demo_json, customer_name)

            # Step 6: Deploy everything to project folder (and optionally to main folders)
            deployment_results = {}
            if deploy_to_storage:
                deployment_results = self._deploy_project_outputs(
                    project_id=project_id or agent_spec.get('agent_id'),
                    agent_spec=agent_spec,
                    agent_code=agent_code,
                    demo_json=demo_json,
                    html_tester=html_tester,
                    deploy_to_main_folders=kwargs.get('deploy_to_main_folders', True),
                    user_guid=user_guid
                )

            agent_id = agent_spec.get('agent_id')
            project_folder = project_id or agent_id

            # Build response
            result = {
                "status": "success",
                "action": "transcript_to_agent",
                "customer_name": customer_name,
                "project_id": project_folder,
                "agent_spec": {
                    "agent_name": agent_spec.get('agent_name'),
                    "agent_id": agent_id,
                    "class_name": agent_spec.get('class_name'),
                    "description": agent_spec.get('description'),
                    "category": agent_spec.get('category'),
                    "actions": [a.get('name') for a in agent_spec.get('actions', [])],
                    "use_cases": agent_spec.get('use_cases', []),
                    "data_sources": agent_spec.get('data_sources', [])
                },
                "files_generated": {
                    "agent_file": f"{agent_id}_agent.py",
                    "demo_file": f"{agent_id}_demo.json",
                    "tester_file": "agent_tester.html",
                    "agent_code_length": len(agent_code),
                    "demo_json_length": len(json.dumps(demo_json)),
                    "html_tester_length": len(html_tester)
                },
                "project_folder": f"rapp_projects/{project_folder}/outputs/",
                "deployment": deployment_results,
                "agent_code": agent_code,
                "demo_json": demo_json,
                "html_tester": html_tester,
                "next_steps": [
                    f"All files in: rapp_projects/{project_folder}/outputs/",
                    f"Open agent_tester.html to test the agent and demo",
                    f"Agent also deployed to: agents/{agent_id}_agent.py" if deployment_results.get('main_agent_deployed') else f"To deploy: copy {agent_id}_agent.py to agents/",
                    "Restart function app to load the new agent"
                ],
                "generated_at": datetime.now().isoformat()
            }

            return json.dumps(result)

        except Exception as e:
            logger.error(f"Error in transcript_to_agent: {str(e)}", exc_info=True)
            return json.dumps({
                "status": "error",
                "error": str(e),
                "action": "transcript_to_agent"
            })

    def _get_transcript_from_storage(self, project_id: str, user_guid: str) -> str:
        """Read transcript from project inputs folder."""
        input_directory = f"rapp_projects/{project_id}/inputs"

        try:
            files = self.storage_manager.list_files(input_directory)
            if not files:
                return ""

            for file_info in files:
                filename = file_info.name if hasattr(file_info, 'name') else str(file_info)
                filename_lower = filename.lower()

                # Check for transcript patterns
                for pattern in self.INPUT_PATTERNS.get('discovery_transcript', []):
                    if pattern in filename_lower:
                        content = self.storage_manager.read_file(input_directory, filename)
                        if content:
                            logger.info(f"Found transcript: {filename}")
                            return content

            return ""
        except Exception as e:
            logger.warning(f"Error reading transcript from storage: {e}")
            return ""

    def _analyze_transcript_for_agent(self, transcript: str, customer_name: str, agent_priority: str = "") -> Dict[str, Any]:
        """Analyze transcript to extract agent specification."""
        client = self._get_openai_client()

        priority_instruction = ""
        if agent_priority:
            priority_instruction = f"\n\nIMPORTANT: The user wants to prioritize building an agent related to: {agent_priority}. Focus on this area if mentioned in the transcript."

        prompt = f"""Analyze this discovery call transcript and design a production-ready AI agent.

CUSTOMER: {customer_name}
{priority_instruction}

TRANSCRIPT:
{transcript}

Based on the transcript, design ONE specific AI agent that addresses their highest-priority need.

Return ONLY valid JSON (no markdown):
{{
  "agent_name": "Human readable name (e.g., 'Artist Contract Analyzer')",
  "agent_id": "snake_case_agent (e.g., 'artist_contract_analyzer_agent')",
  "class_name": "PascalCaseAgent (e.g., 'ArtistContractAnalyzerAgent')",
  "description": "2-3 sentence description of what the agent does and its value proposition",
  "category": "legal|finance|operations|sales|hr|analytics|communications",
  "problem_statement": "The specific problem this agent solves",
  "target_users": ["list of user roles who will use this"],
  "data_sources": [
    {{"name": "source name", "type": "API|Database|File|Manual", "description": "what data it provides"}}
  ],
  "actions": [
    {{
      "name": "action_name",
      "description": "What this action does",
      "parameters": ["param1", "param2"],
      "example_input": {{"action": "action_name", "param1": "value"}},
      "example_output": "Example response text"
    }}
  ],
  "use_cases": ["list of 4-6 specific use cases"],
  "integrations": ["list of systems this would integrate with"],
  "success_metrics": ["how success is measured"],
  "demo_conversation": [
    {{"role": "user", "content": "Example user message"}},
    {{"role": "agent", "content": "Example agent response with **markdown** formatting"}}
  ],
  "sample_scenarios": [
    {{
      "name": "Scenario Name",
      "description": "What this scenario demonstrates",
      "prompts": ["prompt 1", "prompt 2", "prompt 3"]
    }}
  ]
}}

Design 4-6 actions that cover the main capabilities. Make the demo_conversation show a realistic interaction that demonstrates the agent's value. Include at least 2-3 sample scenarios."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        result = parse_llm_json_response(response.choices[0].message.content, "raw_spec")

        # Validate required fields
        required = ['agent_name', 'agent_id', 'class_name', 'description', 'actions']
        missing = [f for f in required if not result.get(f)]
        if missing:
            result['status'] = 'error'
            result['error'] = f"Missing required fields: {missing}"
        else:
            result['status'] = 'success'

        return result

    def _generate_complete_agent_code(self, agent_spec: Dict[str, Any], customer_name: str) -> str:
        """Generate complete, production-ready agent Python code."""
        client = self._get_openai_client()

        prompt = f"""Generate a complete, production-ready Python agent following the BasicAgent pattern.

AGENT SPECIFICATION:
{json.dumps(agent_spec, indent=2)}

CUSTOMER: {customer_name}

REQUIREMENTS:
1. Follow the BasicAgent pattern EXACTLY:
   - Import from agents.basic_agent import BasicAgent
   - Class inherits from BasicAgent
   - __init__ sets self.name, self.metadata with full JSON Schema, calls super().__init__()
   - perform(**kwargs) method that routes to action handlers and ALWAYS returns json.dumps()

2. Metadata must include:
   - name: {agent_spec.get('agent_name', 'Agent')}
   - description: Full description with all actions listed
   - parameters: Complete JSON Schema with all action parameters

3. Code quality:
   - Use logging, not print
   - No hardcoded credentials - use os.environ
   - Wrap external calls in try/except
   - Return JSON strings from perform() - NEVER raw dicts or exceptions
   - Include docstrings

4. Action handlers:
   - Create a _handle_{{action_name}} method for each action
   - Each handler returns a dict that gets json.dumps() in perform()
   - Include realistic mock data that demonstrates the agent's capabilities

5. Include:
   - Module docstring with agent purpose and usage
   - Usage example in if __name__ == "__main__" block
   - All necessary imports at the top

Generate the complete Python code - no placeholders, no TODOs. The agent should work immediately when dropped into the agents/ folder."""

        response = client.chat.completions.create(
            model=os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-4o'),
            messages=[{"role": "user", "content": prompt}],
        )

        code = response.choices[0].message.content

        # Extract code from markdown if present
        if '```python' in code:
            code_start = code.find('```python') + 9
            code_end = code.rfind('```')
            if code_end > code_start:
                code = code[code_start:code_end].strip()
        elif '```' in code:
            parts = code.split('```')
            if len(parts) >= 2:
                code = parts[1].strip()

        return code

    def _generate_demo_json(self, agent_spec: Dict[str, Any], customer_name: str) -> Dict[str, Any]:
        """Generate demo JSON in the ScriptedDemoAgent format."""

        # Build actions list from spec
        actions = []
        for action in agent_spec.get('actions', []):
            actions.append({
                "name": action.get('name'),
                "description": action.get('description'),
                "parameters": action.get('parameters', []),
                "example": {
                    "input": action.get('example_input', {}),
                    "output": action.get('example_output', '')
                }
            })

        # Build metadata
        parameters_properties = {
            "action": {
                "type": "string",
                "enum": [a.get('name') for a in agent_spec.get('actions', [])],
                "description": "The action to perform"
            }
        }

        # Add common parameters based on actions
        param_set = set()
        for action in agent_spec.get('actions', []):
            for param in action.get('parameters', []):
                param_set.add(param)

        for param in param_set:
            if param != 'action':
                parameters_properties[param] = {
                    "type": "string",
                    "description": f"{param.replace('_', ' ').title()} parameter"
                }

        demo_json = {
            "agent": {
                "id": agent_spec.get('agent_id'),
                "name": agent_spec.get('agent_name'),
                "version": "1.0.0",
                "category": agent_spec.get('category', 'general'),
                "icon": self._get_category_icon(agent_spec.get('category', 'general')),
                "description": agent_spec.get('description'),
                "tokens": 750,
                "author": f"RAPP Pipeline - {customer_name}",
                "created": datetime.now().strftime("%Y-%m-%d"),
                "updated": datetime.now().strftime("%Y-%m-%d")
            },
            "metadata": {
                "name": agent_spec.get('class_name', '').replace('Agent', ''),
                "description": agent_spec.get('description'),
                "parameters": {
                    "type": "object",
                    "properties": parameters_properties,
                    "required": ["action"]
                }
            },
            "actions": actions,
            "useCases": agent_spec.get('use_cases', []),
            "integrations": agent_spec.get('integrations', []),
            "demoConversation": agent_spec.get('demo_conversation', []),
            "sampleScenarios": agent_spec.get('sample_scenarios', [])
        }

        return demo_json

    def _get_category_icon(self, category: str) -> str:
        """Get FontAwesome icon for category."""
        icons = {
            "legal": "fa-gavel",
            "finance": "fa-chart-line",
            "operations": "fa-cogs",
            "sales": "fa-handshake",
            "hr": "fa-users",
            "analytics": "fa-chart-bar",
            "communications": "fa-comments",
            "general": "fa-robot"
        }
        return icons.get(category, "fa-robot")

    def _deploy_project_outputs(self, project_id: str, agent_spec: Dict, agent_code: str,
                                  demo_json: Dict, html_tester: str, deploy_to_main_folders: bool,
                                  user_guid: str) -> Dict:
        """Deploy all generated files to project folder and optionally to main folders."""
        results = {
            "project_deployed": False,
            "main_agent_deployed": False,
            "main_demo_deployed": False,
            "project_path": None,
            "files": [],
            "errors": []
        }

        agent_id = agent_spec.get('agent_id', 'generated_agent')
        output_dir = f"rapp_projects/{project_id}/outputs"

        # Ensure output directory exists
        try:
            self.storage_manager.ensure_directory_exists(output_dir)
        except Exception as e:
            logger.warning(f"Could not ensure directory exists: {e}")

        # Deploy to project folder
        try:
            # Agent code
            agent_filename = f"{agent_id}_agent.py"
            self.storage_manager.write_file(output_dir, agent_filename, agent_code)
            results['files'].append(f"{output_dir}/{agent_filename}")
            logger.info(f"Saved agent to: {output_dir}/{agent_filename}")

            # Demo JSON
            demo_filename = f"{agent_id}_demo.json"
            self.storage_manager.write_file(output_dir, demo_filename, json.dumps(demo_json, indent=2))
            results['files'].append(f"{output_dir}/{demo_filename}")
            logger.info(f"Saved demo to: {output_dir}/{demo_filename}")

            # HTML Tester
            self.storage_manager.write_file(output_dir, "agent_tester.html", html_tester)
            results['files'].append(f"{output_dir}/agent_tester.html")
            logger.info(f"Saved tester to: {output_dir}/agent_tester.html")

            # Result JSON (without the large code/html fields)
            result_summary = {
                "agent_id": agent_id,
                "agent_name": agent_spec.get('agent_name'),
                "customer_name": agent_spec.get('customer_name', 'Unknown'),
                "category": agent_spec.get('category'),
                "actions": [a.get('name') for a in agent_spec.get('actions', [])],
                "generated_at": datetime.now().isoformat(),
                "files": [agent_filename, demo_filename, "agent_tester.html"]
            }
            self.storage_manager.write_file(output_dir, "result.json", json.dumps(result_summary, indent=2))
            results['files'].append(f"{output_dir}/result.json")

            results['project_deployed'] = True
            results['project_path'] = output_dir
            logger.info(f"All project files saved to: {output_dir}")

        except Exception as e:
            results['errors'].append(f"Project deployment failed: {str(e)}")
            logger.error(f"Failed to deploy to project folder: {e}")

        # Optionally deploy to main agents/ and demos/ folders
        if deploy_to_main_folders:
            try:
                agent_path = f"{agent_id}_agent.py"
                self.storage_manager.write_file('agents', agent_path, agent_code)
                results['main_agent_deployed'] = True
                logger.info(f"Deployed agent to: agents/{agent_path}")
            except Exception as e:
                results['errors'].append(f"Main agent deployment failed: {str(e)}")
                logger.error(f"Failed to deploy to agents/: {e}")

            try:
                demo_path = f"{agent_id}_demo.json"
                self.storage_manager.write_file('demos', demo_path, json.dumps(demo_json, indent=2))
                results['main_demo_deployed'] = True
                logger.info(f"Deployed demo to: demos/{demo_path}")
            except Exception as e:
                results['errors'].append(f"Main demo deployment failed: {str(e)}")
                logger.error(f"Failed to deploy to demos/: {e}")

        return results

    def _generate_agent_tester_html(self, agent_spec: Dict, demo_json: Dict, customer_name: str) -> str:
        """Generate a self-contained HTML page to test both the real agent and demo."""
        agent_id = agent_spec.get('agent_id', 'agent')
        agent_name = agent_spec.get('agent_name', 'Agent')
        description = agent_spec.get('description', '')
        actions = agent_spec.get('actions', [])
        demo_conversation = demo_json.get('demoConversation', [])
        sample_scenarios = demo_json.get('sampleScenarios', [])

        # Build action buttons HTML
        action_buttons = ""
        for action in actions:
            action_buttons += f'''
            <button class="action-btn" onclick="testAction('{action.get('name')}')">
                <span class="action-name">{action.get('name')}</span>
                <span class="action-desc">{action.get('description', '')[:50]}...</span>
            </button>'''

        # Build demo conversation HTML
        demo_steps = ""
        for i, msg in enumerate(demo_conversation):
            role = msg.get('role', 'user')
            content = msg.get('content', '').replace('`', '\\`').replace('${', '\\${')
            demo_steps += f'''
            <div class="demo-step" data-step="{i}">
                <div class="step-role {role}">{role.upper()}</div>
                <div class="step-content">{content}</div>
            </div>'''

        # Build sample prompts
        sample_prompts = ""
        for scenario in sample_scenarios:
            for prompt in scenario.get('prompts', []):
                sample_prompts += f'<button class="sample-prompt" onclick="sendMessage(`{prompt}`)">{prompt}</button>'

        html = f'''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{agent_name} - Agent Tester</title>
    <style>
        * {{ box-sizing: border-box; margin: 0; padding: 0; }}
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
            color: #e0e0e0;
            min-height: 100vh;
        }}
        .container {{ max-width: 1200px; margin: 0 auto; padding: 20px; }}

        /* Header */
        .header {{
            background: rgba(0, 212, 255, 0.1);
            border: 1px solid #0f3460;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 20px;
        }}
        .header h1 {{ color: #00d4ff; margin-bottom: 8px; }}
        .header p {{ color: #888; font-size: 14px; }}
        .header .customer {{ color: #00ff88; font-size: 12px; margin-top: 8px; }}

        /* Config Panel */
        .config-panel {{
            background: #0a0a1a;
            border-radius: 8px;
            padding: 16px;
            margin-bottom: 20px;
            display: grid;
            grid-template-columns: 1fr 1fr auto;
            gap: 12px;
            align-items: end;
        }}
        .config-panel label {{ display: block; font-size: 12px; color: #888; margin-bottom: 4px; }}
        .config-panel input {{
            width: 100%;
            padding: 10px;
            background: #16213e;
            border: 1px solid #0f3460;
            border-radius: 6px;
            color: #fff;
            font-size: 13px;
        }}
        .config-panel input:focus {{ outline: none; border-color: #00d4ff; }}
        .save-config {{
            padding: 10px 20px;
            background: #00d4ff;
            color: #1a1a2e;
            border: none;
            border-radius: 6px;
            font-weight: bold;
            cursor: pointer;
        }}

        /* Tabs */
        .tabs {{
            display: flex;
            gap: 8px;
            margin-bottom: 20px;
        }}
        .tab {{
            padding: 12px 24px;
            background: #16213e;
            border: 2px solid #0f3460;
            border-radius: 8px;
            color: #888;
            cursor: pointer;
            transition: all 0.2s;
        }}
        .tab:hover {{ border-color: #00d4ff; }}
        .tab.active {{
            background: #00d4ff;
            color: #1a1a2e;
            border-color: #00d4ff;
            font-weight: bold;
        }}

        /* Main Content Grid */
        .main-grid {{
            display: grid;
            grid-template-columns: 300px 1fr;
            gap: 20px;
        }}

        /* Sidebar */
        .sidebar {{
            background: #0f0f1a;
            border-radius: 12px;
            padding: 16px;
        }}
        .sidebar h3 {{
            color: #00d4ff;
            font-size: 14px;
            margin-bottom: 12px;
            padding-bottom: 8px;
            border-bottom: 1px solid #1a4a7a;
        }}
        .action-btn {{
            display: block;
            width: 100%;
            padding: 12px;
            margin-bottom: 8px;
            background: #16213e;
            border: 1px solid #0f3460;
            border-radius: 8px;
            color: #fff;
            text-align: left;
            cursor: pointer;
            transition: all 0.2s;
        }}
        .action-btn:hover {{
            background: #1a5a9a;
            border-color: #00d4ff;
            transform: translateX(4px);
        }}
        .action-name {{ display: block; font-weight: bold; margin-bottom: 4px; }}
        .action-desc {{ display: block; font-size: 11px; color: #666; }}

        .sample-prompts {{ margin-top: 16px; }}
        .sample-prompt {{
            display: block;
            width: 100%;
            padding: 8px 12px;
            margin-bottom: 6px;
            background: #0a0a1a;
            border: 1px solid #1a4a7a;
            border-radius: 6px;
            color: #aaa;
            font-size: 12px;
            text-align: left;
            cursor: pointer;
        }}
        .sample-prompt:hover {{ background: #16213e; color: #fff; }}

        /* Chat Area */
        .chat-area {{
            background: #0f0f1a;
            border-radius: 12px;
            display: flex;
            flex-direction: column;
            height: 600px;
        }}
        .chat-messages {{
            flex: 1;
            overflow-y: auto;
            padding: 16px;
        }}
        .message {{
            margin-bottom: 16px;
            padding: 12px 16px;
            border-radius: 12px;
            max-width: 85%;
        }}
        .message.user {{
            background: #00d4ff;
            color: #1a1a2e;
            margin-left: auto;
        }}
        .message.agent {{
            background: #16213e;
            border: 1px solid #0f3460;
        }}
        .message pre {{
            background: #0a0a1a;
            padding: 12px;
            border-radius: 6px;
            overflow-x: auto;
            margin-top: 8px;
            font-size: 12px;
        }}

        .chat-input {{
            padding: 16px;
            border-top: 1px solid #1a4a7a;
            display: flex;
            gap: 12px;
        }}
        .chat-input input {{
            flex: 1;
            padding: 12px 16px;
            background: #16213e;
            border: 1px solid #0f3460;
            border-radius: 8px;
            color: #fff;
            font-size: 14px;
        }}
        .chat-input input:focus {{ outline: none; border-color: #00d4ff; }}
        .chat-input button {{
            padding: 12px 24px;
            background: #00d4ff;
            color: #1a1a2e;
            border: none;
            border-radius: 8px;
            font-weight: bold;
            cursor: pointer;
        }}
        .chat-input button:hover {{ background: #00ffff; }}
        .chat-input button:disabled {{ background: #333; color: #666; cursor: not-allowed; }}

        /* Demo Panel */
        .demo-panel {{ display: none; }}
        .demo-panel.active {{ display: block; }}
        .demo-step {{
            background: #16213e;
            border-radius: 8px;
            margin-bottom: 12px;
            overflow: hidden;
        }}
        .step-role {{
            padding: 8px 16px;
            font-size: 11px;
            font-weight: bold;
            background: #0a0a1a;
        }}
        .step-role.user {{ color: #00ff88; }}
        .step-role.agent {{ color: #00d4ff; }}
        .step-content {{
            padding: 16px;
            white-space: pre-wrap;
            line-height: 1.6;
        }}

        .demo-controls {{
            display: flex;
            gap: 12px;
            margin-top: 16px;
        }}
        .demo-btn {{
            padding: 12px 24px;
            border: none;
            border-radius: 8px;
            cursor: pointer;
            font-weight: bold;
        }}
        .demo-btn.play {{ background: #00ff88; color: #1a1a2e; }}
        .demo-btn.reset {{ background: #ff6b6b; color: #fff; }}

        /* Status */
        .status {{
            padding: 8px 16px;
            background: #0a0a1a;
            border-radius: 6px;
            font-size: 12px;
            color: #666;
            margin-top: 12px;
        }}
        .status.success {{ color: #00ff88; }}
        .status.error {{ color: #ff6b6b; }}
        .status.loading {{ color: #00d4ff; }}

        /* Responsive */
        @media (max-width: 900px) {{
            .main-grid {{ grid-template-columns: 1fr; }}
            .config-panel {{ grid-template-columns: 1fr; }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{agent_name}</h1>
            <p>{description}</p>
            <div class="customer">Customer: {customer_name}</div>
        </div>

        <div class="config-panel">
            <div>
                <label>API Endpoint</label>
                <input type="text" id="apiEndpoint" value="http://localhost:7071/api/businessinsightbot_function" placeholder="API URL">
            </div>
            <div>
                <label>Function Key (optional)</label>
                <input type="text" id="apiKey" placeholder="Function key for Azure deployment">
            </div>
            <button class="save-config" onclick="saveConfig()">Save</button>
        </div>

        <div class="tabs">
            <button class="tab active" onclick="switchTab('chat')">Real Agent</button>
            <button class="tab" onclick="switchTab('demo')">Demo Mode</button>
        </div>

        <div class="main-grid">
            <div class="sidebar">
                <h3>Agent Actions</h3>
                {action_buttons}

                <div class="sample-prompts">
                    <h3>Sample Prompts</h3>
                    {sample_prompts}
                </div>
            </div>

            <div id="chatPanel" class="chat-area">
                <div class="chat-messages" id="chatMessages"></div>
                <div class="chat-input">
                    <input type="text" id="messageInput" placeholder="Type a message..." onkeypress="if(event.key==='Enter')sendMessage()">
                    <button onclick="sendMessage()" id="sendBtn">Send</button>
                </div>
                <div class="status" id="status">Ready</div>
            </div>

            <div id="demoPanel" class="demo-panel chat-area">
                <div class="chat-messages">
                    {demo_steps}
                </div>
                <div class="demo-controls" style="padding: 16px;">
                    <button class="demo-btn play" onclick="playDemo()">Play Demo</button>
                    <button class="demo-btn reset" onclick="resetDemo()">Reset</button>
                </div>
                <div class="status" id="demoStatus">Click "Play Demo" to start</div>
            </div>
        </div>
    </div>

    <script>
        // Configuration
        let config = {{
            endpoint: localStorage.getItem('agentTesterEndpoint') || 'http://localhost:7071/api/businessinsightbot_function',
            key: localStorage.getItem('agentTesterKey') || ''
        }};

        // Demo JSON data (embedded)
        const demoJson = {json.dumps(demo_json)};
        const agentId = '{agent_id}';

        // Initialize
        document.getElementById('apiEndpoint').value = config.endpoint;
        document.getElementById('apiKey').value = config.key;

        let conversationHistory = [];
        let currentDemoStep = 0;

        function saveConfig() {{
            config.endpoint = document.getElementById('apiEndpoint').value;
            config.key = document.getElementById('apiKey').value;
            localStorage.setItem('agentTesterEndpoint', config.endpoint);
            localStorage.setItem('agentTesterKey', config.key);
            setStatus('Configuration saved!', 'success');
        }}

        function switchTab(tab) {{
            document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
            event.target.classList.add('active');

            document.getElementById('chatPanel').style.display = tab === 'chat' ? 'flex' : 'none';
            document.getElementById('demoPanel').style.display = tab === 'demo' ? 'flex' : 'none';
            document.getElementById('demoPanel').classList.toggle('active', tab === 'demo');
        }}

        function setStatus(message, type = '') {{
            const status = document.getElementById('status');
            status.textContent = message;
            status.className = 'status ' + type;
        }}

        function addMessage(content, role) {{
            const messages = document.getElementById('chatMessages');
            const div = document.createElement('div');
            div.className = 'message ' + role;

            // Handle markdown-like formatting
            let formatted = content
                .replace(/\\*\\*(.+?)\\*\\*/g, '<strong>$1</strong>')
                .replace(/\\n/g, '<br>')
                .replace(/`([^`]+)`/g, '<code>$1</code>');

            div.innerHTML = formatted;
            messages.appendChild(div);
            messages.scrollTop = messages.scrollHeight;
        }}

        async function sendMessage(text) {{
            const input = document.getElementById('messageInput');
            const message = text || input.value.trim();
            if (!message) return;

            input.value = '';
            addMessage(message, 'user');
            setStatus('Sending...', 'loading');
            document.getElementById('sendBtn').disabled = true;

            conversationHistory.push({{ role: 'user', content: message }});

            try {{
                let url = config.endpoint;
                if (config.key) {{
                    url += (url.includes('?') ? '&' : '?') + 'code=' + config.key;
                }}

                const response = await fetch(url, {{
                    method: 'POST',
                    headers: {{ 'Content-Type': 'application/json' }},
                    body: JSON.stringify({{
                        user_input: message,
                        conversation_history: conversationHistory
                    }})
                }});

                const data = await response.json();
                const assistantResponse = data.assistant_response || data.error || 'No response';

                addMessage(assistantResponse, 'agent');
                conversationHistory.push({{ role: 'assistant', content: assistantResponse }});
                setStatus('Ready', 'success');

            }} catch (err) {{
                setStatus('Error: ' + err.message, 'error');
                addMessage('Error: ' + err.message, 'agent');
            }}

            document.getElementById('sendBtn').disabled = false;
        }}

        function testAction(actionName) {{
            const prompt = `Test the ${{actionName}} action`;
            sendMessage(prompt);
        }}

        // Demo functions
        function playDemo() {{
            const steps = document.querySelectorAll('.demo-step');
            let i = 0;

            function showNext() {{
                if (i < steps.length) {{
                    steps[i].style.display = 'block';
                    steps[i].scrollIntoView({{ behavior: 'smooth' }});
                    i++;
                    document.getElementById('demoStatus').textContent = `Step ${{i}} of ${{steps.length}}`;
                    setTimeout(showNext, 2000);
                }} else {{
                    document.getElementById('demoStatus').textContent = 'Demo complete!';
                }}
            }}

            // Hide all first
            steps.forEach(s => s.style.display = 'none');
            showNext();
        }}

        function resetDemo() {{
            document.querySelectorAll('.demo-step').forEach(s => s.style.display = 'block');
            document.getElementById('demoStatus').textContent = 'Click "Play Demo" to start';
        }}
    </script>
</body>
</html>'''
        return html


# Usage example
if __name__ == "__main__":
    agent = RAPPAgent()

    # Test discovery preparation
    result = agent.perform(
        action="prepare_discovery_call",
        customer_name="Acme Corp",
        industry="manufacturing"
    )
    print("Prepare Discovery:", json.loads(result)["status"])

    # Test MVP generation
    result = agent.perform(
        action="generate_mvp_poke",
        customer_name="Acme Corp",
        project_name="Inventory Optimizer",
        problem_statement="Manual inventory counts take 4 hours daily"
    )
    print("MVP Poke:", json.loads(result)["status"])

    # Test quality gate
    result = agent.perform(
        action="execute_quality_gate",
        gate="QG1",
        customer_name="Acme Corp",
        input_data={"problemStatements": [{"problem": "Manual data entry"}]}
    )
    print("QG1:", json.loads(result).get("decision", "N/A"))

    # Test pipeline status
    result = agent.perform(
        action="get_pipeline_status",
        customer_name="Acme Corp",
        project_data={"current_step": 3, "completed_steps": [1, 2]}
    )
    print("Status:", json.loads(result)["progress_percent"], "% complete")
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
