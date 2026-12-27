---
name: "rar-kody-w-connected-solution"
description: "Turn an agent stack (a folder of BasicAgent *.py files + optional metadata.json) or an explicit list of sub-agents into ONE import-ready Microsoft Copilot Studio connected-agent solution: an orchestrator plus one connected sub-agent per agent, wired with InvokeConnectedAgentTaskAction. When an agent.py carries its compiled CapIR (t2p-capir/1.0) \u2014 or one can be recompiled from its seeded data \u2014 each sub-agent ALSO gets a REAL deterministic capability topic that runs the same steps as the agent.py's perform() (trigger -> the user's real query -> filter the seeded records -> branch -> respond, plus the document for artifact capabilities); only the data is mocked, so flipping the in-topic Table() to a live Dataverse / SharePoint connector is the one-line move to production. No code deploy. Bot names are auto-capped to 42 chars and orchestrator channels default off so it imports and publishes fully headlessly."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/connected_solution_agent", "rar_sha256": "2653cc11fe301bc460b4fd94cffb59bfc854f1d88fb5f35a363e3b4aba52e6ce", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.3", "author": "Kody Wildfeuer", "tags": ["copilot_studio", "connected_agents", "power_platform", "deploy", "integration", "converter"]}
---

Connected Solution Agent — turn a set of agents into ONE Microsoft Copilot Studio
connected-agent solution (an orchestrator + one connected sub-agent per agent).

WHAT IT DOES
------------
Given an "agent stack" (a folder of BasicAgent `*.py` files + an optional
`metadata.json`) or an explicit list of sub-agents, this agent emits a single,
import-ready Copilot Studio solution `.zip` shaped as:

    orchestrator bot  +  one connected SUB-AGENT bot per agent
    wired by componenttype=9 InvokeConnectedAgentTaskAction components

Instead of cramming every capability into one base agent's instructions, each
agent becomes its own separately-registerable connected agent (the unit
OneTrust / Agent 365 govern), and a generative orchestrator routes to them.

Every bot is a GPT agent (gpt.default instructions + code interpreter); no Azure
Function / custom connector. AND — when a sub-agent's source agent.py carries its
compiled CapIR (t2p-capir/1.0), or one can be recompiled from its seeded data —
that sub-agent ALSO gets a REAL deterministic capability topic that runs the same
steps as the agent.py's perform() (OnRecognizedIntent on the agent's triggers ->
Question for the user's real input -> a Table() of the SEEDED records -> Filter by
the real query -> branch -> SendActivity, plus a document render for artifact
capabilities). The control flow is real; only the DATA is mocked, so flipping the
in-topic Table() to a live Dataverse / SharePoint connector (binding.connector) is
the one-line move to production and the same logic runs unchanged. The emitted
package uses the exact structure of a real exported Copilot Studio solution, so it
imports with no code.

PROVEN LIVE — and the two non-obvious fixes baked in
----------------------------------------------------
This was imported AND published end-to-end into a real Copilot Studio
environment. The live test surfaced two things static checks cannot, both now
handled automatically:

  1. Bot-name 42-char limit. Dataverse rejects any bot whose display name is
     longer than 42 characters (error 10004). Bot names are capped to 42 here,
     keeping a trailing "Orchestrator" intact.

  2. Orchestrator publish + channels. A headless `pac copilot publish` cannot
     do the Bot Framework / M365 channel app-registration, so an orchestrator
     that declares channels fails publish with a 409 ExternalServiceException.
     Channels are therefore OFF by default (the whole solution then imports and
     publishes fully headlessly). Set orchestrator_channels=true only if you
     will publish the orchestrator in the maker portal (where the channel
     registration + consent happens) to expose it on M365 Copilot / Teams.

USAGE (as a RAPP agent)
-----------------------
    perform(stack_dir="path/to/my_stack")              # build from a stack
    perform(subagents=[{...}, {...}], solution_name="MyPack")   # or explicit

DEPLOY THE RESULT
-----------------
    Autonomous (built in — PURE Web API, stdlib only):
      perform(stack_dir="my_stack", deploy=true)
      Imports the solution into your Microsoft Copilot Studio (Dataverse)
      environment via the Web API ImportSolution action, then publishes every bot
      via PvaPublish (SUB-AGENTS FIRST, ORCHESTRATOR LAST — a connected-agent root
      409s if its children are not published yet). NO pac CLI, NO subprocess, NO
      binary — the IDENTICAL code runs in a local brainstem AND an
      Azure-Function-hosted brainstem. App-registration credentials are read ONLY
      from env (DYNAMICS_365_CLIENT_ID / DYNAMICS_365_CLIENT_SECRET /
      DYNAMICS_365_TENANT_ID / DYNAMICS_365_RESOURCE) or a settings file
      (credentials_path=, ~/.rapp_deploy_settings.json, RAPP_DEPLOY_SETTINGS, or
      ./local.settings.json) — the secret NEVER travels through chat.

    M365 Copilot / Teams exposure:
      regenerate with orchestrator_channels=true, import, then open the
      orchestrator in Copilot Studio and Publish (handles channel registration).

Self-contained: standard library only. Drop into any RAPP agents/ directory.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "capir_mode": {
      "description": "How to build the deterministic per-capability topic inside each sub-agent (the topic that runs the agent.py's perform() logic on STATIC synthetic stand-in data): 'auto' (default) uses an embedded CapIR, else real seeded data, else SYNTHESIZES static stand-in records from the agent's inferred data shape \u2014 so EVERY agent.py maps to a self-documented topic; 'static' uses only real seeded data (no synthetic stand-in); 'embedded' uses only an embedded CapIR; 'off' emits instructions-only sub-agents. Synthetic data is the swap-for-live seam (Table() -> connector).",
      "type": "string"
    },
    "credentials_path": {
      "description": "Path to a local.settings.json-style file holding DYNAMICS_365_CLIENT_ID / DYNAMICS_365_CLIENT_SECRET / DYNAMICS_365_TENANT_ID / DYNAMICS_365_RESOURCE (under a top-level 'Values' object or at the root). Used only for deploy; the secret is never echoed back. If omitted, env vars / ~/.rapp_deploy_settings.json / ./local.settings.json are tried.",
      "type": "string"
    },
    "deploy": {
      "description": "When true, AUTONOMOUSLY import the solution into your Microsoft Copilot Studio (Dataverse) environment and publish every bot (sub-agents first, orchestrator last) \u2014 no pac CLI needed, stdlib only. App-registration credentials are read ONLY from env vars (DYNAMICS_365_CLIENT_ID / DYNAMICS_365_CLIENT_SECRET / DYNAMICS_365_TENANT_ID / DYNAMICS_365_RESOURCE) or a settings file \u2014 NEVER from chat. Default false (package only).",
      "type": "boolean"
    },
    "environment_url": {
      "description": "Optional override for the target Dataverse environment URL (e.g. https://yourorg.crm.dynamics.com). Defaults to DYNAMICS_365_RESOURCE from the creds.",
      "type": "string"
    },
    "orchestrator_channels": {
      "description": "Declare MsTeams + M365 Copilot channels on the orchestrator. Default false (headlessly publishable). True requires a maker-portal publish.",
      "type": "boolean"
    },
    "orchestrator_name": {
      "description": "Orchestrator display name (auto-capped to 42 chars, 'Orchestrator' kept).",
      "type": "string"
    },
    "output_path": {
      "description": "Where to write the .zip. Defaults to <SolutionName>_connected_solution.zip.",
      "type": "string"
    },
    "publish": {
      "description": "When deploy=true, also publish the bots after import (default true). false imports without publishing.",
      "type": "boolean"
    },
    "publisher_display": {
      "description": "Solution publisher friendly name (default 'Default Publisher').",
      "type": "string"
    },
    "publisher_name": {
      "description": "Solution publisher unique name (default 'DefaultPublisher'). Pair a fresh publisher_name with a fresh publisher_prefix to create a brand-new publisher.",
      "type": "string"
    },
    "publisher_prefix": {
      "description": "Customization prefix for the bot schema names (2-8 lowercase alphanumerics, default 'rapp'). Use a FRESH prefix to mint brand-new, isolated bots + a distinct solution instead of updating ones that already exist.",
      "type": "string"
    },
    "solution_display_name": {
      "description": "Solution friendly name.",
      "type": "string"
    },
    "solution_name": {
      "description": "Solution unique name (alphanumeric). Defaults from metadata.json id / stack folder name.",
      "type": "string"
    },
    "stack_dir": {
      "description": "Path to an agent stack folder. Each BasicAgent *.py under it (or its agents/ subfolder) becomes one connected sub-agent; metadata.json (name/description/features/starters) shapes the orchestrator.",
      "type": "string"
    },
    "subagents": {
      "description": "Alternative to stack_dir: explicit sub-agents, each an object with agent_name, display_name, description, instructions.",
      "type": "array"
    },
    "version": {
      "description": "Solution version, e.g. 1.0.0.0.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `connected_solution_agent.py` and embedded as the fenced Python below (sha256 2653cc11fe301bc4…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `connected_solution_agent.py` first:

```bash
python3 connected_solution_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 connected_solution_agent.py   # or on stdin
python3 connected_solution_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/connected_solution_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/connected_solution_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/connected_solution_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Connected Solution Agent — turn a set of agents into ONE Microsoft Copilot Studio
connected-agent solution (an orchestrator + one connected sub-agent per agent).

WHAT IT DOES
------------
Given an "agent stack" (a folder of BasicAgent `*.py` files + an optional
`metadata.json`) or an explicit list of sub-agents, this agent emits a single,
import-ready Copilot Studio solution `.zip` shaped as:

    orchestrator bot  +  one connected SUB-AGENT bot per agent
    wired by componenttype=9 InvokeConnectedAgentTaskAction components

Instead of cramming every capability into one base agent's instructions, each
agent becomes its own separately-registerable connected agent (the unit
OneTrust / Agent 365 govern), and a generative orchestrator routes to them.

Every bot is a GPT agent (gpt.default instructions + code interpreter); no Azure
Function / custom connector. AND — when a sub-agent's source agent.py carries its
compiled CapIR (t2p-capir/1.0), or one can be recompiled from its seeded data —
that sub-agent ALSO gets a REAL deterministic capability topic that runs the same
steps as the agent.py's perform() (OnRecognizedIntent on the agent's triggers ->
Question for the user's real input -> a Table() of the SEEDED records -> Filter by
the real query -> branch -> SendActivity, plus a document render for artifact
capabilities). The control flow is real; only the DATA is mocked, so flipping the
in-topic Table() to a live Dataverse / SharePoint connector (binding.connector) is
the one-line move to production and the same logic runs unchanged. The emitted
package uses the exact structure of a real exported Copilot Studio solution, so it
imports with no code.

PROVEN LIVE — and the two non-obvious fixes baked in
----------------------------------------------------
This was imported AND published end-to-end into a real Copilot Studio
environment. The live test surfaced two things static checks cannot, both now
handled automatically:

  1. Bot-name 42-char limit. Dataverse rejects any bot whose display name is
     longer than 42 characters (error 10004). Bot names are capped to 42 here,
     keeping a trailing "Orchestrator" intact.

  2. Orchestrator publish + channels. A headless `pac copilot publish` cannot
     do the Bot Framework / M365 channel app-registration, so an orchestrator
     that declares channels fails publish with a 409 ExternalServiceException.
     Channels are therefore OFF by default (the whole solution then imports and
     publishes fully headlessly). Set orchestrator_channels=true only if you
     will publish the orchestrator in the maker portal (where the channel
     registration + consent happens) to expose it on M365 Copilot / Teams.

USAGE (as a RAPP agent)
-----------------------
    perform(stack_dir="path/to/my_stack")              # build from a stack
    perform(subagents=[{...}, {...}], solution_name="MyPack")   # or explicit

DEPLOY THE RESULT
-----------------
    Autonomous (built in — PURE Web API, stdlib only):
      perform(stack_dir="my_stack", deploy=true)
      Imports the solution into your Microsoft Copilot Studio (Dataverse)
      environment via the Web API ImportSolution action, then publishes every bot
      via PvaPublish (SUB-AGENTS FIRST, ORCHESTRATOR LAST — a connected-agent root
      409s if its children are not published yet). NO pac CLI, NO subprocess, NO
      binary — the IDENTICAL code runs in a local brainstem AND an
      Azure-Function-hosted brainstem. App-registration credentials are read ONLY
      from env (DYNAMICS_365_CLIENT_ID / DYNAMICS_365_CLIENT_SECRET /
      DYNAMICS_365_TENANT_ID / DYNAMICS_365_RESOURCE) or a settings file
      (credentials_path=, ~/.rapp_deploy_settings.json, RAPP_DEPLOY_SETTINGS, or
      ./local.settings.json) — the secret NEVER travels through chat.

    M365 Copilot / Teams exposure:
      regenerate with orchestrator_channels=true, import, then open the
      orchestrator in Copilot Studio and Publish (handles channel registration).

Self-contained: standard library only. Drop into any RAPP agents/ directory.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/connected_solution_agent",
    "version": "1.0.3",
    "display_name": "ConnectedSolution",
    "description": "Packages a BasicAgent stack into an import-ready Copilot Studio connected-agents solution zip, optionally publishing via the Dataverse Web API.",
    "author": "Kody Wildfeuer",
    "tags": ["copilot_studio", "connected_agents", "power_platform", "deploy", "integration", "converter"],
    "category": "integrations",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

import io
import os
import re
import sys
import json
import ast
import base64
import uuid
import zipfile
import logging
import urllib.request
import urllib.parse
import urllib.error
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

# PUBLISHER PREFIX. Kody, 2026-08-27: "make it aibast for now."
#
# Env-overridable rather than hardcoded, because this repo is public: a bare "aibast"
# default would stamp every stranger's generated solution with a publisher that is not
# theirs, and a solution carrying the wrong publisher is a real problem for them to unpick
# in a tenant. Setting RAPP_PUBLISHER_PREFIX overrides it; unset, it is aibast.
_DEFAULT_PUBLISHER_PREFIX = os.getenv("RAPP_PUBLISHER_PREFIX", "aibast")

logger = logging.getLogger("connected_solution_agent")

# BasicAgent base — use the RAPP runtime's when present, else a minimal shim so
# this file also runs standalone (python connected_solution_agent.py <stack_dir>).
try:  # the RAPP runtime's base when hosted; a minimal shim when standalone
    from agents.basic_agent import BasicAgent  # type: ignore
except ImportError:
    try:
        from basic_agent import BasicAgent  # type: ignore
    except ImportError:
        class BasicAgent:  # minimal fallback
            def __init__(self, name=None, metadata=None):
                self.name = name or getattr(self, "name", self.__class__.__name__)
                self.metadata = metadata or getattr(self, "metadata", {})

# ============================================================================
# Embedded Copilot Studio solution templates (verbatim from the proven packager)
# ============================================================================

DEFAULT_ICON_BASE64 = (
    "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"
)

SOLUTION_XML_NATIVE = """\
<ImportExportXml version="9.2.26023.151" SolutionPackageVersion="9.2" languagecode="1033" generatedBy="CrmLive" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" OrganizationVersion="9.2.26023.151" OrganizationSchemaType="Standard" CRMServerServiceabilityVersion="9.2.26024.00146">
  <SolutionManifest>
    <UniqueName>{solution_unique_name}</UniqueName>
    <LocalizedNames>
      <LocalizedName description="{solution_display_name}" languagecode="1033" />
    </LocalizedNames>
    <Descriptions />
    <Version>{solution_version}</Version>
    <Managed>{managed_flag}</Managed>
    <Publisher>
      <UniqueName>{publisher_unique_name}</UniqueName>
      <LocalizedNames>
        <LocalizedName description="{publisher_display_name}" languagecode="1033" />
      </LocalizedNames>
      <Descriptions>
        <Description description="Auto-generated publisher" languagecode="1033" />
      </Descriptions>
      <EMailAddress xsi:nil="true"></EMailAddress>
      <SupportingWebsiteUrl xsi:nil="true"></SupportingWebsiteUrl>
      <CustomizationPrefix>{publisher_prefix}</CustomizationPrefix>
      <CustomizationOptionValuePrefix>10000</CustomizationOptionValuePrefix>
      <Addresses>
        <Address>
          <AddressNumber>1</AddressNumber>
          <AddressTypeCode xsi:nil="true"></AddressTypeCode>
          <City xsi:nil="true"></City>
          <County xsi:nil="true"></County>
          <Country xsi:nil="true"></Country>
          <Fax xsi:nil="true"></Fax>
          <FreightTermsCode xsi:nil="true"></FreightTermsCode>
          <ImportSequenceNumber xsi:nil="true"></ImportSequenceNumber>
          <Latitude xsi:nil="true"></Latitude>
          <Line1 xsi:nil="true"></Line1>
          <Line2 xsi:nil="true"></Line2>
          <Line3 xsi:nil="true"></Line3>
          <Longitude xsi:nil="true"></Longitude>
          <Name xsi:nil="true"></Name>
          <PostalCode xsi:nil="true"></PostalCode>
          <PostOfficeBox xsi:nil="true"></PostOfficeBox>
          <PrimaryContactName xsi:nil="true"></PrimaryContactName>
          <ShippingMethodCode xsi:nil="true"></ShippingMethodCode>
          <StateOrProvince xsi:nil="true"></StateOrProvince>
          <Telephone1 xsi:nil="true"></Telephone1>
          <Telephone2 xsi:nil="true"></Telephone2>
          <Telephone3 xsi:nil="true"></Telephone3>
          <TimeZoneRuleVersionNumber xsi:nil="true"></TimeZoneRuleVersionNumber>
          <UPSZone xsi:nil="true"></UPSZone>
          <UTCOffset xsi:nil="true"></UTCOffset>
          <UTCConversionTimeZoneCode xsi:nil="true"></UTCConversionTimeZoneCode>
        </Address>
        <Address>
          <AddressNumber>2</AddressNumber>
          <AddressTypeCode xsi:nil="true"></AddressTypeCode>
          <City xsi:nil="true"></City>
          <County xsi:nil="true"></County>
          <Country xsi:nil="true"></Country>
          <Fax xsi:nil="true"></Fax>
          <FreightTermsCode xsi:nil="true"></FreightTermsCode>
          <ImportSequenceNumber xsi:nil="true"></ImportSequenceNumber>
          <Latitude xsi:nil="true"></Latitude>
          <Line1 xsi:nil="true"></Line1>
          <Line2 xsi:nil="true"></Line2>
          <Line3 xsi:nil="true"></Line3>
          <Longitude xsi:nil="true"></Longitude>
          <Name xsi:nil="true"></Name>
          <PostalCode xsi:nil="true"></PostalCode>
          <PostOfficeBox xsi:nil="true"></PostOfficeBox>
          <PrimaryContactName xsi:nil="true"></PrimaryContactName>
          <ShippingMethodCode xsi:nil="true"></ShippingMethodCode>
          <StateOrProvince xsi:nil="true"></StateOrProvince>
          <Telephone1 xsi:nil="true"></Telephone1>
          <Telephone2 xsi:nil="true"></Telephone2>
          <Telephone3 xsi:nil="true"></Telephone3>
          <TimeZoneRuleVersionNumber xsi:nil="true"></TimeZoneRuleVersionNumber>
          <UPSZone xsi:nil="true"></UPSZone>
          <UTCOffset xsi:nil="true"></UTCOffset>
          <UTCConversionTimeZoneCode xsi:nil="true"></UTCConversionTimeZoneCode>
        </Address>
      </Addresses>
    </Publisher>
    <RootComponents />
    <MissingDependencies />
  </SolutionManifest>
</ImportExportXml>"""

CUSTOMIZATIONS_XML_NATIVE = """\
<ImportExportXml xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" OrganizationVersion="9.2.26023.151" OrganizationSchemaType="Standard" CRMServerServiceabilityVersion="9.2.26024.00146">
  <Entities></Entities>
  <Roles></Roles>
  <Workflows></Workflows>
  <FieldSecurityProfiles></FieldSecurityProfiles>
  <Templates />
  <EntityMaps />
  <EntityRelationships />
  <OrganizationSettings />
  <optionsets />
  <CustomControls />
  <EntityDataProviders />
  <connectionreferences>
{connection_references}
  </connectionreferences>
  <Languages>
    <Language>1033</Language>
  </Languages>
</ImportExportXml>"""

CONTENT_TYPES_XML_NATIVE = '<?xml version="1.0" encoding="utf-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="xml" ContentType="application/octet-stream" /><Default Extension="json" ContentType="application/octet-stream" />{overrides}</Types>'

CONTENT_TYPE_OVERRIDE = '<Override PartName="/{part_name}" ContentType="application/octet-stream" />'

BOT_XML = """\
<bot schemaname="{bot_schema}">
  <authenticationmode>2</authenticationmode>
  <authenticationtrigger>1</authenticationtrigger>
  <iconbase64>{icon_base64}</iconbase64>
  <iscustomizable>0</iscustomizable>
  <language>1033</language>
  <name>{bot_display_name}</name>
  <runtimeprovider>0</runtimeprovider>
  <template>default-2.1.0</template>
</bot>"""

BOT_CONFIGURATION_JSON_NATIVE = """{{
  "$kind": "BotConfiguration",
  "settings": {{
    "GenerativeActionsEnabled": true
  }},
  "isAgentConnectable": true,
  "gPTSettings": {{
    "$kind": "GPTSettings",
    "defaultSchemaName": "{gpt_schema}"
  }},
  "aISettings": {{
    "$kind": "AISettings",
    "useModelKnowledge": true,
    "isFileAnalysisEnabled": true,
    "isSemanticSearchEnabled": true,
    "contentModeration": "Low",
    "optInUseLatestModels": false
  }},
  "recognizer": {{
    "$kind": "GenerativeAIRecognizer"
  }}
}}"""

ORCHESTRATOR_CHANNELS_BLOCK = """
  "channels": [
    {
      "$kind": "ChannelDefinition",
      "channelId": "MsTeams"
    },
    {
      "$kind": "ChannelDefinition",
      "channelId": "Microsoft365Copilot"
    }
  ],"""

ORCHESTRATOR_CONFIGURATION_JSON = """{{
  "$kind": "BotConfiguration",{channels_block}
  "settings": {{
    "GenerativeActionsEnabled": true
  }},
  "isAgentConnectable": true,{publish_on_import_line}
  "gPTSettings": {{
    "$kind": "GPTSettings",
    "defaultSchemaName": "{gpt_schema}"
  }},
  "isLightweightBot": false,
  "aISettings": {{
    "$kind": "AISettings",
    "useModelKnowledge": true,
    "isFileAnalysisEnabled": true,
    "isSemanticSearchEnabled": true,
    "contentModeration": "Low",
    "optInUseLatestModels": true
  }},
  "recognizer": {{
    "$kind": "GenerativeAIRecognizer"
  }}
}}"""

GPT_BOTCOMPONENT_XML = """\
<botcomponent schemaname="{schema_name}">
  <componenttype>15</componenttype>
  <iscustomizable>0</iscustomizable>
  <name>{display_name}</name>
  <parentbotid>
    <schemaname>{bot_schema}</schemaname>
  </parentbotid>
  <statecode>0</statecode>
  <statuscode>1</statuscode>
</botcomponent>"""

GPT_DATA_YAML = """\
kind: GptComponentMetadata
displayName: {display_name}
instructions: |-
{instructions_indented}
gptCapabilities:
  webBrowsing: true
  codeInterpreter: true

aISettings:
  model:
    modelNameHint: GPT5Chat

  extensionData:
    lastUsedCustomModel: {{}}

declarativeSkillsMetadata:"""

BOTCOMPONENT_XML = """\
<botcomponent schemaname="{schema_name}">
  <componenttype>{component_type}</componenttype>{description_element}
  <iscustomizable>0</iscustomizable>
  <name>{display_name}</name>
  <parentbotid>
    <schemaname>{bot_schema}</schemaname>
  </parentbotid>
  <statecode>0</statecode>
  <statuscode>1</statuscode>
</botcomponent>"""

CONN_REF_SET_XML = """\
<botcomponent_connectionreferenceset>
{entries}
</botcomponent_connectionreferenceset>"""

INVOKE_CONNECTED_AGENT_BOTCOMPONENT_XML = """\
<botcomponent schemaname="{schema_name}">
  <componenttype>9</componenttype>
  <description>{description}</description>
  <iscustomizable>0</iscustomizable>
  <name>{display_name}</name>
  <parentbotid>
    <schemaname>{orchestrator_schema}</schemaname>
  </parentbotid>
  <statecode>0</statecode>
  <statuscode>1</statuscode>
</botcomponent>"""

INVOKE_CONNECTED_AGENT_DATA = """\
kind: TaskDialog
modelDisplayName: {display_name}
modelDescription: |-
{description_indented}{inputs_block}
action:
  kind: InvokeConnectedAgentTaskAction{input_type_block}
  botSchemaName: {child_schema}
  historyType:
    kind: ConversationHistory"""


def _connected_inputs_yaml(params):
    """The orchestrator-side typed inputs for a connected agent, from the source
    agent.py's perform() params. Per the Copilot Studio connected-agent schema:
    `inputs` (AutomaticTaskInput list) sits at the TaskDialog root and `inputType`
    sits INSIDE the action block. These populate the connected agent's Inputs
    panel and let the orchestrator pass the params when it delegates. Returns
    (inputs_block, input_type_block) — both '' when there are no params."""
    params = params or []
    if not params:
        return "", ""
    inlines, props = [], []
    for entry in params:
        pn = entry[0] if isinstance(entry, (list, tuple)) else entry
        required = bool(entry[2]) if isinstance(entry, (list, tuple)) and len(entry) > 2 else False
        name = re.sub(r"[^A-Za-z0-9_]", "", str(pn)) or "input"
        inlines.append("  - kind: AutomaticTaskInput\n    propertyName: " + name)
        props.append("      " + name + ":\n"
                     "        displayName: " + name + "\n"
                     "        isRequired: " + ("true" if required else "false") + "\n"
                     "        type: String")
    return ("\ninputs:\n" + "\n".join(inlines),
            "\n  inputType:\n    properties:\n" + "\n".join(props))

INVOKE_CONNECTED_AGENT_DEPENDENCIES = '[{{"type":"bot","schemaName":"{child_schema}"}}]'

SYSTEM_TOPICS = {
    "ConversationStart": {
        "display_name": "Conversation Start",
        "description": "This system topic triggers when the agent receives an Activity indicating the beginning of a new conversation. If you do not want the agent to initiate the conversation, disable this topic.",
        "data": """\
kind: AdaptiveDialog
beginDialog:
  kind: OnConversationStart
  id: main
  actions:
    - kind: SendActivity
      id: sendMessage_M0LuhV
      activity:
        text:
          - Hello, I'm {{System.Bot.Name}}. How can I help?
        speak:
          - Hello and thank you for calling {{System.Bot.Name}}. Please note that some responses are generated by AI and may require verification for accuracy. How may I help you today?"""
    },
    "EndofConversation": {
        "display_name": "End of Conversation",
        "description": "This system topic is only triggered by a redirect action,\nand guides the user through rating their conversation with the agent.",
        "data": """\
kind: AdaptiveDialog
startBehavior: CancelOtherTopics
beginDialog:
  kind: OnSystemRedirect
  id: main
  actions:
    - kind: Question
      id: 41d42054-d4cb-4e90-b922-2b16b37fe379
      conversationOutcome: ResolvedImplied
      alwaysPrompt: true
      variable: init:Topic.SurveyResponse
      prompt: Did that answer your question?
      entity: BooleanPrebuiltEntity

    - kind: ConditionGroup
      id: condition-0
      conditions:
        - id: condition-0-item-0
          condition: =Topic.SurveyResponse = true
          actions:
            - kind: CSATQuestion
              id: csat_1
              conversationOutcome: ResolvedConfirmed

            - kind: SendActivity
              id: sendMessage_8r29O0
              activity: Thanks for your feedback.

            - kind: Question
              id: question_1
              alwaysPrompt: true
              variable: init:Topic.Continue
              prompt: Can I help with anything else?
              entity: BooleanPrebuiltEntity

            - kind: ConditionGroup
              id: condition-1
              conditions:
                - id: condition-1-item-0
                  condition: =Topic.Continue = true
                  actions:
                    - kind: SendActivity
                      id: sendMessage_4eOE6h
                      activity: Go ahead. I'm listening.

              elseActions:
                - kind: SendActivity
                  id: yHBz55
                  activity: Ok, goodbye.

                - kind: EndConversation
                  id: jh1GMT

      elseActions:
        - kind: Question
          id: PM68ot
          alwaysPrompt: true
          variable: init:Topic.TryAgain
          prompt: Sorry I wasn't able to help better. Would you like to try again?
          entity: BooleanPrebuiltEntity

        - kind: ConditionGroup
          id: KNxYBf
          conditions:
            - id: DPveFP
              condition: =Topic.TryAgain = false
              actions:
                - kind: BeginDialog
                  id: cngqi4
                  dialog: {bot_schema}.topic.Escalate

          elseActions:
            - kind: SendActivity
              id: GrVHEW
              activity: Go ahead. I'm listening."""
    },
    "Escalate": {
        "display_name": "Escalate",
        "description": "This system topic is triggered when the user indicates they would like to speak to a representative.\nYou can configure how the agent will handle human hand-off scenarios in the agent settings..\nIf your agent does not handle escalations, this topic should be disabled.",
        "data": """\
kind: AdaptiveDialog
startBehavior: CancelOtherTopics
beginDialog:
  kind: OnEscalate
  id: main
  intent:
    displayName: Escalate
    includeInOnSelectIntent: false
    triggerQueries:
      - Talk to agent
      - Talk to a person
      - Talk to someone
      - Call back
      - Call customer service
      - Call me please
      - Call support
      - Call technical support
      - Can an agent call me
      - Can I call
      - Can I get in touch with someone else
      - Can I get real agent support
      - Can I get transferred to a person to call
      - Can I have a call in number Or can I be called
      - Can I have a representative call me
      - Can I schedule a call
      - Can I speak to a representative
      - Can I talk to a human
      - Can I talk to a human assistant
      - Can someone call me
      - Chat with a human
      - Chat with a representative
      - Chat with agent
      - Chat with someone please
      - Connect me to a live agent
      - Connect me to a person
      - Could some one contact me by phone
      - Customer agent
      - Customer representative
      - Customer service
      - I need a manager to contact me
      - I need customer service
      - I need help from a person
      - I need to speak with a live argent
      - I need to talk to a specialist please
      - I want to talk to customer service
      - I want to proceed with live support
      - I want to speak with a consultant
      - I want to speak with a live tech
      - I would like to speak with an associate
      - I would like to talk to a technician
      - Talk with tech support member

  actions:
    - kind: SendActivity
      id: sendMessage_s39DCt
      conversationOutcome: Escalated
      activity: |-
        Escalating to a representative is not currently configured for this agent, however this is where the agent could provide information about how to get in touch with someone another way.

        Is there anything else I can help you with?"""
    },
    "Fallback": {
        "display_name": "Fallback",
        "description": "This system topic triggers when the user's utterance does not match any existing topics.",
        "data": """\
kind: AdaptiveDialog
beginDialog:
  kind: OnUnknownIntent
  id: main
  actions:
    - kind: ConditionGroup
      id: conditionGroup_LktzXw
      conditions:
        - id: conditionItem_tlGIVo
          condition: =System.FallbackCount < 3
          actions:
            - kind: SendActivity
              id: sendMessage_QZreqo
              activity: I'm sorry, I'm not sure how to help with that. Can you try rephrasing?

      elseActions:
        - kind: BeginDialog
          id: 5aXj5M
          dialog: {bot_schema}.topic.Escalate"""
    },
    "Goodbye": {
        "display_name": "Goodbye",
        "description": "This topic triggers when the user says goodbye. By default, it does not end the conversation. If you would like to end the conversation when the user says goodbye, you can add an \"End of Conversation\" action to this topic, or redirect to the \"End of Conversation\" system topic.",
        "data": """\
kind: AdaptiveDialog
startBehavior: CancelOtherTopics
beginDialog:
  kind: OnRecognizedIntent
  id: main
  intent:
    displayName: Goodbye
    includeInOnSelectIntent: false
    triggerQueries:
      - Bye
      - Bye for now
      - Bye now
      - Good bye
      - No thank you. Goodbye.
      - See you later

  actions:
    - kind: Question
      id: question_zf2HhP
      variable: Topic.EndConversation
      prompt: Would you like to end our conversation?
      entity: BooleanPrebuiltEntity

    - kind: ConditionGroup
      id: condition_DGc1Wy
      conditions:
        - id: condition_DGc1Wy-item-0
          condition: =Topic.EndConversation = true
          actions:
            - kind: BeginDialog
              id: dn94DC
              dialog: {bot_schema}.topic.EndofConversation

        - id: condition_DGc1Wy-item-1
          condition: =Topic.EndConversation = false
          actions:
            - kind: SendActivity
              id: sendMessage_LdLhmf
              activity: Go ahead. I'm listening."""
    },
    "Greeting": {
        "display_name": "Greeting",
        "description": "This topic is triggered when the user greets the agent.",
        "data": """\
kind: AdaptiveDialog
beginDialog:
  kind: OnRecognizedIntent
  id: main
  intent:
    displayName: Greeting
    includeInOnSelectIntent: false
    triggerQueries:
      - Good afternoon
      - Good morning
      - Hello
      - Hey
      - Hi

  actions:
    - kind: SendActivity
      id: sendMessage_abmysR
      activity:
        text:
          - Hello, how can I help you today?
        speak:
          - Hello, <break strength="medium" /> how can I help?

    - kind: CancelAllDialogs
      id: cancelAllDialogs_01At22"""
    },
    "MultipleTopicsMatched": {
        "display_name": "Multiple Topics Matched",
        "description": "This system topic triggers when the agent matches multiple Topics with the incoming message and needs to clarify which one should be triggered.",
        "data": """\
kind: AdaptiveDialog
beginDialog:
  kind: OnSelectIntent
  id: main
  triggerBehavior: Always
  actions:
    - kind: SetVariable
      id: setVariable_M6434i
      variable: init:Topic.IntentOptions
      value: =System.Recognizer.IntentOptions

    - kind: SetTextVariable
      id: setTextVariable_0
      variable: Topic.NoneOfTheseDisplayName
      value: None of these

    - kind: EditTable
      id: sendMessage_g5Ls09
      changeType: Add
      itemsVariable: Topic.IntentOptions
      value: "={{ DisplayName: Topic.NoneOfTheseDisplayName, TopicId: \\"NoTopic\\", TriggerId: \\"NoTrigger\\", Score: 1.0 }}"

    - kind: Question
      id: question_zf2HhP
      interruptionPolicy:
        allowInterruption: false

      alwaysPrompt: true
      variable: System.Recognizer.SelectedIntent
      prompt: "To clarify, did you mean:"
      entity:
        kind: DynamicClosedListEntity
        items: =Topic.IntentOptions

    - kind: ConditionGroup
      id: conditionGroup_60PuXb
      conditions:
        - id: conditionItem_rs7GgM
          condition: =System.Recognizer.SelectedIntent.TopicId = "NoTopic"
          actions:
            - kind: ReplaceDialog
              id: YZXRDb
              dialog: {bot_schema}.topic.Fallback"""
    },
    "OnError": {
        "display_name": "On Error",
        "description": "This system topic triggers when the agent encounters an error. When using the test chat pane, the full error description is displayed.",
        "data": """\
kind: AdaptiveDialog
startBehavior: UseLatestPublishedContentAndCancelOtherTopics
beginDialog:
  kind: OnError
  id: main
  actions:
    - kind: SetVariable
      id: setVariable_timestamp
      variable: init:Topic.CurrentTime
      value: =Text(Now(), DateTimeFormat.UTC)

    - kind: ConditionGroup
      id: condition_1
      conditions:
        - id: bL4wmY
          condition: =System.Conversation.InTestMode = true
          actions:
            - kind: SendActivity
              id: sendMessage_XJBYMo
              activity: |-
                Error Message: {{System.Error.Message}}
                Error Code: {{System.Error.Code}}
                Conversation Id: {{System.Conversation.Id}}
                Time (UTC): {{Topic.CurrentTime}}

      elseActions:
        - kind: SendActivity
          id: sendMessage_dZ0gaF
          activity:
            text:
              - |-
                An error has occurred.
                Error code: {{System.Error.Code}}
                Conversation Id: {{System.Conversation.Id}}
                Time (UTC): {{Topic.CurrentTime}}.
            speak:
              - An error has occurred, please try again.

    - kind: LogCustomTelemetryEvent
      id: 9KwEAn
      eventName: OnErrorLog
      properties: "={{ErrorMessage: System.Error.Message, ErrorCode: System.Error.Code, TimeUTC: Topic.CurrentTime, ConversationId: System.Conversation.Id}}"

    - kind: CancelAllDialogs
      id: NW7NyY"""
    },
    "ResetConversation": {
        "display_name": "Reset Conversation",
        "description": None,
        "data": """\
kind: AdaptiveDialog
startBehavior: UseLatestPublishedContentAndCancelOtherTopics
beginDialog:
  kind: OnSystemRedirect
  id: main
  actions:
    - kind: SendActivity
      id: sendMessage_OPsT1O
      activity: What can I help you with?

    - kind: ClearAllVariables
      id: clearAllVariables_73bTFR
      variables: ConversationScopedVariables

    - kind: CancelAllDialogs
      id: cancelAllDialogs_12Gt21"""
    },
    "Search": {
        "display_name": "Conversational boosting",
        "description": "Create generative answers from knowledge sources.",
        "data": """\
kind: AdaptiveDialog
beginDialog:
  kind: OnUnknownIntent
  id: main
  priority: -1
  actions:
    - kind: SearchAndSummarizeContent
      id: search-content
      variable: Topic.Answer
      userInput: =System.Activity.Text

    - kind: ConditionGroup
      id: has-answer-conditions
      conditions:
        - id: has-answer
          condition: =!IsBlank(Topic.Answer)
          actions:
            - kind: EndDialog
              id: end-topic
              clearTopicQueue: true"""
    },
    "Signin": {
        "display_name": "Sign in ",
        "description": "This system topic triggers when the agent needs to sign in the user or require the user to sign in",
        "data": """\
kind: AdaptiveDialog
beginDialog:
  kind: OnSignIn
  id: main
  actions:
    - kind: ConditionGroup
      id: conditionGroup_ypjGKL
      conditions:
        - id: conditionItem_7XYIIR
          condition: =System.SignInReason = SignInReason.SignInRequired
          actions:
            - kind: SendActivity
              id: sendMessage_1jHUNO
              activity: Hello! To be able to help you, I'll need you to sign in.

    - kind: OAuthInput
      id: gOjhZA
      title: Login
      text: To continue, please login"""
    },
    "StartOver": {
        "display_name": "Start Over",
        "description": None,
        "data": """\
kind: AdaptiveDialog
beginDialog:
  kind: OnRecognizedIntent
  id: main
  intent:
    displayName: Start Over
    includeInOnSelectIntent: false
    triggerQueries:
      - let's begin again
      - start over
      - start again
      - restart

  actions:
    - kind: Question
      id: question_zguoVV
      alwaysPrompt: false
      variable: init:Topic.Confirm
      prompt: Are you sure you want to restart the conversation?
      entity: BooleanPrebuiltEntity

    - kind: ConditionGroup
      id: conditionGroup_lvx2zV
      conditions:
        - id: conditionItem_sVQtHa
          condition: =Topic.Confirm = true
          actions:
            - kind: BeginDialog
              id: 0YKYsy
              dialog: {bot_schema}.topic.ResetConversation

      elseActions:
        - kind: SendActivity
          id: sendMessage_lk2CyQ
          activity: Ok. Let's carry on."""
    },
    "ThankYou": {
        "display_name": "Thank you",
        "description": "This topic triggers when the user says thank you.",
        "data": """\
kind: AdaptiveDialog
beginDialog:
  kind: OnRecognizedIntent
  id: main
  intent:
    displayName: Thank you
    includeInOnSelectIntent: false
    triggerQueries:
      - thanks
      - thank you
      - thanks so much
      - ty

  actions:
    - kind: SendActivity
      id: sendMessage_9iz6v7
      activity: You're welcome."""
    },
}


# ============================================================================
# Packager: orchestrator + connected sub-agents, with the 42-char name cap,
# 100-char schema cap, and optional channels (default off = headless-publishable)
# ============================================================================

MAX_SCHEMA = 100


_CONNECTED_INFIX = ".InvokeConnectedAgentTaskAction."   # 32 chars (incl. both dots)


_MIN_ACTION_BUDGET = 26   # always leave at least this many chars for the action suffix


MAX_BOT_NAME = 42


def _cap_bot_name(name: str, preserve_suffix: Optional[str] = None) -> str:
    """Truncate a bot display name to the 42-char limit, keeping a trailing word
    like 'Orchestrator' intact when present."""
    name = (name or "").strip()
    if len(name) <= MAX_BOT_NAME:
        return name
    if preserve_suffix and name.endswith(preserve_suffix):
        budget = MAX_BOT_NAME - len(preserve_suffix) - 1
        head = name[: -len(preserve_suffix)].rstrip()[:budget].rstrip()
        return f"{head} {preserve_suffix}"
    return name[:MAX_BOT_NAME].rstrip()


def _sanitize_schema(name: str) -> str:
    """Lowercase alphanumeric fragment for a bot schema name."""
    return re.sub(r"[^a-zA-Z0-9]", "", name or "").lower()


def _pascal(name: str) -> str:
    """PascalCase alphanumeric fragment for a connected-action schema name."""
    parts = re.split(r"[^a-zA-Z0-9]+", name or "")
    return "".join(p[:1].upper() + p[1:] for p in parts if p)


def _xml_escape(text: str) -> str:
    return (
        (text or "")
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def _indent(text: str, spaces: int = 2) -> str:
    pad = " " * spaces
    return "\n".join(f"{pad}{line}" for line in (text or "").split("\n"))


def _yaml_display_safe(text: str) -> str:
    """Make a one-line value safe as a bare YAML scalar (no colons/quotes/newlines)."""
    clean = re.sub(r"\s+", " ", (text or "").replace(":", " -")).strip()
    return clean.replace('"', "").replace("'", "")


# ============================================================================
# CapIR -> deterministic capability topic (the 1:1 conversion)
#
# A converted agent.py compiles its perform() to a CapIR (t2p-capir/1.0). When a
# sub-agent carries that CapIR, the packager emits a REAL Copilot Studio topic
# that runs the SAME steps perform() runs: OnRecognizedIntent (the agent's real
# triggers) -> Question (the user's real input) -> SetVariable Table() of the
# SEEDED records -> Filter by the real query -> branch -> SendActivity, plus a
# document render for artifact-producing capabilities. The control flow is real;
# only the DATA is mocked. Flipping the in-topic Table() to a Dataverse /
# SharePoint connector (binding.connector) is the one-line move to live data, and
# the same filter/respond/document logic runs unchanged. This is the opposite of
# an actions:[]+modelDescription "gamed" topic.
# ============================================================================

def _yaml_dq(text) -> str:
    """A YAML double-quoted scalar: robust for Power Fx expressions and message
    text (escapes backslash/quote, encodes newlines)."""
    s = (str(text).replace("\\", "\\\\").replace('"', '\\"')
         .replace("\n", "\\n").replace("\t", "\\t").replace("\r", ""))
    return '"' + s + '"'


def _pfx_str(value) -> str:
    """A Power Fx double-quoted string literal (internal quotes doubled)."""
    return '"' + str(value).replace('"', '""') + '"'


def _pfx_safe_text(text) -> str:
    """Strip literal braces from message text so Copilot Studio does not parse
    them as variable bindings (unparseable {...} fails publish). Template tokens
    like {Topic.X} are added AFTER this, so they survive."""
    return str(text).replace("{", "(").replace("}", ")")


def _capir_topic_fields(records):
    """Stable union of record field names (the Table()/filter columns) when the
    binding omits an explicit field list (recovered / recompiled CapIRs)."""
    fields = []
    for r in records or []:
        if isinstance(r, dict):
            for k in r.keys():
                if k not in fields:
                    fields.append(k)
    return fields


def _numeric_metric_field(records, fields, hint=None):
    """Pick the field numeric-threshold queries compare against (e.g. "assets
    above a 30% failure probability" -> a real `Value(field) >= 0.30`). A field
    qualifies only if it parses as a number in EVERY record (so Power Fx Value()
    never errors). Prefers probability/score-like names and 0..1-ranged fields;
    honors an explicit binding `metric_field` hint."""
    if hint and hint in (fields or []):
        return hint
    if not records:
        return None
    numeric, ratio = [], []
    for f in fields:
        vals, ok = [], True
        for r in records:
            if not isinstance(r, dict) or f not in r or str(r.get(f)).strip() == "":
                ok = False; break
            try:
                vals.append(float(str(r.get(f)).strip()))
            except (TypeError, ValueError):
                ok = False; break
        if ok and vals:
            numeric.append(f)
            if all(0.0 <= v <= 1.0 for v in vals):
                ratio.append(f)
    pool = ratio or numeric
    if not pool:
        return None
    for pat in (r"p_?fail|prob|likeli|risk", r"score|rate|ratio|pct|percent|conf"):
        for f in pool:
            if re.search(pat, f, re.I):
                return f
    return pool[0]


# The load-bearing perform() constants (t2p-capir/1.0 CAPIR_CONSTS). The topic
# reads these off the CapIR when present so it mirrors the agent.py's numbers.
_CAPIR_TOPIC_CONSTS = {
    "example_take": 2, "fallback_take": 2, "pdf_records": 3,
    "pdf_prepared": "Prepared for {customer}",
    "pdf_footer": "Synthetic demo data - no customer data was needed.",
}


def capir_topic_action_name(capir: dict) -> str:
    """The custom-topic schema suffix for a capability: Handle<Pascal(key)>."""
    key = (capir or {}).get("key") or "capability"
    return "Handle" + (_pascal(key) or "Capability")


def capir_topic_data_yaml(display_name: str, capir: dict) -> str:
    """Render a capability's CapIR into a REAL deterministic Copilot Studio topic
    'data' YAML that goes INSIDE the sub-agent: OnRecognizedIntent triggers ->
    Question (slot) -> SetVariable Table() of the SEEDED records -> Filter by the
    real query -> ConditionGroup on the match count -> SendActivity, plus (for an
    artifact capability) a SetVariable that renders the document from the matched
    (or fallback) records exactly like perform()'s artifact step. The synthetic
    records live IN the topic and the control flow runs deterministically; only
    the DATA is mocked. Structural 1:1 with the generated agent.py's perform()."""
    capir = capir or {}
    consts = dict(_CAPIR_TOPIC_CONSTS)
    consts.update(capir.get("consts") or {})
    binding = capir.get("binding") or {}
    fields = binding.get("fields") or _capir_topic_fields(binding.get("records"))
    table = binding.get("table") or "records"
    records = binding.get("records") or []
    customer = str(capir.get("customer") or "the customer")
    response = _pfx_safe_text(capir.get("response") or f"Here is how I handle {display_name}.")
    # triggers + grounding facts + the artifact doc come straight from the steps
    triggers, facts, doc = [], [], None
    for step in capir.get("steps") or []:
        op = step.get("op")
        if op == "trigger_match":
            triggers = step.get("queries") or []
        elif op == "knowledge_lookup":
            facts = step.get("facts") or []
        elif op == "artifact":
            doc = step.get("doc")
    prompt = None
    for slot in capir.get("slots") or []:
        prompt = slot.get("prompt"); break
    prompt = prompt or f"What would you like help with for {display_name}?"

    # Power Fx: a real Table() of the seeded records, a real query Filter, a real
    # count, then a real branch -- the exact perform() path.
    recs = []
    for r in records:
        if isinstance(r, dict):
            cells = ", ".join("%s: %s" % (f, _pfx_str(r.get(f, ""))) for f in fields)
            recs.append("{" + cells + "}")
    table_pfx = "=Table(" + ", ".join(recs) + ")" if recs else "=Blank()"
    conds = " || ".join("(Lower(ThisRecord.%s) in Lower(Topic.Query))" % f for f in fields)
    text_clause = "(%s)" % (conds or "false")

    # numeric-threshold support: a query like "assets above a 30% failure
    # probability" sets Topic.Threshold (number, %-aware) + Topic.Direction
    # (ge/le) and the Filter does a REAL Value()-comparison on the metric field,
    # not just text containment. Falls back to text match when no number is asked.
    metric_field = _numeric_metric_field(records, fields, (binding.get("metric_field")))
    threshold_actions, filter_inner = "", text_clause
    if metric_field:
        num_re = r"\d+\.?\d*"
        thr_pfx = ('=If(IsMatch(Topic.Query, "\\d"), '
                   'Value(First(MatchAll(Topic.Query, "' + num_re + '")).FullMatch) '
                   '/ If(IsMatch(Topic.Query, "%"), 100, 1), Blank())')
        dir_pfx = ('=If(IsMatch(Lower(Topic.Query), "above|over|greater|more than|exceed|at least|higher|>"), "ge", '
                   'If(IsMatch(Lower(Topic.Query), "below|under|less|fewer|within|at most|lower|<"), "le", "ge"))')
        threshold_actions = (
            "    - kind: SetVariable\n"
            "      id: setThreshold\n"
            "      variable: Topic.Threshold\n"
            "      value: " + _yaml_dq(thr_pfx) + "\n"
            "    - kind: SetVariable\n"
            "      id: setDirection\n"
            "      variable: Topic.Direction\n"
            "      value: " + _yaml_dq(dir_pfx) + "\n")
        num_clause = ('(!IsBlank(Topic.Threshold) && If(Topic.Direction = "le", '
                      'Value(ThisRecord.' + metric_field + ') <= Topic.Threshold, '
                      'Value(ThisRecord.' + metric_field + ') >= Topic.Threshold))')
        filter_inner = "(" + text_clause + " || " + num_clause + ")"
    filter_pfx = "=Filter(Topic.Records, !IsBlank(Topic.Query) && " + filter_inner + ")"

    grounding = "\n".join("- " + _pfx_safe_text(f) for f in facts)
    ground_block = ("\n\nGrounded in what you told us:\n" + grounding) if grounding else ""

    # artifact (op==artifact): render the document from the matched-or-fallback
    # records, exactly like perform()'s artifact step (hits[:pdf_records] with a
    # data[:fallback_take] fallback). Materializing the real downloadable file is
    # the live-data flip -- a Create-file / Convert-to-PDF flow over these records.
    doc_actions, doc_block = "", ""
    if doc and fields:
        cells_pfx = ' & " | " & '.join('"%s: " & Text(ThisRecord.%s)' % (f, f) for f in fields)
        source = ("If(Topic.MatchCount > 0, Topic.Matches, FirstN(Topic.Records, %d))"
                  % consts["fallback_take"])
        document_pfx = ("=Concat(FirstN(%s, %d), %s & Char(10))"
                        % (source, consts["pdf_records"], cells_pfx))
        doc_actions = (
            "    - kind: SetVariable\n"
            "      id: setDocument\n"
            "      variable: Topic.Document\n"
            "      value: " + _yaml_dq(document_pfx) + "\n")
        prepared = _pfx_safe_text(consts["pdf_prepared"].replace("{customer}", customer))
        footer = _pfx_safe_text(consts["pdf_footer"])
        safe_doc = _pfx_safe_text(str(doc))
        doc_block = ("\n\n[" + safe_doc + "] " + prepared + ":\n"
                     + "{Topic.Document}\n" + footer
                     + "\n(In production, a Create-file / Convert-to-PDF flow over these "
                       "records delivers the real " + safe_doc + ".)")

    hit_msg = (response + ground_block
               + "\n\nI found {Topic.MatchCount} matching record(s) in the "
               + table + " data (synthetic demo data - no customer data needed)."
               + doc_block)
    miss_msg = (response + ground_block
                + "\n\nNo matching record in the " + table
                + " data; here are reference examples to ground the answer."
                + doc_block)
    trig = "\n".join("      - " + _yaml_dq(t) for t in triggers) or ("      - " + _yaml_dq(display_name))

    # intake: ask for the value to filter on. We intentionally do NOT read an
    # orchestrator-passed `Global.<param>` here. A connected agent can only
    # reference a global it has DECLARED as external-settable, and the solution
    # package format gives no reliable way to emit that declaration — referencing
    # an undeclared Global makes Copilot Studio's topic checker throw a
    # PowerFxError ("Identifier not recognized"), which blocks publish. The
    # orchestrator still DECLARES + PASSES the typed inputs (see the connected
    # action's inputType); the agent's generative layer receives them, and this
    # deterministic topic captures the value it filters on via the Question.
    intake_actions = (
        "    - kind: Question\n"
        "      id: question_query\n"
        "      variable: Topic.Query\n"
        "      prompt: " + _yaml_dq(prompt) + "\n"
        "      entity: StringPrebuiltEntity\n")

    return (
        "kind: AdaptiveDialog\n"
        "beginDialog:\n"
        "  kind: OnRecognizedIntent\n"
        "  id: main\n"
        "  intent:\n"
        "    displayName: " + _yaml_dq(display_name) + "\n"
        "    includeInOnSelectIntent: false\n"
        "    triggerQueries:\n" + trig + "\n"
        "  actions:\n"
        + intake_actions +
        "    - kind: SetVariable\n"
        "      id: setRecords\n"
        "      variable: Topic.Records\n"
        "      value: " + _yaml_dq(table_pfx) + "\n"
        + threshold_actions +
        "    - kind: SetVariable\n"
        "      id: setMatches\n"
        "      variable: Topic.Matches\n"
        "      value: " + _yaml_dq(filter_pfx) + "\n"
        "    - kind: SetVariable\n"
        "      id: setCount\n"
        "      variable: Topic.MatchCount\n"
        "      value: " + _yaml_dq("=CountRows(Topic.Matches)") + "\n"
        + doc_actions +
        "    - kind: ConditionGroup\n"
        "      id: hasMatches\n"
        "      conditions:\n"
        "        - id: hasMatches_hit\n"
        "          condition: " + _yaml_dq("=Topic.MatchCount > 0") + "\n"
        "          actions:\n"
        "            - kind: SendActivity\n"
        "              id: replyHit\n"
        "              activity: " + _yaml_dq(hit_msg) + "\n"
        "      elseActions:\n"
        "        - kind: SendActivity\n"
        "          id: replyMiss\n"
        "          activity: " + _yaml_dq(miss_msg) + "\n"
    )


@dataclass
class SubAgentSpec:
    """One connected sub-agent (one agent.py promoted to its own bot)."""
    agent_name: str           # e.g. "loanoriginationassistant"
    display_name: str         # e.g. "Loan Origination Assistant"
    description: str          # routing description the orchestrator selects on
    instructions: str         # the sub-agent's gpt.default instruction blob
    # The capability's compiled CapIR (t2p-capir/1.0), records already injected.
    # When present, the packager emits a REAL deterministic topic INSIDE this
    # sub-agent that runs the same steps as the converted agent.py's perform(),
    # instead of leaving the behavior to the gpt.default instruction blob. The
    # instructions remain as the persona/router fallback.
    capir: Optional[dict] = None
    # The source agent.py's perform() params [(name, description, required), ...],
    # declared as typed INPUTS on the orchestrator's connected-agent action so the
    # Copilot Studio orchestrator passes them when it delegates (the agent's
    # "Inputs" panel) — the contract, structurally, not just in the description.
    params: Optional[list] = None


@dataclass
class ConnectedSolutionSpec:
    """A single solution bundling an orchestrator + N connected sub-agents."""
    solution_unique_name: str
    solution_display_name: str
    orchestrator_display_name: str
    subagents: List[SubAgentSpec]
    orchestrator_instructions: str = ""   # synthesized if empty
    publisher_prefix: str = _DEFAULT_PUBLISHER_PREFIX
    publisher_unique_name: str = "DefaultPublisher"
    publisher_display_name: str = "Default Publisher"
    solution_version: str = "1.0.0.0"
    managed: bool = False
    orchestrator_schema_suffix: str = "orchestrator"
    # When True the orchestrator auto-publishes on import. Leave False so the
    # import itself never depends on the (slower, fail-prone) publish step.
    orchestrator_publish_on_import: bool = False
    # When True the orchestrator declares MsTeams + M365 Copilot channels. This
    # requires a maker-portal publish (headless `pac copilot publish` 409s on the
    # channel registration). Default False = fully headlessly publishable.
    orchestrator_channels: bool = False


class ConnectedSolutionPackager:
    """Assembles a multi-bot connected-agent solution zip from a spec."""

    def __init__(self, spec: ConnectedSolutionSpec):
        self.spec = spec
        # publisher_prefix is the one untamed length input feeding the schema caps
        # below; bound it to Dataverse's 8-char prefix limit so no schema exceeds
        # MAX_SCHEMA for ANY direct caller (perform() already caps it). Mutate the
        # spec too so the CustomizationPrefix stays consistent with the schemas.
        spec.publisher_prefix = spec.publisher_prefix[:8]
        prefix = spec.publisher_prefix

        # Connected-agent components are named
        #   {orch_schema}.InvokeConnectedAgentTaskAction.{Action}
        # and the full schema name must stay within Dataverse's 100-char limit.
        # Cap the orchestrator schema (reserving room for the action suffix) so a
        # long stack name can never push a component name over the limit.
        suffix = spec.orchestrator_schema_suffix
        base = re.sub(r"stack$", "", _sanitize_schema(spec.solution_unique_name)) or "agents"
        orch = f"{prefix}_{base}{suffix}"
        max_orch = MAX_SCHEMA - len(_CONNECTED_INFIX) - _MIN_ACTION_BUDGET   # 42
        if len(orch) > max_orch:
            keep = max(4, max_orch - len(prefix) - 1 - len(suffix))
            orch = f"{prefix}_{base[:keep]}{suffix}"
        self.orch_schema = orch
        # Whatever room is left after the (capped) orchestrator schema + infix.
        self._action_budget = MAX_SCHEMA - len(_CONNECTED_INFIX) - len(self.orch_schema)

        # Assign a unique schema name + connected-action name to each sub-agent.
        self._children = []  # list of (SubAgentSpec, child_schema, action_name)
        seen_schemas = {self.orch_schema}
        seen_actions = set()
        # Children need room for a ".topic.<Name>" suffix within MAX_SCHEMA. The
        # orchestrator schema is capped above; children were NOT, so a long
        # solution + capability name overflowed the Dataverse 100-char limit.
        child_base_max = max(4, MAX_SCHEMA - 35 - len(prefix) - 1)
        for sub in spec.subagents:
            base = (_sanitize_schema(sub.agent_name) or "agent")[:child_base_max]
            child_schema = f"{prefix}_{base}"
            n = 2
            while child_schema in seen_schemas:
                child_schema = f"{prefix}_{base}{n}"
                n += 1
            seen_schemas.add(child_schema)

            pascal = _pascal(sub.display_name or sub.agent_name) or "Agent"
            action = pascal[: self._action_budget]
            n = 2
            while action in seen_actions:
                tag = str(n)
                action = pascal[: max(1, self._action_budget - len(tag))] + tag
                n += 1
            seen_actions.add(action)

            self._children.append((sub, child_schema, action))

    # -- public ----------------------------------------------------------

    def package(self, output_path: Optional[Path] = None) -> bytes:
        buf = io.BytesIO()
        overrides: List[str] = []  # /data parts for [Content_Types].xml

        with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
            # 1. solution + customizations (connector-less, empty RootComponents)
            zf.writestr("solution.xml", self._solution_xml())
            zf.writestr(
                "customizations.xml",
                CUSTOMIZATIONS_XML_NATIVE.format(connection_references=""),
            )

            # 2. Orchestrator bot (router) — instructions list the sub-agents
            self._write_bot(
                zf,
                bot_schema=self.orch_schema,
                display_name=self.spec.orchestrator_display_name,
                instructions=self._orchestrator_instructions(),
                overrides=overrides,
                is_orchestrator=True,
            )

            # 3. Connected-agent delegation components (under the orchestrator)
            for sub, child_schema, action in self._children:
                self._write_connected_action(
                    zf, sub, child_schema, action, overrides
                )

            # 4. Each sub-agent as its own connectable bot — now carrying the REAL
            #    deterministic capability topic (1:1 with its agent.py) when a
            #    CapIR is present.
            for sub, child_schema, _action in self._children:
                self._write_bot(
                    zf,
                    bot_schema=child_schema,
                    display_name=sub.display_name,
                    instructions=sub.instructions,
                    overrides=overrides,
                    capir=sub.capir,
                )

            # 5. Empty connection reference set (no connectors in this topology)
            zf.writestr(
                "Assets/botcomponent_connectionreferenceset.xml",
                CONN_REF_SET_XML.format(entries=""),
            )

            # 6. [Content_Types].xml — every extensionless /data part listed
            zf.writestr(
                "[Content_Types].xml",
                CONTENT_TYPES_XML_NATIVE.format(overrides="".join(overrides)),
            )

        data = buf.getvalue()
        if output_path:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            output_path.write_bytes(data)
        return data

    @property
    def bot_schemas(self) -> List[str]:
        return [self.orch_schema] + [c[1] for c in self._children]

    # -- bot writers -----------------------------------------------------

    def _write_bot(
        self,
        zf: zipfile.ZipFile,
        bot_schema: str,
        display_name: str,
        instructions: str,
        overrides: List[str],
        is_orchestrator: bool = False,
        capir: Optional[dict] = None,
    ) -> None:
        """Write a complete bot: bot.xml, configuration.json, gpt.default, system
        topics, and (for a sub-agent carrying a CapIR) the REAL deterministic
        capability topic that runs the same steps as the converted agent.py."""
        # Copilot Studio caps the bot name at 42 chars; keep "Orchestrator" intact.
        display_name = _cap_bot_name(
            display_name, preserve_suffix="Orchestrator" if is_orchestrator else None
        )
        # bot.xml + configuration.json
        zf.writestr(
            f"bots/{bot_schema}/bot.xml",
            BOT_XML.format(
                bot_schema=bot_schema,
                bot_display_name=display_name,
                icon_base64=DEFAULT_ICON_BASE64,
            ),
        )
        gpt_schema = f"{bot_schema}.gpt.default"
        if is_orchestrator:
            # The connected-agent root needs the channels + isLightweightBot config
            # or its post-publish provisioning fails with a 409 ExternalServiceException.
            poi = '\n  "publishOnImport": true,' if self.spec.orchestrator_publish_on_import else ""
            channels = ORCHESTRATOR_CHANNELS_BLOCK if self.spec.orchestrator_channels else ""
            config_json = ORCHESTRATOR_CONFIGURATION_JSON.format(
                gpt_schema=gpt_schema, publish_on_import_line=poi, channels_block=channels
            )
        else:
            config_json = BOT_CONFIGURATION_JSON_NATIVE.format(gpt_schema=gpt_schema)
        zf.writestr(f"bots/{bot_schema}/configuration.json", config_json)

        # gpt.default component (instructions)
        gpt_folder = f"botcomponents/{gpt_schema}"
        zf.writestr(
            f"{gpt_folder}/botcomponent.xml",
            GPT_BOTCOMPONENT_XML.format(
                schema_name=gpt_schema,
                display_name=display_name,
                bot_schema=bot_schema,
            ),
        )
        instr = instructions or f"You are {display_name}. Help the user with their request."
        zf.writestr(
            f"{gpt_folder}/data",
            GPT_DATA_YAML.format(
                display_name=display_name,
                instructions_indented=_indent(instr, 2),
            ),
        )
        overrides.append(CONTENT_TYPE_OVERRIDE.format(part_name=f"{gpt_folder}/data"))

        # system topics (one set per bot)
        for topic_key, topic_data in SYSTEM_TOPICS.items():
            schema_name = f"{bot_schema}.topic.{topic_key}"
            folder = f"botcomponents/{schema_name}"
            zf.writestr(
                f"{folder}/botcomponent.xml",
                self._topic_botcomponent_xml(bot_schema, topic_key, topic_data),
            )
            zf.writestr(
                f"{folder}/data",
                topic_data["data"].format(bot_schema=bot_schema),
            )
            overrides.append(CONTENT_TYPE_OVERRIDE.format(part_name=f"{folder}/data"))

        # custom per-capability topic: the REAL deterministic behavior, INSIDE
        # this sub-agent (1:1 with the converted agent.py's CapIR steps). The
        # orchestrator stays a pure router and never carries one.
        if capir and not is_orchestrator:
            action = capir_topic_action_name(capir)
            # keep "{bot_schema}.topic.{action}" within the 100-char schema limit
            action = action[: max(4, MAX_SCHEMA - len(bot_schema) - len(".topic."))]
            schema_name = f"{bot_schema}.topic.{action}"
            folder = f"botcomponents/{schema_name}"
            zf.writestr(
                f"{folder}/botcomponent.xml",
                self._topic_botcomponent_xml(
                    bot_schema, action,
                    {"display_name": _xml_escape(display_name),
                     "description": f"Deterministic handler for {display_name} "
                                    "(seeded records + the real user query, 1:1 with the agent.py)."}),
            )
            zf.writestr(f"{folder}/data", capir_topic_data_yaml(display_name, capir))
            overrides.append(CONTENT_TYPE_OVERRIDE.format(part_name=f"{folder}/data"))

    def _write_connected_action(
        self,
        zf: zipfile.ZipFile,
        sub: SubAgentSpec,
        child_schema: str,
        action: str,
        overrides: List[str],
    ) -> None:
        """Write the orchestrator's delegation component for one sub-agent."""
        schema_name = f"{self.orch_schema}.InvokeConnectedAgentTaskAction.{action}"
        folder = f"botcomponents/{schema_name}"
        description = sub.description or f"Delegate to {sub.display_name}."

        zf.writestr(
            f"{folder}/botcomponent.xml",
            INVOKE_CONNECTED_AGENT_BOTCOMPONENT_XML.format(
                schema_name=schema_name,
                description=_xml_escape(description),
                display_name=_xml_escape(sub.display_name),
                orchestrator_schema=self.orch_schema,
            ),
        )
        zf.writestr(
            f"{folder}/dependencies.json",
            INVOKE_CONNECTED_AGENT_DEPENDENCIES.format(child_schema=child_schema),
        )
        inputs_block, input_type_block = _connected_inputs_yaml(getattr(sub, "params", None))
        zf.writestr(
            f"{folder}/data",
            INVOKE_CONNECTED_AGENT_DATA.format(
                display_name=_yaml_display_safe(sub.display_name),
                description_indented=_indent(description, 2),
                child_schema=child_schema,
                inputs_block=inputs_block,
                input_type_block=input_type_block,
            ),
        )
        overrides.append(CONTENT_TYPE_OVERRIDE.format(part_name=f"{folder}/data"))

    # -- xml helpers -----------------------------------------------------

    def _topic_botcomponent_xml(self, bot_schema, topic_key, topic_data) -> str:
        schema_name = f"{bot_schema}.topic.{topic_key}"
        desc = topic_data.get("description")
        desc_element = ""
        if desc:
            desc_element = f"\n  <description>{_xml_escape(desc)}</description>"
        return BOTCOMPONENT_XML.format(
            schema_name=schema_name,
            component_type=9,
            display_name=topic_data["display_name"],
            bot_schema=bot_schema,
            description_element=desc_element,
        )

    def _solution_xml(self) -> str:
        return SOLUTION_XML_NATIVE.format(
            solution_unique_name=self.spec.solution_unique_name,
            solution_display_name=self.spec.solution_display_name,
            publisher_unique_name=self.spec.publisher_unique_name,
            publisher_display_name=self.spec.publisher_display_name,
            publisher_prefix=self.spec.publisher_prefix,
            solution_version=self.spec.solution_version,
            managed_flag="1" if self.spec.managed else "0",
        )

    # -- orchestrator instructions --------------------------------------

    def _orchestrator_instructions(self) -> str:
        if self.spec.orchestrator_instructions:
            return self.spec.orchestrator_instructions
        lines = [
            f"You are {self.spec.orchestrator_display_name}, the orchestrator for the "
            f"{self.spec.solution_display_name} workflow. You route each user request to the "
            "right connected sub-agent and never answer specialized questions yourself.",
            "",
            "Connected sub-agents you can delegate to:",
        ]
        for sub, _schema, _action in self._children:
            one_line = re.sub(r"\s+", " ", (sub.description or sub.display_name)).strip()
            lines.append(f"- {sub.display_name}: {one_line}")
        lines += [
            "",
            "Routing rules:",
            "- Read the user's request, pick the single best-matching sub-agent from the list, and delegate to it.",
            "- Pass each sub-agent only the inputs it needs; do not paraphrase or pre-answer its work.",
            "- If the request spans several sub-agents, handle one sub-agent per turn and confirm before moving on.",
            "- If no sub-agent fits, say so and ask a clarifying question rather than inventing an answer.",
        ]
        return "\n".join(lines)


def generate_connected_solution(
    spec: ConnectedSolutionSpec,
    output_path: Optional[Path] = None,
) -> bytes:
    """Build a connected (multi-bot) solution zip from a ConnectedSolutionSpec."""
    return ConnectedSolutionPackager(spec).package(output_path=output_path)


# ============================================================================
# Build sub-agents from an agent stack (agents/*.py + metadata.json) and validate
# ============================================================================

def _humanize(name: str) -> str:
    name = re.sub(r"_stacks$", "", name or "")
    name = name.replace("_", " ").replace("-", " ").strip()
    name = re.sub(r"([a-z])([A-Z])", r"\1 \2", name)
    return " ".join(w[:1].upper() + w[1:] for w in name.split())


def _humanize_class(name: str) -> str:
    name = re.sub(r"Agent$", "", name or "")
    name = re.sub(r"_agent$", "", name)
    name = re.sub(r"([a-z0-9])([A-Z])", r"\1 \2", name)
    name = name.replace("_", " ").strip()
    return " ".join(w[:1].upper() + w[1:] for w in name.split())


def _safe_literal(node):
    try:
        return ast.literal_eval(node)
    except Exception:
        return None


# Class-body literals a converted agent.py embeds. CAPIR is the compiled CapIR
# (perform()'s spec); SYNTHETIC_DATA holds the seeded records (the build keeps
# them OUT of the CapIR binding, so we re-inject them); the rest let us recompile
# a CapIR when one was not embedded.
_RECOVERED_ATTRS = {"CAPIR", "SYNTHETIC_DATA", "KNOWLEDGE", "RESPONSE",
                    "DOC_NAME", "CUSTOMER", "TRIGGERS"}


def _parse_basic_agent(py_path: Path):
    """AST-extract (display_name, agent_name, description, module_doc, params,
    recovered) from a BasicAgent .py — `recovered` carries any embedded CapIR /
    seeded records used to build the deterministic capability topic."""
    src = py_path.read_text(encoding="utf-8", errors="replace")
    try:
        tree = ast.parse(src)
    except SyntaxError:
        return None
    module_doc = (ast.get_docstring(tree) or "").strip()

    cls = None
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and any(
            isinstance(b, ast.Name) and b.id == "BasicAgent" for b in node.bases
        ):
            cls = node
            break
    if cls is None:
        return None

    self_name = None
    description = ""
    params = []  # (name, description, required)
    recovered = {}  # class-level CAPIR / SYNTHETIC_DATA / ... for deterministic topics
    for sub in ast.walk(cls):
        if not isinstance(sub, ast.Assign):
            continue
        for tgt in sub.targets:
            # class-body literals the build stage embeds (CAPIR = {...},
            # SYNTHETIC_DATA = [...], KNOWLEDGE / RESPONSE / DOC_NAME / CUSTOMER / TRIGGERS)
            if isinstance(tgt, ast.Name) and tgt.id in _RECOVERED_ATTRS:
                val = _safe_literal(sub.value)
                if val is not None:
                    recovered[tgt.id] = val
                continue
            if not (isinstance(tgt, ast.Attribute) and isinstance(tgt.value, ast.Name)
                    and tgt.value.id == "self"):
                continue
            if tgt.attr == "name" and isinstance(sub.value, ast.Constant) and isinstance(sub.value.value, str):
                self_name = sub.value.value
            elif tgt.attr == "metadata" and isinstance(sub.value, ast.Dict):
                # Walk the dict node key-by-key: the metadata literal contains a
                # non-literal value ("name": self.name), so literal_eval on the
                # whole dict fails — pull the literal keys we care about directly.
                for k, v in zip(sub.value.keys, sub.value.values):
                    key = k.value if isinstance(k, ast.Constant) else None
                    if key == "description":
                        dv = _safe_literal(v)
                        if isinstance(dv, str):
                            description = dv.strip()
                    elif key == "parameters":
                        pv = _safe_literal(v)
                        if isinstance(pv, dict):
                            props = pv.get("properties") or {}
                            req = set(pv.get("required") or [])
                            for pn, pinfo in props.items():
                                pdesc = (pinfo.get("description") if isinstance(pinfo, dict) else "") or pn
                                params.append((pn, pdesc, pn in req))

    stem_name = re.sub(r"_agent$", "", py_path.stem)
    agent_name = stem_name
    display = _humanize_class(self_name or stem_name)
    if not description:
        # First paragraph of the module docstring.
        description = re.sub(r"\s+", " ", module_doc.split("\n\n")[0]).strip()
    # Statically infer the SHAPE of the data this agent works with (the dict keys
    # its perform()/helpers read & write) so we can synthesize matching static
    # stand-in records — no execution, no domain rules.
    recovered["INFERRED_FIELDS"] = _infer_record_fields(tree, exclude=[p[0] for p in params])
    return display, agent_name, description, module_doc, params, recovered


def _stack_subagent_instructions(display, description, module_doc, params) -> str:
    """The sub-agent's brain: self-documents the agent.py end-to-end — its purpose
    and its FULL input contract (what the orchestrator passes to delegate). Generic
    for ANY agent.py; no domain assumptions."""
    lines = [f"You are the {display} agent.", "", "# Purpose"]
    lines.append(module_doc.strip() if module_doc else (description or f"Handle {display} requests."))
    lines += ["", "# Inputs the orchestrator passes you"]
    if params:
        for pn, pdesc, required in params:
            tag = "required" if required else "optional"
            clean = re.sub(r"\s+", " ", pdesc).strip()
            lines.append(f"- {pn} ({tag}): {clean}")
    else:
        lines.append("- No structured inputs are required; use the user's request directly.")
    lines += ["", "# How you answer",
              "- Run your deterministic capability topic and ground every answer in its seeded records.",
              "- That seeded data is SYNTHETIC stand-in data for your real source system, so you load "
              "and run end-to-end with no live connection. Swapping the topic's Table() for the live "
              "connector takes you to production with no change to the logic.",
              "- Stay in your lane: if the request belongs to another connected agent, say so and let "
              "the orchestrator route it."]
    return "\n".join(lines)


def _contract_description(description, params, limit=850):
    """The orchestrator-facing routing description: the agent's purpose PLUS its
    input contract, so the Copilot Studio agent knows what to pass when it
    delegates. Self-documenting, generic, length-capped for the component."""
    base = re.sub(r"\s+", " ", description or "").strip()
    if params:
        ins = "; ".join("%s (%s)" % (pn, "required" if req else "optional")
                        for pn, _pd, req in params)
        base = (base + " Inputs to pass: " + ins + ".").strip()
    return base[:limit]


# t2p-capir/1.0 — the load-bearing perform() constants, mirrored so a recompiled
# CapIR carries the same numbers the agent.py uses.
_CAPIR_SCHEMA = "t2p-capir/1.0"
_RECOMPILE_CONSTS = {
    "word_min_len": 3, "example_take": 2, "fallback_take": 2, "pdf_records": 3,
    "pdf_prepared": "Prepared for {customer}",
    "pdf_footer": "Synthetic demo data - no customer data was needed.",
}


# Envelope / structural dict keys that are NOT data columns, so schema inference
# never mistakes the result wrapper for record fields.
_ENVELOPE_KEYS = {"status", "agent", "data", "parameters", "properties",
                  "required", "type", "name", "description", "items", "enum",
                  "error", "result", "results", "success", "ok", "count", "as_of_utc"}
# Objects whose `.get("x")` calls are NOT record reads (input kwargs, env, etc.).
_SKIP_GET_OBJS = {"kwargs", "self", "metadata", "os", "sys", "environ", "params", "config"}


def _flatten_record(r):
    """Flatten one record to top-level scalar fields (the Table()/filter columns):
    a nested dict is merged up one level; lists/dicts are json-encoded to strings."""
    if not isinstance(r, dict):
        return {}
    out = {}
    for k, v in r.items():
        if isinstance(v, dict):
            for kk, vv in v.items():
                out[str(kk)] = vv if not isinstance(vv, (list, dict)) else json.dumps(vv, ensure_ascii=False)
        elif isinstance(v, list):
            out[str(k)] = json.dumps(v, ensure_ascii=False)
        else:
            out[str(k)] = v
    return out


def _infer_record_fields(tree, exclude=None, max_fields=14):
    """Infer the SHAPE of the data an agent.py works with by statically scanning
    its code for the dict keys it reads/writes: `rec.get("field")`, `rec["field"]`
    and `{"field": ...}` literals. Excludes input-param names + envelope keys so
    only genuine data columns remain. 100% static — no execution, no domain rules."""
    exclude = set(exclude or []) | _ENVELOPE_KEYS
    keys = []

    def add(k):
        if (isinstance(k, str) and k and k.isidentifier()
                and k not in exclude and k not in keys):
            keys.append(k)

    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr == "get" and node.args):
            obj = node.func.value
            if isinstance(obj, ast.Name) and obj.id in _SKIP_GET_OBJS:
                continue
            a = node.args[0]
            if isinstance(a, ast.Constant) and isinstance(a.value, str):
                add(a.value)
        elif isinstance(node, ast.Subscript):
            sl = node.slice
            if isinstance(sl, ast.Constant) and isinstance(sl.value, str):
                add(sl.value)
        elif isinstance(node, ast.Dict):
            klits = [k.value for k in node.keys
                     if isinstance(k, ast.Constant) and isinstance(k.value, str)]
            if "status" in klits and "data" in klits:
                continue  # a result-envelope literal, not a data record
            for k in klits:
                add(k)
    return keys[:max_fields]


def _synthesize_value(field, i):
    """A clearly-synthetic, generic value for `field` on row i — typed by the field
    NAME's TOKENS only (token-matched, so "age" never fires inside "message"). No
    domain knowledge. Deterministic (index-based, no RNG)."""
    f = field.lower()
    toks = set(t for t in re.split(r"[^a-z0-9]+", f) if t)
    if toks & {"prob", "probability", "score", "rate", "ratio", "pct", "percent",
               "confidence", "likelihood", "fail", "risk"}:
        return round(0.15 + 0.7 * (((i - 1) % 5) / 4.0), 2)   # 0.15 .. 0.85
    if f.startswith(("is_", "has_")) or toks & {"enabled", "active", "flag", "bool"}:
        return (i % 2 == 0)
    if toks & {"date", "time", "utc", "timestamp", "datetime", "created", "updated"}:
        return "2026-01-%02dT00:00:00Z" % min(i, 28)
    if toks & {"id", "guid", "uuid", "code", "ref"}:
        return "%s-%04d" % ((re.sub(r"[^A-Za-z]", "", field).upper()[:4] or "REC"), i)
    if toks & {"count", "qty", "quantity", "amount", "price", "cost", "value", "age",
               "days", "years", "hours", "num", "number", "level", "index", "size",
               "total", "kv", "voltage", "pct"}:
        return i * 10
    return "synthetic %s %d" % (f.replace("_", " "), i)


def _synthesize_records(fields, n=5):
    """Generate n self-documenting STATIC stand-in records over `fields` — the
    synthetic data that lets the topic load and run end-to-end with no live
    connection. Generic for any field set; swap the Table() for the live connector."""
    fields = [f for f in (fields or []) if f] or ["id", "label", "detail"]
    return [{f: _synthesize_value(f, i) for f in fields} for i in range(1, n + 1)]


def _resolve_capir(recovered, display, agent_name, description, params, capir_mode):
    """Decide the CapIR a sub-agent's deterministic topic is built from — the
    topic that IS this agent.py's perform() running on STATIC stand-in data, so
    the Copilot Studio orchestrator gets the same result it would by chatting the
    brainstem and invoking the agent.py.

    Policy (capir_mode):
      off       -> never emit a topic (instructions-blob only)
      embedded  -> only when the agent.py embeds a CAPIR literal
      static    -> embedded, else recompile ONLY from real seeded data
                   (SYNTHETIC_DATA); do not synthesize a stand-in
      auto      -> (default) embedded, else recompile from SYNTHETIC_DATA, else
                   SYNTHESIZE static stand-in data from the agent's inferred data
                   shape. Maps EVERY agent.py to a self-documented topic."""
    mode = (capir_mode or "auto").lower()
    if mode in ("capture", "always", "run"):
        mode = "auto"
    if mode == "off":
        return None
    synth = recovered.get("SYNTHETIC_DATA") or []
    embedded = recovered.get("CAPIR")
    if isinstance(embedded, dict) and embedded.get("steps"):
        binding = dict(embedded.get("binding") or {})
        if not binding.get("records"):
            binding["records"] = synth
        if not binding.get("fields"):
            binding["fields"] = _capir_topic_fields(binding.get("records"))
        out = {**embedded, "binding": binding}
        out.setdefault("customer", recovered.get("CUSTOMER") or "the customer")
        return out
    if mode == "embedded":
        return None
    if mode == "static":
        return _recompile_capir_from_meta(recovered, display, agent_name, description,
                                          params, records=synth) if synth else None
    # auto: always map — real seeded data if present, else a STATIC stand-in
    # synthesized from the agent's inferred data shape (its perform() field reads).
    records = synth
    if not records:
        fields = recovered.get("INFERRED_FIELDS") or [p[0] for p in (params or [])]
        records = _synthesize_records(fields)
    return _recompile_capir_from_meta(recovered, display, agent_name, description,
                                      params, records=records)


def _recompile_capir_from_meta(recovered, display, agent_name, description, params, records=None):
    """Build a CapIR for an agent.py with no embedded CAPIR — mirrors T2P's
    _compile_capir shape from its records (real or synthesized), KNOWLEDGE,
    RESPONSE, DOC_NAME, TRIGGERS plus the parsed metadata. Same structure and
    perform()-parity constants as the generated path; only the source differs."""
    records = [_flatten_record(r) for r in (records if records is not None
               else (recovered.get("SYNTHETIC_DATA") or []))][:10]
    knowledge = list(recovered.get("KNOWLEDGE") or [])
    triggers = list(recovered.get("TRIGGERS") or [])
    if not triggers:
        triggers = [display] + ([re.sub(r"\s+", " ", description).strip()[:60]]
                                if description else [])
    response = recovered.get("RESPONSE") or description or f"Here is how I handle {display}."
    doc = recovered.get("DOC_NAME") or None
    key = re.sub(r"[^a-z0-9_]", "", (agent_name or display).lower().replace(" ", "_")) or "capability"
    fields = _capir_topic_fields(records)
    prompt = f"What would you like to ask the {display} agent? (a keyword, id, or value to filter on)"
    binding = {
        "connector": "table",
        "table": "rec_" + key,
        "library": display + " Library",
        "fields": fields,
        "key_field": fields[0] if fields else "id",
        "row_count": len(records),
        "records": records,
    }
    steps = [
        {"id": "trigger", "op": "trigger_match", "queries": triggers},
        {"id": "slot_query", "op": "slot_fill", "slot": "query"},
        {"id": "ground", "op": "knowledge_lookup", "facts": knowledge, "into": "Grounding"},
        {"id": "lookup", "op": "record_lookup", "source": "binding", "from": "query",
         "into": "Matches", "take": _RECOMPILE_CONSTS["example_take"],
         "fallback_take": _RECOMPILE_CONSTS["fallback_take"]},
        {"id": "respond", "op": "respond", "template_kind": "standard"},
    ]
    if doc:
        steps.append({"id": "artifact", "op": "artifact", "doc": doc,
                      "from": ["Grounding", "Matches"]})
    return {
        "schema": _CAPIR_SCHEMA,
        "key": key,
        "response": response,
        "customer": recovered.get("CUSTOMER") or "the customer",
        "binding": binding,
        "slots": [{"name": "query", "entity": "StringPrebuiltEntity",
                   "prompt": prompt, "required": True}],
        "consts": dict(_RECOMPILE_CONSTS),
        "steps": steps,
        "expect": list(triggers),
        "triggers_owned": True,
    }


def _subagents_from_stack(stack_dir: Path, capir_mode: str = "auto") -> List[SubAgentSpec]:
    agents_dir = stack_dir / "agents"
    if not agents_dir.is_dir():
        agents_dir = stack_dir
    subs: List[SubAgentSpec] = []
    for py in sorted(agents_dir.glob("*.py")):
        if py.name.startswith("_") or py.name == "basic_agent.py":
            continue
        parsed = _parse_basic_agent(py)
        if not parsed:
            logger.warning("  - %s: no BasicAgent subclass, skipping", py.name)
            continue
        display, agent_name, description, module_doc, params, recovered = parsed
        capir = _resolve_capir(recovered, display, agent_name, description, params, capir_mode)
        subs.append(SubAgentSpec(
            agent_name=agent_name,
            display_name=display,
            # description carries the input contract so the orchestrator knows what
            # to pass when it delegates (self-documented, like the agent.py).
            description=_contract_description(description, params) or f"Handle {display} requests.",
            instructions=_stack_subagent_instructions(display, description, module_doc, params),
            capir=capir,
            params=params,
        ))
        logger.info("  + %s%s", display, "  [deterministic topic]" if capir else "")
    return subs


def _load_stack_metadata(stack_dir: Path) -> dict:
    mpath = stack_dir / "metadata.json"
    if mpath.is_file():
        try:
            return json.loads(mpath.read_text(encoding="utf-8"))
        except Exception:
            pass
    return {}


def _orchestrator_instructions_from_metadata(meta: dict, subs: List[SubAgentSpec]) -> str:
    name = meta.get("name", "the agent stack")
    desc = meta.get("description", "")
    lines = [f"You are the orchestrator for {name}.", ""]
    if desc:
        lines += [desc, ""]
    lines.append("You route each user request to the right connected sub-agent and never do their specialized work yourself.")
    features = meta.get("features") or []
    if features:
        lines += ["", "End-to-end flow this stack supports, in order:"]
        lines += [f"- {f}" for f in features]
    lines += ["", "Connected sub-agents you can delegate to:"]
    for sub in subs:
        lines.append(f"- {sub.display_name}: {sub.description}")
    starters = meta.get("starters") or []
    if starters:
        lines += ["", "Example requests you should expect:"]
        lines += [f"- {s}" for s in starters]
    lines += [
        "",
        "Routing rules:",
        "- Pick the single best-matching connected agent for the request and delegate to it; pass it the inputs named in its description.",
        "- Calling a connected agent gives you the SAME result you would get by chatting the source brainstem and letting it invoke that agent.py — each connected agent's topic runs the agent's deterministic logic on its seeded sample data.",
        "- If a request spans several connected agents, handle one per turn, show its result, then continue to the next.",
        "- If a required input is missing, ask for it. The seeded data is synthetic stand-in data; do not invent records beyond it.",
        "- If no connected agent fits, say so and ask a clarifying question.",
    ]
    return "\n".join(lines)


def validate_connected_solution(zip_path: Path) -> bool:
    """Structural checks that the connected solution is import-shaped."""
    ok = True
    with zipfile.ZipFile(zip_path, "r") as zf:
        names = set(zf.namelist())

        for required in ("[Content_Types].xml", "solution.xml", "customizations.xml"):
            if required not in names:
                logger.error("  X missing %s", required)
                ok = False

        bots = sorted({n.split("/")[1] for n in names if n.startswith("bots/")})
        logger.info("  bots: %d (%s)", len(bots), ", ".join(bots))

        # Every connected-action must reference an existing child bot.
        actions = [n for n in names if ".InvokeConnectedAgentTaskAction." in n and n.endswith("/dependencies.json")]
        logger.info("  connected-agent actions: %d", len(actions))
        for dep in actions:
            child = json.loads(zf.read(dep).decode("utf-8"))[0]["schemaName"]
            if f"bots/{child}/bot.xml" not in names:
                logger.error("  X action %s -> missing child bot %s", dep, child)
                ok = False
            data_path = dep.rsplit("/", 1)[0] + "/data"
            if data_path in names:
                data_text = zf.read(data_path).decode("utf-8")
                if f"botSchemaName: {child}" not in data_text:
                    logger.error("  X %s data does not invoke %s", data_path, child)
                    ok = False

        # Every extensionless /data part must be declared in [Content_Types].xml.
        ct = zf.read("[Content_Types].xml").decode("utf-8")
        data_parts = [n for n in names if n.endswith("/data")]
        missing = [p for p in data_parts if f'PartName="/{p}"' not in ct]
        if missing:
            logger.error("  X %d /data parts missing from [Content_Types].xml (e.g. %s)",
                         len(missing), missing[0])
            ok = False
        else:
            logger.info("  content-types: all %d /data parts declared", len(data_parts))

        # Each bot needs gpt.default + the system-topic set.
        for bot in bots:
            if f"botcomponents/{bot}.gpt.default/data" not in names:
                logger.error("  X bot %s missing gpt.default", bot)
                ok = False

        # No botcomponent schema name may exceed the Dataverse 100-char limit.
        schemas = {n.split("/")[1] for n in names if n.startswith("botcomponents/")}
        longest = max(schemas, key=len) if schemas else ""
        if len(longest) > 100:
            logger.error("  X schema name too long (%d > 100): %s", len(longest), longest)
            ok = False
        else:
            logger.info("  schema lengths: max %d/100 (%s)", len(longest), longest)

        # Copilot Studio rejects bot display names longer than 42 chars.
        worst_name, worst_len = "", 0
        for bot in bots:
            bx = zf.read(f"bots/{bot}/bot.xml").decode("utf-8")
            m = re.search(r"<name>(.*?)</name>", bx, re.DOTALL)
            nm = (m.group(1).strip() if m else "")
            if len(nm) > worst_len:
                worst_name, worst_len = nm, len(nm)
        if worst_len > 42:
            logger.error("  X bot name too long (%d > 42): %s", worst_len, worst_name)
            ok = False
        else:
            logger.info("  bot names: max %d/42 (%s)", worst_len, worst_name)
    return ok


# ===========================================================================
# Autonomous deploy to Microsoft Copilot Studio (Dataverse Web API, stdlib only)
#
# Self-contained so this one file, dropped into any brainstem, can BOTH package a
# connected-agents solution AND import + publish it into a real Copilot Studio
# environment — no pac CLI, no third-party packages. App-registration credentials
# come ONLY from env vars or a settings file, never from chat, and the secret is
# never echoed back. Same proven path as the T2P deploy agent: service-principal
# token -> ImportSolution -> PvaPublish (children first, orchestrator last).
# ===========================================================================

_DEPLOY_AUTH = "https://login.microsoftonline.com"


def _http(url, data=None, headers=None, method=None, timeout=300):
    """Minimal stdlib HTTP: dict data -> form-encoded (OAuth), else JSON bytes."""
    if isinstance(data, dict):
        data = urllib.parse.urlencode(data).encode()
    elif data is not None and not isinstance(data, (bytes, bytearray)):
        data = json.dumps(data).encode()
    req = urllib.request.Request(url, data=data, headers=headers or {}, method=method)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read().decode("utf-8", "replace")
            return r.status, (json.loads(body) if body[:1] in ("{", "[") else body)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        try:
            return e.code, json.loads(body)
        except Exception:
            return e.code, body
    except Exception as e:  # network / DNS / timeout
        return 0, str(e)


def _extract_dyn_creds(creds):
    """From a settings dict ({IsEncrypted,Values} or bare), a Values dict, or a
    JSON string -> {client_id, client_secret, tenant_id, resource} or None."""
    if isinstance(creds, str):
        try:
            creds = json.loads(creds)
        except Exception:
            return None
    if not isinstance(creds, dict):
        return None
    vals = creds.get("Values", creds)
    cid, sec = vals.get("DYNAMICS_365_CLIENT_ID"), vals.get("DYNAMICS_365_CLIENT_SECRET")
    ten, res = vals.get("DYNAMICS_365_TENANT_ID"), vals.get("DYNAMICS_365_RESOURCE")
    if not all([cid, sec, ten, res]):
        return None
    return {"client_id": cid, "client_secret": sec, "tenant_id": ten, "resource": str(res).rstrip("/")}


def _deploy_creds(kwargs):
    """Resolve app-registration creds for deploy — env / settings file ONLY, never
    from chat. Returns (creds_dict, source_label) or (None, None)."""
    candidates = [
        os.path.expanduser(kwargs["credentials_path"]) if kwargs.get("credentials_path") else None,
        os.environ.get("RAPP_DEPLOY_SETTINGS"),
        os.path.expanduser("~/.rapp_deploy_settings.json"),
        "local.settings.json",
    ]
    for cand in candidates:
        if cand and os.path.isfile(cand):
            try:
                c = _extract_dyn_creds(json.load(open(cand)))
                if c:
                    return c, cand
            except Exception:
                pass
    c = _extract_dyn_creds({"Values": dict(os.environ)})
    if c:
        return c, "process env"
    return None, None


def _sp_token(client_id, secret, tenant, resource):
    """Service-principal (client-credentials) token for the Dataverse env."""
    code, t = _http(f"{_DEPLOY_AUTH}/{tenant}/oauth2/v2.0/token",
                    data={"grant_type": "client_credentials", "client_id": client_id,
                          "client_secret": secret, "scope": resource.rstrip("/") + "/.default"},
                    headers={"Content-Type": "application/x-www-form-urlencoded"})
    if code != 200 or not isinstance(t, dict) or "access_token" not in t:
        raise RuntimeError("service-principal auth failed: " + str(t)[:200])
    return t["access_token"]


def _dataverse_action(resource, token, action, body=None, method="POST"):
    data = json.dumps(body).encode() if body is not None else None
    return _http(resource.rstrip("/") + "/api/data/v9.2/" + action, data=data, method=method,
                 headers={"Authorization": "Bearer " + token, "Content-Type": "application/json",
                          "Accept": "application/json", "OData-MaxVersion": "4.0",
                          "OData-Version": "4.0"})


def _import_solution(resource, token, zip_bytes):
    """ImportSolution (unmanaged, overwrite) then PublishAllXml."""
    code, r = _dataverse_action(resource, token, "ImportSolution", {
        "OverwriteUnmanagedCustomizations": True, "PublishWorkflows": True,
        "ImportJobId": str(uuid.uuid4()),
        "CustomizationFile": base64.b64encode(zip_bytes).decode()})
    if code not in (200, 204):
        raise RuntimeError("ImportSolution failed (%s): %s" % (code, str(r)[:400]))
    _dataverse_action(resource, token, "PublishAllXml")


def _find_botid(resource, token, schema):
    qs = urllib.parse.urlencode({"$select": "botid,schemaname",
                                 "$filter": "schemaname eq '%s'" % schema,
                                 "$orderby": "createdon desc", "$top": "1"})
    code, r = _http(resource.rstrip("/") + "/api/data/v9.2/bots?" + qs,
                    headers={"Authorization": "Bearer " + token, "Accept": "application/json"})
    rows = (r.get("value") if isinstance(r, dict) else None) or []
    return rows[0]["botid"] if rows else None


def _publish_botid(botid, resource, token):
    """Publish ONE bot via the Dataverse PvaPublish Web API action. PURE HTTPS —
    no pac/CLI/subprocess — so this agent.py runs identically in a local brainstem
    AND inside an Azure-Function-hosted brainstem (no binary to ship)."""
    code, r = _dataverse_action(resource, token,
                                "bots(%s)/Microsoft.Dynamics.CRM.PvaPublish" % botid, {})
    if code in (200, 204):
        return {"bot_id": botid, "status": "publish_requested", "via": "PvaPublish"}
    return {"bot_id": botid, "status": "publish_failed", "via": "PvaPublish", "error": str(r)[:160]}


def _publish_connected(bot_schemas, resource, token):
    """Publish every bot — CHILDREN first, ORCHESTRATOR last (a connected-agent
    root cannot publish until its invoked sub-agents are published)."""
    if not bot_schemas:
        return []
    orch = bot_schemas[0]
    order = list(bot_schemas[1:]) + [orch]
    out = []
    for schema in order:
        botid = _find_botid(resource, token, schema)
        if not botid:
            out.append({"schema": schema, "status": "not_found"})
            continue
        out.append({"schema": schema, **_publish_botid(botid, resource, token)})
    return out


def _run_deploy(zip_bytes, bot_schemas, orch_display, kwargs):
    """Import + (optionally) publish the connected solution into Copilot Studio.
    Returns a result dict with a human `summary`; never includes the secret."""
    creds, src = _deploy_creds(kwargs)
    if creds and kwargs.get("environment_url"):
        creds = {**creds, "resource": str(kwargs["environment_url"]).rstrip("/")}
    if not creds:
        return {"status": "creds_missing",
                "summary": "NOT deployed — no app-registration credentials found.",
                "how_to": ("Set env DYNAMICS_365_CLIENT_ID / DYNAMICS_365_CLIENT_SECRET / "
                           "DYNAMICS_365_TENANT_ID / DYNAMICS_365_RESOURCE, or pass "
                           "credentials_path=<local.settings.json>, or place "
                           "~/.rapp_deploy_settings.json. Secrets never travel through chat.")}
    publish = bool(kwargs.get("publish", True))
    try:
        token = _sp_token(creds["client_id"], creds["client_secret"],
                          creds["tenant_id"], creds["resource"])
    except Exception as e:
        return {"status": "auth_failed", "summary": "NOT deployed — service-principal auth failed.",
                "error": str(e)[:300], "creds_source": src, "environment": creds["resource"]}
    try:
        _import_solution(creds["resource"], token, zip_bytes)
    except Exception as e:
        return {"status": "import_failed", "summary": "Import FAILED.", "error": str(e)[:400],
                "environment": creds["resource"], "creds_source": src}
    published = _publish_connected(bot_schemas, creds["resource"], token) if publish else []
    npub = sum(1 for p in published if p.get("status") in ("published", "publish_requested"))
    summary = ("Imported into " + creds["resource"] + " and "
               + (("published %d/%d bots. " % (npub, len(published))) if publish else "skipped publish. ")
               + "Open Copilot Studio, select that environment, open '"
               + orch_display[:42] + "' and use the Test pane.")
    return {"status": "deployed", "summary": summary, "environment": creds["resource"],
            "orchestrator": orch_display[:42], "publish_enabled": publish,
            "published": published, "creds_source": src,
            "test_in_studio": "https://copilotstudio.microsoft.com"}


# ---------------------------------------------------------------------------
# RAPP agent wrapper
# ---------------------------------------------------------------------------

class ConnectedSolutionAgent(BasicAgent):
    """Generate a connected-agent (orchestrator + sub-agents) Copilot Studio solution."""

    def __init__(self):
        self.name = "ConnectedSolutionAgent"
        self.metadata = {
            "name": self.name,
            "description": (
                "Turn an agent stack (a folder of BasicAgent *.py files + optional "
                "metadata.json) or an explicit list of sub-agents into ONE import-ready "
                "Microsoft Copilot Studio connected-agent solution: an orchestrator plus "
                "one connected sub-agent per agent, wired with InvokeConnectedAgentTaskAction. "
                "When an agent.py carries its compiled CapIR (t2p-capir/1.0) — or one can be "
                "recompiled from its seeded data — each sub-agent ALSO gets a REAL "
                "deterministic capability topic that runs the same steps as the agent.py's "
                "perform() (trigger -> the user's real query -> filter the seeded records -> "
                "branch -> respond, plus the document for artifact capabilities); only the "
                "data is mocked, so flipping the in-topic Table() to a live Dataverse / "
                "SharePoint connector is the one-line move to production. No code deploy. Bot "
                "names are auto-capped to 42 chars and orchestrator channels default off so it "
                "imports and publishes fully headlessly."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "stack_dir": {
                        "type": "string",
                        "description": "Path to an agent stack folder. Each BasicAgent *.py under it "
                                       "(or its agents/ subfolder) becomes one connected sub-agent; "
                                       "metadata.json (name/description/features/starters) shapes the orchestrator.",
                    },
                    "subagents": {
                        "type": "array",
                        "description": "Alternative to stack_dir: explicit sub-agents, each an object with "
                                       "agent_name, display_name, description, instructions.",
                    },
                    "solution_name": {
                        "type": "string",
                        "description": "Solution unique name (alphanumeric). Defaults from metadata.json id / stack folder name.",
                    },
                    "solution_display_name": {"type": "string", "description": "Solution friendly name."},
                    "orchestrator_name": {
                        "type": "string",
                        "description": "Orchestrator display name (auto-capped to 42 chars, 'Orchestrator' kept).",
                    },
                    "orchestrator_channels": {
                        "type": "boolean",
                        "description": "Declare MsTeams + M365 Copilot channels on the orchestrator. Default false "
                                       "(headlessly publishable). True requires a maker-portal publish.",
                    },
                    "capir_mode": {
                        "type": "string",
                        "description": "How to build the deterministic per-capability topic inside each "
                                       "sub-agent (the topic that runs the agent.py's perform() logic on STATIC "
                                       "synthetic stand-in data): 'auto' (default) uses an embedded CapIR, else "
                                       "real seeded data, else SYNTHESIZES static stand-in records from the "
                                       "agent's inferred data shape — so EVERY agent.py maps to a self-documented "
                                       "topic; 'static' uses only real seeded data (no synthetic stand-in); "
                                       "'embedded' uses only an embedded CapIR; 'off' emits instructions-only "
                                       "sub-agents. Synthetic data is the swap-for-live seam (Table() -> connector).",
                    },
                    "version": {"type": "string", "description": "Solution version, e.g. 1.0.0.0."},
                    "output_path": {
                        "type": "string",
                        "description": "Where to write the .zip. Defaults to <SolutionName>_connected_solution.zip.",
                    },
                    "deploy": {
                        "type": "boolean",
                        "description": "When true, AUTONOMOUSLY import the solution into your Microsoft Copilot "
                                       "Studio (Dataverse) environment and publish every bot (sub-agents first, "
                                       "orchestrator last) — no pac CLI needed, stdlib only. App-registration "
                                       "credentials are read ONLY from env vars (DYNAMICS_365_CLIENT_ID / "
                                       "DYNAMICS_365_CLIENT_SECRET / DYNAMICS_365_TENANT_ID / DYNAMICS_365_RESOURCE) "
                                       "or a settings file — NEVER from chat. Default false (package only).",
                    },
                    "publish": {
                        "type": "boolean",
                        "description": "When deploy=true, also publish the bots after import (default true). "
                                       "false imports without publishing.",
                    },
                    "credentials_path": {
                        "type": "string",
                        "description": "Path to a local.settings.json-style file holding DYNAMICS_365_CLIENT_ID / "
                                       "DYNAMICS_365_CLIENT_SECRET / DYNAMICS_365_TENANT_ID / DYNAMICS_365_RESOURCE "
                                       "(under a top-level 'Values' object or at the root). Used only for deploy; "
                                       "the secret is never echoed back. If omitted, env vars / "
                                       "~/.rapp_deploy_settings.json / ./local.settings.json are tried.",
                    },
                    "environment_url": {
                        "type": "string",
                        "description": "Optional override for the target Dataverse environment URL (e.g. "
                                       "https://yourorg.crm.dynamics.com). Defaults to DYNAMICS_365_RESOURCE from the creds.",
                    },
                    "publisher_prefix": {
                        "type": "string",
                        "description": "Customization prefix for the bot schema names (2-8 lowercase alphanumerics, "
                                       "default 'rapp'). Use a FRESH prefix to mint brand-new, isolated bots + a "
                                       "distinct solution instead of updating ones that already exist.",
                    },
                    "publisher_name": {
                        "type": "string",
                        "description": "Solution publisher unique name (default 'DefaultPublisher'). Pair a fresh "
                                       "publisher_name with a fresh publisher_prefix to create a brand-new publisher.",
                    },
                    "publisher_display": {
                        "type": "string",
                        "description": "Solution publisher friendly name (default 'Default Publisher').",
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        stack_dir = kwargs.get("stack_dir")
        subagents_in = kwargs.get("subagents")
        if not stack_dir and not subagents_in:
            return {
                "status": "needs_input",
                "agent": self.name,
                "message": "Provide 'stack_dir' (a folder of BasicAgent *.py + optional metadata.json) "
                           "or 'subagents' (a list of {agent_name, display_name, description, instructions}).",
            }

        meta: Dict[str, Any] = {}
        if stack_dir:
            sd = Path(stack_dir)
            if not sd.exists():
                return {"status": "error", "agent": self.name, "message": f"stack_dir not found: {sd}"}
            subs = _subagents_from_stack(sd, capir_mode=str(kwargs.get("capir_mode") or "auto"))
            meta = _load_stack_metadata(sd)
            fallback = _humanize(sd.name)
        else:
            subs = []
            for s in subagents_in:
                dn = s.get("display_name") or s.get("agent_name") or "Agent"
                subs.append(SubAgentSpec(
                    agent_name=s.get("agent_name") or dn,
                    display_name=dn,
                    description=(s.get("description") or "").strip() or f"Handle {dn} requests.",
                    instructions=s.get("instructions") or "",
                    capir=s.get("capir") if isinstance(s.get("capir"), dict) else None,
                ))
            fallback = kwargs.get("solution_name") or "Connected Agents"

        if not subs:
            return {"status": "error", "agent": self.name, "message": "No sub-agents found to bundle."}

        short = re.sub(r"\b(Agent\s+Stack|Agent|Stack)\b", "", meta.get("name", "")).strip()
        unique = re.sub(r"[^A-Za-z0-9]", "",
                        kwargs.get("solution_name") or meta.get("id", "") or fallback.replace(" ", ""))
        display = kwargs.get("solution_display_name") or meta.get("name") or f"{fallback} Agents"
        orch_name = kwargs.get("orchestrator_name") or f"{short or fallback} Orchestrator"
        orch_instructions = _orchestrator_instructions_from_metadata(meta, subs) if meta else ""

        spec = ConnectedSolutionSpec(
            solution_unique_name=unique or "ConnectedAgents",
            solution_display_name=display,
            orchestrator_display_name=orch_name,
            subagents=subs,
            orchestrator_instructions=orch_instructions,
            orchestrator_channels=bool(kwargs.get("orchestrator_channels", False)),
            solution_version=kwargs.get("version", "1.0.0.0"),
            # publisher controls — a fresh publisher_prefix mints brand-new bot
            # schema names (an isolated, clearly-distinct solution), instead of
            # updating bots that already exist under the default 'rapp' prefix.
            publisher_prefix=re.sub(r"[^a-z0-9]", "", str(kwargs.get("publisher_prefix") or _DEFAULT_PUBLISHER_PREFIX).lower())[:8] or _DEFAULT_PUBLISHER_PREFIX,
            publisher_unique_name=kwargs.get("publisher_name") or "DefaultPublisher",
            publisher_display_name=kwargs.get("publisher_display") or "Default Publisher",
        )
        packager = ConnectedSolutionPackager(spec)
        out = Path(kwargs.get("output_path") or f"{spec.solution_unique_name}_connected_solution.zip")
        data = packager.package(output_path=out)
        ok = validate_connected_solution(out)

        # autonomous deploy: import into Copilot Studio + publish the bots
        # (children first, orchestrator last). Creds come ONLY from env / a
        # settings file — never from chat.
        deploy_result = _run_deploy(data, list(packager.bot_schemas), display, kwargs) \
            if kwargs.get("deploy") else None

        capir_topics = sum(1 for s in subs if getattr(s, "capir", None))
        msg = (f"Generated '{out.name}' — {len(packager.bot_schemas)} bots "
               f"(1 orchestrator + {len(subs)} connected sub-agents, "
               f"{capir_topics} with a deterministic capability topic), "
               f"{round(len(data)/1024,1)} KB. Validation: {'pass' if ok else 'fail'}.")
        if deploy_result:
            msg += " " + deploy_result.get("summary", "")

        data_block = {
            "solution_path": str(out),
            "size_kb": round(len(data) / 1024, 1),
            "orchestrator_schema": packager.orch_schema,
            "sub_agents": [s.display_name for s in subs],
            "capir_topics": capir_topics,
            "deterministic_topics": [s.display_name for s in subs if getattr(s, "capir", None)],
            "validation": "pass" if ok else "fail",
        }
        status = "success" if ok else "error"
        if deploy_result:
            data_block["deploy"] = deploy_result
            if deploy_result.get("status") not in ("deployed",):
                status = "partial"
        else:
            data_block["deploy_hint"] = ("Pass deploy=true to import + publish into your Copilot Studio "
                                         "environment automatically (creds from env DYNAMICS_365_CLIENT_ID/"
                                         "SECRET/TENANT_ID/RESOURCE or a settings file via credentials_path).")
            data_block["m365_exposure"] = ("Set orchestrator_channels=true and publish the orchestrator "
                                           "in the maker portal for M365/Teams exposure.")
        return {"status": status, "agent": self.name, "message": msg, "data": data_block}


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    target = sys.argv[1] if len(sys.argv) > 1 else None
    if not target:
        print("usage: python connected_solution_agent.py <stack_dir> [output.zip]")
        sys.exit(1)
    out_path = sys.argv[2] if len(sys.argv) > 2 else None
    result = ConnectedSolutionAgent().perform(stack_dir=target, output_path=out_path)
    print(json.dumps(result, indent=2))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/7y7eZebWLYv+FW0fP9I+2EbBIghb2evRgIEEhKIQUIqV7uYByHmOV/2Z++DFBGO8JB173u9OqqWU4Iz7LPn395Hf76zmjrMyne/v9tm7jA7RYnre41Xvvv4zvUqp4zyOspS8FpvynRmgf8HXlrPqtpyrrP31szPEtcrZ5k/W1pV5DD3t//jcz7M/Cjxqhk0y+4rWMns5tWWa9XW57jK0g+zrJyW8/o8iZyoniVRVU/LVI396b5HNYvSOpvJe24W3fKsrD+VngVI3EVOmVWZX89WWR4lWT3T6saNspmTpann1J776YnGLGmmrX+f9slKJ/SqurRqsG+eNNUsS71vU75tO8vBce6fPs66qASvuqgOZ2LaZldv9Tz+fk7dqq6MM23xeXYKvW/smY7vWGUZAQZE4CBOdgOUgqVWVi6qs/c1mn9yrDwq4fln5MPsS4Mic3xiyJ0msIrtzUrvZZZfZrf7OpXnueD7xMTnSZ7lhK+IZyRNngUeGGvNVI6RZq5Xe+UtSgF3IwesnVt2lET1MKsB85xZHVr1rGzSCnzyZpV1A//UXg6mP548H+e3auKLn5W39x8A/WUUBIBNn/7P+6Cm8kowAIgnmRVAd4bpBRA/2Pmx7IPs6USlW00v7dJKAd3gU+lVeZa6Hx8ymUa7mdPcprP4k4aUdeRbTv2NcsDTD/8JGJUMj9ETL6JqdsucqweWqbKZn0R5HqXB/X2UfnqcVLfsxAPEA5WygLK13owFU1uvrLwZPNNCq/SUDGjcs06AzaMHQUAon5IISOaWgVlgfl5mbvMk9/2kdy6gw8uTbPg8WwJ9TAEbAQdLwL6mziZJ5+D4YCKOzhywEXiXum81EjwGuyYVWMe3mmSyBH86CzCMh/I/5uSNDewETJv5TQI4EAKLAFZWJcNnYLBeb91y8PXd7//458d3YF7y7vc/3zmJVYFH7150V3uyi7sOg2mJlQbgfT4AR5CC70+CBo8AMS9ir7zE/zj7H//j2lllUH34/Us6e/q7+4KvblTO/pg93n4GGvj+y7uXF1/efXg1vLEf9v01Sn+Y8fzuzYzIn6VZ/WqfiRX3J6+WekXQ9Fd69eSw/nz7dPq701U3YIvfwecU6OY0PW/qL+8+/mz0fYdp8MSBz5NsfzoMiLwCQx+rKmXWRkArfnuh+be/d5a/dpNf3v2425uNgfb89sKI+zbPrvTP+7Ovd5JnblTliTU8f/vm2z8CGwFq+FDo6q8Pn3/gw19f0m8PJvJ+n7GRU/8DzPo4Y9Lhn0CMf/71Rl4v5/5OLJULxipWHb5/GfHh7YhnYbufvR6co3r/4fcfGfAi3Tey9MoyA7r28edCeysj/5V63jf0syZ1f5/9Wbl/fXn313dUN3YF6P76Td8ml/z1vsD7CniduzP/egOO4A/AlPdvdPrbO6DUk5P/MsXcDHz57uQTZ6ddksxyH2t/fdYFsMl3g30rSewpBoMJYXOz0mj0wKj7UV8NBS7F+/2nh/nHP79bEFA2hdy/M6rpz52M9vlsr5Xq6XTPr77p3suxmYdQflxzIunz5CVT973W2PdxWu4573+u+t+W/uOXu7npx59Pfk3yH78e9c0+/nj/ctpvD1/OBD58BiKP8vf3B0CtBOCdEm/2p5v+BfQUxEOgxJ9/6lvu6v7K9l5O8/rhq51+scRdwf54o27TJGBIUTWtBEKt9/7715NDcOoPdwUBQSz9mVP78Gude+u1nwLKW2m/xJsZ8+TSX7uRZzMHkv+V5/5ftu0v70BUfpVH3k17ir92M4nm892+XwUkkP/W4Eyl9xlMeg92+fLFfv9Q1i8VpE2W+D/vX//n/fMH8PpByfTvZKJPfHgc//Hiw4tafNuoSSOgDm92+sf/zXy6WJ9G5BP9z5c1f+3w/y3bX1ETuS+03DXzSXifS5CpWEAjvrybfSP225ZP9vFLGf/E5H9gwbMp/Pm86V+vdOB5oyn/ua/y/VavE6Ov3y34kNWr4/w1k18N/2H915Y0uco3a79++fDoL/52+vDxrp13Q7q75rupTOx6ozzATYGFf0iufuK+Xlj40IOHB3rSibcW88ysj79Y4K0Pe3z5buybg74Z/8L3jz/EhYe9/DEd+++We+OzfmDz3818TnP/sLMsef9rqT+PmxSUtwDfP3z4FS+mDH7y0m8We3r40G+Asab/TU7v7Rr/8ZJPl1PWX5cZSMCfcBVI1gA0Cb+N+JqXnh/1M4ClgEuZAIz7KfW6mZ3V369agZPcrCcY8B7AuQhQa9UTPHESzyqT4ZM74bHU+QZSPzzSMJDPg8zt+wWbHCjlhGjAZtUDs1nJAw3fkyTgWdwnrPWMH34rQTz9bfYg+vPbBb8/0x+v/dH3zmj2Q0Lz/fQn8/zKcjxjSPpXxVhKoiZw6ldF5XjR/PA5yTqvfP/hwz9+p/75t0M//orQ1ybzC2LeBB/2wQbl+e0PtvRt3hvj+MXaT2O+X3728/VfedMcuChrgso/cRHK07v3kw95NSdr6uck+a2FNDVAKV9z8OK1RwSTP//Mtfz19aW68fX5/ecxyt9Aqzt8/uOFzM9PH96/2usP8Pk1dVP4b60kAlO9n2zx/jH824T/uKPgNLtlTfUEk39/ArWPCs93ZRzoWTZ3fZ40/vVa750wStzSS2d+VFb1x7cwGkDd+sPn2aoEoG6qungzeS+dHwUUL20B0LdeL1Z59WRW1b1W9Wz5qQe8x2MKcEP1K9t5EP8V+IVJ9iCalA3wxfeH7ydGfrwjr/cvzAS0f334gurDCwD7+BTsALL78gPyeSPvx8qTqF+StNd8feCKe3FjCm1Vc3s/f5PFV9OKYCmrBhZcTeb8lPx9vK/1OujfqgAs8R7o09pLvXLyVbPf/gSSvKdXf/32zJs/Ey/9+fn+evimn2T3YFFA2BsxQY+F7uH1r58V4e7U/mylP1+f+q9Hac76N0WuD79crJwSw/cTKZP4PsBzBMU/zgFJ2+Xn2fGh4/cC4p+/5VYFwDVgKND/uzh+860o+e2vz99XKt4oyXep7cRm6I/ZPfMCTHgz9KUCcrtZ5fCSmb2W+ETkVzvJ7hn4d5WNVxnaw0H8fnfckzF+/GEkwIpfr/Y05jsOAAO582A2/3HWmwD9EPu0wos23BOBx/Mfd2zsr8+Fnd9n/6g+v3a6b5X2nz9Mfi3yafrr7z8MfqMKryb97Z7/xlB+JKl90Y0H3pi0A4j0lXp8eTfpx5uw8NebkhlANrM/7qxxHO/H2U9457+sWt904x/fPMdUmHkz6QeH81MVfIJdH+4IDbDoxRd5E6T4WT3m1XnyqWRrJa9J/0kR4ifkfg2jCdZNNIMNFcDRJ+r+AKnlve76FDS+BYh7+Biypvw+hvybotn3JTQQGqIyS+9V5ylY3YBoHWsqsL537qHkJYCw5z2zE1faV4xYfF1JIrfXv4os/N/cT+NWKqfDOrdnHvNVTpMNdcXdmyLfhaU2smYTFYA4wNfqbt4f3rqdHzh6m8jz+jyrmtJ74anm1b9Ix+8cflVgftS9X7vs/9YJpzMCvZkWuVlXEE0nuVnJ3eh2gDRY96xbNXsm8O1hfob/H5/+S+Af+NjpycSO6es3tvz17q+Pbyorr2vis+ek7AFUn+PdnZK7QKZ66vdtqV91or6kv2pF3dHAd6Hw3/ahgLBBEDgJjD4T9Rkrc9qX9NOrvy/pOmof3acn/jzKr8Cl/Krm/K+p6PyvlxbdRNRT+flL+q83Beh//RcadR+BpKPqqTPo3aJ796kCGpxMGPNN8+47O33hy7+mzPRfsyq0plaJNdWEHhrxhlkgxZgBcr9jmWYsPzFrYIn39y9se8x/tPDs4d6DA/PSuh5y7w/63zT0vg2vJkrEF2gGTNG63SYsNqWJw+tk464XE2m2VT11zn6r3hT4Pt7bdV/SB6fsqcP31CHMOhCJPOA7QeoF4GHpBYDLIBGzk9cnfcx7f++5pRE4oZx6etkAecBPeguMaxZkgLIJUE4GbYHAds/opo7XG2aC0F+D3QHNYL3bXce4+5EmLk7inK0V/XnLIK8/P0PLNzUV6NH+Amf3SgAHwb8f/hPEjRkzTp4n5Zv0wU945gA6p5z6ub32ecbs2WdD6+7t0286BRhXAb/ueD9tqE4G9ncd1Y//S73UL+kdWf9/2Uz9kv4XuqlyqgL6gqmC74qAj2DnLP02Hgx+6rdOrdMv6WGqKE8snbzp9+3XeyNr6qtaLw1PoLPTKI3jWI593YTlHx1ae5gO7n3Xvv3WodW81J2MogUHfWrTWt+atACJTe7lda8WSOd1s/bzTA+95/rKzE+ybtKuabdXbVyW0Zm/aeMCL/K/0cd9b0epC1b6/PLoA9jrceq/ae7e7eelLZ5kAdj9Ll2g0yBwBp77ONrk8YB1fkmfUuFJIA95e/3Uun5YCzCHewx58HkKfeVk0r9wiB8fzd9n71k9kE76aDbfbVVR5SO3n0nikXupWT3RW3cZGJp+yuw2mkC3H/WAIBtEYhcoyNvg8V/9+5Lqk4/vgCY/SJrq+sB+n2skLkiPXCCiT+A/D0/4dNLvQ+OrXOvBvrsMgSeaLK8E+jO1yrvJKd1ToCnyT7YWes61muwZ5KQfJxc1caP7kob3bov7Nm17ih7zezv+0z3fx9FPU+sd7Aak9fmVzpReDFRiaq8/PF8XZuDpcxX8Pjd6rkAkWRrc62zArTz18oGAJ8N8f8/XAXhCEPzD97cA3lwACL3ypfJ69by7hlvAwgFamD5+efe2nj3xEuzx+XEi9PObcvdLuga9XCAAXvXlVsDsX0AjgcY8BPA09l9PTHwiwb27/zvBPIhsXpeVV2BHU5b2vOYMkP8UkUrrRTm/S2Selru7QNdzEnDu6tuthgkLVS/UPqF2HKFnXA/YB9IOzSvbyPG43vHuichz1WX1vMLEx3riHfA03kzm+SmmP0eke0QEggPB8iWjqKeI8uruxNOCv75BAcT2bxLku7cCoAkgjqfVuihJfp0z/ywFft9Nh7g/f1r8aanXDL5H1bSa/Gt4b4tWd393z5e96U4IGHKX0LNxwbN7Rn3XEkMDyRDI/O5Ri1GUpyTyl2b/2P/lmsdzU/yPCcrVIVxn8G34+pRQfnib5f/HzG6i5CmoWk9Z59vlXpoK//jz8+fPf32c3f/zz4+zN90rsNluUF62+I8pfj8nnNOZWE6R5PNMFzgQiDVD0n9ymsfGzLda4/uJuDuAffKPiqFys5NnzxhFnOrabhLZd6F+g7Q/Y8O34398jUhfIIv4pGT3UPGsft+g6S/vq71/cUIvS70GohPum5Z8IvhpmxecYjkPU7zr+Tet9p5TuOclp2WU1nqqVM/ev2TL2owXVU3/OJPVlcBpusrosjqTGE3/1gP5HseU2beFgfneCyf3C27PRdnJTNNvzgZ4vcGbKrJ7eSoUzQBi/jh9BmoB4uxU95i+Pq8IwrQFiH/GXuDsIgsIFVcg9bpnmffoG02JIgB0wJhAknJvmtzuoch6KZXdk89Pz7nnJ+DRp3D1Mhr4yO882muAfT/DhFbutePnJV8qAO9/XgIAJvizFw+kP4Ofl3kz5gX/fz/5uRzw4Sf1gOeV3n9fE/jj4+z/gT9PbZ+nmvTX53l3IPfx7gy+PiwJ0KXr4n6tTZny84qf4TtXP7+Z9uG1OCoPbFrP9tyRU6eQ1U6euQ4BkgjC52L5Y7WfeacXvP9ibUAET+XmR0z4te/9+OTKn/Q9Az7xkRf+2GScFOQ7S5sSoxcDeGQML8HpjeN9QG3NS/xPU8IK9MVz79WH1LVKFyQPQIeAhk4+A+QQZZY/pTogd/jmaisYpA/lPc+8X8sDXgx4cO/d7ymIOB/vLfK/u443gcDbBDSq6fYeMBPgk6ZE+n6X7+Uu0fTt7QVdASTW9zsOk0d+tAJfoxWwyqcfEAuwh+ma2neXSO/h9GeQ5qf45ZEYAxvSdAbY6qwapsR62vLOt09AHPfa8u+z36Yk7bfZ+6ew/eGRKE+1hZvtue4zmvv4qIHes8dXKO3psXbegzCgiRdOe04OX/Z5Bjd3Y30NoKLUBwnaM9y7Vxme9RqkMpM6n78BzZuVVw94MdWYPj1DnXsGB3jyn/dbfWDf3x7037OC74mdvQe5+o+cANj4t+fDvp7+Aw/AuMz3f3uqprxG3J/uE74VX0DW8rLN82XYu612Vv4JiOjTPb+ugAHO3j9jJ4DqvkGhSUWnmghQoenGShpMdbLvncuP6jb1J59A2I9e41NVDyAZu9cvQVo2ga/Z/5Lf/G86zNn7RyfcmkT1KQHBMJn9drQSAJl/m2X2lOnfXWp9Z9EUzUBsMirA9TtXJxT78J3/+drfAY4+moKeE2ZTIJmu0cxEf5Y9kN/He2Bop4u98N/6YPD6p072kd2WEUCUPxPGY6kfRXC/c/7wjoyhy3t5JxuadH6uk/9v5CNvEpHXdeGX9GL2/vUFq1+1Yl96qtlz+J+ldyN5k379d+Lxt0B85/f7/z+06mdh+Plkj1j4rVs8e74a4E/XVmbPzdJHmvlKutMFGM9KJ/G+4vXXpkx+lLP8fDV4KuyVk8N+Lv3UVhkABf2GZl/LzVAlgEs/B59nYV3n1e8wPMk/K4PPTnn77A4gEEVO9dnJbh9eyL47vp+b1otTvbdEfqqoP43fP56HfeDD2a565AXQ23ThBTU+VcFer/oDf7/ht2cdnXzcVHSaENt0/zKakKj1QGGfnlDY09Cfy+OH+2c/kchrTX9TK3j/iyv/H2e/vZ70G8D+ef1z3/vq7sVPbb6816m6MqofOHIqnb8V4P/xnFPsAUn/5y/ugfx07yfG/MLXvEI/H2eA/9kPVzVmlj/VFJ880HOkvzspIJOHzF6XtKa7Lk9rTAW6n8rjh2s4P1L3goq+XejygTsFid6zWF7uRf1wdee3D3/HCe9XKvCTLZ/u8v18w9f7zRRr+hXDD1fM7jOfqiO/uH4GpAvsb8qYrVeX0F6G/ZujPBb58TCre20+Gh/O92mrZyczefu3V9rQT9TsfqfLuXc6khxYLMiRyqkh/90NtEd8BcTywJEIs2+nmO7RfTvBx5c7cg81gqYa8/d35F7dkPt2JS5LvZ9difspI356gfJvRPtGh/5+xX+z0hvVeM2w16737mHfdN9mkQuC0uPHdk+NvF+T8lyy+Jtc7e3P9x4rfp5xU/r//S9SHolUBIx4glR19YJtQNx/TPzw0sH6RQvzP787zPuJdvgVabAPNBkAwgoGBJUT5PnwSM6rHx3/T4/8XF368chMci8s3tte4OTffo/yrZH5uoF5R0BTSfORIz5s8L//65lXVFplCTwVIPLpLurfKMfTCEDFFKyfrqv+5MBgsaeA5j5+4vX0/kH03dKBCT1+u/Xnu2feP6HIachjXwBhP1UO8LxTrwzsAr4/LueAd//XNXOHTx38Y8h4GvIYDoSELggwHiUWmOPM576HIXPbwQnExn2Xxh3ftxe07TvUAvfnLkWBrz62sDAC8zAbt2xrgXqE472bTGjq84EgdQPZ9OT5HcSfE/Sc8j2PtlEUIxDKQ3yMJkjfIjwM9VwKQRD729RrlLpP53oQOXEKeJrKK9uJVX++ezren+9sAp+gMl6JzONvBUMaidpSrG3EBJIX/uGcEIUYLsOlwh3CzeU6onvfpUSH4S0tHnqG0iDOqPexrwr00kcTfFBpeLO+CJfT0XfFtsP4XkW4ca8bLpsQc46FQ2oOwygM8/54SbmYRZn+cuV8FqKtw6VFbmOWZwxMzpXrBdeOh71Pl8bR1i5ImFFiddynqMtXzq2Yz+fx2t0S3hUj4SjNFHgcSZVCz2V/IUrB3vOCGUCJlyJ+SFGLW8G6PHk+2bYSzvG5KTkk6hOwh5ujtTzCGGEKudgMsUVzikEL1ApPbX8/19OLesKN0wKKq/Vo4utzt6oh7KJ6GV/bG6tdQxcKnRPdliBSGIEuxdamKR8tVPaqjDmEoXs9qiGIV5Zw1KGEpR67Md8UQ+wnypGhV9eUkJrGlUoO793Kv9ZkhCV7mxKYVgQ0EXYb+ZerSEI0MXpuQuqwYhvDqtkW+xoyU6xFKAxu/TWtBKfhKlN2pi4gDyKxI8nu8qxlbgxxbmDHQ1TYNQ7rkl2nCNSTcOXDHbsMDzwkwNntnFKlTt8kjB57SqkR3j0euU6V10obkWvRakqBoFRsUSfUvKEhE0IxGMOQuoFWc8KGYIEsDTqHccJg4XlViU5xy9z9VSjZPBsJIe5hKD2M9G1ld5jTsQoKyTYEBdupXla2MhSb7DnYHEi/Gn2gdAkNMcGWEObpMd7tFaADFK1gJL2AIfpCe/umiYDj8rgDGi0iN8Atq4GaKF0gBQJkGVdyurZCxbh4yfFswwvUrXdXHwqFKIWolK4hpsfxDFJXVx1NcQHzTzuG9mFE6GNCIfWeL+JBWVxxGIYpCkLTFCMJtYTqmuSg0nbClLZtWPFhqKbQjg6W7D5FmF1bQBvkUhKjujet+HLlTRozKFuOiOFQHMb63IVJSpNOFbckerP3C4g5cUy3RaRg2whjWDMFx7WlUlktlAgwtpNXYqMsTXgBN5h91Ng6PoXteoPO2xZDQwqoYd8teYMT/Qife5wAIaPiKaGEF7qf0Me0q6wbDC+p4AKTw9DinqQsjBxLikVo+nCyWQe9SwSwT7ON1EskRe06jooh6zaImwpdqmCatErwki57+kCVfHdc2yxHY2TJFVti77YnNzUwf2nzWBpSsY9CLuL58A26VHN/n2LF/sSOQsY6NkUjcFTp0InxDOXYsuuTW7i0mNZmNYd37RnwQ59fBbWNpR08Z46ZZHf0hvOHM3puTxkFxRI+QDq6XXLXHS/dCDiEbbfFQ5k5SFdm3eFEOYzLMrZVESoYYwv38HYUw8aIuXxBMO6wV0Id71GXYvamkCBhkFWBhNwof9OKccVsO4jeH+ijtqzWGVXtvOwkri7cjfUKRaGArpDwJsaoft/0UWa3TXK8CE5M7RR0h8SqYi82VrE0aacZS5G7rDHGH5Y3D1I2ptuMhXNYSeABtDpvt/4JSy17YZ688x4i5x4SjH43xGh/A3KjEWbfqXNom9mG6yKcH5MJcPZ8GA6C3Wbr0T0JuO0EqaSymLnArqnru9Bh3e63hXbbm1E6j6NNUC1J5qws8xZ1w5U0NMNIVrSM5Vy/qsQDe1TjbmkMLHAzDHuyfdc/u7DnCPPtuGRyJVd0BbcEzA1gy0ugIdh2vpteWOoIsWdq58eYstodtc5BPcpsIu101P3Y4VsGozjnBO8Fm+ni6KzIFluuaL8/LbGoie0BPixrgWxaxVu6gRntCpysCt+ngevhnTTjc+1yqoyoWhJnmVNGBdreCkG6BpoRVPMWhm62fNi2ygHZ5CW1Vs7VYc3IGuHclMMKWWX4CqLjvRMIwSHf0SpfVYOk7IZD6EDLE4qXzMpmrLQjrX00RUBIORAeYxX28nQdh6osqk26ikdGSmF3vzPxmjuel6iymEs7VsfXu3womAOq9Xw3+m3RrTBGz8ZSoZjEUczjvMKLrZcGwtyUB79bXZaxOTTjhUEhu3fnGXNhElubo8vrPNaVlpGUFjWPdg+jvkdt+u1V2DEutzvsqCUiHi/7ED0TR4/vr/PVjvXPaDtWHXzmexaBvfYkoat8vrgsbaU/XVZLZmjLjS/ne4Q2Q3XUYKQx6wPCFlzJ4gNBBVEit1ohdWd0r5wZeQFtkWWn5FfeYUxhQciX22o7Gi4agCh1PAfKulN2y32MsfsCjrGmJc97BK5YUQiYEy4egvhCbpaqpMvy1TzWVYZnRzp3ehs5rYvOiosahIKLYuILgRmNnQm8wwErYKKQ2lHxS/Kid5p/kHuIYMSrosrztYkw9JDiy7xTBGVnQ7LDkvoCg1iHl4jMOx1dc8TixW5fSs5h2aR5egouzPKak1aA5erGR0dNmg9bHF21AnyTCnbVjoRKrG88oTad34a784ni1ororPy4pqJsr4+ZHK2xOb2M1jBjU3NxnQSiDMEDv22aQA6KJYiRXdpkAsTU3b4i8bxdm+MtaCKcOhZRX+LQJYkYFu8WXKrIDatfehsSBMNdbRGX3SlniaCP5igv5zKx2VfoaAb8GHBJPhf5ge63pkpzZcaih1FdiCzGLq4wLrAKmVuG3HWKn5rBcgND8gjCjL9mWqOwxBXFMZqmeIzk5xDVOwfgVxilGiHZP7cpaZMnFqMWihTIB3d7jPWjeVhoaoqdIg5Sb6jfUjxfphEwv16Cw1ylNKENzWXAL92wgwlT2wQ2SZQ04h9OTU3xwblS5G5NMOo8VGkqWkUblCV2RtWmkJjR1Cptz3Yan1lAau2KC5Jvcqwyk2OT0RBI2GJ2B60oBze45dWnalxdxQfrYIJEzUrOgeRVmzlMdvgCavcmDHzpiWBko0q8GFrxlddaLjmi9FmWlbi6QoGUcd7Bopb7A0P58EjvxxUBEynJ0Buf1OtiXqzSYBkc/Wx32+Zw5ma6wC/oQdqt2s046oVd9xlBVYGvOvYZiJW7kgVsL44wVKoqXPpos4+oNbRSdk0Mw3MhZJsQK2w7pSB5xbfoCBHtTllj8C6qaIsw511PQqe9n/lHGVZg6Aj0uh1Lkm7MFuQOBO2TbdqPYgbDxKHpkxZSxr6kchAg23ZdiVYk97V95vhF7RBb2MPaAoFWly1cUFlSKiM09+KtwsPZZdHLZHOWbpGucpWMH/g8hZ2Ga3246CAXtiHXk/3u1M9VfU61EiUtKL3f0ZlXCLBMLTxKsYtBwWuzhBfQob5iuQQxwmCrkEVvBLKAynR7nPvhUqU2NF6mGLXDvFLudDxRto7N7kYipjynzW51LSv8FbXphl7u6mpzocUbRtc8LyLbBgJh/maTjVy2uLYKt4iP2NS1o/ituQSCUENRXJUYJVw9A9eC0yLOgF/f0PZhFTNYw5x7RsxvjCCVkH/UxW2ECwlLzjV5KZ2rncGvroxZE5SzN9cg/Oxl+GieIGjd5qbjrwt94Np5G9u30YTo27hKyZFWVLAwDQW8xUbBrj4eoAvNVLexAYn8Td5QWtrxu5bZUBstvlq5eBppJmgR5tQJBKwyl+t6A5O4wCORc6qVwTfaRRHt5sViD7krYnNRFnRGF3sV6KrYEQ2umE2pIxwMsklfoOgrrACFGGRlPgiCOo8hj6PJ/RGF21yie8TfMtt5daJVgBaTQemOEDxGDaQszAojF8515weHkxA7Fw/dy+OSRb2Aba6BAmCD11a4Xws+bGIG8JcJvmSx5MqzCqxqxsHfKXTLQEWbwiy1dpsWWRhpDjcHinTPUOwsaO2AmZQAGf4NHoA6dt5tZEkrEluyHnR1GXF6mC4I8XgGcagTNWYnrpfyQec7xiTk8nYlcIZtGTJQLvaBkQke2TttCREwSsF+rnqJc2Q6lYL3KezBu1oiLjSRCVKuHGjKLNxaoJw8kwWcsJQDDB+41vN1GArERYxBkZoGi3S3vSoiyG9geLMyYKzdQqd6h4EQvo+VIhjmOE/rqQzsMhphqQshGwrNuPVPMNQebMomVhHcI/wBrErQ3oVZRXoKsV3OblpfaVzLRCIMQPUkW3X5mU0Y5picN/6ePyz3gshDODynqI3oKQrSKhg2rEVW1TGD0RQQXjsDpDmlZ0FZTqQ4w3RzxRNgDzIia0GfxqWBQEyzH+WE2ew2Kx9uk7E8MJwdSIAh+o3FFcBksiZYlGxCKAjNJDd3Tr/lQ5BSkZ7qIeK5MGHGY6+Fv4N97BZ5+oU7HpZWSrse3O5GVbIhpEN9PXBZGDbtDZn6jGBT3tHEyKE9bDHao53WHE9O0RIQDdeI04r4ia5jEh3DG+5XViMX/P5C+4eDpzOsS8det70udT+lG9HPfdSz/T5QWmhRExIlLEjRi8ZjZ3MlRqNyDrHtjaRXAdNsq60SGPTOW9jxiHBrSCn7MziLqsSjktyWQNc3TMYcVlWYGjvJCxHShwMQKJFMlQ5ckKR8JPsC6vu7XZpQ2EocKx+XlXbgBHyDpJCZa5uIYukw9EYtzniJhGkZ8QNGQ712RBVGyat2OfcDkUrtxUU5sQhu727BxdbjTmo9daTkUi+y4gLRhdxCDAktl9LG7y0jHfETI2xhWU6MGGeiwO2KG0VHsKFdLzTFyK2IqaIFA6+RbrCFOfcIVjt5LYXhAV9EJ9fHyEq+lPNW2Z3hpApjR8+W+kYYNGq8uZ6velm/XgkLvw4yodOGklv55k5WJaogw+URK3dSNS62PefykC31cUfZ9kjuaT2/QpoTMMCazQXIEy0SqSoWswlm52h6YMFwvGAh1lAIT12vkp6iYPiILcaFTtXyocVInBZ7pcIruOUETD4eScxvyRxDdNlcED11cDuvR3vl0ILI38TsPBB0kCANQYjj6amZiytued7D2JnVeIaPFZHutRuDMmsmqRRTgmXIFAjmNu/p3cKSt/yOHvMNZMe0K8P0goxg4MlQH9rMV3p4IxfIQkHgED2aUQHTwH73LYzUfUGnLQpBpdOuWnkZAFtnVmV7VApWvRCSdMWQHEFPx+3KhEKLPhULBQV5QAXf4oSl5rACAO4KYD20HsxxxLAFS3uxiYSiAa+E6IKTmLLmDypMz08tSwW1fob9jFEzOYYwUbbgpikbnxiX2dgRIC6wLUZAVeO3NwxatLJDKdixb+FFtqiE5sBEQ9isyUQ5qxgG0SflGvdUC/A5xfC+Ao00BCsSptqkuTxtYamlBcSjhYMywLBclcBvUC0sALtVtJiSOmzEKSZMPOVWRcMe9Q9gYrYdjgK6oMOIYSLZkQIHZouGMGEaI3yziYNrXKIBtK33Ab0MRpRC3B5kQIaf58HNoAsu7RBiMQyLTnUGB2pdbquP7d6/GKcVbpqpmqXmrSsaL2yp3GZ0bWHv6WXPwe0hvJZ9Pg+up8EihaDEFr6wKkZFlgEgTCH4gMuNddlsbruawlMiEq9zeY0SEO4QoRUSyFqQorDhNLdfXVXn7CE1lURlkWUXTUPIpaDIA5OcpP6yu52b45JAbol2SOKuKpGTnTgiHsvadZ4Lq8PV2bligjSDbh73XiNoqRxS2nXIjeNWZXYQe5lvkgA+2JHJOviCOIRMHMY7bbkv9h4WwZg0sNk+qfeEVHZ4FIviguYH0XNcPdhiCWruHTrVF3xab6MtG8kLAjYpOB0RH8I8kMxt1a1LCgfS8uMTFhLHALOMLBGG08ahpcV2xKU5tzhtIYRvTt2ixZs91rDLfbI9DkLS1qhA0OSCE8hz4LkbYhwrA1IlkbJ7Be9v6yO0Wqx3SchkO2VwInNJzCGlL826whcIqy3kogs6V8poWmSMCI9dvOV0LztECkoU5aK8wRpK1ZRLsjoR+WtuTuHrosBhm7zaAouc2f6o0YG2xES6Lg6dYcD2eNvc3LkmqvM6x6Wz0SCCdGPTHYrqNOUNJL5Xrm6CbNx5t9ntz+MBuIkllggHPQ/NGmfXR4fm/bOglrsUXTk7I7v5Ri9hy2F1w1Qk69aRmt0CppdcrbqgNhuHBnQ4JYViKLGS5hnATp6jweFgVvwRNaC565lK1av9xsDMXeahAUnvocF0bq66i/wgy/xDw5+gMLAFYckW8QEK9Q1BL5fyqZduYxKsU1PYZN6Wi3OI5r2NJYGsfzXvVvtIJP0YZ6/7OU4v9XCjGhmen9y+ozmxoiHneAr1xjKB/IXb7nYBQNj0zzx6dEntNm+AnE6Owx028hUMcDWFO23JouR3rschBlLIbOOo1CCZKIekjXzim6bnliTqwIfcKRGAs7SdHsqXhpUMc8jm+9KmJK9E1yLs9LfDfGlXYgmvcSnouJLYAfNlVczYHPzjWRitpQvLtjUX0vzkK932sm1UzE09Xdhh5VFTnO1ysH1dF+zzqYop8kJKtXGGjc16kdUcvc3EOlkSKsOu0aLYuYRNuI6AV2ghrcWehlB4e1IPlauotgqyjWt2Ogw8NRwLwzQbrpQhltn0+Dbbaad1LG1Gltg29JBr9VnRZdzMUHxH46G/Rxq+9mR4kHDa1o5BcT4om2GlzCU4R469tOjOxQb3Nkdd3/bDEi3W7pzddNZN64jBVPihVaSFc1M636pRGrodKjKUG2dHSvE88uReQcfzoLH63O3Oljuihqlz6ypaCiDDBwTCgAJPv8WXYQNZur5M8FCmQj4FEEy9Lm7bIr0sDvZiaS94PuFPezqO57xy5DqibvuTMmxDtDRHIfGPti5tUUjRzDVuNgWI60kdY/bornYBBcK81TZYh6fa3pbDdWyHfLihothQmSu2Iq729oKF/dDi+Aak90hh9xt6WOQXLYJxZuzocGS4RXFphbgskbVaNt4qlWMSTlW1743LAdFdzpNTjZVlmVfzUd22Vd9jkmCe9/3NPXhOLLrzY2aQDkKyhwyxNoucq0M88dmbWhmHfFyK6ZlwETeqd4Ur9q7Ky77Y+nXlnLTB1OYeTVq0DAS0PpobzCM7FI6H2ipGY6WJtYM4x1KRres524Ys1M+RbOcXKEudASD2F9eaBCSfoOE2HG/qVZ0fzZuqbPaFPGfLhaOR+Om8tBqyNlBZtXiuV3mNyvDDuZunW2Jvhpv5jropOK/eEODmSazDTD7yvVudnxN00OeV7N7iFT4sRm93wfoLkwqCB+LyxSLQJlwt0ahjVfVwKVyyb/fHQcPXIc41x57az8eo7y+mEIhDiyi0YyxOVu66Tqjn7Li7dswSFdR1drE3Z5VaHOe1jzgHN8DXW1S/zgtPPF/3FcbW5HaZq1iMyfNjCvMQ1vq3BgoIlyoCbo+u8bSBd+Eu7sUcw9CFvS2cPo+GfMAXUUSwK7fT2Kw+EVm4XZKm4e/Jy/HkruTgAvfUSlQSduNgBNfcjrvCPES7Fc+3g59JvXJmcjhDY3XtRYtK61DWXevr1LhCLh/2bRhwAcLYe6LPsK5Tjfi21qplsjf3I/Cr2tFa0jrPbyubGLKyF7JmPU9piRkJZG8iTuZcEXmZQfmqUUbrAPu7TQ3io8EvSZ464BJByGtSEliI4HOoSYfNsbHcrhn42IxIecVclE0XA1hjdOJ2vJrpDluQgyVggbRS40G7rcm8UW9UIoHwXWO9gJnYrWXRBepAnXKGTnOJRRmlPeMeboZ1XldGyB7J5eF8tCVPokNnibJ8515KKTEj8eZhHKQevebqZ1GUqm2WLa7jLaaJREDbyjTrBYoq5np+07HD3kWFAZb8Ot3DBioYZr4SCwSarzvWieJk7d9WQ6EV1xVZV5Sf2Dm+btchZTbb/GgmWS5Cm3QQeZO+tjwV84pPFVVDbPKTt+Lruk7a67k1JAEhUHWLSXJWX4ul2JZS5ea7cz8S0Lao3CNn5sJFCPVFuW/dcUFF3PkUXJzS0DRyCXLGnTk2pXxtOoIF4Ug+npJrUuNEnovGDiQ+ms+tDtXlhuOaHOIqE8xFquF3KW9oWNYk7II/1QtxmbC7DApQvYO8gjJVomSqm0u3tuDAFz2JFswSqoBCFEvXvJG9IDR6fXPWSHJr1EoyHRRdG+srlcRlrVyPumsi25wG8dXDdmUBbQbF40TGStweTU1e9kg8zSQxEJTjvgUGVYbN6bRHNXOMV+IAHC4/94t5U2zrYGh8sRSMy7xdIYs1ceXiaNx34vJ83okeVjS35QAbpZkv6/KU0knEhDXtHYlUMWLeFvGuF6nteswPrFSeEqhZGjcY8+XsCu/6or/NXaqPlYGIEnS5EJqt7CtyPG4HkMfleKAmRL/F8QOGsDS6Xbr1YnPLcM+g+3FZyPGhvqjzsoaiVovXlavORanU5oLBYQalzwWhl6ujBNlMlm1r4uJdlzlNX67mZrXFN97abtNGuGDucSOlGbuBpfyajJt8H9HKaXFIbei0NC5H28VP3A439+vtMRwajQWQrUdhNpBDk9xsOd50dsx8ASCevx16b3kIYMNv4iu1uZzVy8ItLgXUik2jaVtogyTLttF2Qkg1LqlSe86Tzm41hpSAj+65Wdb+6qIv2c6LujWHtlet8m0yzE7oGo0XRiFJXgbyPNOF5kvIUvkbu1qU/n7XC3aY+uclCUdI1GzWBTTHinQTbFEadeXugPdze9gpweqcSkoc5G5ZGA2OcflG1YX1iKGqBwOFHEkjI8Wb4O8atZA5vhLKDcMqNx4hdqcyoytNvpCmFBrsXJc57ijr4/KIZN6taYyreMg8HiqBYtcyBHJ3S90uL0IkIvPqakRQShdFv2uKC2Wnzcl1kwg53AYsSvFeaM1T490CePBOYmq7ju6kZ61EN2eD49UFzl/b7DYHiQ7ZdZVlDLmo9lwaQvMrcrusxq1CjnHoCrVMSPkC5hYMujGTw+LAzA8HSkj3cUQfjvK2tbaniyZtrSvdHip+DvPD8RTrDMqu+rNnbud57Tir3ZYTNpqZ8x29jtCmD89a4FKONwYDTGSN1fmlts837rAtQ+SCZcReKY2bB1eySuoniArcy1Fy5zuy6z2j3qu1gPmSl+iVttUV7lKtqfoIUGi3pWmj9zIdWhytzdm23YUu6ZmSOdnivM6ljoyqzSD43e1a9wxGEcpm69yCHETBM7neraHVoYelzVUMMY5DhCVUUPOsFGp/B2JS5jX9QVjzHHnLLwx1JeQWJLXacO6ddINdFfmMciY0CC0uo5S+lVEjuo4YeRhbxBaK1PD69fFaSTpDLlxUW5flXrwydp5Tfr0afUiTlj5iWOf24F7zRebYe7k3QFRyfH4LiQRrppSoI3tuVfVej7qbuTzY2uaKmtvtsTyQhtH17ApvF3QMY/FW2zU+aXphtcVH9JjjXlwh3Gq5liVXsoi9k+M16yJWK67VxQl243rceccRPrgZdyYdijzeoAt0GNIEN3udCeQMU32tFWwcrhSrgjaNcMQYKhfmMNfMt+R2YWPbIc7hxIPI3dK4buZVTnI6IUkIGbV76GjL0nF0hGSd9ZLl1FvLW7iEIzk4dpX6ebesYY6lTfds5ra+BwgwrggOWc2B6xIULxgHSKkz0fDY/drxWR8z47GnL+FJvpTDBak1CWtyv9gTcT4IvHycx5eFmaC6cT4z14AqKVU+ymtpJybUYntqO8iwwtSVAY4Q2ILxLrTJxcVYQHvfiKTEsY4QjaAYeui0hYGqB4LcDlJNp6IrD3Etd0mOYxGuQngJEuYDg3t7dDz2S6eAVf2C6i03HHaHTBzwXMnZJDyPJRZDIeS2sbWL5bWAbF1EWQLnuU6icFXhHZb0Inp1s2wlz/vePAtbMrzN8ZzbbRDCVJtMhFHbTI8U729vLpuf5kc75tuLu92UjrHl6To8La4okXvLGodVe4k4XOPQS04f3bYn2mZ/xIIBwfbCClNvNTbXNpiir7ZcdBrOe+d8g9d7shV9QqacmjX3lGtQkeWpqrAadIYZh2i+V2jVvJAkI/KUE4h7WUW8aLAJBDIuhtqglYEWy+SEK4gCGLQWlWztp4XL3HbH47BnQ0IbidDQ686jKeUknlZ6do2idXcjEtTXCeJEnDdXqnb25S7f6Ye0WKjnM3d0x9Ula1V1iJBR8k5R566NchXmQ3k5MV2yUNM9tlXUXkr4JChLtDgQFYVw5YYlUOIm3PgioduyjjbcSfGPO6PAWChglnkaVyeqYSk02ofdbV6ccIgtmjEah7ALAEoXJZlDipskwpnE254VhYHrB7jJuMVi2FRQGerMdZX7uuYjtaRdr1cbNiDVWC1NvYR3NCpvHAk9Fjt8cyWaKwckTeai1kb4hrAPqZ4PG6G15Utx7hdEBkejXxKtqJnTNVOAhiNVT+iyzdykhpa0k6n5NV0xRocmaKxcJPtaamuBMcwsRE+L2PAtti1738KP7mlcUrLa7I2G7oykKRPuZubp0EkuAsGVYV4keXvaXYyS7LGVCx3qtLpEwI3183BHnq5edhWNzNrbRwW2UHTsXcJaNFtcxre0w3mwcsoyR1+VmOlBPNxkF0VbK+D4zt6p0M3NxWqHF/ZbUbni3bGC8o4MV2oVo9Z4dKgeKNbRibrTQvcOC7vtEbUgiV7TbCOKm7kCpB1kWl4sqL4yQUa7sJesOAKob+ZuYWHykvedtDsa/XyFjGV8S3uGyuZtnvneFes2Zz1bU1S2tWyGCcY8h/a2hsKn8TRdRdJibAsJS53Oc6OjVs2RAFiYP/uuSXZsSyaZFN70aq9e5WN6aTYqtLFTb8ne8POViXSWvxgo6UwXxRjFtw8Nu0czdy5Jtgz5bo2yKSKv5XVwvW63Ki3wvKStIkwtCwtyWoeVd84mSQIorAW0ck9CcwaBr2l3pGifdHRZnvTLJiMvwbWNATrPlkuN05Aeqw6iGAsIgERUQecNFmmkpNBSXOWIYlo7Wd9IItm4rjDsl9BGTEvh4t4iQ1gvs+qq5fvymlfXjqLTzKNtMT/USVyB8J9dhCNgYUlLB146HXOTJ2mm510WaRYmRmxXIVnZZkUlSGYol24eCfuzJopyTcarndWO1gYkoLi+EGP+LO/Vc8Wd2upY57QuMaazHwZXDJ36pG1SqbXOR2UlrTKEa8lNxZ86qRpiI2G0S7sVbGeHLLpSjSt9VQhBZMnrtamGIMTXmzhzt0qOcpGmHLARzUuXEetES1Ca0HsCL3oWHvGmOd6SNUQKVzRx7AHvAkbYZpTjm+sjiYUSuevr4YiKPWxX/nKxFGwGvho7j6mFdncr/OEoLwbSyPnzNUgYGJK1xcbhgFofFJQV0/pc6yXvHMq2rautebHOS0mDgTF7hbhhk8B3zpKf8up2AekcfoG0m7kdLlcsXAHfrA92urmRab+4lq3GZQuPbLRY7+GdwKx66mAn130XHgYSgaQTWnACvFI8KcRDTdKSKsqvm2OyQerD5iik2C4OnM1caTmo1kdx5a2UpTxeimMWH88HJzl7dGkalETewk5CDXJOtAGKdSLDEhJDr1QnbaRNnamOOy90TJtHxuCqJE96dTDOi65Lj1Js2Xu8zdkTV5OVd8p6qg50E4utNGk3VhoUgSNQjpvoq7FckwgfjlFB48zyevTSiKNkSW/95XzIMx2/8vMFVmNBTgqJnawOcy7Al6IMlePVLS+GYc81D2ATljxAqLvukNuaj4w+vAabNb2Vyf1RpmlrO6S5hkl6cqWD01JemxLbtDIIFwuLSLZu7wlGc/Vw+nbQRMKZ59Cw2u3OYsGBhPu8VPXscFb8+c3Y7EZjUFyYji48fb3yx3LBrxZqoLkXkk6jCGPMRIxoym7m+dZwobMVknPbVn1vxB0Eu5hECHSqALGj2187e1OebW7gsNjcK/no0Tx04Obbi3OgQFgTaSXZpw4e7i/apj1S8/DYCaVUM4u0Ly+7IrkN8hrn2NoVUy618uPNqE2rXTVDsmW2nplhI8YFR6mt3SaSG7nLtuvN2Wf3SlCYgdusYugg6NcjLzUCCNjL8xpf6f5WbJYiDdBvvarFKIWFmqt37dq5ljQ/D5x0rRJBWTNmlww1JFqqzq0LdnemxZ0oL1Z7CKu2sb5LsbVlYeQmbTyqOw7Y2Ug320WaNyuuX4wn+HSLhLZ1Bom08+OVxS51QYj49bgiF5ax3Jyo86pD8jN33etkmguRrBB1HDo47vu+uzGJPUs2trCX6HMDa9Wl1iGtpBT3yCTR0uJafn8iVqpFXnAdpsSSyQ61Ym2a0LTbYpcNOgCuTEGzHkCZrN07IltAtz6s10F7wxA0pIgFiICDQqm5oqy9LOpMztBDOfBW/TbF/BW6Eau54QF4hcQeJZyv9PFMQSfWcHrp0gwnZutKiJvtVxje7MwTsSD6MZAWWBtmVybQFrJVjdZqKbdno8T2CPBDBnTVuj2sDtj6hOBcQFYh5bOcqvuGqufcOjwhmNU3lSNBC6CEYpYXdiwPQoJThMyvfa8bZAp4reVZnWMxsM65QyHiDl24scvXJwwVDDcAtqis9r130yX8mEPziFtOPnh7XoD0OF7sm9YL2cLyADzZtt5qDdWCpp3dhRKKsoT7ZGSu8/UA/lBW6kcsLYCiuimPqL2Sx1Ed5ps6Xe+OZhF1BpyvLdivjtdQaI3uJGyXW5BzFOGlkg+J1PKNWfQmj6w029eC/rRZza3EdGgUQq+2bh3xzHTlGncThEOIii1C4wQDFGp7nlx76sa3JWTXdefrfLeKtiR/rIPmMl44QUPYLTnuQ74eMVUkaoQQaa+to3A0irJarQp1EFUx77l4W+zxgoAIH7qU5lA2m928AxD4TNZcAyvFeTXInqdCQ3gSQ5Vc3UwAL4yQ92Woii8m0tAayW6jLd5sWNTKSRzfGvsghmkohRWGXfPY7uqZty7qmTppqnS6QrpKUHHHe3BKxJAvC8aOicpICijyCiDC8njdFmQBc0stGpYLmx5RjjJ1cn7Z6iRSOuix3uY0GjmZtrF2IGU4WS6q0mehKnG7IJwVsanlIA5D/YJDZw4EJUZgeV/TUMvaQIkPIukpOGhkQ7G7rIH36xNsDglVuqtj6sen4hqdXehkyIc9y+PEyXDaZJ9d9t75KmhuuQmYxVEe0u24Ry/oqjDPc9ddizuaaujTKkiMghsw2A7mYbXmvbRKQzcM14XoEeFcl6h2N6LXc0/A65V+qryr78SFtfBu6MrCarfbqgLTRbS1IWRZmUMqvj5d5eXQKfpVRK7FyTCG6+WS8E45Nw8CypNSt12ObC/uRYf2jwcdKc8O7tIrTua1aw6ZKI/gjGuWol54o2/PRQ7JFzXXV5rMDcWc9/WKkjqLdLW4pjZjYsQ8dob1c0KRKlcPbY5I0K3KL9Vhc0AwHUnNCDEXlz2su77cKEfLtnbXYp+UTXXyzmHOCOU+jRHNm5PeNpbjwyEiCofiXH+f+la7p7y8Cirf9DcgLAexv22wnYw6V4xksCMxx7iq3XChZFFDZVdykzKddR3PVygAHsCllF7hLqqX5M02P0XXPpQQBG5O4t4ZzkeG6Ft9G8cB1JF8nurBlkYKV+xaniz2R8I9ZEhqaAV8SYxGWyDUBpfWaoCBoL9T1c2xHHnPrWu3RgylOi4XHtvVbN6d5pBuiFt1TDtMvOo0n+bISmk4dA8LWMHvBzfK3ZO1rja6Wg4yvAlEeK8a65XTqhifKFF7CRfa/LDDGGyFbM7MXCS8hCYWF37A2iTplscAz+o5SK/hfaTzG8Ec5zUPdNJYWFUuJzi0K5RzpiWGzVxahR7sBL9iGLpFSn97oLmGYzp8Qfy/FJ23eqtAEEYfiIKcSpMziAwdOefM019u5cay2Z3Zf87Rh5DswXLJUUR6BOLhJc47XKusOokBkD5DP/vWmLnvMgo8kJUDX9pw2qVe2hOdjvX7SULhu6hLbL4hJJ3LIskU/ci1/f7XDYR//sPotQt9Ywes9JKhhynlPM2Yg676AKMBnthSjh04Aq/NPK+vPxDqjZ/RZigtdc9bxBymhNcfM5gF6qiz3NxB7/EizlJ7oRU6PdHW82fwloZ/ARL9AalExtZFjqlWHDw9lgD21/XiQ4d09PqH9b3oyaVAkeBDy07zwApU/SEFZHCzN662HnbZYPhClV3x0U0cs+3aWQa3H3OWX6dyaLevppl25/xdE7CnEbVlCJcHu/SFGIi+bwuYBnTEMoz7bjGxJ47VCaIitbIWScz9KhvZOj/rXrw7s/3W2Z4BuIxfoAVm2nJyDIunDTUceaNfFqxYabxtp0zfgFhube3GYfckW7EnDC1rHUrG6Hs6o2aiTB74egEfbehn7RRhYwFsL8svmiyN/RAedZR2/WS5Pc+Dt4e/2AVp88OqVtIg8c25CLwhprjLv78uQO2hrhKlmEM0IYmjbcHS+Drh0LRyatQp0JDmELA6v41cAyi1yaTjau+LLpnqFqHP8fvnCMN8Xx4HC5PIqdh3+a7FiGgxtpVg7HtH3su/YERX266RhPqWHmlOMFDRd6Im4t0Btl36VKqIfkXM9Gh/UePjc0B5LZE5p8UN2/KBXl6qLHz32zWHw6Ikwn1e8nl3W2zzS/QbHwxWTogy3MPifoj7IKw3FmvnOQ/pA9SJd4cKSzP9nqJhhMUro5W1fbmlF6t3du7xlabp9bXiVem37uqbzzR6FNLg/orXZl1/kgZBM9nwzwhtfdQv8sz0Pt9ds4bTEim8ztwtIDDZKJY9KxnPLpauDjVETMwYGjuCLPbNbMhWsg+Pa2oJKGareIOclJVsEelsxamwXhYNO2MQaC/LwpkF28J+WaJlzf7je9MumiADNG/luPGPWgafD3iVO3+7qDmvi7Php4RqnUn6/hup+enLbsV2AQmVziqKBHvM0+xIMTL+9l+fPp3GCk4A1tjvlL+VYsXTWfBn6bRyeN3FE8oDtIfXpxz8hT74RcWN8GUNkBMCwEpf+BWtcn/Dmgljjya4I8MhoxYACXnIz1U4Y8gjFh2uocyQT+k6blgJ66/+4SDkQSShealJe4h085mzNJ/UawRJQpZs5DB3ZYy+dh3eSnGhGp60Ure0vqM2rrMcrzPpXRbEyV4gEG9I7E5Sd4GCe+j1aLWvngKSPk46tX2iOGachFZayaSKkXXwSjyC4KlC88lfsl6TPYKpzGlEWQkpmkO4hF6mlBASwkswUDwGd9xMjHmp0mCxS2r6Zln0KtfIA5rYq2u+qYMdwmbJvNSZmDYbnoxSuTgcTYwMhvGItEju5qXfpO+pR7uRYOaORQEdKcaY2PgGItR+Zpno+2Pri4r1Oi4Xge0j5D62WNSo1wYsOrlVtEH9WpFYX4NIUBOq0HLvQzCwGvRrh2nyWsu/jagl3VkQCbYSi51frRkb9us9iithvF72Y819sHyF9kvdOgGAY5osXSSJaTy7OGok5ehc4APLJjhgtVQu678ygoRFOteFzLtv+ExgqOnj6rloJb+TGivP4eSCA8RdsKS5/H6j0xn0P+t3bKdWaBfe6OPJVp/sUR/CMoJ0qtyqFTNxeDAipa9ImdTEintPWdnwtVXMFwI6rAPa3acv5L90xFpdRHDepx6wXI4V/GKx85b5cezXWfDU/WJz7oO+T+JZd//4oFzXXLGWxDK5ZQEufZVZrvzUmihdHW2p+RU8PvYyxOwWsjYMOJ3vjV0ZkSl7U4kQQ6IJNRCQI/dNHzBt9JFiPlmNn7k6rnkyXfDIPNOonoWAudWrXyh3Z6QdezWw2eEUp8Ddq/JjpLfbTQCyu739I7D1NIboLchchbfMn1rcXqQeIJuO6B0zKLiBbBPfwGXcSNEm6Vpun10dAL0yTwoFKdh+16lh3Z+st9BcNXQisR35j/9lWQb5aleKzq4vvqHZYS85QGp+OGLaBnn8crd3hCtyodfTta59hk7HRHJ1aAQ/RTQHVFwD05CZJ9um34K3EQBlMKJmHshCGsNZQabXAPjUUkPCCQEcQeylRKk6svIw9QdmbkAKPlcBDicZRiNX9z8vAxXIz357cL1AJTYGduqYpLn1ry/aJG43nxV+LN3eKAuXMfdXneHJ29yuwZeQ0ZpTyHvImsGa6765KOoywPQhuGtVw5DvWRRCO3JounLyJyqEfSF/lKBBJATawprM6JQyD0DcNoNnFg5bXrF77clU6Kn9FVvC52uXfhpQEzGLhRi5Fn3WtXX8DCpIHRNOiCH7kK9dv+63RWCcjCTxFZj7taFuDdfR5FiRVB3tnqotXzeI66QL/bn5GOnROW6Cy2h8D9JDINDO+4VRV3E8rRYwvCOZJQttf6dXhcTouUxnvVkf1xbX7NdLsbo/aTjefcsc5CfnA9nNv8KjXEF/RDJ5zG7n2X1/TeIb4mSj9Ilc/g2x55kpuJSLn/ZXDFfvLuUyK7qRHOEjS37TzXH4uQ7Mc6yf0odcHA+WPmTDwrRUHTMKMNc7dhC6JaI66bOThR5Aiagz3edKPHWQ7oV21cMd5F6RaKVDr86d8JG+i9eOucyZGMEn4hYHVyR3ssOxFPtmAlH8eY76EYlE//0l1xfpSZZAbGD4jGaz1/0+clQmUKl4iLYm4kSypOFj85SRT9GNOLAWLXakwxHEwuq8u4v+fwJnJwVTidcLLSBUcLL5msZJ7wfexZfldU3ZnfnqvSks2nqEDQN/jAftMNIawIR3jPFwQhhM497J+N4ulYEqw/c3D1HV7KHNN+fvzLMz+u2EcF9KxayeMLJVMTgSK3a2MZjR3Ep/zgQx3r0Cbf/3ZQ6MQA5Tremfdko/SIaZ5zzzNdq/ISxU5/ALWA+qt6rBctZDE2NxDqzUhDN/P3dNRA3QMxgjF/rYlkgbBcQcNmac2GKQWmGbHJ1G6eUPDyemnMG/SLeB+E3piThwldflEI13MnLP7xyZ+i+7Ni31iGLSeZdnUjKjfebiT87X09/EqTBvO1ExI/JN0qnoH4cZank5WFrRpFg7W7lgl6gYeQFGXh2fN3JqgRGZW+iEElbcsMGSMKE2lmtv1Z5uXAPfr6fV3ms3wYy+Ay9pmNXjt2oSD2mc1un8I+hQbWHHNMYnrNZfvmto5UTKBCt5BZXWzM68JdONIhBk2sGqJz6CcBCOtNAh0RmAMLXc/891cEKOXwpxSE8oo0uW5zNFSdaLe3/pr58uy9G4Ipd1YlzQ6qeqCyj5drayHIQeFwz2TPHDjqPeFAq8EtGSvOElNRwuTmwimwUAZRn+YG7stdk23nurA5xek9cZ8myWB1HmvBfkJI979qo22EhYDYXQFOAEXZQGBvDaFBKhCmjjoHjw2Q31kNZ0sM0R+3F2oeEBcWbxJDqN8hZpG6YFgrkcGmywl1dP0vf2LziJf7WwbkqKS48dMM7cJJJgxbHJEGPIhYNqek3LQG4dmp5opAZycwiy/roLbdjjtLK6LI62CU+4QtMlVKwax32SEwCQjqvP0rdK2yDEIJ5Sbisqs+9ZACCHCsk/yAraxS42bVoNfvWwqMroNgfjN0t24I4MREpMc0FYU7aRUehRFLJsI8UFhhN6O0TRuU3ovqp77ADQH56cfPpJ/jGvjalUrGY03h4eIjVuPajdtbcr5u6NuXJ051PlbAUUdaYitwwTWUTCrIwvjdXYTIITmf5n5gFrj+nN9bbCtTv79eRQezmiIU5kYzjnNDstzVjepZDNow5PZ+6HPwBBa2PX2a2lQENfCFKsZjCg1z8gs13wCvh9pUoHw4V7rEp549QCgv/yfPiRvMBA3cwgu7Nj1hx44SxQ9IFDuSdZazV2+JE7UzReU4JB2u2hk8b8LWwnZzCh7vK+Z0ZJD1pw5CUbW9k9Ju4gttA06QGQR++OwPyYnv5HOLwz2kFQFSLqsQk8H7PWPg5BfRO60so+TRNoO2NcQB8kKN6jXkdbjvzy6vVovIPTBoBWcZHp5WYGo8GgYWmKFrbw9fnFy80YiqkwIWrgfm9TL9upiHR+G6I/2R2OvxB4ba4RRDk73Elf9tc++i571WxaBdn3I7KHIeCBwHnOGKGP0chAB0SU5N+dj7fwhyfOrz110dPJMo/Gkpp0uzYhoFP+3zRsY7Z/D0rIxE92JB230CMYopAhOqIImW/z11jOX7tf9McFQ9IH/BztJmE8X68EIk56QdSm/MO5Wjp6pOwDORMdt7fsW07vLaGjYff3lnJq7I5e4neqXv6fE790/Z6zPcsjA+dRivPg7JBnq32nGO62XkkZPTHXIXvIgo84DlKXCEKqDcGFgH7wRmxpewxZ0SpV66j+5NIbBzIiRrTBiPZjvw85PcIJ6Bl+0qaI4NDoeof9Ga/r4nxiCmR1z7cjkdIDPnPxW3Iq1R4wu9NS1AZZd/gGAl5+Sz136aEylLZZGS95d6Zks5tdWqAZ4vwUiP9cYPiq5MajtjbZnPM+87zib3/zt8Pgv7F0CZuVteL/nfEvlCvt8Ut/31rGrH8rkw8VUWadWJUgyeVvFGX2vtggHPW7evPOa0uxUoqwk9gswnyg6OnCSUOuBpkJXEsu1x8Ynkyr90AmARA0q+Kz/v4AkscLf92ic3uG/kLXPmoFozX0TTUB4ZKjJY6zFtWoOvgUiahoBYUeE7iwcog7xyrCrePdDFAUf+D+7NjrFdKxLdMMZ5WAU/5swto1IsGYZSdMtvd94SwoiPocKRvL3tZO3ZnliSppoIkolPPJO53faR9Qp0vkeLy7X4ISMXbrnKQpeDNsDWHzssyrjvn+QcfTos72BtF5Yq9bkyM6zl2KB4pBpowB1DA2HKTA+ehWHEPx1ZSzES/PxiyNGa9hhjQ01QzwUxtqLjqE77e+aXL9UaMa7tzGfP0wiykaDY1ef9O4HO/8FFai0rRwX/dFdueLWOauGfX29vSNriJ0/3NWRQeB6pzYrhBkr3MOMpmhTTvZZSgUsACaHmolSyNnLjKV32DE2Jj2KhTV5iK0Tfc5cOKE2YWpHj87kajysxAemDkwpzFdMjHGmsMyAYB0xXXALOOy2HBWOWNmjvzrEilOmUHQjlq7Y4ySn8IxBztF3omSTmG6BrEoYusSxUWfEgAv3dWB75/AW2txsCXnLMX2mqQKVbhNmqWNt3XauGJiXRnlE/LYbLlF46QlYSCdJvPqTDaXv/0d3xBUXuoZNlCK0JEfLOPpXeb1h9n3n5xdsQapPjDI0o17qwDX5gviyuUhfa4HC7we0GJht1o2JWPHrb7H2O/eaZdE25t1UJGkypaVPoMB5Jvzjh/t/ZaLPKOrOF2fUM+0StCKrfwJpnkMUoJG64luq9VaMX4NvkbUUJfHUkl6Nt1csXCdrEgWZWL130SlHj4QFmkX2YnjxAKaSMth9+w33t+oKrVjMj+mRs+bVCtSPe02/NSmI+PqT1fqC9hyO3ERNTx24wCxyDiBi1AWkLAhIG7H2BSP4KsZ+KzLVzgblyyT3iCe0ZZDhMugiGzWlu+038W5KijZKBrg9NXC/QkB0ANp2o8mjcAez0u2z+5/4EkM25/cv8ypHMlxYab1mkGmZuaOc7mecnmLhTmKNa0eFCrIsnDjVPl1RfQr1fY60B+tu/4c0Hawe5Hp09iCb+VF+d1TeWUBBAta/vrcOOj7j9rv69csDjwUA24l9RopHL89qDOpgS07gqNRVn4GCY0S1+JGns8sJ/JH5AIvlQeBIuXQqUBll67jNP1Pa2OV/JFYS/rRdY7OtKrbnudtqevYYjcjnfxRZM8hZUsVNhZxjKvt+Qnpm/duVpCGizTL23UOge7A4g3lB9ee91/NuhGQK44ym4Wa5f3DBdq+89LpYtil3ZWFR5tgwOyE/oHJAIDGGNAZCfvcDfzmOMC15zTt51t1erTFMWc/sjbJPTnVoifazZFalb0SQ6SWI06QWg8m2yPxQhwTciyHiluMQUPxvmYPqEYqyn5K0/SLwASz6EXDhHTTZLqNl82PQTjeJ/XO7f7whjrSg7R7V4VLvWh1NEgS3V89FTIOWPx8AEBDsfQalQPSuR2m7u86lnBGLJvxWbRb8oetGWdn+EKxKyU3miy0NfraPJzb60J78dmZU8vsryIUVXnkAfNGyrjwYy+MZIsjktOXJ4HihU+4RAV901s4o4VjnceD6xD5mJf3eVWoUd7Fa7A8vus7W3dnm/7biVov3T6VDpLvAKkzB4tUad+cxQa+Gjpbwuz3SS21R8Ygoi44/u2FsBuqLGxogFUZQiZDWI5ms3zwnyntKdls6I/ZjNTDz+qiXYEnQmR8Fcj6I3tSdh6wndV5zIQCkddhDIM3s3aIH5nL1oi3sJVzNG5Q9D6+OSFcV3VkN5krWLQcwu5BN8J9+foX+ntobNxnSS5rom7K1WNMyB2oYPb7weDEde/QKPQ2nvcnVzNAIe/yM2SlwDpbQCpNxiise0+4tHBv98I3e6tUmn/4hmFqMexKVM/aX9GdDSS/DPwHkInFRwX2piXHfvtAqXDfHVVgBp1Surj3NmitoACQZaqQA2AwpaK8iD9X7q09ooks9iuIpYZrzfV2lqa1HXC23NuSOQkEI4uWIelZ+DjilARlPBAvIdoJy6uQwyojJTfFTFSIuCd5gMgm6bVEsd3wlcXJMGEXoT2ueKdx4m3vHMc2X31ROz7HJlEzh36dizd2Vyb2rMRJpWKUQkkH7kZNYdET7djy8B7OZv7onIUJ5/hb0EyZFTS3w+IgpaVwh0/6ZtoiLZzNgh/wCJ3N7+KCqXyxnbziJj7/TSjHgAFMPqjip5S5Wjmmyxznh4SedYG4Obp/BQvCHcKS2B1cZDGpP6LYQCu/bFdwGkYxrwnyRPrxbEJ5HcxiE6kPMRAJT7SkXBuNBCoHXx9tYpMo6+7806vgR5RxPMqmRLuG5vavUF26FN1ccsaWCpbQsagrdTnlqo/aWaLZpwVokSCmt/Te7DjO4gs87hWAT5ugQYG3DThrAQfnzsjbUoUbAGiapcWqjrpx6vTU5xKOk+NrlfGm3wsOcBZn70PkNbk2hS4xYb8t4IkLnJKOFpe4Lf3/dhC3OO/Ob4I1zhnifItRn8IjWiZbMEPKv2tUr4ZZz4Ud0S7RPEXQ8xb4ntKjqAU5J/ce1hQnf6eXcik0hpIUQNEmUNt0cBYNKOhXhe3gZvGx2zbyzPboVQzjBjWiZPK1h82k9Mg5G4X7qJC5R0yyNxwQxf1HLVcqC1yk2Q8SnYeI5Ms6AIbmeyFZBDlg/BIB2gfQEcEi1l6O7pNypSl3/BFHLgI+OkHboRm/Qz883/IPCDS2+E3n1dRwapr2rAP4pT98BnghGEby3kpzzrLw9qY34NLxaV8mnNwtHTp4eBkQekG2eXybq6BRYNoOYoyufaofHL5KkPZGt2gIoCaGi5RoGcKKYt3tC3QRbJ/0dvva+TLZyZ8PV57dUU+wb6cu9HOJWTn9XTHmPY7QNS7jXcyDcR3yDjiXuoQz59hQAxsnxFe6eXG9xkqdCXmRTHhyrctWKEZpsNgPJNjLdIsEYl/mtQdJ5WOUPed2sqFTZZ8X/8ZHRhBa8rz75exwTqFGvPemfqPhpALoUc2DZDv4J3j6HJCBEcHA8Lmf4SNjKKkDly7vDPT3VZlSNUebHHp0bA3UZQAGNzTQhRMj4pLsxnT14PQZVADRdixXLW3CxMAgZ9aP8cBHI3jG0NjDtD4dEu7Ukqj6RPVrL4V2EkOG6y4aQcYDMEHGzOYA6SvxKSr+a67vbrXmaUZsS0sJHQJooK+fym+WBydvyFPw8UA7EbBiCAcGF+Zri/pBBY4DGCABPETdfK37td4Aoj2ObxBIWUHjKlKrutvkive55maagfXH8RCBknoPsgDSTO74FmumApgGGGbOa2Xp4GsudnrA2KFtQ740MKqrQeqCu2oH+YUbo4fEu4DDKMZNGK4cqtLB0xrqIVAEeAvKsDq7Ecv1kaNtyeJGz/E3Hnkvdu4BaToO4Thv0tx9g4/cW/TFavx/wyt/rO6B3Ksw91sOCn88Ah/uNCDMNRF2Gki6x+oVAEClAFxc+3I9PAI1ahEe+jZJc+2JFddob0MRBj8d0jzAUXi3pH5BX7AkNwJfWzIfXDhGrfDbKqHewFqzYJF4jKykSOMwJKRwFefZxhk38FHsqu3Om/PLX9P1xZTSRGxcPYGey/itqODNW33ct4W+VxTcUPwc6MaHQcUgkuB69s/vvxrG/a9JRmAGrPv3wiE5hvg6yaBl4CGcL3JwVz7Lut2uPuWbXz6MTHuvYe2ASDPwLDtV45fLtXeoLMhcxKUxf7wX32JJP+lAjj1l2jVvgOMdO4j7erQLl3eAAK8PfAuqzBoZygQYIzLMaGn6PULh4ANHxIiHSx+SHWb60Gc0j6D7HkOHJgjBemBnL5brrUpT9Kqn9N8FuabhdmdJVov/jfI2DnPwm5F5Yu1DaBNxjx+i7JNigqHOjyA/tpYW9bQcXSoNdFDekhZ+0wYYR0BEEKSYBTUfftmLY/wNtt3tmpcA3BwDZuw2A9hvEGrf3PDBNNvQSm6nCxWf8dG8H6+j95ui7bG0Hs9PRpX+FP2QnLXPl23c0cR518+EiGT0dESF87WjHcF91/jKClxJsZDvk440sMZ5myfkUD9BQNK1OdmQsBeieBCaA6oCSFFLrPNocnkWV9xZXZF6eh9upQs6FUCAJhtNX8Lys9LI1vyBMxRp8IDoS1G/1BdY3qQUYPkZYRAWK2DnCVhsgqXNNDcXzrgAPj7/VqEJ5OErD5yotSdQlHbTwX4X5F+BOv1lfcUh8Rq2H0ur30yd1mxXPr4HguGXxpEmBWSocCmpy+fnWbEHa/Hj3miGVl/YD8fqwSIGFPtpPKuVTPPfZrEp3MAEvfuiTrjLmiPFp2j8sNBQjLSErzOgDzYVQgzYma7VMwi4ZdNjHNQIamM7ctBH3IeFA481tmpxkKNZKPqDTuIERNFqReVM8rAgeidYcOIXJZhn7LR2KbFgigQJsEvNYTXwmReEjAhJEbxbOzyokZ9HWu6gjPNHSovwbN59B9FGF9/9vis4ehczZ8356tJaEzvxO/aPF9AyBQcwfG3gYKhbCo3IoGT0aXrGMKPlPSoiHj5ERyF36G/qWzTaHbL9sR8FfBv6MBdAu1CHMjTkR/M5H+FIgnU/o76tPhsTuw/084H8oWiKL1TTMTw8fQm8JxvtVD3SYfYVamvgaelrzSf3+bQPuuRbYTgH0+6dqVysYoFtdPcUe+2hofmb0eItfjstjaU4fPGHk1D4IEa2PwTxRZ4VqPjBfMujRxNet7CXXf3VD5sqFMcdbg3+Xg5jx7ydvt1/CnuMJCUaULdcvzWcyG+sfFfCb610jsSYFGTzOqlHLrecTve09ow9IJHg6MHqXqJxhnnh4VGSOE+Mx8+R6N13+mOkyP0UqOceIDAslvcvgWHpPOJwacsEGgV7TcA0orcAJw1uwW+0G/yl11vriKVaX4/EdVzcL81mV/ypyY4eAFxjdigCJ9FhhlR6cNbNWb/xA2gzmaEAESL+DwmN0XgbmiB/B+CVrjRQxWxmvaWRlmobzoh50oivlxMOyYrke1yAfuePKW5DxqkoFnk17A5Lpib544KMZnsStAhBP2tUBqvBL6J8Zaisn5AQ0MLK8+fetC2xYNbC88MSCNOf0P2waEcmFo8fz3hVHRYe3vM7aVRXfGlcmiPl3L1hnF8F0G3dlaOLYToXuiZvoJEO/whrB6IXAy2w7NohO4Zxq2gcKFEMJhA1STkAL8aePMarNDQ1RNDweHm8l4tVJ98zi7mAOjUCJHpodxakWdbdKgcmozve8RuM675uIrQ3iAGJPYNtA4aFaQg9mAtFDceMp55tGQuNy6ecscRE2sMDAsxXe4LAoCgfnnGP1tMdA7VoCf43Shbh0B2esvBDuhTJnC6b9eRUrnRDiAYBiC2kU80B/V6nKYgcAJkaH3IRqGX58qnJRgwann6szzQNYfhjEOOb97C1HmfQ5h9AHtzQv4l7lOiBfON/+Wq8aHNPBUn4sQiCl08DXhD4/BAWULUvX3wNDKRMBRwIKb//3JNFPu7DKXiFZhPJH6a29nm88brl54ltoNDwnXAHMSINb9kPIMyja+pqiEqF8+Mn25y0NLXNbQEXUkFKke+2gPxYewORgLre1BeVDec/Co4vX3nr9LzN1Xu6srWfjxhpFVvPxHXTxHLcDlbv4Hd+Ap4sNAn88n2kxW71g+5IySOd5nchB9DawYJzV/BX6ut2IQIt4cSM2scRiLlkgHMj1iXpfEdCXNHMIwZioGraKCUn8f+/ybkXGgqmLvIe+7SrwPpgnx8lxXMZ396nfbbS5oxQiRo+zhkNKI7RrVZfzes3iWMkELQKe1ilPZE/CbyuFoCut/zT7vsHj9F5wlmhpVLyKP6nfN6Y9+Nat+XgDBut3bve+TO2XZ/xqL54hruDKdqq3GBiIUWJacpp7eGsnngy04EBz543Fa00oUZo6hg4KF+rud8Q+hUlggVJwGGlkXr/P4TkkGChYBtD2YJDfPq55oaU86Ip0r2E288J2/OuaveEvvCuI5J+hkAV0rFLXTPwgRZ/PEadr4C9NUltPfiA+/1ns1n3jR2ahKRznWvqIowdPbONusuKJSX3HW/Ye/17tkzatwsY3NttdxDbPY0KIKjcVf2BPrE7mzfftYPGsM0ILA3VvYBhvGipRjPYBKw/CtWo1SET7D4P9ATkFT1Qa5Zrw/WBcolGyV5fMLfcAv607pcA5Nmcx+i5J+WJFW1TX2lD9iXYfdDpj3YoPzN6kUTYspmgfM8fyrrn4aPU8dXGw+K+aHcWwEOKMGjjHE+IWZQ+WA/bDkTo2xgJlfx88M1VulQUFy/anztS35RxeKpMcs+7u7b/xoa/f1mQZ5O75o0aFELVfPOHtp5tVqaGP3AIeyX2O5NQodDmsHjd8p0fIG7omrEM13yg6Trb7CW+swwxN7QHrxx4gxIHpAt/CU6dhhHgD3wQaTokX8qfOC6OuGnVkVO4MhLGB9wIeZrmhI9Zpw9pR//E85Atk6W56Y9MU4wSuoSc2iY0QLGHmwcxjx5f4KhoxfI1K1pNyHIwaCVDd8p4Z/CZmwtYqZCnNaLTPp5UWliu0RIHO0ML/LtbiH4nw2F5g3XOBYUaHD8BBgQ5aWyE8VMJOyBw5nLWjdJfwGLFQZtujruCPhuIvnEibesbn9f9oXxwqyUZODfVOffZzdbsCwgkAtHjF/0u4KafS2CahP9vOPy4wEei9uv7pzclm/asz5+2rB9SLbXG0936vW7njY7VJcBI/KHO4kg+yaUWK3WhOKXwYwTVeVbQs7S3JbuOXSBWjcgGMspxMyRBQ4KmGcYI/2QtbVntV3J+iQM9XivbyqagI3nnammmFHpLYu+6Bi0I4XbBB70DodfpxdYnq4FPAwWgyYpVv7GWP6Q5ti5ClqmjIK+ZZ4JAt5lfic0PztVLeyB5tzF2A/HggIF5dGfOtQ3Ru3DBTYEuXdVSbGl4kjVxIxJ2RcBNoSN5qLWa1na21dBCZQOPP6bdyPSBH99vnq+fqVFGre47L0io4k1FIb091hm/+Ok+KZoaR8f7Jehol8JtDMc4x6qpew3gF851Ex55wKi8pEr8eiGRRwZq+Y7NaUeYaqDAZOUwWRmmClAE5Et55hvsE7SyCeDSBkMJ8gN+2g+NCpiJZXNpfCLW4yzpayyFNJ6E+s3uq+SI1YpFxL6Zo8TvPRDyDvwDHpBp9fBmDkYtd6Ep7DGEnEG3h748z+YBPwB4J4/coqizz5CHfKOT11hd7TXCIJM0vjutQF3YAjj8yLXZz3zvN5KqTwatw44l8mDi465EZqGlnoeKqAgAzs9nnkZQ+lsqOPHfcy/Pt+8XKgzocVtFNZzTpPHusyiBzeUGz2Z7k0iMJRsoKkXN1tbzKPn25u2tJnNn8uTPMVi34GM2P04RkuAAbwPHy9ipvJGtvnB5UvdtPCmSJz7bG2uSteevQyP8bWstE7U5G3zZSChArsf7vkjNpCdMtM/nN6XppPUnWs0LRctVGGltW02zZYAHjF7bwpbP1reQhu9Tl6OVlwq8eEVlOMFtpafth2w7IEmipceNYKeDbe41f10HnMQy97jcOF32Rh2/BRO2Nmf3U9560AAIcSiSu5MoXM6bSoKLhTXXp2s2EeoIcb70aVi+UNqZSVO2PdPiquEpnUoZNOZUkA7HtwY6+GJ60ICZpkUPdtL/j9R+eqX1kQMMhMhrWr8Q+7w0HJSKk6mVzCASR7uh80E5cVcSq1mzHbCR4vXOiGd4L0QRkDtRimOrIrjcIc3+JBZIEEswXwhF3gIpTLIt4/JUkL57R5s0NrcHi8yBsXIU3PGLYWqAo3dxFm8R8CLcz1s3FSIIqMlxXSLzOnGl5hygHAB6oHEihR2zLrBVe3s7ds+liMAJRbv4wMz51jZdKblMJUpDwM4QfXwutRzjkgTvFk0dWjM6a5rhLpAM+Ousdi6YRjqm8x7zzXEIwrfBpwAInbaWX+qD4waGRLnw1By7iL4Yr0MWacsOePDVOdyLBoty0Sx1KnHi9AmtGGU+7SwAOE/J/AHu5MjVSdfq3QrzEU5kSEeKdVDUAgVGA6D5bg2ST3CHM2PwM23NFOWT044636MH3aHHKHqW7PhaTUoR/PxmPA8FqyXYz5rBmkMeyod/8UObyBkcPS3aRE6PKUwuMRJExKeaRm7oJo0sR3o4I71o/vnZibqjMT7+L+QPGbwfpKPNZAAJjZYGoivpumfF52IGEeTA9mYldo5lWe5dUgFt7zx+23bROaCMiDnZfHh3IC3eaZI+DgzhzzlQ/x21sDVAxMdh7/CpWkS/35gFZ8f8RcEXxaDUuJTGXF8sMpc0UJ8tBwlnbF5LckDfNDGpTxH01Ar7eCCIFrV/lxO8iTj6wVPYe1b+TfXvIANS9M7b0lrvpY02UdfS97L5Jt790o9DysOP0j/to5Q654F71Op8MIEHULTdMR84fDf36ingNHvaEva+T1Dck4AgtU4e2ZU3O6lYy4q1zQXo+LILAwMdDZbQhwYPCF7fX4CYK+Y17loAA8KQUXoWGq9m55z82t4HbMHyK8rOQ2T4/KeIB4LNuhhzFCZav9UpGgN4zcYX6asPRH0Dge6BosBPIbbrxx0SzVkGklDv9EEvIGNkwiw6aBncpy3X6+yjHF6NfDH8R/v92CqnrXOVt8WveHwkZpZ9SRoNK31WZYXFmyb4deM0SaustJqyoyjNbzLbNGZ/uDPOUgA3/doncP/cM81EHJSydn2Ihep+Gpsuw3TvodmpFLeqaZ6vh5Equu3GtMCTQmTxc0WKjJjBE+oxiLveK+EKbi9Aj4q6FDtp+jcX/rQ6/bFSHCOWw3XI600AK82reUkL7kOQKeC1ztxlLWF2z4F9BpB3q54lZcGAMX/wV8A+U4TQmocqcB5iTTfYnqArLEg8OBtCrtU/mO8LMaYirM/RiBJsUIMIjMt318KBeQOvxdgGtS1NgdI+whbh2DZQlxf28+JLizD3xnUV6rPdFTqICKx9Rhhnxv8m3wYXdjwlqPL/Md/41NJ/sCB4ZfS3HSBoRcAWne0VZRBXFeZVSNjCjkaH7w08WfVbpgR73vE0qfSo2HJOmJNdrr0dHz/8j4msv52gbRw+147CCca/toU0GYNTOg9Y5+cQx3JBNu1UInaCb883w/nUzCPA1pJXg1cF8vSmoCKcS9+InOSK/WZQC6nCUyojI0mAIEwZUAru6dO+bGLawTadSoD7CUTMSn/NnyRaMpRJSFYDysLA4J+HZt8hRIkvqccaQuEIgeEcMJ2D2zeHIQgRGBxLOdLQ60vxxF5ai68yw9XL+zvKRqHUn2wdILPixTI4fRqE1mG8O4AN1LEIVj6zGGWJTUqJT2R+P2nxSXPO9eG8uj1wW+G/bCkqMjb/vKSffqmfnnB4SThK8R3XtLtsBugI4iGMnEitNbRQxmC4iUloYayU+neemwl0C7ChH2VyM+B2vemhdVcD1DPh0dmX47w6AmDO+VeZP74QbNCXBuqFgj3Yje3YYS6oUD1qjZJrw3nhTGCXhMeeaegoClmWFuuyGeX2Uy3upTstB4xjbC7clzw61fGycEE5wjxbVCAO14DMxrfPbFDoZ9zAr/obwS77AzHqD6wpBuQoFpAonjKoo1IhqR+gkM7rPKSPJD6S/W8Xg8MvXC6psS9jvDrRTlaAskHrs6tvjiqgo+p5SwL9pXs2t0J9qWNGY4JFnPr/r32YRqHaJBNraYv//1DqxQWv2WTmBqjq9o/aQ5Abbs0bi1nGSN+sGyuru1D/lRxptTRzHqzvLTIiWB/ISzKY8Ju6/mCR+RO+JcicBsBSSEtLIqf8EjFxjPbJnzHmRm6rP4q/qkR96D9k1TyXkKX/H7Mwgh/F0LtNWWSRnw4/AiHAALYKV+4aUiRCV7xuDrdF8mH9GO0tNBNNCMXU5jWS2j8sL88Tf3HU7n8uT1U/tvkVUk9QXDIqeP93ghRdB9OdcFCS88OaxKOt/l2y1HF3fvMQxCRx6C+VGJ2RMv/EctOXioprxdPWPznsldgnUq7LIJXZGah3JV7ovfgeEy1BFFfXKctTQl4hKxaUFk5HOhqigtl/GnkwO/JA7gydpsQoVylf69/U18t25H9enj/mWlk2fIf4a0PjeBMxpxhrLvK+xvF/cHTN+jB+hyCzYYPjGATwXuKPle5vyErQ8Ssm+8ylkQiEDz3/Mk5CQQFkFddIZH9xSbpawBr8WVV9SiJyT63WodFiyyiidlW5KYagfSd0wj43EcA71iHzm9f17CM2CfZ2mASthFStSLXEX6zhJdTaPmRCO89aAtD6q8W6xS9yKulPTxVsjhaDhJDmsOo0Kqn7GcyQEMTvxILCKhNVujBmXgWw2lEBaCy1xSYCUHWaj8du1qXEljgGLAdB3k3L9CcTfw6i7dpE/hCw/0HbRPnLz5PTryPKd17zd5BGoa3Qds+D21MzAw+H3I9nagyQrRslqT+208jx/dD2AoFlw1PMZ0aWNOuzuMN/mTP18vS8y9JuXN69UbIrDNDEX/JL/BneqJbZ3XVdgq4/VZIsqdv9v5cqhBWs9j0pil5dUNo/X8hMJhCgJHn1BtakCnukgbSCeTeRALBGBbkPpyYtiGyZ8t3T9Q7mcVA3hBoLzxT/orDe/KWzGlGl9YfkpGgPriZsWHmokdEDSeJakOXuowH3ikB7cnAPi0JAW5wPVMHOWyu2QLBt4aHgGQV9HMbHcG6KPvvYTvTEaU3n6cXTmwap5oMQ2FYV0fIF1oePfFKH9mCGeCZ+i69ROhnMG1DyEHmuSr4b0pR2ktZdtwnHjXR74dTKDxukK/Hp3dmvOY8ZgNs3K7UdylKaxmk9jS1GRNIAOvtSo5en+1RrANMt6xWWJBZ2CEuhWdKrXO6B/nhrs8Bh3jGFvoGJpG03mxIkLTXmCrYd3Sj265yLCjBvwYJ8CJwJ8dX3rrPLbJTlHIajU4a/lhhWrepLbkSyYaWo/sdsp9iz8algP5c6VDU5b76OyqQV9rk3TKXpiAlxZK/SZvbcmfDoXODBiRLhL0bC5GTauaU9K1dmT83jCMdlYSFWJuVOpv5zMkbp4FQllJqvl9zTvLSx3alTuPDxfl+yqf254axfO5wLAioJ4KBBIXQwUiZWUKh2BYC5EW+9/bwaWu8UpKzuCWP9WLl85Xk4O6xpbKeYZv/uklqqNFLiCSBJRC8xhfWLlb59zDWWntRz7BCiMhLhsyw3ownLUxO2jD1gJ45ykiRSuH99DEVAkBQsUnbkT0j5ZVrF6WA1dk3IPxs/QdbMVNlI+dv5K/xOhTaAT0U4mI8AavjmirjfpBoBLCNIp14JQdTOH2t7QPJXyneZBtURTwSk8wb3sd4QZ/rj0KgVV6L2RDpsfyNPiipsQkVN2/+6hvj7rSi9CrU9UAUqzow+LLwQWHC69Wu6v4t4rytQxH9B1FdcZhNSHjH+AiV36G6bOOatEP0+Lorg9a+HsxMcZFmFOol/r4g/mh+fiIqfLD1HrLwOE/WfhTO/suZYXY6tVBpxV6y2SrGYRP0NjsR0f4M8TR2NXNtBMFP8l8wl9Px/WAFd9XQDeAfwp/7QEjI9N2Oh5q/7fyN7t6apJ04XlBZsbM5Tyol0mzqNSygY0TrMT1ReTUkos2JC3WbIn7chl1obSScGFcgn/D4Eez6nkDDGNqyOtaJEzhdww/3K3hkidenJavbKEvVh+20LOvcrmDY89ZJRyNMCWcOSvQcrHjws58iG/2Q/vtT1b48ZNwxNOWDP55yI87A8GlM6OeDxB3iKnfOdJjC+jUeRPypy3wSrX1ZuIUCY5E/aNxR2ZoGV/VkTYQrHpL543vnjkSDe1fTHkdRYTj8AdoRcUIIPF8ey/vvlE+XqRjmB/iHE/aOJRe16fzQIquiJqApB3zp21C/11Sb/NS6Ced3wNXzEhIrzR7so5/F2VgUbIjIs/1lzXt8ueWDLJCeNlyumMkV/P7tut2QX5aTLwUdtNqHsxsz6bK+tJi2DEypbQ7eTRtBKWxcJ2jdlzPO6nfbNK1SYTFvU/96Y+SMkK4d6rZRSbV9W/W90jnZvOHyYZdqVX1gYRyfmQjljNiIPveKPsxNXQvtfM08NjRe8AtSQJdATXW1wdQrFijukzLxkea7Jxf19/Ciw6ia4lSleEKYdov9iJrrfeOF+LM/N8LFx6WHEjWeV6ftUq4mUJhFNny0hxAb3GPP+QTKH0EI2mbAlJei+/qokJ6QvjXjUlTs5cpTffSnvxAxBpHJPczC4xghG/6sVP/qjkz9r3GSbhQpgeFeud5RVWaoZTHy9IWB/ZhHNqpqo8dWUDftN4y9IuPE4qmTMdnn47/935ET9Uo6VfFdfS6E1K/O5Iycw/sPLVz0CeFQAWc3FA8kdY6O1gn7c1PsDHCd/FXy77b4vL2+IEeYPFQOSYQOsqT+G+xuZsc+66+FeMY4aOAypFyfVVEX2/nqbJKzWz60+BOv/vwlTZ0uopLz5QVL1jbvRxpgC3bHm13ftwTrTetWv4480BK5BwH+0vWTrP4rOYstBIIiiH8QCtyXu7uwSNLjb1w+znpwIXfXq3kG6E48+Fp34J0vO2ptuELFbaW+HNqljZdcyrlomZDLKAuzemug+c9oo2+zI9+vEax1kyW/YraDgDxgpjIZa0YKUMTLYmyMLSql+faZwfAn6kQeo5tfQ6+cYwEn7HgdSAyjX6itr230Sk6JxKJH9H/Reys36tu7MW/EltTtAiKbD3tpW/oPDk4HAVTgrywwPGSShlsBHcegsXym673AMwMEQPicD47OH76oAJ1PcJwntSQvr56cIYVctQlS4rVdHVdP1/RDq2BqZFTSE7VOYv+Y+jhQvWPMj2d14kxK27lrKaiRT2aj6NKeuEZN6/xwtAs9sK5xD3lWXiQQ//x607jY1gcKkWyxzqb1r6h9TDkAEJViKq29/BAybYeX5G74R0Jbp5o7CAM+EJF9ly3mhH/gRknKt4hQDZ+Crgp+Y6pPRXrNPSnuBe9au/IHbi4jk+Oescq0wPaEglBLs71Fjf48IZFdxqtCdWXYRGwiYGmq/VWWhE6QwY/S0Vm2ZWY3MXZi7iGzMDAgYrIMeo8yvbp0kvR5sQ7tzzsdj9nT1exQ8dj9PXwRg2tGG2ylAOqVGx4z16o+BbzLhDc+ea7o/3e0PSC77wit1yFaHOYDsBiyZ1uKXrX0bbVPJnlJjaIqwYx72S6wtmm3AfsAJ025Nkv0dsztKm6mX+h3lFd82l9QfIg81lzXWZ1dTPq5PMsDaQqYQ6jOHEtWz9PRlbZ/PhxF/FexX8BaXziRrz3KNJ0Ks2SvA/f43E+orvTpwGPfm1EYdaXRaZO8/qe3GzcicF6F/xcfyi0PJBPABBGS70eMaMocsGYU2pTWWMogCPPcAbFUMaXpIUf8lElVwaRNGTA8dZxFQMiURfc801k4xWlhtzor/fmAjM/IYZyKA7U27Zt+4tE21+b9XFeG9HIxzB8EJqpH4wEpGk8+9OR5uwTdPm2X710KN46SwKrGyFSwXhVrfpihtahns+61B3ImG4XG5rnhdrnSIcXJwr4DGLaa9fgNHMFavzNYeXy5e1ZUdu+PrQttL2NzW/xMQocgsyZOoYe4jZ/1VG9wo5vU4GdSjxFA8uLx/S5C8d3BiPNYNSF4g5ckTrFz8fMut1e5dc/jPwXnyDcSTGq1KmdITpNV143nROl5DdekciGnFm40KacYwRPefn1A2DNvrtOc66ippA1+bsmElCtg2P3oF2wMq1E1rtMkntYJjZe+NLFlmoBpOm9SBB6114s71fhX8HdOT2JNok1P1a/l9MuZxKtYfzFKs4dTiiueDQ0A8kAk3MbjjuVDxj8Xw74KdAxzXhmdE1dnb62bEefRhPFy+DmgfH3L0ehO/59pYwFjrGiVXY3kTwfg+R4D274/npV6zJMVDdMj5+QiL9fiRWiqI8iglx1VNcOcfI/c9Jyuyd9i88s04Ui0wVbadwlUFUc+kgTmkv6x24rrTSqt46CfLJb9X9Lb/YIGNoTDZ8BlNBrcuq4yOotTyU5K6wmy78TgLrQzs/eyKmBA0p4pvAvCpHz7Q5wGHEx3VppylynFecAgdwhp4iPJ5Lm4DAfk9GOmONS9B6pGs7uZ/fL+NC+ZbNRhtknXzhIwbMjOAOBIlEW1dwEdTpLth760cMhkl8PtXibraGzhIctPv3o9PDnOJTG1ScvMdx4skFOLVcPckzU8epYUSezWM5IzCWbCD+913rgN4KeLW/dc8njCsYlCYK6FbuREbgidC3xs+DYCM0DV7TYu7iIkb4Ejl4pKf2heInME+xRT/uQf3tE9ZUmz8gL1c0enAUm8Dk3BV53qSc0zncIjIy58Lsng1oo+EtiGzEeI0yK1JMuN8Uki1N44Wz7P+yRLK+fyos4EmVqoSVXava/rgxsxuI5l0azuqDHB/l10OUuYqmEEPyK/wagMcfwwnyORyETwh9M6RRA4PfjtxWmQR9EYd+5xs9f5KJv3GnphImj1pUEWebQfpAecC4p6tPgyP0fTtilEfQDYri/couCVPrCq15zSADi+CZVXar5M5fah32ZmTvxfZpLFAWDDtzgDii5LckKsErIUD+alu/jdjryskuUvySt1H5DziIBtX+nhU+FgW4YVS27zjequcD0+BaaQT0sMwX2imSmgJ/YHUElv0AAaB+5waMpMcGXACGpIRK/oHdmOw43bCcYRDXp4Z+nvrASvVgadhbLAPf8DF6rUyYb8cZb02itpk/mAoXWBc+b5xtv1SmJsLuRvWTwx1soVyb54ANhoxIhSgVG//RjDjIvoDfHiyp3H7NpOJUkQze3CaOheevUvRj0ne8jklm5MF3T1WhVOWv+0v1gBH4+sB2N2P6w5NZqMmGZwvvgiABnStAXIbk/eqa+3HjgI6IdfpdpU6Dx4M28noI3EAkdICQJwJSIYMV/ziCY/XX1maRIw1MGUdQ8BaBmgF0kEDzYH8+rkFJsoqUf07rd84VasUpBnhMKPh0kUSrJd041zqAxTtgZrZWJvETGlK7azY5CpcGD4Rz2OFNkxa/crnjMOgHqEltYFusUYutdNQSeIK8MMJwk+z8IWpdHjmkoUnxWSZo+BgtcWPE1vvgICveuOGgQSJVGR3Q2zFJNinQgqc92eccEV97sSL53lrXTh7RSJHU3oetfzn2C2pGic4FnosvFxYQgXGcovmvgRdrJ/THx01jzodUv+vt0ZPk0XWsDLMQIlXPjdoIgx6oEkTUU8GSNLaA3tLSfM3vFaQZobE1JZHjK/VfkCQ8duO0DASi4hkKgV2NIVTmltB0gtvb0VF7QzfCCITw5YWiT4Lpw2x2YKl1/ii9BBxtJEEzP8/iFN67zXGnEWo32SFDziPdOy8+qgrmRKvR39tC1IGy0iNkx/7VWoKLomoC6iJE11FB7MXOIwZcSIxtIVtYmv1CjhQ1BFR/qCqg5rufQcRCRzRw+pNU71QWXnkmvTgk5rByfZYII8RM0Pq+ddcyI8Lf4E0fH+zwYpkUTa3gKmsq2EYQZ9aF7PfMdohKRDC6Opad9irGcu9VnebJT8nUhHiPgsfl+87X/2u72xFNrTeo2dTWPRjR0/48tSi94AMIq34Wb9EuqVkDC307/dK+yUoLPEJgqZa0UmPbi14Q8Mi+uSf0LZzb559Gjrk4BUwST+wHJolDHom7LHbMZIuv2Wq+K5QpKwD49Pu6LCb2H5tVrG+P4eN8DVBhl17iHRxP7I5xAPv8OEPs0nxvNBFq32bbdj6/1JUl7Fp2hDs0y4mSf/ZE49mXy9w9K48uPKk6Dxl8cqydyar36BeEIQfwxdrPoHkC8tSKwu824fvq+0ryVSShhmA3liJRlk03a5VkIumpw89beWLTwMN9ug+ymUJWObddNMaaMlFl0goA4D8cPIB0MO3taiKzkrGtW0fP/s4OuW0LotUeufkEMG1pTjVwqVULjB21oCz4AKj8n4PZfg3s16fLqZg9eVHaY2Q304pRtkXObsTYiXE0PdcxZlaukAaPD/V92SMN97IKEfmgTR8odluZbf7Y17REQiZ+IshbrpG5pHbXNY97zDf0qWeFErVZk14Xg+F6LOWuMYdzdeiRyQBIv/uf1oRFIn9zvTAds4tqFkIt2KnkksW5POd9/F2oluNPGTyJkN22ysZAhY2+r6KOouvkIG0RV4tKA8yyZU99L9rMpXFTGUqrAlHVomNvZpigXIWU1uVNYLryngUgEQU3hghE2n+Fr70I23WseUT6Sh9g98FlIUm7ZXi7oV49IFS+oFv+W/ibvAidBeIZfXitzdVIkgM6XAMOhEPSja/HUgjGH2FzVhb3SXT6piPDsqwnAQ+w/xqaQ20bi3uVSUi023GHkCp3RlN1FRUM6UuFJj0TzucTDNKEx28gZrYmjHaugH/HDrkwH1RgEUEiTGxgjAQIWHANdkmalPMYzV47iTLky+x8MVLUhXj3iYiIXVWCLLs4c69OivQirHDtjgLXt8cGTRG0q74hhDlusg3voS8kgAYgFdK+XjL7xhRuTn2EKLQnI5K02w8+gRC79hoPXU55Jd+jWP2h5j+kEDVzSjAu/UEakc5Nx/jo8UjB15l7chsuDsq9/t4kgFNP1YST3YIVqqKIY31TNKcM4VcCYjfFtuAyhU42fUbsRA2/BIh6scDkxSMThFd67a7eUWBwxLPEkShKiE+gwSSz1EykUESLj7XwR3AjIY/D+uVxQl81C5G84VMdtOZQZLJ/ku4CgDmpXX16bLkIEqXBuZDt3UVJE86kf25iwUCDeJ1GNlNJBHxX0aB8A28kSGFnURTtxybY7CldIbQS2MdmttJKuCxr8P2C93OT1qyDxtAEuv/lm4IrX1xHKhjiH8yMpbCZ1LW3nCZTVIB27itHEOKnI9I0MS6CyTAI2aY46AAG6ysNIEHkpoFmUHqY7NnGCCZUCjrIv4In1raC7cMS+jA00L3y4mhX4sFlOCkutRTpMXYc/dQ72w4ziYu3zf05GKFquhqwzumMsuawUcqWt/n/++fXgerKNTVZnO46DZC13DLC8ErUk5gUm6+efuiBtJBNUbKh5SOFVvsV3HsS53cYFZeRhlYQvaNY3siuJPqsHk3TZnW0b2lV2A683vYCbCkjAiLebt54WnusvtonPgEYBsqL1ohNY9wjty6fT9V49RJnD5vYbHwX5bwcyskXrb5daiX7QZjzznz6jgviepxnu9bU8bqJSs+Lo+XPNCMJ9o9BGiHOnvGaKU8I+7UHs9mR1y7Xmbg1GyyeiIrsj9J5/JWUZXm6JQPxFHq8eUloKUz0GOL89UkYUVABxVwePzQ4S5S1Y9nrmfIoS1sKX7OXtsgNXzuz5ZzFcTZ3I4cR+xCs+WT+qhzNdYXg2TGR9h3lFd97u4647jYkUQfhR2YpBeqn6DsLl+4gUGlp9FqEJOdghITlKjCihU03ggKnl5aIcs2iKVaVFNzlDlaSDVBsUL2BDS0zDjJKxRyZVARoJI8W8GMv2/JfJuSy/oxBEn5kvKnAEnRReVy1/Ln8U+uQQDuZbl4wzgVx6eSpO9zX8Z2kwwlU0OaLVQydhDEfRwHDpppG5NNuNzIFfr4B6g8C/kAPGdOibXdUQrPmKprtsQtJrcee9bDArfPhTcpnlFfzH1mN0geJb3VN5ZR/2DMr8iCP3uUjc6XRBuvmFl1HCTCJa27tURGFuYLs2as1VzkADIZlpec6vDndG9FEWG6gUHaYdlIt1dZctgRSpfqO7cGFpGGV00eWeJV2zxgBQU6YjIqa5/HuNnNLPGVjPFhiTU6HAHAQoK/DxVDJbiaKEVSKIq9RiyhD3KYRQ+aFfKl1yI/tbpaqBFivd95+qtCz250uwlPHSDd8iE6bqrqCYoy+DldGMlWMbyg2qeU+o130ol+OHWqtEYpe10+/0yrkbjvEl9GrFiAYvHPC+6S446czZoCQ4xfiFGbL58YZO5p5clM/m0lJRtfitt54dY4Zg2FNqaIzhB0ftkUTL3+Vp9GnQj4geeWDymr7H1WOtUB4+Fq47RbvlOVAx04Vn7Epkk4g1Sue3uIlgiq2fP6SnlPY4pGVpEMec1PhVrVb/m/cyJX2c4nXoZRhZDVmSPEmSIa2cxBk5/KXMB0G9KT+XOjnD+CFl9WTH8XzvyInPd8kYG7Q0Bks3Opr+l37a7ML79uhp+5kEb2Gkys9+Q+tHDQknW/5IItDqHk1DvtWuLENKS823F4UqM4s6AjFHqChHpCuV+rh8Np5fh5HueKGOmF/uoqZoK0DdKiNTHiirQXA5lAjdyv+WHxX/g6jDQ3dqbppSuQLV4puAkpybYMm/hWpBOWZz4xqIBAVDypGY452xZNjemaRTAL2NVf+v+N3sVTJ9CLT8GD1zImx+Hr/oxh4eR4kj3QOvj0qxqfeWu5eqKmqX1P5bhITA9zEAI5CN6xyl/ZJ6habg5qTpRSDWbmac46zD3FzhyFzVIUsgHGNWkgLcn4PNYVPJ+7LeBR1rrDqvnwxM9b9UZ4BLp2XXEOJvt+B/Q5VNY1+JtXaDz0mX2JI2grEfhF/XxCVvn9ToVw+V8/DQUIwjKiro7vNMYtcT7DbBq4rWGU5GMBJXX2e6uicx3f934+tA2aCvW+dOXcd0SieoNC5HlNYQ/y8Q0uBOVOQ516WxOiXzugVtCyVmulBRc6kOE2fvsOgAzCn0roWEqx6VqpcMblegl6v76EpDzYDjT/7Qak9h8CGxjVInGX8Is5oBf6u2nytO+130eVhxAeunbFV+VBhaTWJ9II6VQxzeroTKrrCzNl34CFmbn25q0JRmAMVVZKktFW+v9ul5hKePPDDHMr38ZFY5xNPhd/4iTotFw6v/bH7Sq+jqCfVFiZYcXoQnTQ0NpJMoJTY2VyBUlezYBtqZh0ybp4wb8ROYniaIOmbdImNBa56XVYqnndJgV6LH/SBZ16ANDtRJbQd9oyV70s7ozuKULu5okNbbSEPO2t7Qtw1lrlk737D7ev35wjcek5VTZQrOSl3Zqq6fNuA+XhOF8iJFlteORzhYlYb3flLZUBu9djjbP04bR2ElnkwQgi1FJ+Qn/IC9mixblLloplrbZZcd/lwktoq5znp6kIA5MtnBLIqbTyn+SMZ4prz5rFfPeCNN2rqLW1TyblOMTZzKe/JdQ/HyKSmLJNIsjEtPq8X+VUVzGo3MkN5NNHaxYFpde+17inRbRk+0RpCOFENUAYztrvhm+AiBZgZZ8lfO3yf/fta7JcseDpweyfsTf6/mhv34axD49UkiPy3cSsrpe6icd8BObi3tLLPn6N5nBLikUblZzX7vB2yV7E8Fzg8aVtkwwSX7zMM0O5jGGisgNZ0SzSrRoL+sjhBlFxbj8Mc+Rdcqg0FOA2x0ZVGA86OXYWgiMH0tvOB2pGlI053nS+eEuYgRQfItr3038NWznt8BPQIFMEzkV011IHa8cDXo3AJKYfPw8h84Rv4nj43WVBxVK28Wf41Re4PuDJEk3UuJqHQorY8RmSWa6e3jUBzaD13aMz91+N6+RPogzy7KKTENbKD3I/74h6QdB+XzptlRS++s/JVaI8EZVX5vWakJKkaCaNC9r7X3VzsZsJFN5KJVBAmURm0VpBXlI8hXQV07qvrbEe/p8WFmQDNJGv9f46BnZfJdmMbFJdlJLLMT2Zar+FLYkVXgC98CtWO9WyhT7OipDgQrKLI0KxgNIwcfA9WRpSKVt7E2v44bG0Cd+FHuaTDDprYZbnTqdsut9DOUZahM5VHp8DxbvlqS0gM2RjVoPEol2KurNyyxWAa9x7iagYiODStIFCGwK+6dE2IEdfg2E3IaTIXUhjiSOxUKRa5TJxM5lsbcCetFWdTy7ULAFeKFE5znc2XuK+817Jmcz4uGuUScJnadevPJjyLRVfMXtIFOgQp3N4HEy0qOBUp/h/XBqgcZHtprJKwBHHq75aaR9LyMKLPXPvCcUxbVOjlp3mMRa9Jq3bgFqs3Z/DdbCfKuuVJ8xFAtUqH6aoHU721MrCr0jVdrrsszMYLquXB/LL9Ev5hEYCIlinp6m+CKLKHhWx93JpypkRmSesZhcvNc9qWLSUMZWLkWnzTBd84mMRzFtrpUCO8r0tL8ANfDYkbRWvMITPnlD9vaLSGr13qOvQHzWv9CbYacOLnuvSS0fXcV15ilrDWezpg0Cdck0FOOIpfRQ63u85Rljph/biJygorvqCZ/9FKZ+a2jlR3N6Qk4LxpfiRt+cLmz7Et6Dz04JJ+a0w2dCknDCAuPiQZcSM5ehb4DvbRLDPPigq8qQkifVbHDB58H0+2xptgiQBFFuBa52lS43067M7EM6OWF7QvIKxL2ytnw/vsTa0qfkLVJhRV000yKynn+avH7QmTdxP9NGnw53n7+myJi8WHDz4inPi9X6AM2smwe7piWMwQ7XOevVYTv9YG1NArbfB0voza478mOi1MRdtJltOCHCDHIR8nxgiMdgOVnigwT3nVv+t3nh39v5V/QJIGX0VfSu4CoEtRO/PKsNTxSSqhmI0K53Et9O4cnxiLbddEfcPjisIUc4QqUcV+dCi7xxlwP1OvRjWJHBK5Q8pxbx3+yn5kXHM+niv7e0f6oiO3LaQza6hab5Rt1DguXENnmSg76m7rexfvxP+pVKD9hNhfNGxRowTCZQc4qMYwMDwWyMpmXmF0Swy+NWgpEWw85TaV9+4kzpzRG0ftuZF/lTTn8jxYS7LQ3B64GCbjlicOmEZ0bFLKU50SY5xR4K7sH8mGEbvZx6Ha01VlZ5424aXnPj/QFJni5zGh4XyiMdfnkBDCZ0rFcFR4wmnRQZcl2XaNCORRlFgqBqWf4gqQCO3L89EMv3unVBAA+m9yNQRS3pRjBC19bJoVZTt/fccY4luXEiLTIWLobVI5c5einct8IHaMUOejj3zHKkBv0yPXm0yZmDfBXlAXMUIWUa4TyYc3JVBXRRz6KT5DSikajtlxsXbOlKsKXkOlK8/JC/IPGsPvnZHIqYafJiHknXHwGVmoT4hpa2uIGMdQgFvxnY/torhEosodwq/q5MpS/5MC8FOkCxzzs5sGMu6b98YZYu6P3fg9YCrBOpa5F7FH6pfPxn5fK5lkZzpHJOH026eAj4Z/POYQju/7JNP0iG4gJpCbmZ2T85e7G4kgKhok39AA2upkyV+BTOZN0dloWr81QmmVQk4xNZHyIDaTOQfV8nCaHny12gAfnAQht79U0XUTxd8XYLvFBOAfYwOnkxYgrgV4q/Ic9ZgFCroKUIKq0Eb6JG9PpAY+4GRRTrgoNZsbny91soyf6o0AN1snQcvb2DOv2mC0YU3ym5umiRWuoT6O92UX5VoZ4rsDcljhz/6W1Cm+6XQsfRLh/leVklZwEv3ZoucFpx/binpX7A4gVte5+XnVulwKTiM/z7N+hTf9Kyzi8FY77Hfl/hUAXjlAYEARJK+e6aNyqJU1iEp+zsgZYl81OQm32BI8Utie8YBkByM93eq2UNudF1y0BzgZ7xkGR/Pk12L4XHmmsCUixHSXELGxYhTL0RvbcCRMeJ2TtgA2hIa8qxWJ75o8QdkxXIYeMkeaB+IpTXJfsBcvnDmqAN436oD4og/qA4CMI7H9u80qSfLZmtYdVWQyk6YIHHKIUB7CDltAytv0uf1REWlGQE5BXG6zHxGZEejjn2DHtkooaiOVZ2otNCngKqVpbFwQnfATTeSeZPgC52HntrDtl6TViyEqNgYPHNQTbX9aCM4yPFRozs4fBvh0G2nWVYdwRznxiuRUIIn/zFXnlk4OJu86svjD8mATOhhkytXuoMxlAKSsL1QOW31P2emsbNH3d2VRCT8ypfC06bh5a+Rsyi8T6uUJZ/BcIlWGHEvZNTBX5hRRBoe/UZHBCvY+MuEJIY/aODjEMHsP1cJsnhTFUvn0AkfMuhHByrcjD/kdOuIXTK/5hB8CoVFky5SOU3ODBRdiE3o4HhkX4j+oMJ9VweooD9XVHzKNXkz/1NuRUg9vzOqBjs1dfzl5iu04Rpw8qS2OAKIye7FZ3rVnpPzfF+5ftlMVSsIQ98809QtLPljjATZ/YAquPabPPC0kNokb8JhAIVF5YwTd/g7VLdIs2hLZH1eSYFg7g7nKlqh+qIwwP2dOW/0nK6iHvjjF/zzqJsQdPHjaPq157kPS3ZHCwn3q8QGVOK7xm1FNIMLq+QiQL3lIxIp4m+ga1hdrt1O8QPNK3/zB9cx1Ug/WfXm6Nn22EB/aNtmlsS/wbZ54621wZ3KQiCzLs1XPlizNZg6VgV3fxz/6y2kS1I1wPu8A4pgWNlWAko19XhWDn8qdKfl1itok/tQlXhtABVecXLx2ELz9Ez+7Ef+VKRoP9lQHI0ac9UV6wQ4cBnqL9SRfo8zERbi6OgDBns5TlZT/zT4/AzWfwQyh/1ZKhFBi2TPA7EvVvtSAviOM91LpXhBsPWAxdTTBArY5OOzMJw9jMqrm2KJ4p7E3l2wY361ThM1pqQUikzhZR8ulpqf0AhYrjG6Z457wnPLgFaXRFkHsYZGJ3t1DT7I/QBuFSCcUGmByn/yijUwnXmICuFj1+hSk8cGyyqtA+aFlCqWJOo/JBDwhTFMVDNEZkFlpNCfPxkFLqcGBeS8VzytfUXMJ4LrTmZiTP+p/dfWgfy22OHUlx7NUWw6P/ARVKIpkPUHiirHL+IS3buEC4feGN1Zx36Mon4qMc2t6jZUgDtX5lAl/ucikWM3N9UitikJxWzpOOxnTknoO6b8RPv/ObRfuQn09T0QtxgdTVmufOZ+aiaxrWpUMZWebrsEf6dWjY/O6JY1cxGIiMlCfL5upmdcYovRWtt7ZgRbzCcT/DGXT61Fu8xlJMc60YfriiTxoFP84J6Wu/hxxWivuqeWHkEbgeF2x7MuOhnO8hf+5oFWpbPwOM3b7b5aeP9XW5KvmAGUuqIsDzast9ObHkLC4e5dnEDoqachJ0dipbi5daxDShSV1QkGMtZHWF3WUCWYbkguF3GDTRmJC3P8Cq8TZAKY0TMrWXeQylCpS+KiKHGlL6/BYNXo6Q6O5jef5tNWprw5/TvNKS8+4ddsrFznueF3d8+y8Eo4+YTxfzOye6Is+Ao05UKgOs7nBxKZnSS/X4o/ngn3nyp/fQaoc+o3tHGpf114Su+wzRYlL+O6Ep1vRoPu6AY8avpo1pUwfzEmEJLs2yf7kaCDZMcJfNMvYNP2bc9pvJxkn3XsAoXgCVh6DZZbzlIQnZPo2I2XR5HsI6/DVLIPErQkhkt5YC4FcQ1+6uO8Wdwwjb5uZsc7sy6c3QPe8Sj8RKhAcsbrxiN5FVEyMIO4/4bQhwrb14JejGD1ld00YokQc/x/0G3C2PiEzmAtZTsGfBrqVr6SLbdFj8XW8cCT5FVxcKnMXHwhO87Dw15sZN1W5jKK6O2So91KkL41y9TchcnNX9xA+nE06NRXvP9JQC3MChr1DAzkvVOcGXjsI6C6zlLTu4KoFP9sFsAkfrYrQWfD2tRCs2kDMnvyHqHmgyRNksxAjoYvKyVjCpbryORsb8VjiY1INsOLM6NbcT45ck0X9gqeveuOZMxiAAempzJpGvXpLnTuqVs92QL2m/kz4JJjJKKK5NC2X+m/ZWMUeS62Nfk/FRVkVSZODJqJLRMn/OsSkaDsOlb8xIdVCa5cjFM5cHkGGAyaWdn3fGa/2TbCTrKkc9yzvoFFCoFIi9SogLvwudzXQ7HMCJcjDr9XgH1WiZ309KvE6IDobETRkLiu4y4qbMysnGUH0DGo7q33EVZ85+F7Rfjk/UKKKx368sfY391KMAjmyeR6ZFzn4vp1Rb7CLvhrcMniIDq4XD6NPf1fJyqVvnXHYV3QWFXygRe8ejl1/drdrme98P4JQaOHckdwzF1UD3oZ8zMp15bVszAfcDrQTe6F+ctd2zzk8UEbuBqO7dgv9EjK2KgLaEfYZwjWh3B3LMlF9Uw3FFkKwU9NCcb8dnViKSN44wxFOQtC1kiQBVFaNBZ1M9natwvD4Mr/BqasKl2Mz1mUWB1ke/RbTi/48s2hOhEpC9Zqu0Ou5CSXTKaqvLSwjIBGx/Be+xV+HEjExdDa8IUYfR0ykqwhIUuLVTJyN4/BwU9rEDjAW5YdRstwwJpvvvS3q8Zu0ejPUCakFc1dQOAIiyEIFXp4Tj5dXPaG5LFGjdopkci2SWV3b5MKJT9dEgp59866lhKk8gSRcYrsUQnaxtNgAjNJSHH4tIC+0/4M02UyLcZylpzVhJrF6vp5zohpyw93KP5TZD+Bycs+i060ogVp1Tv1nhwRDqiWk7DTMjcOtZio2fWaZ8F9N2QxfxKNTwx8YHDS9vxk9GzsscF89tk0qSp4vHdWYcZXeV3xrhXF5gLuxbQe8ENHr7skk8aaiLJznevkZFL8rPyaJ9VJYD6/8ivH5dkMa7ACn4tUnTGr7YxuWQbe0yAR/FoIxrxIjiE8psio7AtSpfg+T0xGFStue9U71xZO2lFVjl/40qqVOvX3Msj3I+po7Ooabz8IEYX8xI2BEFxEfw6MsseadN6sc3ItsttKHCrkKfXVt/okziL4gPWVQpYDv9aMfbnWSet6AzK7A9OVmNDT0kFbM6GWYBP/R1y8faLn7z4tY0jwpCCAsUGC6jY1g5NOzNdOzp2v5Wgm0rTQDcJ1h4HhGwF/71D+dcktYHF1pNbNBy6jzAa/58kHN8JxyKFfXp1mgl7ivWvqQlWP70xfwT0QwJZShBPZ3LKoj+dItTgoB3zhDBfDIGkfMN2VTW1LOT4Vu8JYBVVLJm/evMpaPIS98qb49WOyhRDeZq1RtsmeIx0DO/Adz3K332F1YRjFjJ7Cu9al0DzDbiURVZ2XSW3zVL2iXYDYHcl3ktoCsvtVyBfUdyCv2gJP9qFZ6jubYdujULC3fQcRzudKzcek6WqOQT83pkTm9UUe1692YocoyVM1YT/evtRP+X7ME5I1rnjCL0bZkMuGe1N+6dphGFmZKWGeMAnFuMoCjtcZE5OnP03eLi5sOIcJF6YFOIZiDfi5VUb51LwZ8A8h+a0tiNabuJINKwylSalG8SpRIi2bFIGKFTWP1BpSWI9+3JwHxpA82OjT/zrdcHK9TcBXgxzMCZN+aW6ndUAinYN+yWmOzpzbrVTL0c+IM7DTkGTJvgg62FmtKZW6H3RHRlXO7yhhHQQJU71AEtFC5HETo1QHasemA9UGIJgQttUi/HnEJKmSSjJCbIzdJaD+XBAZt/WmMzizZd2WtUKpGnStTnEFWPzKB+/f9cYx847dNrsF6kFkzleE6INtXCUFGXDOFtRT7DOqxmjWyVZBq01QrwiuxiczqzRqHQwBuDpp/2+qDCUYoSpv/x0yuzPDo/P+6tviz2MqrFG9kSO/B/m/d7rrTQ6l8mdFQZk+TOpU4bhqecQoBJF4nonWCOuSo6IlPAjLgOIjj8EaQhm/CR4nI2C22uh5wQRxM4pNDo09rzzQztjQP0OmNgtRxT2mcfWJbK2Mofi8YLlcS173HSNsJ1cYw11lV1thcBFZ1uLvJ48bm6cGEUOY8cQb58cuK8OKk4ijFqfY+qznR0zfLV2AdhVgXR2/s0S+MeCLjU+edyyvonhH0Oj5Fpzko+hLgSEHddRIM4adI0XpNhHPd6L5grdDqqlo28knsKCjKM4G0Y1nHgnr/tDg21XItJ6ZH1wuvCU9FBKyoC87xTDQnQI7LXHN4bXpM7hJq9cm/FPwQsQnS3C+HFPnQ9tkk/RRr7mpmkK77AzhWPGhhyKg5VW7xlJo1m6dzU115tvV3mYRXJbswmSgpNtpBOQtJdJRCQjpuG8KmcGG9DWDfUOi/9Y67ia1HHO6OefKR+I6K8PmrMq7x+thdPy8LLqRnmrCEO1r5lcO0mBcltPhD+llu0zX7hczb4OtCPAI2MKJM8gULZ60R/pZcndG756JxMm3qAWO5LzUyBh7nBNZARXjGeuXoEtlsa2+Hq8tAcrP+VWN6Uv3F+Y6fZBfTNnjC98VgEC1XnpXtEk5gX7bZo2Jj5yRlv+FcTKnS/5qsTqPkDTDpWaZQF6eTn9sIKMBJ6qaZZ68YeIgUwBwrt/OzzTbgyx7727Dnom5nhsn+usqS9zn3lao6SSCY/hLFFXnjtbgGfO7a4agm2aJNQknp6uJzd45RJlFtDRkwTcM7GUu5v08SuD1PZMl53xTQhMCbnXmZBYR2aWfE74pLSStNpwAGZs14CCUZmn7eE/xEnN4cmtCJDA1wq5TOK0Ajdoqj0Llwhh5uMAZm91IK5mbm6xArP82WTU8VQkM6K1lxPUw1hmUOAz4vDC9Kz9eEYQTTBVX6+ibMvQVwFOiE9Qn9eIzrihi39a1orWtCeP5leUOYslYXACvCO6PAJkTwhFRPcE/EXFwEdBaBatLQPGTY2yw7ydWOIRHSV/QXohH9WM0yQhJxLXPQMNdy+x7DbCGRhZl7SdojhsIvHFLP/g12k6bD/f9sib6YeFzQJrmnm1u6R18u3o4QG5aYQm+YFnEdtby4/4YqZP5O2skl/Z4+iR4r8cTWUbGdxabGI9dpRNQGnOcsuajtZKiPxD5hEn5iZY+fZZEJqR9+nXdBLfc0uxoybNcjABgTQ7ap5JZWutdypJdq1UhRd8AEuxHclKJ0EGf+/oVjzbTR6oD8ASRp6iiBHeX9oxJT0+LyBvYUl0gNFKQ9pbuVO5uarTzzTmR0F4FbMWodSU3hfjlq9NyK752RKltwQ5JFwLnTJvtb7MZ7DCA0+BcMKYOw/ljMtnj/++b5mET2mGZb2hRupcFQT/+OtM4iFLAV4TDPSdhZSjS5iTh6be0pQs+izKA0JdOHWm46q7aE6E5+tVS53GBQVldI3RR7PLa4iKZ47IjgiAkUO7/fKQM4NguxSFf5N8VF+zUchCHxJDRIEOqs+NRSAFnzYuL+96DTK8gmIcj/JBA5Y4U+9sSU/N0CtkAoxvU6skg5O6KQd4Eam7tumrCfTuj5+cT/DhaO0eBOzrYKwHDQyH1jZHC/tfSZoNdhs6hfH5enIlgFscHn1zyVV21hoZUrd66gww6AU9oXmheU7PKP37C3RIsf0+fjdLJSVlZkEueb4jgN/XR7a/UJmNjfyLRB4VjJWlt8vupQpsPDMhUngmmq7stjE6xGnc/Pp254peUkrrvf4BYuyAEHnYMRQwRtOD9ED/9e+ye750DlJGgcYU8x+8D1sKHIDAWaQIPj75xvZrPLm4TLIDeRCFy+HxtCBCrs7WUEGzNQP7OfrBJuws8JQjNjIhklcnvwyhnElc5L6VzY3V0nFjaR9qggeEKfA1Xu3h/mqP5p8aOYJ8L1R4odH11qGx2LJDvFx3nE1nO88CajcW370ZmSD/a4zudt17MLRl/szmdFfumJyxI1gzUxBcZwBuoSgLg7FlIbCO0lVrOhAyPXSvxC5WNAMMduezLhf4Z5Z2ol800Bc+iXwLkDlixwQ2A1VzZstfA8b3T/PQ7RTwowZQVJRNoLz7pBsrbnDJK6ahd134FNGWtMkYTgi2/ZLCwWB2cIldT5WRYe9TkkWProywpiURsqu10e4wSpjhYzjaX3PDdtY11rRPIv4soreAGKV3dI+r+QK0I1vRq2oGIb+WCFsZtr3jRhBSFktckpnZtU1O9XbBdxULSAMyYdxZgD6e9ECLAQmP+0YvAc8HOIsiBwji/uvHjqA4l9qwzp+b/v3KDQYB7MYQC8o05saVT3PJU43KCe/mmydfaazEC1lQP7sQgsqKhlacy2h8bmbuTpYVkRrLA8YiK34N2U6w0OK33xL1A+iKJN8PUytFN9UC146IIzsZ3u24UgsiMsZFFcC2iGH84tu2ZzZYo23QFhaPbOe9aJYEfQUYjzyzJC6Jeni4RsF4MMDO2dOjkMp/BomrJ9wtKO/DYAIpuyztuedYtbEh3870FpKkwYz9H6f8z/F1XETp5Yb/lWA0I7rFdOW8i+3Dfi45mLP/poj3xdPsNdDCu5Y6SzyzHZbBmd4HTkiWkH5BIhlJ7Bw0CCTKoOzrOI0cdANhKUykrKiZ5uBGrfH0t5pnHyVnhAqWEffucou79sPeTD4rU38tRV5NEkGNBAG9iCIkDCjgVBz3OpybdW+Byt3aC+bl3jjFYCevEUjYbBgLfAHyQX/CQ1kv6pIvgSF4cdpX/WFj6xfDblcUyDv8PNvQF8SYzoSZ6d6uHVTxHczxgZ5GK5XJIeJSmihAz9XZln8GU81P2xP+WRWeNsp8ne/mYPc3556svC/c/jytENlAYCa3ycVh1x4dIOlAM0uy23zvBX4lhpt62VDpOHWgWXWyZzrbkceDXFGB2lhIwxEsdn19gStrorUEUOJrCIy2Cs2X3VloDPEmQu2RaeD4vXV/oR9BA8IgfaUoUpLa0MjSDdSRCBnNmUnJudTK+h73lBs8W3XwLm921E0ohLQNKWymHMFiAobbl/Bcmfo+TsaR3KJNSrhMTrY38axbg0KGZPwikDz9WGOEyQNj2LgiZr2QOhcACRFvJ8pn+ryxNJqjbnR+DfUp/tr/ON06xr5X/n2qulp8hnQAIzzElu4SClf/7zYMcrQL2eB4lvXqEVVlyiYnVYIqLTaM2QVSVhdjB9wD6JwQwG0mQDAsdN6ULtjD4jZbCo09XVGx+FZe6kj7aIe6T5CcSIVv6Su9KvQVS5yzaDnY9IDYo5bQ7RKqinwZFAZ+hfeVNeGg5JSQVtU+Q4dEDxRlgoityTrjzxdSAu0JgTEZL1j9ccLG3BybFoCKa28i9B3IkgKSY1LeZyETZ5aotsoJs8Cod6guBZhM1f4ITiu5pJGs5WKmrLMCT96oWCFh8r+TlkBps9nuFK8HE5oUEUAQDls/C0squ10ZS4ZdZnwbrKHVBH8qkCssN2pHUoprBPRjxw678QI5BHSTdXuOJwZ935KCxmvtJFi/olyXb+81/49KsyDvWNNB5REEIpj+TOxCQ5Hz9bBZ6uNkJ+UeG9aGTnPZQpF8qUmBr59gte0LUorkUnDw1rBDK6smC5WiEansXbz8upPAbcK5De7bT+sxN0qRCpWB/myAp3LU3oy98tKUn2i80NBEFOhqcg7BUl5trjlMrGYpDX020tNj5wV9I5QKqSN4Oxc94ZEhVNuze1XiN/3+wm58HhYv1NqUAmkCrH5y4jOqkXirigSLnKovISPrSRsKkZQUmi10zrzvq8x43e6NLcdFRoqOcnAWLCfmqKfFbWsPM8ze415xCtVvF0t9gmfdvGSiF529B3Vk/IVST32/DcW5TUagEBJIpEhQ2hcN1bXyocpltZ9a+yPmwzXdRQPWjo5HZfaZe/So9oSTsAWZhZcF0m3l0+NlLTwq5iiBmLqe83AKKLNeOOrflAxecCXhwjAar+oWep8Qo/eD8z7oT1fbQEU2HHoyGU/j9ZtWrgWc08qG+kFr2CgFCcOXluETZkG88QQiUH8TgdzyTU/Z0QMAwoPNaYh0rCbPdfUidqGcBxtgnDNlfBbVS/xFMF9YkmgQuUejucdIoDShZ9U5qLKiUXrrxO+B5b3wOMUynIlK+TOZGA6LE6AWn5FmhTpRrYeoq9tnnLDmjL1dFVN/AkMTwgif5YEr3W1rV2mmwlyItuYaL7EzrKxj7J/2J7PQ8tA9UF2jXSF/vtJL1wStLwrBfH7nN5hyLk3ZW+k5/RAJOv+ZTFGWBgEPHlxF3fJU8FsnVjT6ksc3YgX+P3bAilOXtaF0HPyz6Ksfj6sNHEfJ2Yo8rJ0eRUzDgj6/z2JGQ29Lsu/zTqFsQeO4M7z0EptUq4b33SPXuRbbUPewhGURAwj77W4vIPKfbMG5js/IIlyLL9qCftmandXyVtoxTEHMUnoYuf560HNHKnWyUoIVwwzEWkZIBPqckljlcuIHYfqJ69iDJLmVZBMloHjN3xkLpW2sa4YEVfVIlfU4UXVHkZyx+WAksD7XMX1HztOrNG7IkBSOtlxOK0zHeNRAkiR9ObRH8tawMoFqdphVkA2En94Xd8zT9Gwpf43kkrsPtEx58KnXWIzDYVuKNoFR6urxY3coUvIaN8pZtSfus2fJ8e+ni957jB43oORNqUZBhNO6Q/RlKvyP1PRTrWwbT7HmRVJ8SIDKtTJ1f7U3mHpY4eMLbn38KkGLgSARawJxzqSqMRE2Ullpmjep8thFBPExgJCb9faAndzYT4dxSjHYb+f1uyjBU21u7fP3YAyuLMA6e2VflWzUdhh7n2K11PmxQbbgO71If7WypP+dk9/3AUV8vDKUVq36mlzZ4OTenk7yaJda7WMr+hik3I6GZnBMGdt41ahkb5gc+yAkrt3Gg6Xva835QdAruRdtfq5sF/bJ3nDGIxOEVe0JlV0DeMF+y+DsvZOa6rZWKtOaHABefNr3RDJqtKJMG4cQ43dqexGSoq6TXpYWALduhTsQRVP8X354SbJ+4zmkx+0DO22li80WTou4I6afJ+B1xLgm6Tt0UisuUP4gM7yiDO6K/vq0A+H6kn4fXhCvszsmceEqZYSbDN7EmCbCx03Eof2QrMamwzKi37M3yyquaJPgqjBSF521CE31Y9N8oRQdiqwLji146bHgHz1xwcD8fZhXpkJeKLL6L1WFTHxwV5Rv6oHkd20OUwA8/QWZEq5/X9d2P0p4TzIPG5s1c0+NosUOJynbFTMoKo0tWrb9anN6/JAV8SKZXpxwhoVuVfJcEkNtyc3J45kVgJ9Hs+BFtzq3n4PLM2D6RkpuNH+7M28GNprF6i/XEHcwU95ySskb/mDSl+er+2dmgHie3RlWoOiKmMnAMfqwzE5AyHfpS1eAxNrY3B3V9LUZCqlWRWYQkuDKrxhmUNanByiDqY2RM/HzO0vYFkpjdM2MxfVT0lf1d81zSv4xdzKlaIOAoWhSy0QgsxYIiwS1f7gPEjyyMvx4Poxb2TShIWdlGRJaBeRCcp6aafhDR6rDVYvV8QAtero1SAYJm/dHRyqCeRJYnf3Ti9PPh4WgjUbN6diNgCR9e7Piyw35Lm0DFeCpEH5oZT988oE6xuwlNjEqWVwHm+sK0OM8XUKs7vUY/T5jHa2Euy/l32yPO6UeDuj68db++6vWS4Mwx/3wEKEa6tzPN68MYLeCzsNMcXaKaEuXxUz3yz9fwGLblfPX6gBErStKEJTdstah03CdIagyAmPlGjJdy4gQDJ3nmrouxCudqv/dUYd7BhWKz6DIoyfVvv4yx8W8msFJcNG2sCQjZQus405n8KRcbT+L8U1a+GWmQEgSD/5vinwtSyuJFB8XCQq2wD7GUNaAIaWk7YggEFELbJQFECByN/N9C2JTIBn3MANlVNwFHkzD2XaLvtIApZtlsxhM4cnqvSfkMncqmJzEUwJlHserKcvi/q1MKJEb1YfphX2dRy9V3OWqiVVp+UgFn1us7d/uK8TS/n8Kr1FMzrLl0AkYUuoX6FkRfkx8FXfwyI/RqMBpqbCAeDy/wQkuckBp3oikJcEvMoKNrPfuZslDvggCbPW2LqOlX7aAtPwbu2Gmx+rr4pp2WQKdwldMWkEOwTsnOYLJAc4f8OrWK8VZ9IjfQV2E5vKphII69D1mCv81eHl3c9/KunZy7a0SvC9PvotknGUIOKMKOMa7DLh/GKWTBVaSYvYJ/PYS//ayWMb+96fMgEoPuCLb7rYDTnRElKlCVmCv2HohgeOqTfuMrMO8Hw+QSTU9tREB1hwCV5uw8Og3Qq4ta/5a/X2hcI5OQVd/X8BmbXLkepcR7kb9uzqAbZf7WwNrPrQ3low6dJzWwc9QixuT59SLUoJjwZNSUdab+Wq4Y2vxVjvM+t5lYdBMwplIwNmfz6bq39FgmJhsjrJiPcfRh7M9X6UYNpuhPzAzUOfwiNQzrtlwN/K1TJdNbvjOHmA+5dDCYPcWGbbSXVqsI2stPEabqwx75Fv8V00UUZvigsnxgNGXiBzWoO3LV5oi1yMwHqhr97KlRRnS6l5z9almwbKPi0qf6+PNBfWwofKXIKEx67ewPPu9RZuZCuWjCkpf8fLpi5ZyqWrx9j7vBiolT4QywSMi8ZPrctlQNqp5600ngwMSpMURChpRRhNX8Sq2o8Ne1ovRe+KLRPfv3W5UJKIeT4MQuj4MspfOwzpY6HiXmG/mH1H/GvTZJ5rTTHbzbOI7lg6JlBS/qQnzLJGlL0yRpHgfHJvEDiA6QjwC29SxCBqxFTTQRdtstCqJiHAiP+su3dwTAskq8ugRD8Hf+5v6uuq//u5I3g/IvSvozOCzs18hfi8Ya59Cd4yfNO8HGSO+sXeLJmDTTp1PXFJSi0krNG2QR2xNYvewRvLuO61t1iVOW5FRgKOOVTuP+sB+Tm56Y+S1uxKtZ2RNsdinncATvsRVDqgOb5dUsYJLDd7TkhHifKNuLigtYy/roRbjgH0peDjxEnUtwZ3Mns2gZ2FL4GH5ryoT0ti+XilJGf+aT9cBxdH48psbyi1Hh8i0WNo6vnM+IUMjdkJoPKba8KKEa8yqtgjbuK/is+5c/PprcP5nkn1VewoANwuK87ao8QA14Wh+Zk75A8qlF9mbVM3bXAKiz1cZM2dKBuDwQ9b1zV9uGFgRigXw058shXm+CFTukG6xZcUBaM8wFjAnRmHfqzIfTXJ9mBJHRudnNwvqYNbDJ366G+40qtjZLB598B6sn59WDtXfMR0YCsjCWeiVyTjmJzkxXH9YvJH1Wj/rGZTLSOZHYZjLHSizPzt2W8Kyv9eG5BaJxLnVVkNHDfKErVsM9Xu7/0E1+Qrp6IyjyQifh9jEbf5Mxlz+uBGlOpThD+AY7Z0FGdwj0VNsKJ9t2nuYyUO1WS9aYAI0Y+BHh+WCRzdIgkTcpvBySpS+eOvOKucoIekOAFTcXSsUoDYfs6y1ThkayiUlVThozHUJOk6jG054M7jJo95EtypcqvTauJrQ6SR87yrB9bb3JPERrsV2mZ6erBWMuqOUw4ZSYxsAb4HWb7QtlsHstLd7yefqwCOQ2HESzhgFuRUAERsLXx+GbEpFRansQhid+oAgKoZ3ilHVe58Ufef8dfF1SOFAg2/o9/WxhIT9VnosLT5FLMRDX3X4+BP4BDkGMvOFDpHMepML1vFDzbTqRpjD4hbz10q1orf/m1DJ7ZeCjxqZCYf45tcjV4HdiNblzLdXEqEtAoNdy+o80BFSdBleN9f5HB0Avi1elKLutHh5aVO6VT86fao0LVUWbXvY4rBCRTPGST6qETWzj/HkJ8JptvbU7jwGTwDqpBuW+/o7n2mL9npbtTRkDWfV5UpOadwRlHFBbaMWSco3DA2yrcNeQcCbev4U3Ua8Sl8f5yrQfCKCt4aNiF2KFkDvfx5uZ5q7Mi4DAKpufES/F8qihsZlONiaJRIH5lCD3IwCc4ldwwx6CIf7WrmpTFLPV7MY/36ny9FUxVcT0rehu88HWFpEzNWg4xQjF6WEMWUlyH665t/PBaWO5vwVy5jlJeKL2bREZVs6qe75WHzGlQT/z8I1ezHOZT6hHz1L0jn/3Ut3Y7sQpcz12LJBKJBFV1OihJEIbZveJfEJ8AzMY918hZirhF83nJ1OZ5STjJxN+QNT9qs24ScvGqQKnVOBDnfdn/DGVm56eOo3XWDAtdPJ4RdMtwUgQ/vYftgpM60vHTr4mszGbOctOW6kMiofd1BuJws1+LbA82WAMa6v7NnRE28Zoos5+p73l/lj52vuaTi19zsrQ+1qBmC8bENIhUeZ3x/CEUHMvR3Bjhcx94qoTNBEktZkFSx7fshSievMAy+iniKw7ACg/dWibXq7ZP+LiL37mYyfygq/QyhyUfO6qfBsfdbpFAGnGAcmpUbl9qBLiR4c9nYzbPI+rdcQHZqsTXLkY9cxiAR57ahGkg/MgZ2raxD0HUDqFv+k3XenqeK0KdyUNib62qYbEXhDiavG9pDIRd3p9cKrx2yitXAUqEWgLlq8RP4V4zqB4xxyGHXcqTL2Fputdeem25RuVBi3miUmG6m0Sp5mIQ8LVw2LoLVUF5wgGhFVeZRj5uMiG/4FcqL5YrQEsZxmyb6i1SofA5/H9XrSb1TkIAAFKw6E4XrZkrVHEUWtCDLp04As9Bci545EYX+HTBid43+bfnzzI9A2I1xsKd4QQVq0NxBvBqmSj1MeEZ4B60TasK9bySNTTQ5U65t5WA+K7cO3ESB/mB+yOlDq4UAtFSb3EETUPCuqV8NK8NuASAaADXVDcl13N5xxQgasqPBagVyUnoipsI0I2Y/gUxDf7wHpiXyIwkJ96+eo/vf5ZHuPwv9zQJ6eW3aUfHOd2mPlF0vBFGcrzrL+HPaFnuwbywLi7oH0O/VqrVWAvyMeV0+vMBknTBQmg6MCdgZ/zBNPUcrso3AuOHHylsSDRHODaz65Ufx36VyhSLHa/hqQ5awt4kV9/js5EwkdZyTsdMABXpOyQHzHnSiXoSOEpVvyjnGevyhELzgAy2dV0q8+sUs8gM+WlLfIZdf79sGhVZ0DzwmEUZhNlWcezNlvJo7oDO0GgXo5Rf7tuaUTfaT5YgrD0hWZ7pM+qeI6oSDfXMEyE1+FuaMF6pO+qoCF1Dn+B7UqRny9h5ys9yvEaik8FjfqhT+p2H5A8c49L1g41zPFB4oFVF6HfDoRfXeo+Ksq7MkeBIkA5bIpDHP7bxbmGnb4MflOiEMJ59cR5CHxf7MQImQOoCov0Xonwunlo0Wjqcbpte0VrWfpYLZjzU2F//3oD6eeRoRqhWlmvcCv0Q82ui0685hz2HtGWRw50OFWYS2MA5iddY3BZeQXPafzfN3NYk+NFYgs/eGmV/LP1+s3PPYls0u5HkM4hgUcQpHDj4hoqvrMhNEV+xxyhEuzNbMDxp30n9UTo7ZssCtBVbQG15bOQ49CLBpzwIcwNJrfZE1a9mC9lO5NaS3d1mGov5fwISPjYZ7WEqYN7AgTaUq0oVqT8ufjc9k0qXMF0/rw9pHJqHWHI3GTg8jIH1/PM2gEmkMHaEfrQdMrsuF0zTB2GQtWQzmdTUfrhd0jx07HrTf7sN/i2egoqQzJHYn9R41Pa8zHJwD2UAv4sMho7bYZ5rIppnpTbjAsHvj+sZgQCZwJPfH+kjE595tCNGCqmgiyJedVdswMvoFOgFegEdHKdmdSZoBnR2VKxwoT4rVAC3fAPO1mNvCbht11qvSnE95TuKbZ4D1JHT0QbpanTBzFMsellaB0O5wZHAG7Egfc/mUq/cKbP+xJ+ubvTEN2dHdTg4qzGwpuToLYUNsQJSMOA0M+qkzsKRaZKmR+I2uB9sqCyfEM/vaBsrszfqzwSJJMAOB7sp/zpkxqrWudhmuBRHRaccY2Cz9wIkmoHpe/4jD73DBLssVWyYh2ABbTyCoMuQFpl5+rp3Qlrc3o3n2mkEts5ZYgR9G8smXjrllGF7O5nVh4ydoFogK39CYCcTIlAAN60yGPQIK6eH2GGjRznAtspLD1X8Kxohr0pOErNgjS7RsUUy4BsvTunOPJU7uRWNijPf2YWlkZa89Bi3X4ftrPdW7WgJ6QOH2KfyURRKV4uUGYuku3I2x9ovtEkRysPp88s+T2WljXl6A1fbCiF9pjR5mVOlTyCEFntb6ld36ynvtZsfeUQw5+duuVCHJTelFIjNvHR2mw4noSR4z8gaPUBehVDDgLRV6g3SQgJRAGlHqYn54ufKCxdxUHkg8ZeG3Tn7ZE6CUSjv7uIIT0xXomii+bEC4LNkgduUPgo3qGC5CL7aBwm0dRaPim6CTzy1cEVn9fV7rGbb7H+rU+OVFXt/n5+W1qX6N3EZQ3wlFKsQ6xXfe6LbNZ509FN2Ufr7q+cJgUW107PU1/Z/C3ks/Fz/atfOc8yXjwDb8/GKClTib4yDQ3jijLc+mNADAKa5esaPLUMVpvtyBHN5ykW7NY/e/YJiIdjJbafivAH9X7racTCRuDxNUzGUmBTTmZPChmgl0yXqVmztHWKV/QP3N76lEdX9EUtRd6krKn14LOIvaNH40ceB+Rii4TfQAs4j5b+fs9aJHz+5OHgSLQxAbY2yjp25aRqGnDuqo9TBqZNjkUhvUiUqr+SRbGxYlTnMK/Hpy9V2T8MRpG+HJvH+vRTEJR/+VtPcMaYh36Vj0dXyyn7fijjMwlprf5Yrx+OpJ7Ez8ScAKw98sFW4dmyawI190vweF5gx4dFx0IWheCFKINdDzhLWz/nBtDeK4MwumR9Zln1s6MV2L+FBwzxbvmRvPEyz2LJyfz9klEhANrwkGCu0VgzaHG66J8eCjN2mPtzhZeXAP30Vyucc6dvtQ1Mc8pvKBFpJJvErzbCkE9peEqIB1+ZQbEik5Eyi/jdxy+rHMJ/i7gh54PXKOarC5VlYgI14Sc5D1KwnQbJi2Q8BMjhg16x/Sg8UKqi1A36DskDzdYhs/eGFiPb4XJG0IqmSpvNGNNVBUF72b1K+aG1i4++KpGq6RN7X+HIDDPAwTG+oY2qq47kUok3Br1eCMXCycljGRrhNnw/LYwuHZA/+3naBiN9f5oiocpeC2IrWL7LYjxCO5YbA0a4ZLTewVsSaNZS4vjQ1tQcU7ErqY08GWsQ+0F3snAq5BpgTEgDT4oXIqQf1gWwW7B2Qo01j05LeteXDFAn6MMpZLEQJOXnNZLDmBwGx88wVey6KAey4jO6Cym9cW9rIwYluj/50UE4lplNMe0uN8Vg+l3Xk7vG55haHe5aRaDAZPLVJK4Zwwm2yRzPa6FTlzenR5jlSvUuYI0IWrljRjOh+fX3QSQLDYMEU/05nmpQwwdf+x2bgiHMy84zPUj48nPJypLu0SVWkM59q/0JxawmjYNHb1zr9zocL2KFGmqJN1md9UQYoCfQy2bVEtQEAy4WyScviV1y1J27j3OGC5NGgQTxI2l1Y4lSLwn46rI2bT5su93aFaCo6JppMKem0/XWXWQW3SGDRkup5n6PvY1FydY4aZ2+EI46iyN2rzcaYZpEust4j1ZRVLF41kvlylcrz466hZ8QuDRJmbwMxZrHSE/nf5GzuInsTIjMSBdLnCgbGDNhhe+9HJdyJxwlJy45ejPw3S+Zzm2mcZOqaDKRkHhtP7rvQDmSrJWbZ/vu0w4+c5w2146vyVbeCpwAJaEq6Q6GHONPjCS9MqhEtVmFFOhfuSsjERLzb4DDJGFgougvv9/tEwFumXoaMTU9qf252aNoskMF8xYHHuLvd8ejPKRJ4hBP3uxeOJxXvLrobap/kPriM+raloidie2UDHdhJAIlWg+JyzFAIq8zPm9zrAPG2d7iwH96hhWOTyYWPitOmHb07C+taOHaj0GjlkJP8ZfUVxvIKhkOOHMmFYjh3YptaaSy1vsqjSripNUpkRYM4pJeJlyrDsAI8nEoy7mm1/nPFFU/ErJyPA0ZBV3Wm6hnkGzYh0u9Levz0LyIhPvGjWt21i9zbsIM8d/pRhd+SLCwpJzdn/zvLxOVEWJhGf4iVc6nWuLgo0gUBIhZ+LZQVpKtQgyd4LY6PypMVCKpIz/iiq8ZhOj6qwCxRLCF2ej7RDAmKcKWV1ZV06q8Rcw2WhzDO01m3Qv5zvisHvqM5BWMm3YDbCwRmdROb+eVWxxQWMxiyRWsaisqXe5z+K40ib2t9GHa66OxsgBumb9eNEoPmCf6c+D+TZwM09tpewle3cgPsMHNurml3Kblp3xpZ3d1vjsuxaF1/JuJoHuX/IW9aXXoU89tcdpUvs4e18fYe9dC5Ms2f6XVxZimeOymoAAjpN0sHujObrloIOIczch4rygyu9M6hEALPE8yTeovnSPR2vIuuVShSnLn0H8jOErs5+waJPY+me9btS7QoI8rBecUu/Br3YGyue/PH5Gbw3KhUSYjYYVGmojRK4WDF1aKHj3foz+R7ceO2bk/StMF5r2W30YURY1Ay34+Cn6hAc2cc8nzTvEEI2E5dbwr8nUAS0fMtajK+n4yMUwBgpmr4x1JCPJMd5p9uq79kuYjX26fNDpSj0PwIr5MsfYGRdYHRls9n7z0l4hy5Szr+SZcX/FXnTsQm2/pqtADYyxf9FXo09QnY1jV9TRozTfw6tHv5SlMKgIZVie+ibFOuO4vQilBVjHn/inTbBM5IK/a2SVxKDZZoKy5TcjXhlKJWKpIDuP/zia0V2iH7tWeFzbXhP20SoMtbUereFt+kvDU9S0uwUQJywcyrkS/a+AdrquIi4cml+gGocTjL3bPd/5a9NJ9KeoHzp9vNjnviFzVx+Jr+rXG5QPm6/3Tndt+RtTzNX5YdBuFwcHKxABnU1ZJqQ31vxOHUUBW4aFo/tYpWcDSFrc/pqRjTmphSlg3am3o50sNrZZve6fm98TckSM6opLqr2dYyBwHh4PL8tiMGf0zm5FqxN7FiFJxYOK7KpIsoZnUwdVmQMHe7UBIYn5tY6UsATUdTDFsiFnRumcdA5pFcWqwvZm5PZXbsQxVNGSKoLHt/B50HpsICPNNP/PuxSB1m0og/0R67FF8jsALM83FKHfoldwo5WuAwusj058qd6ww+hwWPOLwrU1Ttm33VQEGuKmja2qx8jn7aaiwGJ98ZQ3bEEvimzrsyfWZ6mzU9opp8Y60uO4UVU4efbu9sP2bIC9ZKq5ZI5CAwgdQH2Ii4peP1InNTZDWBa8g5ypkFeyxizFrjIj/DgPRATeuDogQHQTn9+LwDugI2I8AONYnZpi3U7GuoX1ytML2uv/EzPfvq9ffvmbGjhNlj613n/gdtWI8jkpeRXraGivbjwYeGJD7c4Cgv2Wvb4jsTGOI0wh4NdIn9e6SDPKlnWo7oSWHC1XbIsP5Hpa8mPLtCW2CROwVdb8fsllQYg4yi30+5Q25xOclpRnxrXVNeUDjwLqjLJaw+ZH6zT0iIpp+z01ZX0olS9R0k++g31yLXjcnI4qhgELNvBBvKn3qgZC0yTEgyY8PNw1NJU0f6YQq5lfJUf3eD0IEr2coevMneIihJ2CnfokirDFbyL81o/Lc/ayRnf1kci8eOA1GwC63Nq9cjUqLnSZ05kNZ0zOFUGBX+OKpDT+zLX+CSWe9gYDR5V5QGieXAOI0CT3zGI7zPF3qS7tJu6uyiFkOsxCSfc+VLWLBgwu+sfZ7bfXF+yt+4Ak8rj2uNYfoSxahhV9f+l8ziluerKCPYV6J6Kqb5jQZ1VRR6w9H/wW7qhLEIYMSRnSaiCyWcQLwj4Gbu13KuYoWTzwDCf129IXVflFjpVFVz+FdZ35V3QRkQytaW/66TW98CCI9+l3sTmChYKIpFS2XeXB94cFD2gRzHddiXrwhzXXEAya74vKgISU4ExTTElvwVkgkRhqZotd3Ywh/YDAyi8hrcTheo8vNRhK1DnpZSMSyR3fB/IwMfnbJwxZn7XAbKWYSE821FWdyUdX6iKyCcikGfud7Oi8P7EgepxEl06WmJAPxOrobKF9FV9RjDE1KBkg7q8dCKr8QD3SDpt3m8LbPAqi/cTByyBzucRwip3EWDGGR+YceCYP4pFhnZpOiJPtJUr3YqyeVsMX9mx6WgLIJObGSIqdJ6HNGRh7Rp2pahgQp3tgyTHGoVxA3RVqI6q1ftRoFZwBeRikHPfGDksqS+Myx1OWNj9/YDk0f53M4VRUDlu0mqmE3gd05pvkhBNynMT6Kiqqg44imjJ/v7G9n/CDmjJhRKHIwDQEzfLFbRvlp5ne7KCQwb3XkhSDLyDpQde1Oyb7kTCKm3JtgZuE65EmFk44xXi06cyA8oH/LF+jkjgfYaI3pCh+szQqYCT5dhvgiOxbYVA7T6p5dl8IRuLgWzOnC12t/Dii1JabMSXOyksRUjMd1BGIcxTDjwCc5UX8AMAj4fNlUlC7bNeCT94NmGZ6WzMXuTplIwh2dI2Ys9h8Ez9UDeNvMQGOZiINoLs52Xikz2vjJoB0OhOdTzboDZ0VT3LUNHJvxdF2tRD8PFTJkz1HNT7jEvpO+C3UhcPGJM9rvSSXD5t4IJl2IdvlrxdcHGXj+tnlW0MdKYsXp6THTOvvWDb43bT0Q9S2Pax3bCWwr47VNz6oB96WZncV7oxaBRdSa0dB+Tbouk32E0VibKSsQ+/z62QzGOZpbTDqxd0N8nckSKsepe7IVsX6KT3I8GAHCxzcNR2QYCuDD12C5vRaNm+wGE6RbmNDeCB1AHhul12/oI+PVRL4YyDE7TvIFkFl+byVlxZ6vZOO6pwExofYwp1rEXxVL0YSINn1MSq9Cfml98NGY+glVn76wF4lNGLPycT2RydHYxn3ulcbaXOe5xtHwDudopGB2z3M5HAE0Ng1rtWQbpiqjmRDaFwGFj/XKoFH3dY/i1rbKGJx1zaiTGcTBJPkD5Pxh6ufjDXmgpfq9n4x53j4DjDKUR0EeA1/wm0BDGN/Y+1uBp1BkDUFgLr6E6WhEbOV3H8Alx5122orZb113T3DPREaVI6o/5b78yMs7vkpa0oxsdB3H7zp9JJZQWH4+QX3FGe80yM2xnMgaXZ12jb7rZ59IKIHII/vy9FYuq8YHBCV3IUDy6tB80bZmsUbMjbcsXdSh6qYqtwMPQiU24N1x4s2d0T4U69Rjg0828TSg9EslGIVrtS2LWF/tIArto51S8QQRjgfZ2KIxd1aTC/PVDNWhvmpB4fXHhdvDRGTi2ONLj00jGPebD9ppAXbiCHDedXcoFQhkfvfSy+n6QH7kTxZ9oXALLyvO+9yo0CjFizLVuIn/XGdFBwC8nfUjgJ7Qh8oi+Iqjin0pwDB9MwKyEx1m8+uTgfAV54Dnf7XcQFGUGDB57ztEgn5fT5WdnSJu3PvSVnoE0+qtUwR4BLpH3YWuCHhS1nU0EUoeDXC4dwL0HMKEoVS9sff8MiaTQkuBGswBNlwWeBQLek4WPNQR16HY7ZebLM8Nv4f3wJ9fh2Tsr7cofJZYAO5ztJhH0hwp/Sm5mC5+mHwMQ7odQ6MlBqHKmROa5HtcNL3WM4ltWgMeMloxid22V57cMWgNilGkValZKqaERIDntNKwHNp/fomhwvoRPJFGTeUGTjJg4uwGftoXJoEDbMjfaG1irriJPw3pZL9Mjmoi2KA2WBJv6K4wF2hZ0mCj76rYVA5xq1gPua8ukkuRofhpiJ0GjkukejcTouxynOYrhJTJ+gwEDRa0Sma0vI5d6TtaLCsePQ467iRhGUV86RJKTJ37AZf0vNfj/RjqAPPJiGjxz2n4heE32OpqJadFUxMB66xDun8aWspicMRTMTZd0mAQpvOMCH57xl0reHvdgPF0lEJaU0BRI0JLW8d/nzuffB3NazcVv5ZyL/q7C4JRktu+oL5+MyH45RFU8PbGQ05Fa5fzRADw67VsIRE/FkayJtW37sHyN0V+qHUfPVo9Sk0Djxz2vJDzMI/4AwwJuse/45MZxW/IWg4BxV8eDPe06xKN73T3kT4c2+lIm+wlT38E0luLjqBO6knun/I44VJW66lIrbNh8P5dIYiVtaZeEo+PhsB0Fn+Anxv1pYCIQLjqnbUMepiqLTtnl1MKTPO+CDNYQMSAx9kmP02LhoQ4QenwgTJRhpq2ih/qNBbDJz4gJTJ2a5qUG5rr0DOrQHhRrgsVp3mLnihiHlbavEeWf5v57NOAPt7dUFmSWdl7u0FzAX+w7ORvrLry48ecU72ol6Qi6eCsbN/GIbmI9JzRbEzRw4zQpTqDKrohcuC7fAhokuqZHBD5LGSTiwDcRG7qtuwXYpxQjgQTCLODBtkkdZqtlp5/mkwyH3sXkRGXaWnC0ylLor5XHkoHmvwzSr98gliNC8KPVkIlqlbKek8qseJz5I7f9LPnMM5a1+/kGF70PryTz5CkiLZVN1k1LvZGxeXDJPeEVQWXkelnWSz2vD4kCBTrTVZmWK/RzjXvB/xql/fIyrFFBH1qnmXBdLZZR+u0ln1updRTFNVpN/jhorBGXunAUb38sGCDYQ1KHw0PdjmaZwS02fUKId9q690X01qXS/V8Et4eKyiUrm+wkXMsB3NhpxezQOV3pVIApB8MvExKAU2RL6/0GmcKZEFimGx4uQF53rNF7da2QoTdj2P884YPRXfm+PmdrdvY7SfxJOp5pp+NhJJ+fHIayukajgcteapmfk1jPTL+WCN4lVAUSeL9WX/fRV2guSI7L4DKZr3pz+Kj8mJ3J17rL3AjpsiGbU/jTJ7D82bg2Wysh+28WIT0fVIvisKH8IGdBdBgCO8NP8YWChZSWr8gO8XwiKP2iNsM4jvSfxxPBnadhzYqfZ9fEb6lFBeR9/WNO0jlRd9TFpMNNyeQT5nXrG5DxnaeLvvCosu2si1RuCNAZ83FlKdSFZA+6HTMnC+hoqBUcWYrxJhKoMIn/OySaJFJUzSAjFZ2ZEziBvaFOvsTEyyBiqu0GTNf3WtmXawXrWdmbLfMfm8fRpBqMBbEcztewqPbWN0z3DX2Qweq0ODcXnDA4J7oIaPEz7OvOrygrflp60QpNm7NWKmkKZsjaIN0R16Q4uqmtYjzmeRPdfO33GttNGB5bsLJUpxS59cHOMgBavWAJp0cgRQbeIwgv8p94GuKLPhnfFuNPKiuhFOxnuw0l4jgh6uCe9DNk2wq6PIprKr5GiITrPwER4L37GfpmC5paY2xdrlxC0hMnK/FehijndVSUNGCo/7XVRVsZB9W2sHn7W8SiRlLWkpBa8rKBOts2YwYZjFEULllbS7lhDp1bEkut7K19sPrwYriFyEnnpdLz6A8fizLXdq/MF2TvIPli1bmmQEGSqlpU9u4ofwxZE9n4EoPwmXhZdr2QBqQWqn6EmJ+Tv6sKesbXovE7W1FtkP/i2HZ49aRv6bub8XXzhU29UWQlP5inYdV6zD1CWziC3hrDObcTouY5BfnexEr66pW42iufpWg8Qyr8AFmDHzsYxbEuThVS4nJzmPV5hZ4ag0f1qCMdc6JuQkDPCHmojfoXdqlQeajWk62VSnXMQYkiJp7yz1KRv3voePUk86HV0FYPctQpJY7an4wupqGcSZ/K14lJVmp2fda1FB2OPJwEH/8mE5CrWJFreSrXGei/k17ovQQQjQHSEWhdLt1WBmrh99F0mubR9LHy9gkFEXO0S4gmnDEJLG+QCSz2EIakWHSLm6lyseWFfULZcYX6Wgin/TX4LF2s569J2N05iAEiWvnpZu/xNJRGskS486VRMTc9lJ/i8+9V+FcqXY4n/S1jJ+AuNmy6BD9cGC1h8C8w29l1fZaXZJk1fyiztH5/X72A93Qw49DnRgEcB7VHL2xW4LAkqqMulN0R62O7dPw7efy4ARb0G3/8ca+y9QzVEoUqK8gxA5dlUQKbVZ59Tfo2mW0r96CS3zW0xYDeLhX1ZhePvcXDpaf3GiqXM6XaBNq/zMtyu7eBkPR1hhw+laHwfAH8xXzoYUsUclET4Sz1TU/i4hfm7QO38a3SjiMiJThqNYj1g7PR7A+lysPCbs1XASSv/ZS+kDeIuK894fjCAHE9/cYehD0J/f9WGubxcS+aAxo5i+l7/INk159oKGBF58kbkkjHP4e0Ruh/Iu+rrZNTasQ8+lsqBfdGmUV4JwX5leHP3c9gWSqVMLhEESlQM58ykc/7aoTFNitcVyF69VPpUjnlf6ZM11k1cfVOsSe5ymUinHZBTNPp4Kwska63xGEVi6PFyYisr4p0GzfyoJeKamYt9mmHDo8/KVTPADXtyr7MMVcO/7KWIbsw+fT4XbJ4ZY3NL1XEBZetT+cdqDX/koYfwROMsJ3IOBobMFjoNvmaycE6gxWybMavhIUBYPKblS2ZLp6Tvj854km0LNjm128tF+px6D8xSGZY4Q+oCz9QBv+8euoXVDtqqk7LvjVJFdWfF6orBLlKFpQ/U2fCqdcLjOgWuyQ6I2Vdpzeq4zIvw3P/cEmt0xDIPr8AJFb6kQv6oEFAF/4bxnUZ9DBXdEP8ObWIPWqfKR6nmMnZSU+G7KU6E2QG6wNqCSJiE0lBfXDw1bSv9Gx2VOJF4cchjaeELgBTzhpJCOcD8twu2y90smmpUb9JAFuQQkBSdtyP/C6mN7Xq9CV1Tve50RyD8nvYURldZ5qVSxyEvHgQkD4V8RBrCZyV9CmcOqaAnueYosxaEieKfcTMPA0bdXrYvQj1TDcI/22f3DM0nCq75tEY5eKt0GsHt+Y20MtynPxOioXGRdNTU52El2+yWx465mytWzNGqjghXF+KWFF98/lF/6u7Qsg4YZzg1DiXaLuZ9sVThKgO8LoEwAEz/1pfrJGjhHDF93muRfhQBiyUpvktErY8MMnO6mqnvPH+Syh3Zhn2sqNEAviD+wmkhK5HrfviN7i5dDTHgkxOK1vrlGK3TqNDQoU7XUW5gtqVz4aWjKrqzN1+336FNf0dIEn6yfJbn8TXj9IC0Nqy8E4A/U5WDpxn46uv1bS6Wb2K5vS9Bc/5Bbv4563wXe0AvgLgVmr/Q1Xzp3LxfmmSEf7e/kMyrDDH8MTzg/IvYnUe3tsxujy91BqZOQetptGTggqY/eL7Dgp3r2HYsqrw3d2TeAk0aO6HXwDoeXCDtAR3PbWlmaNd+Jn+XHjOxrqhR5H3SOgt1vk0lthFa0qgxngF1Cdg/LWRTLet93/fBN1ufIjchc983CU4zhE3hwQdvJBx19ukNaFoXkZ3UScmbHrwYpZOH+fo7C/rmF/nT6JdXk350P6XfMFsNc5K4f4OydMCDczm2+AjwV38A7Pr77466XfDEVj7VdQ+EUPmBaQmoMM0suXh0yh6POcrUJFELwSzPWB7f2KSyVYLFctMvewZX2WHNDiA0vKPZu4+N7IOf9GoUDUrgGbA2vHQEUlGCXT7xN7tgzVlzdJSjdDiqSO2mTcDFhcLfLhSZSs9B/w88V3ZAuIJFz1rLdalsPa9g5cOjgO0qk/enq6SBSXlUmVni3lSEAZ7Ol6adbRyK/r21O02s/oMj05X2QmLmnuhSx+0B4XUZ0N7eDkAaC8qcpLMHRWFnH9PEN5NKh5+REOaz/HJymhGiqBk1PXnSmJ17FOL/ky4TYEBcSoF6nmQYzN0tyPSozd34K5KgGHsV4ea6LXonmbmoXID0ITWWLqXsm0hokKgvd21gfT2VwAxkivLf3DvKduEVNn+uu86iYIXk71hVsEO8x+Fn+qnS21GOxWQAxB6hbycYGPd39dOgGu7xQ7OJwdstCY7LDkCTm2FF7mEbCYm82tUtEA+gbF5gx9Ke5vnnbZK98IxWyF7YIgVb++HGWfY73OmiWDAIWZ6hgD4PAOQH6AQuu+vTFKqB8td6cmV9cmRDlinvUbZioyXNdTUCqTsDairiCZ/G/vjDTjddVRg/70Vtu4s3miDOJ5BDG8ttvEUWUNIhe1wF6RlS9Qgc48EjHh4D9K7bdXEhU30ocGrDjbdASpNKkf9jQiJ9LcEk98lXl843iJ6hoK05FPk8eRaQA4dN7ecJgd2nw3ZQMN242foiT6PX6LRXODeBk6G5AM0m8uFJaOSG6dxxSIkuqOOsfHbs3bBOiD9wLP4ubWaTXevLqOshwTX/htJlaXT28bRK/T2z5boYd9chQU+2j16Lf4kUEtuCfYjgc6kx/ZUHUJ/1k/+snBUoG16xSAJglVeFWJ89cbeEdxcE+GliDPLhz4paL5uYEchn0TxmEgP1jwlX73WET5TAHRxNluctX3jnwKVYTAIGEZ04dqieREm614l9/iLWjeFH/S5nj8Fq3dPJ9fTIgbOr+WANAOyCsFQo63uRbzaqPysF8LVjuyXr3DLSiPcjhjVajZEqrPi7i/HmFqygWZFEtnWTN8VIsZ6ouZVYTU3E1c59QTZSycu5/bYwwhO8Q13C2T6JnObD8fzs8C0Xd0SXnfXvEWGwY52m316s6PAxo/R2aWvaEJArw+bE+4+QBHHposPx41sVie68kP4pqZtVoZ+z5WpqzPQ5Wr0XC1U/KM3XqjOA3bE6kBNWHILETKtZcP5kAwDYu5lPgrQboFYsrhsUwqLVrkE9yr1bnqhl34PUkaG+v9bY63+UvhRvUFefcuqzjMHbwL8x1NRb+KBAmkmWVIjLpGFnKsPsp/vqXECCcqImpaJXEMYsAY5OEZFZPl3MXms/78qsGGPmGtlANlzGKus1ZHGk5nf8urOnfsiARLvvknCjkOk/XQAgJK3uuGrE7AQtDcno46IkcfeLQcYhCYyxyyFS2wKKp9z35fHOVQIjmRFw7j2woV8bNoPjTjPyh5W2ziwEcFmmgsp7mGwjo4Zxj208NPY8/tCwNU68K/J5fOXQHsby6xxcCrxY3i5qqWwwYnpPuykr7KRceVXV5xHVhPZQtTBKWIdu5mGvw9WJwDFs+GnsZQWUhoqKdLNOdW3V/ofbaLBW1yH9qI2NxnmVY2+o2S27ICIWg1mhv5viPQEPHB0h9ZysMLgZRI84a8VNgxOoHlKxBuao2sAENxRwZ6uDrcW+jeTsVapAcXrQax1x0ay+x+WK4hFWUnTV+rhDQm9lXOYbw37ya3BcLVsmXRUwhe1LagKtNYYAo7CrPKxhF0usNHEhedMCEANX2bxkQuIiVJWlBba+hUYDTv1048mcBCqFyw20Okmy12G99AYJtGJDqrTJSQUcdORz6Hz0XQ6XRXg+EtlUkYp7S3feN88CNkI5GJ8SBkC7uS8yR/jSWTA0u4N3t2cezscPB3u+X4i3kigGZ6rXrOI/0A0uVcK7ABC6mCVNlljJ6Ak7PIEBqlJUbsW2n7mDcum1XSmBMua0C4wZSdgpWKPtqNtB6FFtMBQH/FxbfEgDol6p//+Keou3yI+/yff/+TjsOQp1ue/dc6dvtWj8N/xWU+bP853e+OaxVDKPbuBmEonKbfb5HD4DdJEQxMkCIjkbQoEpRMipRAkeKbEcS7WcBoDGNwDidInMQolGNp/s9///d//DMt4/Eed3g3//2//lnyOPv3/znWv/9/J/G//+OfJa3fU/j+J/h3Rt1evhtLvPyrHbP7X+e//t+b//V/3/y3271uef9f72v/UwQZowAIw1D0Lp3Fxc3LlGJjKUQTklRdvLupCG7hkZ//iMFlYd4b4hAsFe3VC3FFsqjWciVf/wXeXnXEdIJExmQryeYgAyP1p1S/WSR9TR49QAykm/qkHb+24xTuB2CsEF0/NgEA -->
