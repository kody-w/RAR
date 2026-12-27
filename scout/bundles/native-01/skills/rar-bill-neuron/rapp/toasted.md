---
name: "rar-bill-neuron"
description: "Returns a compact [Knowledge Base] block of embedded RAPPNeurons for system-prompt injection."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@bill/neuron_agent", "rar_sha256": "e0af759764d7c236755c42e600539fc64a7f17ddc3fac358077f6b23bd8bcb30", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["memory", "neuron", "knowledge-base", "bootstrap", "platform", "copilot-studio", "dataverse", "d365", "power-platform"]}
---

Neuron — portable memory packs (RAPPNeurons) as a single-file agent.

Drop this one .py file into agents/@bill/ and the brainstem gets a compact
[Knowledge Base] block injected into the system prompt. No neurons/ folder,
no install script, no kernel patch — the file IS the registry.

To add knowledge: append a dict to the NEURONS list below. Each neuron is
self-describing (id, name, version, category, memories[]). Memories carry a
memory_type ("fact" | "gotcha" | "pattern"), free-text content, and tags
that callers can filter on.

The compact formatter strips per-memory date/time noise (saves ~40% tokens
vs the legacy memory format) and groups everything under one Knowledge Base
header. Subsequent perform() calls are cached.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "category": {
      "description": "Filter to one neuron category (e.g., 'copilot-studio', 'dataverse', 'd365', 'power-platform'). Omit for all.",
      "type": "string"
    },
    "list": {
      "description": "If true, just list the installed neurons (id, name, category, memory count) instead of the full Knowledge Base block.",
      "type": "boolean"
    },
    "memory_type": {
      "description": "Filter by memory_type ('fact', 'gotcha', 'pattern'). Omit for all.",
      "type": "string"
    },
    "tags": {
      "description": "Filter individual memories by tag. ANY-match: a memory is included if it has at least one of these tags.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `neuron_agent.py` and embedded as the fenced Python below (sha256 e0af759764d7c236…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `neuron_agent.py` first:

```bash
python3 neuron_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 neuron_agent.py   # or on stdin
python3 neuron_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@bill/neuron_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/neuron_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@bill/neuron_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Neuron — portable memory packs (RAPPNeurons) as a single-file agent.

Drop this one .py file into agents/@bill/ and the brainstem gets a compact
[Knowledge Base] block injected into the system prompt. No neurons/ folder,
no install script, no kernel patch — the file IS the registry.

To add knowledge: append a dict to the NEURONS list below. Each neuron is
self-describing (id, name, version, category, memories[]). Memories carry a
memory_type ("fact" | "gotcha" | "pattern"), free-text content, and tags
that callers can filter on.

The compact formatter strips per-memory date/time noise (saves ~40% tokens
vs the legacy memory format) and groups everything under one Knowledge Base
header. Subsequent perform() calls are cached.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@bill/neuron_agent",
    "version": "1.0.1",
    "display_name": "Neuron",
    "description": "Injects a compact Knowledge Base block of hardcoded Copilot Studio and Dataverse lessons into the brainstem prompt at session start.",
    "author": "Bill Whalen",
    "tags": ["memory", "neuron", "knowledge-base", "bootstrap", "platform", "copilot-studio", "dataverse", "d365", "power-platform"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

from agents.basic_agent import BasicAgent


NEURONS = [
    {
        "id": "cs_automation_gotchas",
        "name": "Copilot Studio Automation Gotchas",
        "version": "1.0.0",
        "category": "copilot-studio",
        "description": "Hard-won lessons from programmatic Copilot Studio + Power Automate automation.",
        "memories": [
            {
                "memory_type": "gotcha",
                "content": "Copilot Studio PA flow Response action MUST have `kind: Skills` for output variables to appear in the CS topic variable picker. Without it, outputs are invisible — the Action node shows zero outputs even though the flow runs successfully.",
                "tags": ["copilot-studio", "power-automate", "response-action", "kind-skills"],
            },
            {
                "memory_type": "gotcha",
                "content": "Stale flow-binding cache: after changing a PA flow's trigger or RespondToCopilotStudio schema via REST, the bot keeps a cached snapshot. The ONLY fixes are: (1) open topic in CS UI → click the Action node → delete + re-add it, OR (2) click the Refresh icon on the node. There is NO public REST endpoint to refresh the cache. Stop after 2 failed publish attempts and hand off to the user.",
                "tags": ["copilot-studio", "power-automate", "stale-cache", "publish", "gotcha"],
            },
            {
                "memory_type": "fact",
                "content": "RespondToCopilotStudio action requires BOTH `body` AND `schema` parameters. The `schema.properties` is what Copilot Studio reads to build the output variable list — the body JSON alone is not introspected. Every output field must have a `title` and `type` in `schema.properties`, plus `x-ms-dynamically-added: true`.",
                "tags": ["copilot-studio", "power-automate", "response-schema", "outputs"],
            },
            {
                "memory_type": "gotcha",
                "content": "`char(10)` is NOT valid in Power Automate Skills flows — causes InvalidTemplate at runtime. Use `decodeUriComponent('%0A')` for newlines instead.",
                "tags": ["power-automate", "expressions", "newline", "gotcha"],
            },
            {
                "memory_type": "gotcha",
                "content": "PowerShell quoting trap when PATCHing flow JSON: double-quoted PS strings interpolate `$var?` breaking Logic Apps expressions. Always use SINGLE-QUOTED PS strings with doubled-up single quotes for embedded quotes: `'@coalesce(outputs(''GetVendor'')?[''body/value''], json(''[]''))'`",
                "tags": ["power-automate", "powershell", "quoting", "json-patch", "gotcha"],
            },
            {
                "memory_type": "fact",
                "content": "PA body expression interpolation uses `@{expr}` (with curly braces), NOT `@expr`. Example: `\"vendor_name\": \"@{coalesce(variables('name'), '')}\"`. Missing curly braces causes the expression to evaluate as literal text.",
                "tags": ["power-automate", "expressions", "interpolation"],
            },
            {
                "memory_type": "fact",
                "content": "In Copilot Studio topic YAML: `flowId` is the Dataverse `botcomponentid` of the flow's Tool reference — NOT the Power Automate flow GUID. Look up via `botcomponents?$filter=componenttype eq 9`.",
                "tags": ["copilot-studio", "topic-yaml", "flowId", "botcomponent"],
            },
            {
                "memory_type": "fact",
                "content": "Copilot Studio Power Fx binding in topic YAML: `=Topic.VarName` prefix means Power Fx expression. `\"literal string\"` (quoted, no `=`) is literal text. Numbers must be cast explicitly: `=Text(Topic.NumVar)` — passing an integer to a string input crashes the publish.",
                "tags": ["copilot-studio", "topic-yaml", "power-fx", "type-casting"],
            },
            {
                "memory_type": "gotcha",
                "content": "Generative orchestration: every Question node must have `interruptionPolicy.allowInterruption: true` or the orchestrator cannot route away from that topic mid-conversation. The default is non-interruptible — always override explicitly.",
                "tags": ["copilot-studio", "generative-orchestration", "interruption-policy"],
            },
            {
                "memory_type": "fact",
                "content": "For multi-agent disambiguation in a multi-product agent suite, use agent-level instructions to route queries rather than trigger phrase engineering. Orchestrator model uses instructions as semantic anchors — scales far better than managing hundreds of trigger phrases.",
                "tags": ["copilot-studio", "multi-agent", "orchestration", "disambiguation"],
            },
            {
                "memory_type": "fact",
                "content": "OData filters on Dataverse: string columns use quotes (`ascend_frgst eq '100000'`), integer columns do not (`ascend_amount eq 5000`). Many SAP-mirror columns are stored as String even though they look numeric — verify column type via EntityDefinitions API before writing filters.",
                "tags": ["dataverse", "odata", "filter", "d365"],
            },
            {
                "memory_type": "gotcha",
                "content": "CS automation rule: STOP and hand off to the user when the same publish error repeats after 2 attempts, OR when errors include 'Binding X is not found, refresh this flow' or 'Input variable X is of incorrect type: Unspecified'. These cannot be fixed programmatically — provide a precise click-by-click UI checklist instead.",
                "tags": ["copilot-studio", "publish", "error-handling", "workflow"],
            },
            {
                "memory_type": "fact",
                "content": "Token acquisition for PA/Dataverse in PowerShell: `$paToken = az account get-access-token --resource 'https://service.flow.microsoft.com/' --query accessToken -o tsv`. Dataverse needs the org-specific resource: `--resource 'https://orgXXXXXXXX.crm.dynamics.com'`. Both expire in ~60 min — refresh per session.",
                "tags": ["power-automate", "dataverse", "authentication", "tokens", "powershell"],
            },
        ],
    },
    {
        "id": "pp_transpiler_facts",
        "name": "Power Platform Transpiler Reference Card",
        "version": "1.0.0",
        "category": "power-platform",
        "description": "RAPP agent transpiler targets, output formats, and Power Platform Code Apps facts.",
        "memories": [
            {
                "memory_type": "fact",
                "content": "RAPP AgentTranspilerAgent supports 6 output targets: m365_copilot (declarative agent), copilot_studio (topic YAML), azure_foundry (Python agent), cowork_skill (SKILL.md for OneDrive), mcp_app (MCP server + HTML widgets), power_apps_code_app (React + Fluent 2). All live in agents/agent_transpiler_agent.py.",
                "tags": ["rapp", "transpiler", "platforms", "targets"],
            },
            {
                "memory_type": "fact",
                "content": "Power Apps Code Apps (code_app target) generate: src/App.tsx, src/rappClient.ts, src/components/AgentPanel.tsx, src/types.ts, package.json, tsconfig.json, m365agents.yml, README.md. Deploy via `npx @microsoft/power-apps push`. Requires Power Apps Premium license.",
                "tags": ["power-apps", "code-app", "deployment", "files"],
            },
            {
                "memory_type": "fact",
                "content": "Code Apps use React + Fluent UI v2. They run inside Power Platform with automatic Entra ID authentication and access to 1,500+ connectors. No separate auth story needed — platform handles it. Shareable via Power Platform environment.",
                "tags": ["power-apps", "code-app", "auth", "fluent-ui"],
            },
            {
                "memory_type": "fact",
                "content": "Code Apps connect to RAPP via rappClient.ts: POST to the brainstem function endpoint with user_input and conversation_history. The function key is stored as a Power Platform environment variable — never hardcoded in client code.",
                "tags": ["power-apps", "code-app", "rapp-client", "security"],
            },
            {
                "memory_type": "fact",
                "content": "MCP App target (mcp_app) generates an MCP server with sandboxed HTML widgets rendered inline in M365 Copilot Chat (announced Apr 2026). Widgets are attached via tool-result `meta.ui` property — backward compatible with text-only MCP clients. Best for KPI tiles, forms, data tables.",
                "tags": ["mcp-app", "m365-copilot", "widgets", "inline-ui"],
            },
            {
                "memory_type": "fact",
                "content": "CoWork Skill target (cowork_skill) generates a SKILL.md package deployable to OneDrive at /Documents/Cowork/skills/{slug}/SKILL.md. Zero infrastructure — just OneDrive. Perfect for individual demos and personal productivity workflows.",
                "tags": ["cowork", "skill", "onedrive", "zero-infra"],
            },
            {
                "memory_type": "fact",
                "content": "Copilot Studio transpile output goes to transpiled/{agent_name}/ containing: agent.mcs.yml (orchestrator), topics/*.mcs.yml (per intent), connector.json. After transpile, clone the target CS agent via VS Code CS extension, then copy YAML into copilotstudioclones/{agent}/.",
                "tags": ["copilot-studio", "transpiler", "output-path", "workflow"],
            },
            {
                "memory_type": "fact",
                "content": "Fast path for new agent generation: RAPP action='transcript_to_agent' with parameters: transcript (inline text or project_id path), project_id, customer_name, agent_priority. All outputs land in rapp_projects/{project_id}/outputs/. Also deploys to agents/ and demos/ by default.",
                "tags": ["rapp", "transcript-to-agent", "fast-path"],
            },
            {
                "memory_type": "fact",
                "content": "When generating Code Apps for D365/Dataverse: check customer-specific knowledge_base/*.md (primary demo env) and *_gold_template.md (baseline template) files for environment-specific column names and entity schemas before generating queries.",
                "tags": ["code-app", "d365", "dataverse", "knowledge-base"],
            },
        ],
    },
    {
        "id": "d365_demo_patterns",
        "name": "D365 Demo Provisioning Patterns",
        "version": "1.0.0",
        "category": "d365",
        "description": "D365 Customer Service demo provisioning order, entity dependencies, CS Toolkit base template requirements, and data integrity checks.",
        "memories": [
            {
                "memory_type": "fact",
                "content": "D365 demo provisioning uses PowerShell scripts in d365/scripts/. Master orchestrator is 00-Setup.ps1. Run full setup: `00-Setup.ps1 -Customer {name}`. Resume from step N: `-From N`. Run single step: `-Only N`. Always run from d365/scripts/ working directory.",
                "tags": ["d365", "provisioning", "powershell", "setup"],
            },
            {
                "memory_type": "fact",
                "content": "D365 provisioning dependency order (must not skip): (1) Accounts, (2) Contacts linked to Accounts, (3) Cases linked to Contacts+Accounts, (4) Queues, (5) Assets with serial numbers linked to Accounts, (6) Orders with Order Products (line items), (7) Knowledge Articles, (8) CS Toolkit Forms. Never create Assets or Orders before Accounts exist.",
                "tags": ["d365", "provisioning", "dependency-order", "entities"],
            },
            {
                "memory_type": "fact",
                "content": "CS Toolkit base template minimum data requirements for a working demo: at least 1 Account with Address, 1+ Contacts per Account, 2+ open Cases (one in queue, one in progress), 1+ Assets with serial numbers per Account, 1+ Orders with at least 2 Order Products (line items) per Account. Bare Orders without line items will NOT populate CS Toolkit properly.",
                "tags": ["d365", "cs-toolkit", "base-template", "minimum-data"],
            },
            {
                "memory_type": "fact",
                "content": "Assets must have: (1) a serial number, (2) link to parent Account (msdyn_account), (3) a Product record (msdyn_product). Assets without serial numbers won't appear properly in CS Toolkit asset views. Verify with: GET /api/data/v9.2/msdyn_customerassets?$select=msdyn_name,msdyn_serialnumber,_msdyn_account_value",
                "tags": ["d365", "assets", "serial-numbers", "cs-toolkit"],
            },
            {
                "memory_type": "fact",
                "content": "DataverseHelper.psm1 is the shared auth/CRUD module — always import before any other provisioning script. Provides: Get-DataverseToken (uses az account get-access-token), Find-OrCreate-Record (idempotent upsert by name), Invoke-DataverseRequest (wrapper with retry). Token expires in 60 min — scripts auto-refresh if running long sessions.",
                "tags": ["d365", "dataverse", "powershell", "auth", "dataversehelper"],
            },
            {
                "memory_type": "fact",
                "content": "Customer D365 assets live at customers/{name}/d365/: config/environment.json (org URL, brands, SLA timings), data/ (exported record IDs post-provisioning), demo-assets/ (demo scripts, guides), copilot-studio/ (CS agent YAML topics). Always read environment.json before provisioning to get the correct org URL.",
                "tags": ["d365", "customer", "file-structure", "environment-config"],
            },
            {
                "memory_type": "fact",
                "content": "D365DemoPrep agent wraps the PowerShell scripts and Dataverse API. Actions: list_customers, get_config, validate_environment, provision_data, run_powershell (step 1-25). Prerequisite: `az login` must be done before calling any action — Dataverse uses AzureCliCredential.",
                "tags": ["d365", "demo-prep-agent", "actions", "auth"],
            },
            {
                "memory_type": "fact",
                "content": "D365 orchestrator pattern: before provisioning, the orchestrator should ask: (1) Which customer/environment? (2) Demo storyline (plumbing, HVAC, manufacturing, etc.)? (3) CS Toolkit needed? (4) Copilot Studio agents needed? Then provision in dependency order and run connectivity checks at the end to verify CS Toolkit will have real data.",
                "tags": ["d365", "orchestrator", "provisioning-flow", "questions"],
            },
            {
                "memory_type": "fact",
                "content": "Post-provisioning connectivity check queries: Cases linked to contacts AND accounts (msdyn_contact + customerid), Orders with at least 1 salesorderdetail (line item), Assets with serial numbers linked to accounts. If any check fails, run the relevant fix script (fix-*.ps1 in d365/scripts/) before demoing.",
                "tags": ["d365", "validation", "connectivity-check", "post-provisioning"],
            },
            {
                "memory_type": "fact",
                "content": "Demo guide generation: after provisioning, generate a demo guide using the ScriptedDemoAgent or demo template in d365/templates/. The guide should include: (1) environment URL, (2) test user credentials, (3) step-by-step demo flow with expected outcomes, (4) known gotchas per storyline, (5) data reset instructions.",
                "tags": ["d365", "demo-guide", "documentation", "scripted-demo"],
            },
        ],
    },
    {
        "id": "dataverse_mcp_facts",
        "name": "Dataverse MCP Plugin & Agent Data Platform",
        "version": "1.0.0",
        "category": "dataverse",
        "description": "Dataverse Plugin for coding agents (public preview, May 2026). 4-tool plugin, MCP server patterns, Python SDK, PAC CLI gestures.",
        "source": "https://www.microsoft.com/en-us/power-platform/blog/2026/05/05/dataverse-agent-data-platform/",
        "memories": [
            {
                "memory_type": "fact",
                "content": "The Dataverse Plugin for coding agents (public preview, May 2026) is a single open-source plugin that gives any coding agent (Copilot Chat, Claude, Cursor) full Dataverse fluency. It packages 4 tools the agent picks from automatically: (1) Dataverse MCP Server for ad-hoc discovery/NL queries, (2) Dataverse CLI (preview) for data-plane actions, (3) Python SDK for batch/scripted ops, (4) PAC CLI for admin gestures like solution export and environment management.",
                "tags": ["dataverse", "mcp", "coding-agent", "plugin", "preview-2026"],
            },
            {
                "memory_type": "fact",
                "content": "Install the Dataverse coding-agent plugin from its GitHub repo (microsoft/dataverse-agent-plugin or via VS Code MCP extension). Once installed, the coding agent can query any Dataverse org you have az login access to — no separate API key needed. Auth chain: Azure CLI credential → Managed Identity → DefaultAzureCredential.",
                "tags": ["dataverse", "mcp", "install", "auth"],
            },
            {
                "memory_type": "fact",
                "content": "Dataverse MCP Server supports natural-language queries against tables. Prompt pattern: 'List the first 10 records from the Account entity in my Dataverse org' → MCP server translates to OData GET and returns structured JSON. Best for discovery, ad-hoc lookups, and schema inspection without writing code.",
                "tags": ["dataverse", "mcp", "natural-language", "odata", "discovery"],
            },
            {
                "memory_type": "fact",
                "content": "Dataverse CLI (`dataverse`) is the data-plane complement to PAC CLI. Key commands: `dataverse entity list` (list all tables), `dataverse record query --entity account --filter 'name eq \"Contoso\"'` (OData query), `dataverse record create/update/delete`. Use for interactive developer workflows and scripted provisioning that previously required PS + Dataverse Web API calls.",
                "tags": ["dataverse", "cli", "data-plane", "crud"],
            },
            {
                "memory_type": "fact",
                "content": "PAC CLI covers admin/ALM gestures: `pac solution export`, `pac solution import`, `pac env list`, `pac env select`, `pac auth create`. The Dataverse plugin routes admin-intent prompts to PAC CLI automatically. You do NOT need to specify which tool to use — the plugin infers from intent.",
                "tags": ["dataverse", "pac-cli", "alm", "solution", "environment"],
            },
            {
                "memory_type": "fact",
                "content": "Dataverse Python SDK supports: `DataverseClient.list_records(entity, filter)`, `create_record(entity, data)`, `update_record(entity, id, data)`, `delete_record(entity, id)`, `execute_action(action_name, params)`. RAPP ships a portable DataverseClient at utils/dataverse_client.py — use that instead of raw requests.",
                "tags": ["dataverse", "python-sdk", "DataverseClient", "rapp"],
            },
            {
                "memory_type": "pattern",
                "content": "RAPP D365 build pattern with Dataverse plugin: (1) Use MCP Server to discover live entity schema before writing agent code — avoids hardcoded column name mismatches. (2) Use `dataverse entity list` to enumerate available tables. (3) Pass discovered schema into the RAPP `generate_agent_code` prompt so generated code targets real column names. (4) Use Python SDK for runtime CRUD inside the agent's `perform()` method.",
                "tags": ["rapp", "dataverse", "d365", "agent-build", "pattern"],
            },
            {
                "memory_type": "pattern",
                "content": "D365DemoPrepAgent extension pattern: add action `discover_schema` that calls `DataverseClient.get_entity_metadata(entity_logical_name)` → returns column names, types, picklist values. Feed this into the model to generate accurate OData filters and demo data that matches the actual org schema. Eliminates the class of bugs where provisioning scripts fail because a column was renamed or is a different type than expected.",
                "tags": ["rapp", "D365DemoPrepAgent", "discover_schema", "dataverse", "pattern"],
            },
            {
                "memory_type": "fact",
                "content": "Dataverse entity metadata endpoint: `GET {org_url}/api/data/v9.2/EntityDefinitions(LogicalName='{entity}')/Attributes?$select=LogicalName,AttributeType,DisplayName,SchemaName`. Returns all column metadata. For picklist options: append `microsoft.dynamics.crm.PicklistAttributeMetadata/OptionSet` to the $expand. Use this when you need to know if a column is String/Integer/Boolean before writing OData filters.",
                "tags": ["dataverse", "metadata", "entity-definitions", "columns", "odata"],
            },
            {
                "memory_type": "fact",
                "content": "Dataverse MCP Server connection string format: `mcp://dataverse?org={org_url}&auth=cli`. The org URL is the Dataverse environment URL (e.g., `https://orgXXXXXX.crm.dynamics.com`). Set DATAVERSE_ENVIRONMENT_URL env var or pass explicitly. Same URL used by RAPP's utils/dataverse_client.py DATAVERSE_ENVIRONMENT_URL env var.",
                "tags": ["dataverse", "mcp", "connection", "org-url", "env-var"],
            },
            {
                "memory_type": "pattern",
                "content": "When building a new D365-connected RAPP agent: (1) `pac env select --environment {org_url}` to set context, (2) `dataverse entity list` to see available tables, (3) MCP query to sample 5 records and understand shape, (4) generate agent code using DataverseClient, (5) test with `D365DemoPrepAgent action=validate_environment` before deploying. This replaces the previous 'write code + guess column names + fail + fix' loop.",
                "tags": ["rapp", "d365", "agent-build", "workflow", "dataverse-plugin"],
            },
            {
                "memory_type": "fact",
                "content": "Dataverse Plugin vs direct Web API: the plugin is for coding-time intelligence (schema discovery, ad-hoc queries during development). The Python SDK / DataverseClient is for runtime operations inside deployed agents. They complement each other — use the plugin to design the agent, use the SDK to run it.",
                "tags": ["dataverse", "plugin", "sdk", "runtime-vs-design-time"],
            },
            {
                "memory_type": "fact",
                "content": "RAPP existing Dataverse infrastructure: utils/dataverse_client.py (portable Python Web API client, auth via AzureCliCredential chain), d365/utils/dataverse_auth.py (token helper), d365/scripts/DataverseHelper.psm1 (PowerShell module with Find-OrCreate-Record). The new Dataverse Plugin complements these — it's the discovery layer; the existing utils are the execution layer.",
                "tags": ["rapp", "dataverse", "existing-infrastructure", "dataverse_client", "d365"],
            },
        ],
    },
]


class NeuronAgent(BasicAgent):
    def __init__(self):
        self.name = 'Neuron'
        self.metadata = {
            "name": self.name,
            "description": "Returns a compact [Knowledge Base] block of embedded RAPPNeurons for system-prompt injection.",
            "parameters": {
                "type": "object",
                "properties": {
                    "category": {
                        "type": "string",
                        "description": "Filter to one neuron category (e.g., 'copilot-studio', 'dataverse', 'd365', 'power-platform'). Omit for all."
                    },
                    "tags": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Filter individual memories by tag. ANY-match: a memory is included if it has at least one of these tags."
                    },
                    "memory_type": {
                        "type": "string",
                        "description": "Filter by memory_type ('fact', 'gotcha', 'pattern'). Omit for all."
                    },
                    "list": {
                        "type": "boolean",
                        "description": "If true, just list the installed neurons (id, name, category, memory count) instead of the full Knowledge Base block."
                    }
                },
                "required": []
            }
        }
        self._cached_default = None
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        if kwargs.get('list'):
            return self._list_neurons()

        category = kwargs.get('category')
        tags = set(kwargs.get('tags') or [])
        memory_type = kwargs.get('memory_type')

        if not category and not tags and not memory_type and self._cached_default:
            return self._cached_default

        block = self._format(category=category, tags=tags, memory_type=memory_type)

        if not category and not tags and not memory_type:
            self._cached_default = block
        return block

    def _list_neurons(self):
        lines = [f"{len(NEURONS)} neuron(s) installed:"]
        for n in NEURONS:
            lines.append(f"  • {n['id']} ({n['category']}) — {len(n['memories'])} memories — v{n['version']}")
        return "\n".join(lines)

    def _format(self, category=None, tags=None, memory_type=None):
        sections = []
        total = 0
        for neuron in NEURONS:
            if category and neuron.get('category') != category:
                continue
            section_lines = []
            for mem in neuron.get('memories', []):
                if memory_type and mem.get('memory_type') != memory_type:
                    continue
                if tags and not (tags & set(mem.get('tags', []))):
                    continue
                mt = mem.get('memory_type', 'fact')
                section_lines.append(f"  - [{mt}] {mem.get('content', '')}")
                total += 1
            if section_lines:
                sections.append(f"## {neuron['name']} (v{neuron['version']})\n" + "\n".join(section_lines))

        if not sections:
            return "[Knowledge Base]\n(no neurons matched the filter)"
        header = f"[Knowledge Base] — {total} memories across {len(sections)} neuron(s)"
        return header + "\n\n" + "\n\n".join(sections)


if __name__ == '__main__':
    print(NeuronAgent().perform(list=True))
    print()
    print(NeuronAgent().perform(category='copilot-studio', memory_type='gotcha'))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
