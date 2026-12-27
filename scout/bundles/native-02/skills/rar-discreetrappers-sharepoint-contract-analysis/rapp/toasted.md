---
name: "rar-discreetrappers-sharepoint-contract-analysis"
description: "Analyzes recording and entertainment contracts FROM THE LABEL'S PERSPECTIVE. Identifies risks to the label, flags artist-favorable terms, extracts clauses, and generates executive summaries for label decision-makers. Supports PDF, DOCX, and TXT formats."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/sharepoint_contract_analysis_agent", "rar_sha256": "6bfac36ced9e10e89b7a35b6e3a7464d3cc66e4f8832feedbbde899852aa3893", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "Bill Whalen", "tags": ["integrations", "sharepoint", "contracts", "analysis", "legal"]}
---

Agent: ContractAnalysisAgent
Purpose: Analyze, interpret, and summarize contracts stored in Azure File Storage
Data Sources: Azure File Storage (contracts/ folder), Azure OpenAI for analysis
Production Ready: Reads real documents, extracts text, performs AI-powered analysis

Supported formats: PDF, DOCX, TXT
Storage path: contracts/ folder in Azure File Storage

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Action to perform. Use 'full_workup' when user says 'work on' a contract to run comprehensive analysis.",
      "enum": [
        "list_contracts",
        "full_workup",
        "analyze_contract",
        "extract_clauses",
        "summarize_contract",
        "identify_risks",
        "compare_contracts"
      ],
      "type": "string"
    },
    "audience": {
      "description": "Target audience for summary: legal, business, executive",
      "enum": [
        "legal",
        "business",
        "executive"
      ],
      "type": "string"
    },
    "clause_types": {
      "description": "Specific clause types to extract: financial, rights, obligations, termination, exclusivity, territory, duration",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "contract_name": {
      "description": "Name of the contract file in Azure storage (e.g., 'artist_agreement_2026.pdf')",
      "type": "string"
    },
    "contract_name_b": {
      "description": "Second contract name for comparison (used with compare_contracts action)",
      "type": "string"
    },
    "summary_type": {
      "description": "Type of summary: executive (brief), detailed, or legal",
      "enum": [
        "executive",
        "detailed",
        "legal"
      ],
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `sharepoint_contract_analysis_agent.py` and embedded as the fenced Python below (sha256 6bfac36ced9e10e8…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `sharepoint_contract_analysis_agent.py` first:

```bash
python3 sharepoint_contract_analysis_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 sharepoint_contract_analysis_agent.py   # or on stdin
python3 sharepoint_contract_analysis_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/sharepoint_contract_analysis_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/sharepoint_contract_analysis_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/sharepoint_contract_analysis_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Agent: ContractAnalysisAgent
Purpose: Analyze, interpret, and summarize contracts stored in Azure File Storage
Data Sources: Azure File Storage (contracts/ folder), Azure OpenAI for analysis
Production Ready: Reads real documents, extracts text, performs AI-powered analysis

Supported formats: PDF, DOCX, TXT
Storage path: contracts/ folder in Azure File Storage
"""

from __future__ import annotations

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/sharepoint_contract_analysis_agent",
    "version": "1.0.2",
    "display_name": "ContractAnalysis",
    "description": "Analyzes contract documents in Azure File Storage with Azure OpenAI \u2014 clause extraction, risk flagging, and comparison.",
    "author": "Bill Whalen",
    "tags": ["integrations", "sharepoint", "contracts", "analysis", "legal"],
    "category": "integrations",
    "quality_tier": "community",
    "requires_env": ["AZURE_FILES_SHARE_NAME", "AZURE_OPENAI_API_VERSION", "AZURE_OPENAI_DEPLOYMENT_NAME", "AZURE_OPENAI_ENDPOINT", "AZURE_STORAGE_ACCOUNT_NAME"],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════


import json
import logging
import os
import io
import re
from datetime import datetime
from typing import Optional, Dict, List, Any
from agents.basic_agent import BasicAgent

# Document processing imports
# Note: Auto-installation of missing packages is handled globally by function_app.py
# These imports will trigger auto-install if the packages are missing

# PDF support - try pypdf (modern) first, then PyPDF2 (legacy)
PDF_SUPPORT = False
pypdf_module = None

try:
    import pypdf
    pypdf_module = pypdf
    PDF_SUPPORT = True
except ImportError:
    try:
        import PyPDF2
        pypdf_module = PyPDF2
        PDF_SUPPORT = True
    except ImportError:
        logging.warning("PDF support disabled - pypdf/PyPDF2 not available")

# PDF generation support (reportlab)
PDF_GENERATION = False
try:
    from reportlab.lib.pagesizes import letter
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.lib import colors
    from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
    PDF_GENERATION = True
except ImportError:
    logging.warning("PDF generation disabled - reportlab not available")

# DOCX support
DOCX_SUPPORT = False
DocxDocument = None

try:
    from docx import Document as DocxDocument
    DOCX_SUPPORT = True
except ImportError:
    logging.warning("DOCX support disabled - python-docx not available")

# Azure imports
try:
    from azure.identity import DefaultAzureCredential
    from azure.storage.fileshare import ShareFileClient, ShareDirectoryClient, ShareServiceClient
    from openai import AzureOpenAI
    from azure.identity import get_bearer_token_provider
    AZURE_SUPPORT = True
except ImportError as e:
    AZURE_SUPPORT = False
    logging.warning(f"Azure SDK not fully installed: {e}")


class ContractAnalysisAgent(BasicAgent):
    """
    Production contract analysis agent that reads documents from Azure File Storage
    and uses Azure OpenAI to extract clauses, generate summaries, and identify risks.

    Storage Structure:
        contracts/           - Root folder for all contracts
        contracts/templates/ - Standard contract templates for comparison
        contracts/analysis/  - Stored analysis results (optional)

    Supported Actions:
        - list_contracts: List available contracts in storage
        - analyze_contract: Full analysis with all extractions
        - extract_clauses: Extract specific clause categories
        - summarize_contract: Generate executive summary
        - identify_risks: Compare against standard terms
        - compare_contracts: Compare two contracts side-by-side
    """

    def __init__(self):
        self.name = 'ContractAnalysis'
        self.metadata = {
            "name": self.name,
            "description": "Analyzes recording and entertainment contracts FROM THE LABEL'S PERSPECTIVE. Identifies risks to the label, flags artist-favorable terms, extracts clauses, and generates executive summaries for label decision-makers. Supports PDF, DOCX, and TXT formats.",
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "description": "Action to perform. Use 'full_workup' when user says 'work on' a contract to run comprehensive analysis.",
                        "enum": [
                            "list_contracts",
                            "full_workup",
                            "analyze_contract",
                            "extract_clauses",
                            "summarize_contract",
                            "identify_risks",
                            "compare_contracts"
                        ]
                    },
                    "contract_name": {
                        "type": "string",
                        "description": "Name of the contract file in Azure storage (e.g., 'artist_agreement_2026.pdf')"
                    },
                    "contract_name_b": {
                        "type": "string",
                        "description": "Second contract name for comparison (used with compare_contracts action)"
                    },
                    "clause_types": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Specific clause types to extract: financial, rights, obligations, termination, exclusivity, territory, duration"
                    },
                    "summary_type": {
                        "type": "string",
                        "description": "Type of summary: executive (brief), detailed, or legal",
                        "enum": ["executive", "detailed", "legal"]
                    },
                    "audience": {
                        "type": "string",
                        "description": "Target audience for summary: legal, business, executive",
                        "enum": ["legal", "business", "executive"]
                    }
                },
                "required": ["action"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)

        # Initialize Azure clients
        self.storage_account = os.environ.get('AZURE_STORAGE_ACCOUNT_NAME', 'stov4bzgynnlvii')
        self.share_name = os.environ.get('AZURE_FILES_SHARE_NAME', 'azfrapp-ov4bzgynnlviiov4bzgynnlvii')
        self.contracts_folder = 'contracts'

        # Initialize OpenAI client
        self.openai_client = None
        self.deployment_name = os.environ.get('AZURE_OPENAI_DEPLOYMENT_NAME', 'gpt-5.1-chat')
        self._init_openai_client()

    def _init_openai_client(self):
        """Initialize Azure OpenAI client with managed identity."""
        try:
            endpoint = os.environ.get('AZURE_OPENAI_ENDPOINT')
            if not endpoint:
                logging.warning("AZURE_OPENAI_ENDPOINT not set")
                return

            credential = DefaultAzureCredential()
            token_provider = get_bearer_token_provider(
                credential,
                "https://cognitiveservices.azure.com/.default"
            )

            self.openai_client = AzureOpenAI(
                azure_endpoint=endpoint,
                azure_ad_token_provider=token_provider,
                api_version=os.environ.get('AZURE_OPENAI_API_VERSION', '2025-01-01-preview')
            )
            logging.info("ContractAnalysisAgent: OpenAI client initialized")
        except Exception as e:
            logging.error(f"Failed to initialize OpenAI client: {e}")

    def _get_share_service_client(self) -> Optional[ShareServiceClient]:
        """Get Azure File Share service client."""
        try:
            credential = DefaultAzureCredential()
            account_url = f"https://{self.storage_account}.file.core.windows.net"
            return ShareServiceClient(
                account_url=account_url,
                credential=credential,
                token_intent="backup"  # Required for token-based auth
            )
        except Exception as e:
            logging.error(f"Failed to create share service client: {e}")
            return None

    def _list_files_in_folder(self, folder_path: str = None) -> List[Dict]:
        """List all files in the contracts folder."""
        try:
            service_client = self._get_share_service_client()
            if not service_client:
                return []

            share_client = service_client.get_share_client(self.share_name)
            target_folder = folder_path or self.contracts_folder

            try:
                directory_client = share_client.get_directory_client(target_folder)
                files = []

                for item in directory_client.list_directories_and_files():
                    if not item.get('is_directory', False):
                        file_name = item['name']
                        # Get file properties
                        file_client = directory_client.get_file_client(file_name)
                        props = file_client.get_file_properties()

                        files.append({
                            "name": file_name,
                            "size_kb": round(props.size / 1024, 2),
                            "last_modified": props.last_modified.isoformat() if props.last_modified else None,
                            "path": f"{target_folder}/{file_name}"
                        })

                return files
            except Exception as e:
                if "ResourceNotFound" in str(e):
                    logging.info(f"Folder {target_folder} does not exist, will be created on first upload")
                    return []
                raise

        except Exception as e:
            logging.error(f"Error listing files: {e}")
            return []

    def _read_file_content(self, file_path: str) -> Optional[bytes]:
        """Read file content from Azure File Storage."""
        try:
            service_client = self._get_share_service_client()
            if not service_client:
                return None

            share_client = service_client.get_share_client(self.share_name)
            file_client = share_client.get_file_client(file_path)

            download = file_client.download_file()
            return download.readall()

        except Exception as e:
            logging.error(f"Error reading file {file_path}: {e}")
            return None

    def _write_file_content(self, file_path: str, content: str) -> bool:
        """Write content to Azure File Storage."""
        try:
            service_client = self._get_share_service_client()
            if not service_client:
                return False

            share_client = service_client.get_share_client(self.share_name)

            # Ensure directory exists
            dir_path = '/'.join(file_path.split('/')[:-1])
            if dir_path:
                try:
                    dir_client = share_client.get_directory_client(dir_path)
                    dir_client.create_directory()
                except Exception:
                    pass  # Directory may already exist

            file_client = share_client.get_file_client(file_path)
            content_bytes = content.encode('utf-8')
            file_client.upload_file(content_bytes)

            logging.info(f"Successfully wrote file: {file_path}")
            return True

        except Exception as e:
            logging.error(f"Error writing file {file_path}: {e}")
            return False

    def _generate_download_url(self, file_path: str) -> str:
        """Generate a download URL for the file.

        Note: This storage account uses Entra ID authentication only (shared key access disabled).
        The returned URL requires authentication to access. Users can:
        1. Open in Azure Portal to download
        2. Use Azure Storage Explorer with their credentials
        3. Access via authenticated API calls
        """
        account_url = f"https://{self.storage_account}.file.core.windows.net"
        file_url = f"{account_url}/{self.share_name}/{file_path}"
        return file_url

    def _save_analysis_report(self, contract_name: str, analysis_data: Dict) -> Dict:
        """Save analysis report as professional PDF and return download info."""
        try:
            # Generate report filename
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            base_name = contract_name.rsplit('.', 1)[0]  # Remove extension
            report_name = f"{base_name}_analysis_{timestamp}.pdf"
            report_path = f"contracts/analysis/{report_name}"

            # Generate PDF report
            if PDF_GENERATION:
                pdf_bytes = self._generate_pdf_report(contract_name, analysis_data)
                if pdf_bytes:
                    # Write PDF to storage
                    if self._write_file_bytes(report_path, pdf_bytes):
                        download_url = self._generate_download_url(report_path)
                        return {
                            "saved": True,
                            "format": "PDF",
                            "report_name": report_name,
                            "report_path": report_path,
                            "download_url": download_url,
                            "size_kb": round(len(pdf_bytes) / 1024, 2)
                        }

            # Fallback to JSON if PDF generation fails
            report_name = f"{base_name}_analysis_{timestamp}.json"
            report_path = f"contracts/analysis/{report_name}"
            report_content = json.dumps(analysis_data, indent=2, default=str)

            if self._write_file_content(report_path, report_content):
                download_url = self._generate_download_url(report_path)
                return {
                    "saved": True,
                    "format": "JSON",
                    "report_name": report_name,
                    "report_path": report_path,
                    "download_url": download_url,
                    "size_kb": round(len(report_content) / 1024, 2)
                }
            else:
                return {"saved": False, "error": "Failed to write file"}

        except Exception as e:
            logging.error(f"Error saving analysis report: {e}")
            return {"saved": False, "error": str(e)}

    def _write_file_bytes(self, file_path: str, content: bytes) -> bool:
        """Write binary content to Azure File Storage."""
        try:
            service_client = self._get_share_service_client()
            if not service_client:
                return False

            share_client = service_client.get_share_client(self.share_name)

            # Ensure directory exists
            dir_path = '/'.join(file_path.split('/')[:-1])
            if dir_path:
                try:
                    dir_client = share_client.get_directory_client(dir_path)
                    dir_client.create_directory()
                except Exception:
                    pass  # Directory may already exist

            file_client = share_client.get_file_client(file_path)
            file_client.upload_file(content)

            logging.info(f"Successfully wrote binary file: {file_path}")
            return True

        except Exception as e:
            logging.error(f"Error writing binary file {file_path}: {e}")
            return False

    def _generate_pdf_report(self, contract_name: str, analysis_data: Dict) -> Optional[bytes]:
        """Generate a professional PDF analysis report."""
        if not PDF_GENERATION:
            return None

        try:
            # === DEBUG LOGGING: Dump structure of all data sections ===
            logging.info("=" * 60)
            logging.info("PDF GENERATION - DATA STRUCTURE ANALYSIS")
            logging.info("=" * 60)

            # Check executive_summary
            exec_summary = analysis_data.get('executive_summary', {})
            if isinstance(exec_summary, dict):
                logging.info(f"executive_summary keys: {list(exec_summary.keys())}")
                if exec_summary.get('parse_error'):
                    logging.error(f"executive_summary has PARSE ERROR")
                logging.info(f"  - summary length: {len(exec_summary.get('summary', ''))}")
                logging.info(f"  - risk_level: {exec_summary.get('risk_level', 'MISSING')}")
                logging.info(f"  - key_points count: {len(exec_summary.get('key_points', []))}")
            else:
                logging.error(f"executive_summary is NOT a dict: {type(exec_summary)}")

            # Check risk_assessment
            risk_assessment = analysis_data.get('risk_assessment', {})
            if isinstance(risk_assessment, dict):
                logging.info(f"risk_assessment keys: {list(risk_assessment.keys())}")
                if risk_assessment.get('parse_error'):
                    logging.error(f"risk_assessment has PARSE ERROR - raw: {risk_assessment.get('raw_analysis', '')[:500]}")
                logging.info(f"  - overall_risk_level: {risk_assessment.get('overall_risk_level', 'MISSING')}")
                logging.info(f"  - risk_score: {risk_assessment.get('risk_score', 'MISSING')}")
                logging.info(f"  - risks count: {len(risk_assessment.get('risks', []))}")
                logging.info(f"  - summary length: {len(risk_assessment.get('summary', ''))}")
            else:
                logging.error(f"risk_assessment is NOT a dict: {type(risk_assessment)}")

            # Check full_analysis
            full_analysis = analysis_data.get('full_analysis', {})
            if isinstance(full_analysis, dict):
                logging.info(f"full_analysis keys: {list(full_analysis.keys())}")
                if full_analysis.get('parse_error'):
                    logging.error(f"full_analysis has PARSE ERROR - raw: {full_analysis.get('raw_analysis', '')[:500]}")
                logging.info(f"  - contract_type: {full_analysis.get('contract_type', 'MISSING')}")
                logging.info(f"  - parties count: {len(full_analysis.get('parties', []))}")
                logging.info(f"  - financial_terms keys: {list(full_analysis.get('financial_terms', {}).keys()) if isinstance(full_analysis.get('financial_terms'), dict) else 'NOT DICT'}")
            else:
                logging.error(f"full_analysis is NOT a dict: {type(full_analysis)}")

            # Check extracted_clauses
            extracted_clauses = analysis_data.get('extracted_clauses', {})
            if isinstance(extracted_clauses, dict):
                logging.info(f"extracted_clauses keys: {list(extracted_clauses.keys())}")
                if extracted_clauses.get('parse_error'):
                    logging.error(f"extracted_clauses has PARSE ERROR")

            logging.info("=" * 60)

            # Create PDF in memory
            buffer = io.BytesIO()
            doc = SimpleDocTemplate(
                buffer,
                pagesize=letter,
                leftMargin=0.75*inch,
                rightMargin=0.75*inch,
                topMargin=0.75*inch,
                bottomMargin=0.75*inch
            )

            # Define styles
            styles = getSampleStyleSheet()
            title_style = ParagraphStyle(
                'CustomTitle',
                parent=styles['Heading1'],
                fontSize=20,
                spaceAfter=20,
                alignment=TA_CENTER,
                textColor=colors.HexColor('#1a365d')
            )
            heading_style = ParagraphStyle(
                'CustomHeading',
                parent=styles['Heading2'],
                fontSize=14,
                spaceBefore=20,
                spaceAfter=10,
                textColor=colors.HexColor('#2c5282')
            )
            subheading_style = ParagraphStyle(
                'CustomSubHeading',
                parent=styles['Heading3'],
                fontSize=12,
                spaceBefore=12,
                spaceAfter=6,
                textColor=colors.HexColor('#4a5568')
            )
            body_style = ParagraphStyle(
                'CustomBody',
                parent=styles['Normal'],
                fontSize=10,
                spaceAfter=8,
                leading=14,
                alignment=TA_JUSTIFY
            )
            bullet_style = ParagraphStyle(
                'CustomBullet',
                parent=styles['Normal'],
                fontSize=10,
                spaceAfter=4,
                leftIndent=20,
                bulletIndent=10
            )
            risk_high = ParagraphStyle(
                'RiskHigh',
                parent=styles['Normal'],
                fontSize=12,
                textColor=colors.HexColor('#c53030'),
                spaceAfter=8
            )
            risk_medium = ParagraphStyle(
                'RiskMedium',
                parent=styles['Normal'],
                fontSize=12,
                textColor=colors.HexColor('#dd6b20'),
                spaceAfter=8
            )
            risk_low = ParagraphStyle(
                'RiskLow',
                parent=styles['Normal'],
                fontSize=12,
                textColor=colors.HexColor('#38a169'),
                spaceAfter=8
            )

            story = []

            # Title
            story.append(Paragraph("CONTRACT ANALYSIS REPORT", title_style))
            story.append(Spacer(1, 0.1*inch))

            # Contract info header
            story.append(Paragraph(f"<b>Contract:</b> {contract_name}", body_style))
            story.append(Paragraph(f"<b>Analysis Date:</b> {analysis_data.get('analyzed_at', datetime.now().isoformat())}", body_style))
            story.append(Spacer(1, 0.2*inch))

            # Horizontal line
            story.append(Table([['']], colWidths=[7*inch], rowHeights=[2]))
            story[-1].setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#2c5282'))]))
            story.append(Spacer(1, 0.2*inch))

            # Executive Summary Section
            exec_summary = analysis_data.get('executive_summary', {})
            if exec_summary:
                story.append(Paragraph("EXECUTIVE SUMMARY", heading_style))

                if isinstance(exec_summary, dict):
                    summary_text = exec_summary.get('summary', '')
                    if summary_text:
                        # Use larger max_length for executive summary - don't truncate
                        story.append(Paragraph(self._clean_text(summary_text, max_length=2000), body_style))

                    # Risk Level Box
                    risk_level = exec_summary.get('risk_level', 'unknown').upper()
                    risk_style = risk_high if risk_level == 'HIGH' else (risk_medium if risk_level == 'MEDIUM' else risk_low)
                    story.append(Spacer(1, 0.1*inch))
                    story.append(Paragraph(f"<b>Overall Risk Level: {risk_level}</b>", risk_style))

                    # Key Points
                    key_points = exec_summary.get('key_points', [])
                    if key_points:
                        story.append(Paragraph("<b>Key Points:</b>", subheading_style))
                        for point in key_points[:10]:  # Limit to 10 points
                            if isinstance(point, dict):
                                # Format dict with point and clickable ref
                                point_text = point.get('point', '')
                                point_ref = point.get('ref', '')
                                clickable_ref = self._format_clickable_ref(point_ref, analysis_data.get('_contract_text', '')) if point_ref else ""
                                formatted = f"{self._clean_text(point_text, max_length=300)} {clickable_ref}"
                            else:
                                formatted = self._clean_text(str(point), max_length=300)
                            story.append(Paragraph(f"* {formatted}", bullet_style))

                    # Recommendation
                    recommendation = exec_summary.get('recommendation', '')
                    if recommendation:
                        story.append(Spacer(1, 0.1*inch))
                        story.append(Paragraph(f"<b>Recommendation:</b> {self._clean_text(recommendation, max_length=1000)}", body_style))

            story.append(PageBreak())

            # Risk Assessment Section
            risk_assessment = analysis_data.get('risk_assessment', {})
            story.append(Paragraph("RISK ASSESSMENT", heading_style))

            if isinstance(risk_assessment, dict):
                # Check for parse error
                if risk_assessment.get('parse_error'):
                    story.append(Paragraph(
                        "<b><font color='red'>Warning: Risk assessment data extraction encountered issues.</font></b>",
                        body_style
                    ))
                    # Show raw analysis if available
                    raw_analysis = risk_assessment.get('raw_analysis', '')
                    if raw_analysis and len(raw_analysis) > 50:
                        story.append(Paragraph("<b>Raw Analysis Output:</b>", subheading_style))
                        # Show first 2000 chars of raw analysis
                        story.append(Paragraph(self._clean_text(raw_analysis[:2000], max_length=2000), body_style))
                else:
                    # Overall risk
                    overall_risk = risk_assessment.get('overall_risk_level', 'Unknown').upper()
                    risk_score = risk_assessment.get('risk_score', 'N/A')
                    risk_style = risk_high if overall_risk == 'HIGH' else (risk_medium if overall_risk == 'MEDIUM' else risk_low)
                    story.append(Paragraph(f"<b>Risk Level: {overall_risk} | Score: {risk_score}/100</b>", risk_style))

                    # Summary
                    risk_summary = risk_assessment.get('summary', '')
                    if risk_summary:
                        story.append(Paragraph(self._clean_text(risk_summary, max_length=1000), body_style))
                    else:
                        story.append(Paragraph("<i>No risk summary available.</i>", body_style))

                    # Individual risks
                    risks = risk_assessment.get('risks', [])
                    if risks:
                        story.append(Paragraph("<b>Identified Risks:</b>", subheading_style))

                        # Create table cell style for wrapping text
                        cell_style = ParagraphStyle(
                            'CellStyle',
                            parent=styles['Normal'],
                            fontSize=8,
                            leading=10,
                            spaceAfter=0
                        )
                        header_cell_style = ParagraphStyle(
                            'HeaderCellStyle',
                            parent=styles['Normal'],
                            fontSize=9,
                            leading=11,
                            textColor=colors.white,
                            fontName='Helvetica-Bold'
                        )

                        # Build header row with Paragraphs
                        risk_data = [[
                            Paragraph('Category', header_cell_style),
                            Paragraph('Severity', header_cell_style),
                            Paragraph('Description', header_cell_style)
                        ]]

                        for risk in risks[:10]:  # Limit to 10 risks
                            if isinstance(risk, dict):
                                desc_text = self._clean_text(risk.get('description', 'N/A'), max_length=300)
                                risk_data.append([
                                    Paragraph(risk.get('category', 'N/A'), cell_style),
                                    Paragraph(risk.get('severity', 'N/A').upper(), cell_style),
                                    Paragraph(desc_text, cell_style)
                                ])

                        if len(risk_data) > 1:
                            # Adjusted widths: Category 1", Severity 0.7", Description 5"
                            risk_table = Table(risk_data, colWidths=[1*inch, 0.7*inch, 5*inch])
                            risk_table.setStyle(TableStyle([
                                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#2c5282')),
                                ('FONTSIZE', (0, 0), (-1, -1), 8),
                                ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
                                ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                                ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
                                ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#f7fafc')]),
                                ('TOPPADDING', (0, 0), (-1, -1), 4),
                                ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
                                ('LEFTPADDING', (0, 0), (-1, -1), 4),
                                ('RIGHTPADDING', (0, 0), (-1, -1), 4),
                            ]))
                            story.append(risk_table)
                    else:
                        story.append(Paragraph("<i>No individual risks identified.</i>", body_style))

                    # Artist-favorable terms from risk assessment
                    artist_favorable = risk_assessment.get('artist_favorable_terms', [])
                    if artist_favorable:
                        story.append(Spacer(1, 0.15*inch))
                        story.append(Paragraph("<b>Artist-Favorable Terms (Label Concerns):</b>", subheading_style))
                        for term in artist_favorable[:6]:
                            if isinstance(term, dict):
                                term_text = term.get('term', 'N/A')
                                label_impact = term.get('label_impact', '')
                                ref = term.get('ref', '')
                                impact_text = f" - {label_impact}" if label_impact else ""
                                ref_text = f" (Ref: {ref})" if ref else ""
                                story.append(Paragraph(f"* {self._clean_text(str(term_text))}{impact_text}{ref_text}", bullet_style))

                    # Negotiation points
                    negotiation = risk_assessment.get('negotiation_points', risk_assessment.get('negotiation_priorities', []))
                    if negotiation:
                        story.append(Spacer(1, 0.15*inch))
                        story.append(Paragraph("<b>Recommended Negotiation Points:</b>", subheading_style))
                        for point in negotiation[:8]:
                            if isinstance(point, dict):
                                priority_text = point.get('priority', point.get('point', str(point)))
                                ref = point.get('ref', '')
                                ref_text = f" (Ref: {ref})" if ref else ""
                                story.append(Paragraph(f"* {self._clean_text(str(priority_text))}{ref_text}", bullet_style))
                            else:
                                story.append(Paragraph(f"* {self._clean_text(str(point))}", bullet_style))

                    # Deal breakers
                    deal_breakers = risk_assessment.get('deal_breakers', [])
                    if deal_breakers:
                        story.append(Spacer(1, 0.15*inch))
                        story.append(Paragraph("<b>Potential Deal Breakers:</b>", subheading_style))
                        for item in deal_breakers[:5]:
                            if isinstance(item, dict):
                                issue = item.get('issue', 'N/A')
                                ref = item.get('ref', '')
                                ref_text = f" (Ref: {ref})" if ref else ""
                                story.append(Paragraph(f"* {self._clean_text(str(issue))}{ref_text}", bullet_style))
                            else:
                                story.append(Paragraph(f"* {self._clean_text(str(item))}", bullet_style))
            else:
                story.append(Paragraph("<i>Risk assessment data not available.</i>", body_style))

            story.append(PageBreak())

            # Full Analysis Section
            full_analysis = analysis_data.get('full_analysis', {})
            logging.info(f"PDF Generation - full_analysis keys: {list(full_analysis.keys()) if isinstance(full_analysis, dict) else 'NOT DICT'}")

            story.append(Paragraph("DETAILED CONTRACT ANALYSIS", heading_style))

            if isinstance(full_analysis, dict):
                # Check for parse error
                if full_analysis.get('parse_error'):
                    story.append(Paragraph(
                        "<b><font color='red'>Warning: Detailed analysis data extraction encountered issues.</font></b>",
                        body_style
                    ))
                    # Show raw analysis if available
                    raw_analysis = full_analysis.get('raw_analysis', '')
                    if raw_analysis and len(raw_analysis) > 50:
                        story.append(Paragraph("<b>Raw Analysis Output:</b>", subheading_style))
                        # Show first 3000 chars of raw analysis
                        story.append(Paragraph(self._clean_text(raw_analysis[:3000], max_length=3000), body_style))
                else:
                    # Contract Type
                    contract_type = full_analysis.get('contract_type', 'Not identified')
                    logging.info(f"PDF Generation - contract_type: {contract_type}")
                    story.append(Paragraph(f"<b>Contract Type:</b> {contract_type}", body_style))

                    # Get contract text for snippets
                    contract_text = analysis_data.get('_contract_text', '')
                    logging.info(f"PDF Generation - contract_text length: {len(contract_text) if contract_text else 0}")

                    # Parties
                    parties = full_analysis.get('parties', [])
                    logging.info(f"PDF Generation - parties count: {len(parties) if parties else 0}")
                    if parties:
                        story.append(Paragraph("<b>Parties:</b>", subheading_style))
                        for party in parties:
                            if isinstance(party, dict):
                                try:
                                    party_ref = party.get('ref', '')
                                    clickable_ref = self._format_clickable_ref(party_ref, contract_text) if party_ref else ""
                                    story.append(Paragraph(f"* {party.get('name', 'N/A')} - {party.get('role', 'N/A')} {clickable_ref}", bullet_style))
                                except Exception as e:
                                    logging.error(f"Error rendering party: {e}")
                                    story.append(Paragraph(f"* {party.get('name', 'N/A')} - {party.get('role', 'N/A')}", bullet_style))

                    # Term - handle both string and dict formats
                    term = full_analysis.get('term_duration', '')
                    if term:
                        if isinstance(term, dict):
                            term_val = term.get('value', 'N/A')
                            term_ref = term.get('ref', '')
                            clickable_ref = self._format_clickable_ref(term_ref, contract_text) if term_ref else ""
                            story.append(Paragraph(f"<b>Term:</b> {self._clean_text(str(term_val))} {clickable_ref}", body_style))
                        else:
                            story.append(Paragraph(f"<b>Term:</b> {self._clean_text(str(term))}", body_style))

                    # Effective Date
                    effective_date = full_analysis.get('effective_date', {})
                    if effective_date and isinstance(effective_date, dict):
                        date_val = effective_date.get('value', '')
                        if date_val:
                            date_ref = effective_date.get('ref', '')
                            clickable_ref = self._format_clickable_ref(date_ref, contract_text) if date_ref else ""
                            story.append(Paragraph(f"<b>Effective Date:</b> {self._clean_text(str(date_val))} {clickable_ref}", body_style))

                    # Financial Terms
                    financial = full_analysis.get('financial_terms', {})
                    if financial and isinstance(financial, dict):
                        story.append(Paragraph("<b>Financial Terms:</b>", subheading_style))
                        # Use the formatter for complex nested values
                        if financial.get('advances'):
                            formatted_advances = self._format_value_for_pdf(financial.get('advances'))
                            story.append(Paragraph(f"* Advances: {formatted_advances}", bullet_style))
                        if financial.get('royalty_rates'):
                            formatted_royalties = self._format_value_for_pdf(financial.get('royalty_rates'))
                            story.append(Paragraph(f"* Royalty Rates: {formatted_royalties}", bullet_style))
                        if financial.get('payment_schedule'):
                            formatted_schedule = self._format_value_for_pdf(financial.get('payment_schedule'))
                            story.append(Paragraph(f"* Payment Schedule: {formatted_schedule}", bullet_style))
                        if financial.get('label_investment'):
                            formatted_investment = self._format_value_for_pdf(financial.get('label_investment'))
                            story.append(Paragraph(f"* Label Investment: {formatted_investment}", bullet_style))
                        if financial.get('recoupment_terms'):
                            formatted_recoup = self._format_value_for_pdf(financial.get('recoupment_terms'))
                            story.append(Paragraph(f"* Recoupment: {formatted_recoup}", bullet_style))

                    # Rights Secured (AI returns 'rights_secured' not 'rights_granted')
                    rights = full_analysis.get('rights_secured', []) or full_analysis.get('rights_granted', [])
                    if rights:
                        story.append(Paragraph("<b>Rights Secured:</b>", subheading_style))
                        for right in rights[:8]:
                            if isinstance(right, dict):
                                exclusivity = "Exclusive" if right.get('exclusivity') else "Non-exclusive"
                                right_desc = right.get('right', '') or right.get('description', 'N/A')
                                scope = right.get('scope', '')
                                duration = right.get('duration', '')
                                ref = right.get('ref', '')

                                details = [f"{exclusivity}"]
                                if scope:
                                    details.append(f"Territory: {scope}")
                                if duration:
                                    details.append(f"Duration: {duration}")

                                clickable_ref = self._format_clickable_ref(ref, contract_text) if ref else ""
                                story.append(Paragraph(
                                    f"* {self._clean_text(str(right_desc))} ({', '.join(details)}) {clickable_ref}",
                                    bullet_style
                                ))

                    # Artist Obligations
                    artist_obligations = full_analysis.get('artist_obligations', [])
                    if artist_obligations:
                        story.append(Paragraph("<b>Artist Obligations:</b>", subheading_style))
                        for obligation in artist_obligations[:6]:
                            if isinstance(obligation, dict):
                                obl_text = obligation.get('obligation', 'N/A')
                                deadline = obligation.get('deadline', '')
                                ref = obligation.get('ref', '')

                                deadline_text = f" (Deadline: {deadline})" if deadline else ""
                                clickable_ref = self._format_clickable_ref(ref, contract_text) if ref else ""
                                story.append(Paragraph(
                                    f"* {self._clean_text(str(obl_text))}{deadline_text} {clickable_ref}",
                                    bullet_style
                                ))

                    # Label Obligations
                    label_obligations = full_analysis.get('label_obligations', [])
                    if label_obligations:
                        story.append(Paragraph("<b>Label Obligations:</b>", subheading_style))
                        for obligation in label_obligations[:6]:
                            if isinstance(obligation, dict):
                                obl_text = obligation.get('obligation', 'N/A')
                                impact = obligation.get('financial_impact', '')
                                ref = obligation.get('ref', '')

                                impact_text = f" (Cost: {impact})" if impact else ""
                                clickable_ref = self._format_clickable_ref(ref, contract_text) if ref else ""
                                story.append(Paragraph(
                                    f"* {self._clean_text(str(obl_text))}{impact_text} {clickable_ref}",
                                    bullet_style
                                ))

                    # Label Protections
                    protections = full_analysis.get('label_protections', [])
                    if protections:
                        story.append(Paragraph("<b>Label Protections:</b>", subheading_style))
                        for protection in protections[:6]:
                            if isinstance(protection, dict):
                                clause = protection.get('clause', 'N/A')
                                ref = protection.get('ref', '')
                                clickable_ref = self._format_clickable_ref(ref, contract_text) if ref else ""
                                story.append(Paragraph(f"* {self._clean_text(str(clause))} {clickable_ref}", bullet_style))

                    # Termination Clauses
                    termination = full_analysis.get('termination_clauses', [])
                    if termination:
                        story.append(Paragraph("<b>Termination Provisions:</b>", subheading_style))
                        for term_clause in termination[:6]:
                            if isinstance(term_clause, dict):
                                trigger = term_clause.get('trigger', 'N/A')
                                who = term_clause.get('who_can_trigger', '')
                                impact = term_clause.get('label_impact', '')
                                ref = term_clause.get('ref', '')

                                who_text = f" (By: {who})" if who else ""
                                clickable_ref = self._format_clickable_ref(ref, contract_text) if ref else ""
                                story.append(Paragraph(
                                    f"* {self._clean_text(str(trigger))}{who_text} {clickable_ref}",
                                    bullet_style
                                ))

                    # Artist-Favorable Terms (risks to label)
                    artist_favorable = full_analysis.get('artist_favorable_terms', [])
                    if artist_favorable:
                        story.append(Paragraph("<b>Artist-Favorable Terms (Label Concerns):</b>", subheading_style))
                        for term in artist_favorable[:5]:
                            if isinstance(term, dict):
                                term_desc = term.get('term', 'N/A')
                                concern = term.get('concern', '')
                                ref = term.get('ref', '')

                                concern_text = f" - {concern}" if concern else ""
                                clickable_ref = self._format_clickable_ref(ref, contract_text) if ref else ""
                                story.append(Paragraph(
                                    f"* {self._clean_text(str(term_desc))}{concern_text} {clickable_ref}",
                                    bullet_style
                                ))

                    # Overall Assessment
                    assessment = full_analysis.get('overall_assessment', '')
                    if assessment:
                        story.append(Spacer(1, 0.15*inch))
                        story.append(Paragraph("<b>Overall Assessment:</b>", subheading_style))
                        story.append(Paragraph(self._clean_text(str(assessment)), body_style))
            else:
                story.append(Paragraph("<i>Detailed analysis data not available or could not be parsed.</i>", body_style))

            # SOURCE CONTRACT SECTION - Appended with page anchors for clickable references
            contract_text = analysis_data.get('_contract_text', '')
            if contract_text:
                story.append(PageBreak())
                story.append(Paragraph("SOURCE CONTRACT", heading_style))
                story.append(Paragraph(
                    "<i>The original contract text is included below. Click any page reference in the analysis above to jump directly to that location.</i>",
                    body_style
                ))
                story.append(Spacer(1, 0.2*inch))

                # Style for contract text (smaller, monospace-like)
                contract_style = ParagraphStyle(
                    'ContractText',
                    parent=styles['Normal'],
                    fontSize=9,
                    spaceAfter=6,
                    leading=12,
                    leftIndent=10,
                    rightIndent=10
                )

                # Split contract by page markers and create anchors
                # Look for [PAGE N] markers in the text
                page_pattern = re.compile(r'\[PAGE\s*(\d+)\]', re.IGNORECASE)

                # Split text by page markers, keeping the markers
                parts = page_pattern.split(contract_text)

                if len(parts) > 1:
                    # We have page markers
                    current_page = None
                    for i, part in enumerate(parts):
                        if i % 2 == 1:  # This is a page number
                            current_page = part
                            # Create anchor for this page
                            anchor_name = f"contract_page_{current_page}"
                            story.append(Spacer(1, 0.15*inch))
                            # Page header with anchor
                            story.append(Paragraph(
                                f'<a name="{anchor_name}"/><b>--- PAGE {current_page} ---</b>',
                                subheading_style
                            ))
                        else:
                            # This is content
                            if part.strip():
                                # Clean and split into paragraphs
                                paragraphs = part.strip().split('\n\n')
                                for para in paragraphs:
                                    if para.strip():
                                        clean_para = self._clean_text(para.strip(), max_length=2000)
                                        if clean_para:
                                            story.append(Paragraph(clean_para, contract_style))
                else:
                    # No page markers - create anchors for every ~2000 chars as "pages"
                    chunk_size = 2000
                    chunks = [contract_text[i:i+chunk_size] for i in range(0, len(contract_text), chunk_size)]
                    for page_num, chunk in enumerate(chunks, 1):
                        anchor_name = f"contract_page_{page_num}"
                        story.append(Spacer(1, 0.15*inch))
                        story.append(Paragraph(
                            f'<a name="{anchor_name}"/><b>--- PAGE {page_num} ---</b>',
                            subheading_style
                        ))
                        clean_chunk = self._clean_text(chunk.strip(), max_length=2500)
                        if clean_chunk:
                            story.append(Paragraph(clean_chunk, contract_style))

            # Footer
            story.append(Spacer(1, 0.5*inch))
            story.append(Table([['']], colWidths=[7*inch], rowHeights=[2]))
            story[-1].setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#2c5282'))]))
            story.append(Spacer(1, 0.1*inch))

            footer_style = ParagraphStyle(
                'Footer',
                parent=styles['Normal'],
                fontSize=8,
                textColor=colors.grey,
                alignment=TA_CENTER
            )
            story.append(Paragraph(
                f"Generated by ContractAnalysis Agent | {datetime.now().strftime('%B %d, %Y at %I:%M %p')}",
                footer_style
            ))
            story.append(Paragraph(
                "This analysis is for informational purposes only and does not constitute legal advice.",
                footer_style
            ))

            # Build PDF
            doc.build(story)
            pdf_bytes = buffer.getvalue()
            buffer.close()

            logging.info(f"Generated PDF report: {len(pdf_bytes)} bytes")
            return pdf_bytes

        except Exception as e:
            logging.error(f"Error generating PDF report: {e}")
            return None

    def _clean_text(self, text: str, max_length: int = 500) -> str:
        """Clean text for PDF rendering - escape special characters and normalize Unicode."""
        if not text:
            return ""
        text = str(text)

        # Normalize Unicode characters that don't render in standard PDF fonts
        unicode_replacements = {
            '\u2011': '-',   # Non-breaking hyphen → regular hyphen
            '\u2010': '-',   # Hyphen → regular hyphen
            '\u2012': '-',   # Figure dash → regular hyphen
            '\u2013': '-',   # En-dash → regular hyphen
            '\u2014': '-',   # Em-dash → regular hyphen
            '\u2015': '-',   # Horizontal bar → regular hyphen
            '\u2018': "'",   # Left single quote → apostrophe
            '\u2019': "'",   # Right single quote → apostrophe
            '\u201a': "'",   # Single low quote → apostrophe
            '\u201b': "'",   # Single high-reversed quote → apostrophe
            '\u201c': '"',   # Left double quote → regular quote
            '\u201d': '"',   # Right double quote → regular quote
            '\u201e': '"',   # Double low quote → regular quote
            '\u201f': '"',   # Double high-reversed quote → regular quote
            '\u2022': '*',   # Bullet → asterisk
            '\u2023': '>',   # Triangular bullet → greater than
            '\u2024': '.',   # One dot leader → period
            '\u2025': '..',  # Two dot leader → two periods
            '\u2026': '...', # Ellipsis → three periods
            '\u2027': '-',   # Hyphenation point → hyphen
            '\u2032': "'",   # Prime → apostrophe
            '\u2033': '"',   # Double prime → quote
            '\u2039': '<',   # Single left angle quote
            '\u203a': '>',   # Single right angle quote
            '\u00ab': '<<',  # Left double angle quote
            '\u00bb': '>>',  # Right double angle quote
            '\u00a0': ' ',   # Non-breaking space → regular space
            '\u200b': '',    # Zero-width space → remove
            '\u200c': '',    # Zero-width non-joiner → remove
            '\u200d': '',    # Zero-width joiner → remove
            '\ufeff': '',    # BOM → remove
            '\u00b7': '*',   # Middle dot → asterisk
            '\u2212': '-',   # Minus sign → hyphen
            '\u00d7': 'x',   # Multiplication sign → x
            '\u00f7': '/',   # Division sign → slash
            '\u2248': '~',   # Almost equal → tilde
            '\u2260': '!=',  # Not equal → !=
            '\u2264': '<=',  # Less than or equal
            '\u2265': '>=',  # Greater than or equal
            '\u00b0': ' deg', # Degree symbol
            '\u00a9': '(c)', # Copyright
            '\u00ae': '(R)', # Registered
            '\u2122': '(TM)', # Trademark
        }

        for unicode_char, replacement in unicode_replacements.items():
            text = text.replace(unicode_char, replacement)

        # Replace any remaining non-ASCII characters that might cause issues
        # Keep basic extended ASCII (accented letters) but remove other oddities
        cleaned_chars = []
        for char in text:
            if ord(char) < 128:  # Standard ASCII
                cleaned_chars.append(char)
            elif ord(char) < 256:  # Extended ASCII (accented chars) - keep these
                cleaned_chars.append(char)
            else:  # Other Unicode - replace with space or skip
                cleaned_chars.append(' ')
        text = ''.join(cleaned_chars)

        # Clean up multiple spaces
        while '  ' in text:
            text = text.replace('  ', ' ')

        # Replace problematic characters for reportlab XML
        text = text.replace('&', '&amp;')
        text = text.replace('<', '&lt;')
        text = text.replace('>', '&gt;')
        text = text.replace('\n', ' ')
        text = text.replace('\r', '')

        # Limit length to prevent overflow
        if max_length and len(text) > max_length:
            text = text[:max_length - 3] + "..."
        return text.strip()

    def _format_clickable_ref(self, ref_text: str, contract_text: str = '') -> str:
        """Format a reference string as a clickable internal PDF link with snippet.

        Converts refs like "Page 3, Section 4.1" to clickable links that jump
        to the corresponding page in the appended contract text.
        Includes a short snippet from the referenced page for context.
        """
        if not ref_text or ref_text == 'N/A':
            return ""

        # Extract page number from reference (e.g., "Page 3" or "Pages 3-4")
        page_match = re.search(r'[Pp]age[s]?\s*(\d+)', str(ref_text))
        if page_match:
            page_num = page_match.group(1)
            anchor_name = f"contract_page_{page_num}"
            clean_ref = self._clean_text(str(ref_text), max_length=100)

            # Extract a snippet from the referenced page if contract text is available
            snippet = ""
            if contract_text:
                # Find the page marker and extract text after it
                page_pattern = re.compile(rf'\[PAGE\s*{page_num}\](.*?)(?:\[PAGE\s*\d+\]|$)', re.IGNORECASE | re.DOTALL)
                match = page_pattern.search(contract_text)
                if match:
                    page_content = match.group(1).strip()
                    # Get first 80 chars as snippet, clean it up
                    if page_content:
                        snippet_text = page_content[:120].replace('\n', ' ').strip()
                        # Truncate at word boundary
                        if len(snippet_text) >= 80:
                            last_space = snippet_text[:80].rfind(' ')
                            if last_space > 40:
                                snippet_text = snippet_text[:last_space]
                        snippet = self._clean_text(snippet_text, max_length=80)

            # Build the clickable reference with optional snippet
            if snippet:
                return f'<a href="#{anchor_name}" color="blue"><i>(Ref: {clean_ref})</i></a> <font size="8" color="gray">["{snippet}..."]</font>'
            else:
                return f'<a href="#{anchor_name}" color="blue"><i>(Ref: {clean_ref})</i></a>'
        else:
            # No page number found, just return plain ref
            clean_ref = self._clean_text(str(ref_text), max_length=100)
            return f"<i>(Ref: {clean_ref})</i>"

    def _format_value_for_pdf(self, value: Any, indent: int = 0) -> str:
        """Format a value (potentially nested dict/list) into readable text for PDF."""
        if value is None:
            return "N/A"

        if isinstance(value, str):
            return self._clean_text(value, max_length=None)

        if isinstance(value, (int, float, bool)):
            return str(value)

        if isinstance(value, list):
            if not value:
                return "None"
            # For simple lists, join with commas
            if all(isinstance(item, str) for item in value):
                return ", ".join(str(item) for item in value[:5])  # Limit to 5 items
            # For complex lists, format each item
            parts = []
            for item in value[:5]:
                parts.append(self._format_value_for_pdf(item, indent + 1))
            return "; ".join(parts)

        if isinstance(value, dict):
            # Format dict as readable key-value pairs
            parts = []
            for k, v in value.items():
                # Clean up key name (replace underscores, capitalize)
                key_name = k.replace('_', ' ').title()
                formatted_value = self._format_value_for_pdf(v, indent + 1)
                if formatted_value and formatted_value != "N/A":
                    parts.append(f"{key_name}: {formatted_value}")
            return "; ".join(parts) if parts else "N/A"

        return str(value)

    def _extract_text_from_pdf(self, content: bytes) -> str:
        """Extract text from PDF content using pypdf or PyPDF2.

        Includes clear page markers for document reference tracking.
        """
        if not PDF_SUPPORT or pypdf_module is None:
            return "[ERROR: PDF library not available. Install with: pip install pypdf]"

        try:
            pdf_file = io.BytesIO(content)
            pdf_reader = pypdf_module.PdfReader(pdf_file)

            text_parts = []
            for page_num, page in enumerate(pdf_reader.pages):
                page_text = page.extract_text()
                if page_text:
                    # Clear page markers for AI to reference
                    text_parts.append(f"[PAGE {page_num + 1}]\n{page_text}\n[END PAGE {page_num + 1}]")

            return "\n\n".join(text_parts)
        except Exception as e:
            logging.error(f"PDF extraction error: {e}")
            return f"[ERROR: Failed to extract PDF text: {e}]"

    def _extract_text_from_docx(self, content: bytes) -> str:
        """Extract text from DOCX content."""
        if not DOCX_SUPPORT or DocxDocument is None:
            return "[ERROR: python-docx not available. Install with: pip install python-docx]"

        try:
            doc_file = io.BytesIO(content)
            doc = DocxDocument(doc_file)

            text_parts = []
            for para in doc.paragraphs:
                if para.text.strip():
                    text_parts.append(para.text)

            # Also extract tables
            for table in doc.tables:
                for row in table.rows:
                    row_text = " | ".join(cell.text.strip() for cell in row.cells)
                    if row_text.strip():
                        text_parts.append(row_text)

            return "\n\n".join(text_parts)
        except Exception as e:
            logging.error(f"DOCX extraction error: {e}")
            return f"[ERROR: Failed to extract DOCX text: {e}]"

    def _extract_text(self, file_path: str, content: bytes) -> str:
        """Extract text based on file extension."""
        ext = file_path.lower().split('.')[-1]

        if ext == 'pdf':
            return self._extract_text_from_pdf(content)
        elif ext in ['docx', 'doc']:
            return self._extract_text_from_docx(content)
        elif ext == 'txt':
            return content.decode('utf-8', errors='ignore')
        else:
            return f"[ERROR: Unsupported file format: {ext}. Supported: pdf, docx, txt]"

    def _extract_json_from_response(self, response: str) -> Dict:
        """Extract JSON from AI response, handling various formats."""
        if not response:
            logging.error("_extract_json_from_response: Empty response received")
            return {"parse_error": True, "raw_analysis": response, "error_type": "empty_response"}

        # Clean up common issues in AI responses
        cleaned_response = response.strip()

        # Remove control characters that can break JSON parsing
        cleaned_response = re.sub(r'[\x00-\x1f\x7f-\x9f]', ' ', cleaned_response)

        # Check for truncated JSON (common when hitting token limits)
        # If it starts with { but doesn't end with }, try to repair it
        if cleaned_response.startswith('{') and not cleaned_response.rstrip().endswith('}'):
            logging.warning("_extract_json_from_response: Detected possibly truncated JSON, attempting repair...")
            # Try to find the last complete key-value pair and close the JSON
            repaired = self._repair_truncated_json(cleaned_response)
            if repaired:
                try:
                    result = json.loads(repaired)
                    logging.info(f"_extract_json_from_response: Parsed from repaired truncated JSON, keys: {list(result.keys())}")
                    return result
                except json.JSONDecodeError as e:
                    logging.warning(f"_extract_json_from_response: Repaired JSON still invalid: {e}")

        # Try 1: Look for ```json code block
        json_match = re.search(r'```json\s*(.*?)\s*```', cleaned_response, re.DOTALL)
        if json_match:
            try:
                result = json.loads(json_match.group(1))
                logging.info(f"_extract_json_from_response: Parsed from ```json block, keys: {list(result.keys())}")
                return result
            except json.JSONDecodeError as e:
                logging.warning(f"_extract_json_from_response: Failed to parse ```json block: {e}")

        # Try 2: Look for ``` code block without json tag
        code_match = re.search(r'```\s*(.*?)\s*```', cleaned_response, re.DOTALL)
        if code_match:
            code_content = code_match.group(1).strip()
            if code_content.startswith('{'):
                try:
                    result = json.loads(code_content)
                    logging.info(f"_extract_json_from_response: Parsed from ``` block, keys: {list(result.keys())}")
                    return result
                except json.JSONDecodeError as e:
                    logging.warning(f"_extract_json_from_response: Failed to parse ``` block: {e}")

        # Try 3: Look for first { to last } (the JSON object)
        first_brace = cleaned_response.find('{')
        last_brace = cleaned_response.rfind('}')
        if first_brace != -1 and last_brace != -1 and last_brace > first_brace:
            json_str = cleaned_response[first_brace:last_brace + 1]
            try:
                result = json.loads(json_str)
                logging.info(f"_extract_json_from_response: Parsed from braces, keys: {list(result.keys())}")
                return result
            except json.JSONDecodeError as e:
                # Try to fix common JSON issues
                logging.warning(f"_extract_json_from_response: Initial brace parse failed: {e}")

                # Apply multiple fixes in sequence
                fixed_json = json_str

                # Fix 1: Remove trailing commas before ] or }
                fixed_json = re.sub(r',\s*([}\]])', r'\1', fixed_json)

                # Fix 2: Fix missing commas between } and { or ] and [
                fixed_json = re.sub(r'}\s*{', '},{', fixed_json)
                fixed_json = re.sub(r']\s*\[', '],[', fixed_json)

                # Fix 3: Fix missing commas between } and "
                fixed_json = re.sub(r'}\s*"', '},"', fixed_json)
                fixed_json = re.sub(r']\s*"', '],"', fixed_json)

                # Fix 4: Fix newlines inside strings (convert to spaces)
                # This is tricky - need to only fix inside strings
                # For now, just remove literal newlines that aren't escaped
                fixed_json = re.sub(r'(?<!\\)\n', ' ', fixed_json)

                try:
                    result = json.loads(fixed_json)
                    logging.info(f"_extract_json_from_response: Parsed after JSON fixes, keys: {list(result.keys())}")
                    return result
                except json.JSONDecodeError as e2:
                    logging.warning(f"_extract_json_from_response: JSON fixes didn't help: {e2}")

                # Try to find and fix the specific position of the error
                try:
                    # Sometimes the AI includes extra text after the JSON
                    # Try parsing incrementally to find where valid JSON ends
                    for end_pos in range(last_brace, first_brace, -1):
                        if cleaned_response[end_pos] == '}':
                            try:
                                result = json.loads(cleaned_response[first_brace:end_pos + 1])
                                logging.info(f"_extract_json_from_response: Parsed with truncated end, keys: {list(result.keys())}")
                                return result
                            except json.JSONDecodeError:
                                continue
                except Exception:
                    pass

        # Try 4: Direct parse (if entire response is JSON)
        try:
            result = json.loads(cleaned_response)
            logging.info(f"_extract_json_from_response: Parsed directly, keys: {list(result.keys())}")
            return result
        except json.JSONDecodeError as e:
            logging.warning(f"_extract_json_from_response: Direct parse failed: {e}")

        # Failed to parse - log detailed error info
        logging.error(f"_extract_json_from_response: ALL PARSE ATTEMPTS FAILED")
        logging.error(f"Response length: {len(response)}")
        logging.error(f"Response starts with: {response[:200]}")
        logging.error(f"Response ends with: {response[-200:] if len(response) > 200 else response}")

        return {"parse_error": True, "raw_analysis": response, "error_type": "json_parse_failed"}

    def _repair_truncated_json(self, json_str: str) -> Optional[str]:
        """Attempt to repair truncated JSON by closing unclosed brackets/braces."""
        try:
            # Track the nesting level
            stack = []
            in_string = False
            escape_next = False
            last_complete_pos = 0

            for i, char in enumerate(json_str):
                if escape_next:
                    escape_next = False
                    continue

                if char == '\\' and in_string:
                    escape_next = True
                    continue

                if char == '"' and not escape_next:
                    in_string = not in_string
                    continue

                if in_string:
                    continue

                if char == '{':
                    stack.append('}')
                elif char == '[':
                    stack.append(']')
                elif char in '}]':
                    if stack and stack[-1] == char:
                        stack.pop()
                        last_complete_pos = i + 1

                # Track positions after complete key-value pairs
                if char == ',' and not in_string:
                    last_complete_pos = i + 1

            # If we're still in a string, try to close it
            if in_string:
                json_str = json_str + '"'

            # Find the last complete structure and close everything
            # Try to truncate at the last comma and close
            if stack:
                # Find last comma outside of string
                truncate_pos = json_str.rfind(',')
                if truncate_pos > 0:
                    # Truncate at last comma and close all open brackets
                    repaired = json_str[:truncate_pos]
                    repaired += ''.join(reversed(stack))
                    return repaired
                else:
                    # Just close all open brackets
                    return json_str + ''.join(reversed(stack))

            return json_str

        except Exception as e:
            logging.warning(f"_repair_truncated_json failed: {e}")
            return None

    def _call_openai(self, system_prompt: str, user_prompt: str, max_tokens: int = 4000) -> str:
        """Call Azure OpenAI with the given prompts. Handles model-specific parameter differences."""
        if not self.openai_client:
            return "[ERROR: OpenAI client not initialized]"

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]

        # Try different parameter combinations for model compatibility
        # gpt-5.x models may not support temperature or max_tokens
        param_combinations = [
            # Try minimal params first (most compatible with newer models)
            {"model": self.deployment_name, "messages": messages, "max_completion_tokens": max_tokens},
            # Try with max_tokens instead
            {"model": self.deployment_name, "messages": messages, "max_tokens": max_tokens},
            # Try with temperature for older models
            {"model": self.deployment_name, "messages": messages, "max_tokens": max_tokens, "temperature": 0.3},
        ]

        last_error = None
        for params in param_combinations:
            try:
                response = self.openai_client.chat.completions.create(**params)
                return response.choices[0].message.content
            except Exception as e:
                error_msg = str(e).lower()
                # If it's a parameter compatibility error, try next combination
                if "unsupported" in error_msg or "not supported" in error_msg:
                    logging.info(f"Parameter compatibility issue, trying next combination: {e}")
                    last_error = e
                    continue
                # For other errors, fail immediately
                logging.error(f"OpenAI call failed: {e}")
                return f"[ERROR: OpenAI analysis failed: {e}]"

        # All combinations failed
        logging.error(f"All parameter combinations failed. Last error: {last_error}")
        return f"[ERROR: OpenAI analysis failed after trying multiple parameter combinations: {last_error}]"

    def _chunk_text(self, text: str, max_chars: int = 30000) -> List[str]:
        """Split text into chunks for processing large documents."""
        if len(text) <= max_chars:
            return [text]

        chunks = []
        current_chunk = ""

        # Split by paragraphs to maintain context
        paragraphs = text.split('\n\n')

        for para in paragraphs:
            if len(current_chunk) + len(para) < max_chars:
                current_chunk += para + "\n\n"
            else:
                if current_chunk:
                    chunks.append(current_chunk.strip())
                current_chunk = para + "\n\n"

        if current_chunk:
            chunks.append(current_chunk.strip())

        return chunks

    def _analyze_full_contract(self, text: str, file_name: str) -> Dict:
        """Perform comprehensive contract analysis from LABEL perspective."""
        system_prompt = """You are an expert contract analyst working for a MAJOR RECORD LABEL (Label perspective).
Your job is to analyze contracts and assess them from the LABEL'S business interests.

This is a BUSINESS ANALYSIS tool for internal use. You are analyzing an ACTUAL contract document.
The document text includes [PAGE N] markers showing where each page begins - use these for references.

Analyze the provided contract and extract structured information.
IMPORTANT: All assessments should be from the LABEL's perspective - what benefits the label, what risks the label faces.

REFERENCE FORMAT: Use the [PAGE N] markers in the text to identify page numbers.
- If you see content after "[PAGE 3]", reference it as "Page 3"
- If the document has visible section/article numbers, include them: "Page 3, Section 4.1"
- If no section numbers are visible, just use the page: "Page 3"
- References help readers locate content but don't need to be formal citations

Return your analysis as a valid JSON object with the following structure:
{
    "contract_type": "type of contract (e.g., Recording Agreement, Licensing Deal, Service Agreement)",
    "parties": [{"name": "party name", "role": "role in contract (Label/Artist/Licensor/etc)", "ref": "Page X"}],
    "effective_date": {"value": "date or null if not found", "ref": "Page X"},
    "term_duration": {"value": "duration description", "ref": "Page X, Section Y"},
    "financial_terms": {
        "advances": {"value": "amount or null", "ref": "Page X, Section Y"},
        "royalty_rates": {"value": "rates description", "ref": "Page X, Section Y"},
        "payment_schedule": {"value": "description or null", "ref": "Page X"},
        "label_investment": {"value": "total label financial commitment", "ref": "Page X"},
        "recoupment_terms": {"value": "how label recoups investment", "ref": "Page X, Section Y"},
        "other_payments": [{"description": "...", "ref": "Page X"}]
    },
    "rights_secured": [{"right": "description", "scope": "scope/territory", "exclusivity": true/false, "duration": "how long label holds rights", "ref": "Page X, Section Y"}],
    "label_protections": [{"clause": "protection description", "ref": "Page X, Section Y"}],
    "artist_obligations": [{"obligation": "what artist must do", "deadline": "when", "consequence_if_breached": "label remedy", "ref": "Page X, Section Y"}],
    "label_obligations": [{"obligation": "what label must do", "financial_impact": "cost to label", "ref": "Page X, Section Y"}],
    "termination_clauses": [{"trigger": "what triggers termination", "who_can_trigger": "label/artist/either", "label_impact": "effect on label", "ref": "Page X, Section Y"}],
    "key_dates": [{"event": "description", "date": "date or relative timing", "ref": "Page X"}],
    "artist_favorable_terms": [{"term": "term that favors artist MORE than industry standard", "concern": "why this is a concern for label", "ref": "Page X, Section Y"}],
    "missing_label_protections": ["standard label protections that appear to be missing"],
    "overall_assessment": "2-3 sentence assessment from LABEL's perspective - is this deal favorable to the label?"
}

Be thorough but concise. Extract actual values from the contract text.
Remember: You work for the LABEL. Artist-favorable terms are potential concerns.
ALWAYS include page/section references for every finding.

CRITICAL INSTRUCTIONS - YOU MUST FOLLOW THESE:
1. Output ONLY the JSON object - no other text before or after
2. Do NOT ask any questions - just analyze and output JSON immediately
3. Do NOT ask for confirmation or clarification - proceed with analysis
4. Do NOT mention length limits or offer to split output - just output the JSON
5. Start your response with { and end with } - nothing else
6. If information is missing, use null or "Not specified" - do not ask about it

Your response must be valid JSON starting with { and ending with }."""

        # Handle large documents by chunking
        chunks = self._chunk_text(text)

        if len(chunks) == 1:
            user_prompt = f"Analyze this contract:\n\n{text}"
            # Use larger max_tokens for full contract analysis to accommodate detailed JSON
            response = self._call_openai(system_prompt, user_prompt, max_tokens=16000)
        else:
            # For large documents, analyze chunks and synthesize
            chunk_analyses = []
            for i, chunk in enumerate(chunks):
                user_prompt = f"Analyze this section (Part {i+1} of {len(chunks)}) of a contract:\n\n{chunk}"
                chunk_response = self._call_openai(system_prompt, user_prompt, max_tokens=2000)
                chunk_analyses.append(chunk_response)

            # Synthesize the chunks
            synthesis_prompt = """You are synthesizing multiple partial analyses of a single contract.
Combine these analyses into one comprehensive JSON structure, removing duplicates and resolving any conflicts.

CRITICAL: Output ONLY valid JSON. Start with { and end with }. No other text.
Do NOT ask questions. Do NOT offer options. Just output the combined JSON immediately."""

            user_prompt = f"Combine these partial contract analyses:\n\n" + "\n\n---\n\n".join(chunk_analyses)
            response = self._call_openai(synthesis_prompt, user_prompt)

        # Parse the JSON response with retry logic for empty results
        essential_keys = ['contract_type', 'parties', 'rights_secured', 'financial_terms']
        max_retries = 3

        for attempt in range(max_retries):
            analysis = self._extract_json_from_response(response)

            # Check if analysis has essential keys (not just empty or error)
            has_essential_data = any(
                key in analysis and analysis[key]
                for key in essential_keys
            )

            if has_essential_data or analysis.get('parse_error'):
                # Either we got good data or a clear error - don't retry
                break

            if attempt < max_retries - 1:
                logging.warning(f"Full analysis returned empty (attempt {attempt + 1}/{max_retries}). Retrying...")
                # Retry with more forceful prompt
                retry_prompt = f"""IMPORTANT: Your previous response was empty or incomplete.
You MUST output a complete JSON object with contract analysis.

Analyze this contract NOW and output ONLY the JSON (start with {{ end with }}):

{text[:40000]}"""
                response = self._call_openai(system_prompt, retry_prompt, max_tokens=16000)

        # DEBUG: Enhanced logging for analysis result
        logging.info("=" * 40)
        logging.info("_analyze_full_contract - RESULT ANALYSIS")
        logging.info(f"Full analysis completed with keys: {list(analysis.keys())}")
        logging.info(f"Raw response length: {len(response) if response else 0}")
        logging.info(f"Raw response preview: {response[:500] if response else 'None'}")

        if analysis.get('parse_error'):
            logging.error(f"_analyze_full_contract - JSON PARSE FAILED!")
            logging.error(f"Raw analysis: {analysis.get('raw_analysis', '')[:1000]}")

        # Log specific key values
        logging.info(f"  - contract_type: {analysis.get('contract_type', 'MISSING')}")
        logging.info(f"  - parties: {len(analysis.get('parties', []))} found")
        logging.info(f"  - financial_terms: {type(analysis.get('financial_terms')).__name__}")
        logging.info(f"  - rights_secured: {len(analysis.get('rights_secured', []))} found")

        if not any(key in analysis for key in essential_keys):
            logging.warning(f"Analysis may be incomplete - no essential keys found!")
        logging.info("=" * 40)

        analysis["_metadata"] = {
            "file_name": file_name,
            "analyzed_at": datetime.now().isoformat(),
            "text_length": len(text),
            "chunks_processed": len(chunks),
            "retry_attempts": attempt + 1
        }
        return analysis

    def _extract_specific_clauses(self, text: str, clause_types: List[str]) -> Dict:
        """Extract specific types of clauses from the contract."""
        clause_descriptions = {
            "financial": "All financial terms including advances, royalties, payments, fees, revenue sharing, expenses",
            "rights": "All rights granted or reserved including intellectual property, licensing, usage rights, exclusivity",
            "obligations": "All obligations and duties of each party, deliverables, performance requirements",
            "termination": "Termination conditions, notice periods, breach definitions, consequences of termination",
            "exclusivity": "Exclusivity clauses, non-compete provisions, first refusal rights",
            "territory": "Geographic scope, territory definitions, regional limitations",
            "duration": "Term length, renewal options, extension conditions, effective dates"
        }

        types_to_extract = [ct for ct in clause_types if ct in clause_descriptions]
        if not types_to_extract:
            types_to_extract = list(clause_descriptions.keys())

        extraction_details = "\n".join([f"- {ct}: {clause_descriptions[ct]}" for ct in types_to_extract])

        system_prompt = f"""You are a contract clause extraction specialist.
Extract the following types of clauses from the contract:

{extraction_details}

CRITICAL: For EVERY clause extracted, you MUST include a document reference:
- "ref": "Page X, Section Y" or "ref": "Page X, Article Y"
The document text includes [PAGE N] markers - use these for exact page numbers.

Return a JSON object where each key is a clause type and the value is an array of extracted clauses.
Each clause should have: "text" (the clause text or summary - keep under 200 words), "ref" (Page X, Section Y), "key_points" (2-3 bullet points).

Example format:
{{
    "financial": [
        {{"text": "...", "ref": "Page 3, Section 4.1", "key_points": ["Advance of $X", "Royalty rate of Y%"]}}
    ]
}}

ALWAYS include page and section references for every extracted clause.

CRITICAL INSTRUCTIONS - YOU MUST FOLLOW THESE:
1. Output ONLY the JSON object - no other text before or after
2. Do NOT ask any questions - just extract and output JSON immediately
3. Do NOT ask for confirmation or clarification - proceed with extraction
4. Do NOT mention length limits or offer to split output - output the JSON directly
5. Start your response with {{ and end with }} - nothing else
6. If a clause type has no matches, use an empty array: "type": []
7. Keep each clause summary under 200 words - summarize if needed
8. Extract UP TO 3-5 most important clauses per category (prioritize key terms)

Your response must be valid JSON starting with {{ and ending with }}."""

        # For large documents, process only the most relevant text
        text_to_process = text[:35000]  # Reduced limit for better processing

        user_prompt = f"Extract clauses from this contract. Output ONLY valid JSON:\n\n{text_to_process}"
        response = self._call_openai(system_prompt, user_prompt, max_tokens=6000)

        # Add logging for debugging
        logging.info(f"_extract_specific_clauses - Response length: {len(response) if response else 0}")

        result = self._extract_json_from_response(response)

        # If parse failed, try with retry
        if result.get('parse_error'):
            logging.warning("_extract_specific_clauses - Initial parse failed, retrying...")
            retry_prompt = f"""IMPORTANT: Output ONLY valid JSON. No other text. Start with {{ end with }}.

Extract clauses from this contract into JSON format:
{text_to_process[:25000]}"""
            response = self._call_openai(system_prompt, retry_prompt, max_tokens=6000)
            result = self._extract_json_from_response(response)

        return result

    def _generate_summary(self, text: str, summary_type: str, audience: str) -> Dict:
        """Generate a summary tailored to the audience - FROM LABEL PERSPECTIVE."""
        audience_instructions = {
            "legal": "Use precise legal terminology. Include specific clause references. Highlight legal risks to the LABEL and compliance considerations.",
            "business": "Focus on commercial terms and business implications FOR THE LABEL. Emphasize label ROI, recoupment timeline, and operational impacts to the label.",
            "executive": "Provide a high-level overview for LABEL C-suite. Focus on label investment, rights secured, strategic value, and key risks to the label. Keep it concise."
        }

        length_instructions = {
            "executive": "Provide a brief 150-200 word summary with key bullet points.",
            "detailed": "Provide a comprehensive 400-500 word summary covering all major aspects.",
            "legal": "Provide a thorough legal summary of 300-400 words with specific clause references."
        }

        system_prompt = f"""You are a contract summarization expert working for a MAJOR RECORD LABEL.
Your summaries are FOR LABEL EXECUTIVES and should reflect the LABEL's interests and perspective.

{audience_instructions.get(audience, audience_instructions['business'])}
{length_instructions.get(summary_type, length_instructions['detailed'])}

IMPORTANT: Frame everything from the label's business perspective:
- "Label investment" instead of "artist advance"
- "Rights secured by label" instead of "rights granted"
- "Artist-favorable terms" = potential concerns for the label
- Risk assessment = risks TO THE LABEL

CRITICAL: Include document references (Page X, Section Y) for key claims.
The document text includes [PAGE N] markers - use these for exact page numbers.

CRITICAL: The recommendation MUST align with the risk level:
- LOW risk: "Proceed" or "Proceed as drafted"
- MEDIUM risk: "Proceed with caution; consider negotiating [specific terms]"
- HIGH risk: "Do not proceed without changes to [specific critical terms]" or "Renegotiate [specific issues] before proceeding"

Return a JSON object with:
{{
    "summary": "the main summary text FROM LABEL PERSPECTIVE",
    "key_points": [{{"point": "bullet point text", "ref": "Page X, Section Y"}}],
    "label_investment_total": {{"value": "total financial commitment from label", "ref": "Page X"}},
    "rights_secured": {{"value": "summary of rights label obtains", "ref": "Page X, Section Y"}},
    "critical_dates": [{{"event": "...", "date": "...", "ref": "Page X"}}],
    "action_items": ["any actions needed by label team"],
    "risk_level": "low/medium/high (risk TO THE LABEL)",
    "artist_leverage_concerns": [{{"concern": "term giving artist unusual leverage", "ref": "Page X, Section Y"}}],
    "recommendation": "recommendation aligned with risk level - if HIGH risk, must specify required changes before proceeding"
}}

ALWAYS include page/section references for key findings.

IMPORTANT: Do NOT ask clarifying questions. Do NOT ask for confirmation. Just execute the summary and return the JSON."""

        user_prompt = f"Summarize this contract for a {audience} audience:\n\n{text[:40000]}"
        response = self._call_openai(system_prompt, user_prompt)
        return self._extract_json_from_response(response)

    def _identify_risks(self, text: str) -> Dict:
        """Identify risks TO THE LABEL and deviations from standard terms."""
        system_prompt = """You are a contract risk analyst working for a MAJOR RECORD LABEL.
Your job is to identify risks TO THE LABEL, not to the artist.

IMPORTANT PERSPECTIVE:
- Artist-favorable terms = RISKS to the label (higher costs, less control, early reversion)
- High advances/royalties = FINANCIAL RISK to label
- Strong artist termination rights = OPERATIONAL RISK to label
- Early master reversion = ASSET RISK to label
- Creative control for artist = COMMERCIAL RISK to label
- Non-recoupable payments = DIRECT COST to label

CRITICAL: For EVERY risk identified, you MUST include a document reference:
- "ref": "Page X, Section Y" or "ref": "Page X, Article Y"
The document text includes [PAGE N] markers - use these for exact page numbers.

Analyze the contract for RISKS TO THE LABEL:
1. Financial exposure (high advances, guaranteed payments, non-recoupable costs)
2. Asset risks (early master reversion, limited rights duration, territory restrictions)
3. Operational risks (artist approval requirements, key man clauses, delivery delays)
4. Revenue risks (high royalty rates, favorable streaming splits, limited 360 participation)
5. Legal/compliance risks (regulatory, indemnification gaps)
6. Competitive risks (artist leverage, termination options)

Return a JSON object:
{
    "overall_risk_level": "low/medium/high (RISK TO LABEL)",
    "risk_score": 1-100 (higher = worse for label),
    "label_financial_exposure": "total potential label investment/loss",
    "risks": [
        {
            "category": "financial/asset/operational/revenue/legal/competitive",
            "severity": "low/medium/high/critical",
            "description": "what the risk TO THE LABEL is",
            "ref": "Page X, Section Y",
            "label_impact": "specific impact on label operations/finances",
            "recommendation": "how label should address this in negotiation"
        }
    ],
    "artist_favorable_terms": [
        {"term": "what favors the artist", "industry_standard": "what's typical", "label_impact": "why this hurts the label", "ref": "Page X, Section Y"}
    ],
    "missing_label_protections": ["standard label protections not found in this contract"],
    "negotiation_priorities": [{"priority": "item label should push back on", "ref": "Page X, Section Y"}],
    "deal_breakers": [{"issue": "term that may be unacceptable", "ref": "Page X, Section Y"}],
    "summary": "2-3 sentence risk summary FROM LABEL'S PERSPECTIVE"
}

ALWAYS cite the specific page and section for every risk and concern.

IMPORTANT: Do NOT ask clarifying questions. Do NOT ask for confirmation. Just execute the analysis and return the JSON."""

        user_prompt = f"Analyze risks in this contract:\n\n{text[:50000]}"
        response = self._call_openai(system_prompt, user_prompt)

        # DEBUG: Log the raw response before parsing
        logging.info(f"_identify_risks - Raw response length: {len(response) if response else 0}")
        logging.info(f"_identify_risks - Raw response preview: {response[:1000] if response else 'EMPTY'}")

        result = self._extract_json_from_response(response)

        # DEBUG: Log the parsed result
        logging.info(f"_identify_risks - Parsed result keys: {list(result.keys()) if isinstance(result, dict) else 'NOT DICT'}")
        if isinstance(result, dict) and result.get('parse_error'):
            logging.error(f"_identify_risks - JSON PARSE FAILED!")

        return result

    def _compare_contracts(self, text_a: str, text_b: str, name_a: str, name_b: str) -> Dict:
        """Compare two contracts using sectioned analysis for better coverage."""

        # For any substantial contracts, use sectioned comparison to avoid truncation
        # Sectioned mode analyzes each area (financial, rights, etc.) separately
        # This provides better coverage and avoids the model refusing due to incomplete text
        total_length = len(text_a) + len(text_b)
        max_single_contract = max(len(text_a), len(text_b))

        # Use sectioned mode if total > 30k OR if either contract alone is > 20k
        # This ensures we don't truncate important contract content
        use_sectioned = total_length > 30000 or max_single_contract > 20000

        if use_sectioned:
            return self._compare_contracts_sectioned(text_a, text_b, name_a, name_b)

        system_prompt = """You are a contract analysis assistant performing an EDUCATIONAL comparison of two recording agreements.
This is a BUSINESS ANALYSIS exercise for training purposes, NOT legal advice.

Your task: Compare these two contracts and identify factual differences in their terms.
Analyze which contract has more favorable terms from a BUSINESS perspective (lower financial commitments, stronger protections, better rights retention).

When comparing terms, note which contract (A or B) has:
- Lower advance/payment obligations
- Longer rights retention periods
- Broader territorial coverage
- More comprehensive protections
- Clearer deliverable requirements

CRITICAL: Include document references for BOTH contracts in the format:
- "ref_a": "Page X, Section Y" (for Contract A)
- "ref_b": "Page X, Section Y" (for Contract B)
The document text includes [PAGE N] markers - use these for exact page numbers.

Compare these two contracts and identify:
1. Key differences in financial terms, rights, obligations
2. Which contract has more protective clauses (from a business standpoint)
3. Which contract has higher financial exposure
4. Notable terms that differ significantly between the two

Return a JSON object:
{
    "similarity_score": 0-100,
    "contract_types_match": true/false,
    "more_label_favorable": "a/b/neutral (which contract has more protective business terms)",
    "key_differences": [
        {
            "aspect": "what's being compared",
            "contract_a": "terms in first contract",
            "contract_b": "terms in second contract",
            "ref_a": "Page X, Section Y",
            "ref_b": "Page X, Section Y",
            "label_preference": "a/b (which has stronger business protections)",
            "label_impact": "business significance of this difference"
        }
    ],
    "unique_to_a": [{"clause": "clause description", "ref": "Page X, Section Y"}],
    "unique_to_b": [{"clause": "clause description", "ref": "Page X, Section Y"}],
    "financial_comparison": {
        "contract_a": {"label_investment": "total financial commitment", "royalty_exposure": "royalty rates", "ref": "Page X"},
        "contract_b": {"label_investment": "total financial commitment", "royalty_exposure": "royalty rates", "ref": "Page X"},
        "lower_label_cost": "a/b",
        "better_label_margin": "a/b"
    },
    "rights_comparison": {
        "contract_a": {"rights_duration": "...", "territory": "...", "reversion": "...", "ref": "Page X, Section Y"},
        "contract_b": {"rights_duration": "...", "territory": "...", "reversion": "...", "ref": "Page X, Section Y"},
        "stronger_label_rights": "a/b"
    },
    "risk_comparison": {
        "contract_a_risk_level": "low/medium/high (financial/operational risk level)",
        "contract_b_risk_level": "low/medium/high (financial/operational risk level)",
        "lower_label_risk": "a/b"
    },
    "overall_assessment": "factual summary of which contract has more favorable business terms and key differences",
    "recommended_standard_terms": ["notable terms from either contract worth considering"]
}

ALWAYS include page/section references from both contracts for every comparison point.

IMPORTANT: This is an educational analysis. Provide factual comparisons. Do NOT ask clarifying questions. Just execute the comparison and return the JSON."""

        user_prompt = f"""Compare these two contracts:

=== CONTRACT A: {name_a} ===
{text_a[:30000]}

=== CONTRACT B: {name_b} ===
{text_b[:30000]}"""

        response = self._call_openai(system_prompt, user_prompt, max_tokens=6000)
        result = self._extract_json_from_response(response)
        result["_metadata"] = {
            "contract_a": name_a,
            "contract_b": name_b,
            "compared_at": datetime.now().isoformat(),
            "comparison_mode": "standard"
        }
        return result

    def _compare_contracts_sectioned(self, text_a: str, text_b: str, name_a: str, name_b: str) -> Dict:
        """Compare large contracts by analyzing sections separately then synthesizing."""
        logging.info(f"Using sectioned comparison for large contracts: {name_a} vs {name_b}")

        # Define comparison sections
        sections = {
            "financial": {
                "focus": "advances, royalties, recoupment, payment schedules, 360 terms, merchandise, touring splits",
                "analysis_criteria": "Compare total financial commitments, royalty rates, recoupment structures"
            },
            "rights": {
                "focus": "master ownership, duration of rights, territory, exclusivity, reversion triggers, publishing",
                "analysis_criteria": "Compare scope and duration of rights granted, territorial coverage, reversion terms"
            },
            "obligations": {
                "focus": "delivery requirements, album commitments, promotional obligations, key man clauses",
                "analysis_criteria": "Compare deliverable requirements, commitment levels, operational obligations"
            },
            "termination_risk": {
                "focus": "termination triggers, exit clauses, breach remedies, force majeure, key man provisions",
                "analysis_criteria": "Compare termination conditions, exit mechanisms, breach remedies"
            }
        }

        section_results = {}

        for section_name, section_info in sections.items():
            section_prompt = f"""You are a contract analysis assistant performing an EDUCATIONAL comparison of two recording agreements.
Focus ONLY on {section_name.upper()} terms in these two contracts.

FOCUS AREAS: {section_info['focus']}
ANALYSIS CRITERIA: {section_info['analysis_criteria']}

Extract and compare {section_name} terms from both contracts factually.

Return a JSON object with this EXACT structure:
{{
    "section": "{section_name}",
    "contract_a_terms": {{
        "summary": "brief summary of {section_name} terms in Contract A",
        "key_values": ["specific values/terms found"],
        "refs": ["Page X, Section Y"]
    }},
    "contract_b_terms": {{
        "summary": "brief summary of {section_name} terms in Contract B",
        "key_values": ["specific values/terms found"],
        "refs": ["Page X, Section Y"]
    }},
    "differences": [
        {{
            "aspect": "specific term being compared",
            "contract_a": "value/term in A",
            "contract_b": "value/term in B",
            "label_preference": "a/b/neutral (which has more favorable business terms)",
            "reason": "factual explanation of the difference"
        }}
    ],
    "section_winner": "a/b/neutral (which contract has more favorable terms in this section)",
    "section_assessment": "1-2 sentence factual assessment of key differences"
}}

IMPORTANT: This is educational analysis. Do NOT ask questions. Just analyze and return the JSON."""

            user_prompt = f"""Compare {section_name.upper()} terms:

=== CONTRACT A: {name_a} ===
{text_a[:50000]}

=== CONTRACT B: {name_b} ===
{text_b[:50000]}"""

            response = self._call_openai(section_prompt, user_prompt, max_tokens=3000)
            section_results[section_name] = self._extract_json_from_response(response)

        # Synthesize all section results into final comparison
        synthesis_prompt = """You are an educational contract analysis assistant synthesizing sectioned comparison results.

Based on the section-by-section analysis provided, create a comprehensive factual comparison summary.

Return a JSON object:
{
    "similarity_score": 0-100,
    "contract_types_match": true/false,
    "more_label_favorable": "a/b/neutral (which has more favorable business terms overall)",
    "section_winners": {
        "financial": "a/b/neutral",
        "rights": "a/b/neutral",
        "obligations": "a/b/neutral",
        "termination_risk": "a/b/neutral"
    },
    "key_differences": [
        {
            "aspect": "term being compared",
            "contract_a": "value in A",
            "contract_b": "value in B",
            "label_preference": "a/b (which has more favorable terms)",
            "label_impact": "business significance of this difference"
        }
    ],
    "financial_comparison": {
        "contract_a": {"label_investment": "total commitment amount", "royalty_exposure": "royalty rates"},
        "contract_b": {"label_investment": "total commitment amount", "royalty_exposure": "royalty rates"},
        "lower_label_cost": "a/b",
        "better_label_margin": "a/b"
    },
    "rights_comparison": {
        "contract_a": {"rights_duration": "...", "territory": "...", "reversion": "..."},
        "contract_b": {"rights_duration": "...", "territory": "...", "reversion": "..."},
        "stronger_label_rights": "a/b"
    },
    "risk_comparison": {
        "contract_a_risk_level": "low/medium/high",
        "contract_b_risk_level": "low/medium/high",
        "lower_label_risk": "a/b"
    },
    "deal_breakers": [{"contract": "a/b", "issue": "notable concern"}],
    "overall_assessment": "2-3 sentence factual summary of key differences between the contracts",
    "recommended_standard_terms": ["notable terms from either contract"]
}

IMPORTANT: This is educational analysis. Provide factual comparisons only."""

        synthesis_user = f"""Synthesize these section comparisons:

{json.dumps(section_results, indent=2, default=str)}

Contract A: {name_a}
Contract B: {name_b}"""

        synthesis_response = self._call_openai(synthesis_prompt, synthesis_user, max_tokens=4000)
        result = self._extract_json_from_response(synthesis_response)

        # Add section details and metadata
        result["_section_details"] = section_results
        result["_metadata"] = {
            "contract_a": name_a,
            "contract_b": name_b,
            "compared_at": datetime.now().isoformat(),
            "comparison_mode": "sectioned",
            "sections_analyzed": list(sections.keys())
        }

        return result

    def perform(self, **kwargs) -> str:
        """Execute contract analysis action."""
        try:
            action = kwargs.get('action', 'list_contracts')
            contract_name = kwargs.get('contract_name')
            contract_name_b = kwargs.get('contract_name_b')
            clause_types = kwargs.get('clause_types', [])
            summary_type = kwargs.get('summary_type', 'detailed')
            audience = kwargs.get('audience', 'business')

            # List contracts
            if action == 'list_contracts':
                files = self._list_files_in_folder()
                return json.dumps({
                    "status": "success",
                    "action": "list_contracts",
                    "contracts_folder": self.contracts_folder,
                    "files": files,
                    "count": len(files),
                    "supported_formats": ["pdf", "docx", "txt"],
                    "usage": "Use contract_name parameter with the file name to analyze"
                }, indent=2)

            # All other actions require a contract name
            if not contract_name:
                return json.dumps({
                    "status": "error",
                    "message": "contract_name is required for this action",
                    "available_contracts": self._list_files_in_folder()
                }, indent=2)

            # Read the contract
            file_path = f"{self.contracts_folder}/{contract_name}"
            content = self._read_file_content(file_path)

            if not content:
                return json.dumps({
                    "status": "error",
                    "message": f"Could not read contract: {contract_name}",
                    "path_tried": file_path,
                    "available_contracts": self._list_files_in_folder()
                }, indent=2)

            # Extract text
            text = self._extract_text(file_path, content)
            if text.startswith("[ERROR"):
                return json.dumps({
                    "status": "error",
                    "message": text
                }, indent=2)

            # Execute the requested action
            if action == 'full_workup':
                # Comprehensive analysis: runs everything in one go
                logging.info(f"Running full workup on {contract_name}")

                # 1. Full contract analysis
                analysis = self._analyze_full_contract(text, contract_name)

                # 2. Risk identification (run first - this is the authoritative risk source)
                risks = self._identify_risks(text)

                # 3. Executive summary for business audience
                summary = self._generate_summary(text, 'executive', 'business')

                # 4. Extract key clauses (all types)
                all_clause_types = ['financial', 'rights', 'obligations', 'termination', 'exclusivity', 'territory', 'duration']
                clauses = self._extract_specific_clauses(text, all_clause_types)

                # Synchronize risk levels - use risk assessment as authoritative source
                # This ensures consistency throughout the PDF report
                authoritative_risk_level = risks.get('overall_risk_level', 'unknown')
                authoritative_risk_score = risks.get('risk_score', 'N/A')
                if isinstance(summary, dict):
                    summary['risk_level'] = authoritative_risk_level
                    summary['risk_score'] = authoritative_risk_score

                # Compile full report (include contract text for PDF with clickable references)
                full_report = {
                    "contract": contract_name,
                    "analyzed_at": datetime.now().isoformat(),
                    "executive_summary": summary,
                    "full_analysis": analysis,
                    "risk_assessment": risks,
                    "extracted_clauses": clauses,
                    "text_length": len(text),
                    "_contract_text": text  # Include for PDF generation with clickable refs
                }

                # Save the analysis report to Azure storage
                save_result = self._save_analysis_report(contract_name, full_report)

                # Build concise chat response (fits on one screen)
                risk_level = risks.get('overall_risk_level', 'Unknown').upper()
                risk_score = risks.get('risk_score', 'N/A')
                risk_summary = risks.get('summary', '')

                # Get top 3 risks with references
                top_risks = []
                for r in risks.get('risks', [])[:3]:
                    if isinstance(r, dict):
                        ref = r.get('ref', 'N/A')
                        desc = r.get('description', '')[:80]
                        severity = r.get('severity', '').upper()
                        top_risks.append(f"- [{severity}] {desc} (Ref: {ref})")

                # Get key financial terms with references
                fin_terms = analysis.get('financial_terms', {})
                advances = fin_terms.get('advances', {})
                adv_val = advances.get('value', 'N/A') if isinstance(advances, dict) else advances
                adv_ref = advances.get('ref', '') if isinstance(advances, dict) else ''

                royalties = fin_terms.get('royalty_rates', {})
                roy_val = royalties.get('value', 'N/A') if isinstance(royalties, dict) else royalties
                roy_ref = royalties.get('ref', '') if isinstance(royalties, dict) else ''

                # Build the chat summary (short, fits one screen)
                chat_summary = {
                    "headline": f"Analysis Complete: {contract_name}",
                    "risk_level": risk_level,
                    "risk_score": f"{risk_score}/100",
                    "key_findings": [
                        f"Advance: {adv_val}" + (f" (Ref: {adv_ref})" if adv_ref else ""),
                        f"Royalty: {roy_val}" + (f" (Ref: {roy_ref})" if roy_ref else ""),
                    ],
                    "top_risks": top_risks,
                    "recommendation": summary.get('recommendation', '') if isinstance(summary, dict) else '',
                    "full_report": {
                        "message": "Full analysis with all details saved to PDF report:",
                        "download_url": save_result.get('download_url', 'Report generation failed'),
                        "report_name": save_result.get('report_name', ''),
                        "size_kb": save_result.get('size_kb', 0)
                    }
                }

                return json.dumps({
                    "status": "success",
                    "action": "full_workup",
                    "contract": contract_name,
                    "chat_response": chat_summary,
                    "_full_data": {
                        "executive_summary": summary,
                        "full_analysis": analysis,
                        "risk_assessment": risks,
                        "extracted_clauses": clauses,
                        "report_saved": save_result
                    },
                    "_metadata": {
                        "analyzed_at": datetime.now().isoformat(),
                        "file_name": contract_name,
                        "text_length": len(text)
                    }
                }, indent=2)

            elif action == 'analyze_contract':
                result = self._analyze_full_contract(text, contract_name)
                return json.dumps({
                    "status": "success",
                    "action": "analyze_contract",
                    "contract": contract_name,
                    "analysis": result
                }, indent=2)

            elif action == 'extract_clauses':
                result = self._extract_specific_clauses(text, clause_types)

                # Build concise chat summary
                clause_summary = []
                for clause_type, clauses in result.items():
                    if isinstance(clauses, list) and len(clauses) > 0:
                        # Get first clause of each type with its reference
                        first_clause = clauses[0]
                        if isinstance(first_clause, dict):
                            clause_summary.append({
                                "type": clause_type,
                                "count": len(clauses),
                                "sample": first_clause.get('text', '')[:100] + "..." if len(first_clause.get('text', '')) > 100 else first_clause.get('text', ''),
                                "ref": first_clause.get('ref', 'N/A')
                            })

                chat_summary = {
                    "headline": f"Clauses Extracted: {contract_name}",
                    "clause_types_found": list(result.keys()) if isinstance(result, dict) else [],
                    "summary": clause_summary
                }

                return json.dumps({
                    "status": "success",
                    "action": "extract_clauses",
                    "contract": contract_name,
                    "clause_types_requested": clause_types or "all",
                    "chat_response": chat_summary,
                    "_full_data": {"extractions": result}
                }, indent=2)

            elif action == 'summarize_contract':
                result = self._generate_summary(text, summary_type, audience)

                # Build concise chat response
                summary_text = result.get('summary', '') if isinstance(result, dict) else str(result)

                # Extract key points with refs
                key_points = []
                for pt in (result.get('key_points', []) if isinstance(result, dict) else [])[:4]:
                    if isinstance(pt, dict):
                        key_points.append({
                            "point": pt.get('point', ''),
                            "ref": pt.get('ref', 'N/A')
                        })
                    else:
                        key_points.append({"point": str(pt), "ref": "N/A"})

                chat_summary = {
                    "headline": f"Summary: {contract_name}",
                    "risk_level": result.get('risk_level', 'N/A') if isinstance(result, dict) else 'N/A',
                    "summary": summary_text[:300] + "..." if len(summary_text) > 300 else summary_text,
                    "key_points": key_points,
                    "recommendation": result.get('recommendation', '') if isinstance(result, dict) else ''
                }

                return json.dumps({
                    "status": "success",
                    "action": "summarize_contract",
                    "contract": contract_name,
                    "summary_type": summary_type,
                    "audience": audience,
                    "chat_response": chat_summary,
                    "_full_data": {"result": result}
                }, indent=2)

            elif action == 'identify_risks':
                result = self._identify_risks(text)

                # Build concise chat response
                risk_level = result.get('overall_risk_level', 'Unknown').upper()
                risk_score = result.get('risk_score', 'N/A')

                # Get top 3 risks with references
                top_risks = []
                for r in result.get('risks', [])[:3]:
                    if isinstance(r, dict):
                        ref = r.get('ref', 'N/A')
                        desc = r.get('description', '')[:100]
                        severity = r.get('severity', '').upper()
                        top_risks.append({
                            "severity": severity,
                            "description": desc,
                            "ref": ref
                        })

                # Get deal breakers with references
                deal_breakers = []
                for db in result.get('deal_breakers', [])[:2]:
                    if isinstance(db, dict):
                        deal_breakers.append({
                            "issue": db.get('issue', ''),
                            "ref": db.get('ref', 'N/A')
                        })

                chat_summary = {
                    "headline": f"Risk Analysis: {contract_name}",
                    "risk_level": risk_level,
                    "risk_score": f"{risk_score}/100",
                    "financial_exposure": result.get('label_financial_exposure', 'N/A'),
                    "top_risks": top_risks,
                    "deal_breakers": deal_breakers,
                    "summary": result.get('summary', '')
                }

                return json.dumps({
                    "status": "success",
                    "action": "identify_risks",
                    "contract": contract_name,
                    "chat_response": chat_summary,
                    "_full_data": {"risk_analysis": result}
                }, indent=2)

            elif action == 'compare_contracts':
                if not contract_name_b:
                    return json.dumps({
                        "status": "error",
                        "message": "contract_name_b is required for comparison",
                        "available_contracts": self._list_files_in_folder()
                    }, indent=2)

                # Read second contract
                file_path_b = f"{self.contracts_folder}/{contract_name_b}"
                content_b = self._read_file_content(file_path_b)

                if not content_b:
                    return json.dumps({
                        "status": "error",
                        "message": f"Could not read second contract: {contract_name_b}"
                    }, indent=2)

                text_b = self._extract_text(file_path_b, content_b)
                result = self._compare_contracts(text, text_b, contract_name, contract_name_b)

                # Build concise chat response
                more_favorable = result.get('more_label_favorable', 'neutral')
                winner = contract_name if more_favorable == 'a' else (contract_name_b if more_favorable == 'b' else 'Neither')

                # Get comparison mode from metadata
                metadata = result.get('_metadata', {})
                comparison_mode = metadata.get('comparison_mode', 'standard')

                # Get top key differences with refs
                key_diffs = []
                for diff in result.get('key_differences', [])[:5]:
                    if isinstance(diff, dict):
                        key_diffs.append({
                            "aspect": diff.get('aspect', ''),
                            "contract_a": diff.get('contract_a', '')[:60],
                            "contract_b": diff.get('contract_b', '')[:60],
                            "preference": diff.get('label_preference', '').upper(),
                            "impact": diff.get('label_impact', '')[:100] if diff.get('label_impact') else ''
                        })

                # Financial comparison
                fin_comp = result.get('financial_comparison', {})
                financial_summary = {
                    "contract_a_investment": fin_comp.get('contract_a', {}).get('label_investment', 'N/A') if isinstance(fin_comp.get('contract_a'), dict) else 'N/A',
                    "contract_b_investment": fin_comp.get('contract_b', {}).get('label_investment', 'N/A') if isinstance(fin_comp.get('contract_b'), dict) else 'N/A',
                    "lower_cost": fin_comp.get('lower_label_cost', 'N/A'),
                    "better_margin": fin_comp.get('better_label_margin', 'N/A')
                }

                # Rights comparison
                rights_comp = result.get('rights_comparison', {})
                rights_summary = {
                    "contract_a_duration": rights_comp.get('contract_a', {}).get('rights_duration', 'N/A') if isinstance(rights_comp.get('contract_a'), dict) else 'N/A',
                    "contract_b_duration": rights_comp.get('contract_b', {}).get('rights_duration', 'N/A') if isinstance(rights_comp.get('contract_b'), dict) else 'N/A',
                    "stronger_rights": rights_comp.get('stronger_label_rights', 'N/A')
                }

                # Risk comparison
                risk_comp = result.get('risk_comparison', {})

                # Section winners (for sectioned mode)
                section_winners = result.get('section_winners', {})

                # Deal breakers
                deal_breakers = []
                for db in result.get('deal_breakers', [])[:3]:
                    if isinstance(db, dict):
                        deal_breakers.append({
                            "contract": db.get('contract', ''),
                            "issue": db.get('issue', '')[:100]
                        })

                chat_summary = {
                    "headline": f"CONTRACT COMPARISON: {contract_name} vs {contract_name_b}",
                    "comparison_mode": comparison_mode,
                    "overall_winner": {
                        "more_favorable_to_label": winner,
                        "verdict": "Contract A" if more_favorable == 'a' else ("Contract B" if more_favorable == 'b' else "Neutral - Neither clearly better")
                    },
                    "section_breakdown": {
                        "financial": section_winners.get('financial', fin_comp.get('lower_label_cost', 'N/A')),
                        "rights": section_winners.get('rights', rights_comp.get('stronger_label_rights', 'N/A')),
                        "obligations": section_winners.get('obligations', 'N/A'),
                        "termination_risk": section_winners.get('termination_risk', risk_comp.get('lower_label_risk', 'N/A'))
                    },
                    "financial_comparison": financial_summary,
                    "rights_comparison": rights_summary,
                    "risk_comparison": {
                        "contract_a_risk": risk_comp.get('contract_a_risk_level', 'N/A'),
                        "contract_b_risk": risk_comp.get('contract_b_risk_level', 'N/A'),
                        "lower_risk": risk_comp.get('lower_label_risk', 'N/A')
                    },
                    "key_differences": key_diffs,
                    "deal_breakers": deal_breakers if deal_breakers else "None identified",
                    "overall_assessment": result.get('overall_assessment', ''),
                    "recommended_terms": result.get('recommended_standard_terms', [])[:3]
                }

                return json.dumps({
                    "status": "success",
                    "action": "compare_contracts",
                    "contract_a": contract_name,
                    "contract_b": contract_name_b,
                    "chat_response": chat_summary,
                    "_full_data": {"comparison": result}
                }, indent=2)

            else:
                return json.dumps({
                    "status": "error",
                    "message": f"Unknown action: {action}",
                    "valid_actions": ["list_contracts", "analyze_contract", "extract_clauses",
                                     "summarize_contract", "identify_risks", "compare_contracts"]
                }, indent=2)

        except Exception as e:
            logging.error(f"ContractAnalysisAgent error: {e}")
            return json.dumps({
                "status": "error",
                "message": str(e),
                "type": type(e).__name__
            }, indent=2)


if __name__ == "__main__":
    # Test the agent
    agent = ContractAnalysisAgent()

    print("Testing ContractAnalysisAgent...")
    print("\n1. Listing contracts:")
    print(agent.perform(action="list_contracts"))
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
