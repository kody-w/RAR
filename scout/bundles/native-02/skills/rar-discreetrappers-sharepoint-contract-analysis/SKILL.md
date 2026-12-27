---
name: "rar-discreetrappers-sharepoint-contract-analysis"
description: "Analyzes recording and entertainment contracts FROM THE LABEL'S PERSPECTIVE. Identifies risks to the label, flags artist-favorable terms, extracts clauses, and generates executive summaries for label decision-makers. Supports PDF, DOCX, and TXT formats."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/sharepoint_contract_analysis_agent", "rar_sha256": "6bfac36ced9e10e89b7a35b6e3a7464d3cc66e4f8832feedbbde899852aa3893", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "Bill Whalen", "tags": ["integrations", "sharepoint", "contracts", "analysis", "legal"]}
---

# ContractAnalysis

Reads recording contracts from the record label's side, lists the risks and compares two deals.

- **Needs:** contracts in Azure file storage (AZURE_STORAGE_ACCOUNT_NAME, AZURE_FILES_SHARE_NAME), AZURE_OPENAI_ENDPOINT and Azure's Python packages
- **Sends:** the contract's text, to your Azure OpenAI; its report, to your Azure file storage

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "list_contracts"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `sharepoint_contract_analysis_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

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

## From its maker

Agent: ContractAnalysisAgent
Purpose: Analyze, interpret, and summarize contracts stored in Azure File Storage
Data Sources: Azure File Storage (contracts/ folder), Azure OpenAI for analysis
Production Ready: Reads real documents, extracts text, performs AI-powered analysis

Supported formats: PDF, DOCX, TXT
Storage path: contracts/ folder in Azure File Storage

## In this folder

`sharepoint_contract_analysis_agent.py` is `@discreetRappers/sharepoint_contract_analysis_agent` 1.0.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
