---
name: "rar-kody-w-copilot-studio-deploy"
description: "Deploys Copilot Studio agents into Dataverse four ways: REST ImportSolutionAsync, the pac CLI pipeline, the quality-gated FACTORY chain, or the NEW-experience MCP shape (BlastBox two-solution: inline-MCP connector + new-generation connected agents, channel-less parents, publish-verified)."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/copilot_studio_deploy_agent", "rar_sha256": "9c15148dcff8ac706a3a49a941dc42e3b915a8e9cb0a6b8a147b0a3a60308153", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.2.0", "author": "kody-w", "tags": ["copilot-studio", "deploy", "dataverse", "power-platform", "pac", "import-solution", "destructive", "assimilated", "factory", "quality-gate", "synthetic-data", "pipeline", "mcp", "new-shape", "blastbox", "connected-agents"]}
---

Copilot Studio Deploy (assimilated) — push forged CS bundles into Dataverse.

Consolidates copilot_studio_deploy (REST ImportSolutionAsync) and rapp2mcs_factory
(pac-CLI analyze->normalize->package->deploy) into one deploy surface. Each source
agent's real logic is embedded verbatim as an internal engine; a single dispatcher
routes by `engine`. Destructive imports are confirm-gated; creds come from
local.settings.json / environment, never hardcoded.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "rest: auth_test|inspect_env|package|plan_deploy|deploy|one_shot ; pac: scan|pipeline|analyze|normalize|package|deploy.",
      "type": "string"
    },
    "confirm": {
      "description": "Required true for the DESTRUCTIVE import/deploy step.",
      "type": "boolean"
    },
    "engine": {
      "description": "rest = REST ImportSolutionAsync (service principal); pac = pac-CLI end-to-end pipeline; factory = quality-gated agent.py -> RAPP pipeline chain (SYNTHETIC_DATA seeds, connector hygiene, verified deploy; modes check/scaffold); mcp = NEW Copilot Studio experience (BlastBox two-solution MCP shape: inline-MCP connector + new-generation cliagent parent/connected child, channel-less, publish-verified). actions generate|deploy|verify.",
      "enum": [
        "rest",
        "pac",
        "factory",
        "mcp",
        "help"
      ],
      "type": "string"
    },
    "environment": {
      "description": "pac engine: target Dataverse environment URL.",
      "type": "string"
    },
    "forge_dir": {
      "description": "rest engine: directory of forge output YAMLs to package.",
      "type": "string"
    },
    "input_path": {
      "description": "pac engine: brainstem agents/ dir or blueprint.",
      "type": "string"
    },
    "output_dir": {
      "description": "Where to write packaged solution artifacts.",
      "type": "string"
    },
    "package_zip": {
      "description": "rest engine: path to a prebuilt .solution.zip.",
      "type": "string"
    },
    "swarm_name": {
      "description": "Swarm/agent set to package + deploy.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `copilot_studio_deploy_agent.py` and embedded as the fenced Python below (sha256 9c15148dcff8ac70…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `copilot_studio_deploy_agent.py` first:

```bash
python3 copilot_studio_deploy_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 copilot_studio_deploy_agent.py   # or on stdin
python3 copilot_studio_deploy_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/copilot_studio_deploy_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/copilot_studio_deploy_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/copilot_studio_deploy_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Copilot Studio Deploy (assimilated) — push forged CS bundles into Dataverse.\n\nConsolidates copilot_studio_deploy (REST ImportSolutionAsync) and rapp2mcs_factory\n(pac-CLI analyze->normalize->package->deploy) into one deploy surface. Each source\nagent's real logic is embedded verbatim as an internal engine; a single dispatcher\nroutes by `engine`. Destructive imports are confirm-gated; creds come from\nlocal.settings.json / environment, never hardcoded."""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/copilot_studio_deploy_agent",
    "version": "1.2.0",
    "display_name": "CopilotStudioDeploy",
    "description": "Deploys Copilot Studio agents into Dataverse four ways: REST ImportSolutionAsync, the pac CLI pipeline, the quality-gated FACTORY chain, or the NEW-experience MCP shape (BlastBox two-solution: inline-MCP connector + new-generation connected agents, channel-less parents, publish-verified).",
    "author": "kody-w",
    "tags": ["copilot-studio", "deploy", "dataverse", "power-platform", "pac", "import-solution", "destructive", "assimilated", "factory", "quality-gate", "synthetic-data", "pipeline", "mcp", "new-shape", "blastbox", "connected-agents"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}

from pathlib import Path
import base64 as _b64
import glob
import importlib.util
import gzip as _gz
import io as _io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile as _tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
import zipfile
import zipfile as _zipfile

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # pragma: no cover
    try:
        from basic_agent import BasicAgent
    except ImportError:
        class BasicAgent:  # type: ignore
            def __init__(self, name=None, metadata=None):
                self.name = name
                self.metadata = metadata


class _EngineBase:
    """Plain shim so the embedded source-agent engines don't need BasicAgent.
    Each engine sets self.name/self.metadata in its own __init__; we just absorb
    the super().__init__(...) call without side effects."""
    def __init__(self, *args, **kwargs):
        if args:
            self.name = getattr(self, "name", args[0])


# ============================================================================
# Embedded engines — REAL logic ported verbatim from the source agents
# ============================================================================
_TOKEN_CACHE = {"token": None, "expires_at": 0, "resource": None, "tenant": None}

def _redact(s, keep=4):
    if not isinstance(s, str) or not s:
        return s
    if len(s) <= keep + 4:
        return "***"
    return s[:keep] + "…(" + str(len(s)) + " chars)"

def _brainstem_dir():
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.dirname(here)

def _read_local_settings():
    """Read local.settings.json next to brainstem.py. Returns (settings_dict, path)."""
    candidate = os.path.join(_brainstem_dir(), "local.settings.json")
    if not os.path.exists(candidate):
        return None, candidate
    with open(candidate) as f:
        raw = json.load(f)
    return raw.get("Values", {}), candidate

def _normalize_resource(url):
    """Trim trailing slash + ensure scheme. Dataverse expects bare base url
    for /.default scope and for API calls."""
    if not url:
        return ""
    url = url.strip().rstrip("/")
    if not url.startswith("http"):
        url = "https://" + url
    return url

def _settings_summary(values):
    """Public-facing summary that NEVER includes secret values."""
    return {
        "tenant_id":        _redact(values.get("DYNAMICS_365_TENANT_ID", ""), keep=8),
        "client_id":        _redact(values.get("DYNAMICS_365_CLIENT_ID", ""), keep=8),
        "client_secret":    "<REDACTED>" if values.get("DYNAMICS_365_CLIENT_SECRET") else "<MISSING>",
        "resource":         _normalize_resource(values.get("DYNAMICS_365_RESOURCE", "")),
        "use_dynamics":     values.get("USE_DYNAMICS_STORAGE"),
    }

def _acquire_token(values):
    """Client-credentials grant. Returns (token, expires_at_epoch).
    Caches in-memory until 60s before expiry."""
    tenant   = values.get("DYNAMICS_365_TENANT_ID", "").strip()
    client_id = values.get("DYNAMICS_365_CLIENT_ID", "").strip()
    secret   = values.get("DYNAMICS_365_CLIENT_SECRET", "").strip()
    resource = _normalize_resource(values.get("DYNAMICS_365_RESOURCE", ""))

    missing = [k for k, v in [("DYNAMICS_365_TENANT_ID", tenant),
                              ("DYNAMICS_365_CLIENT_ID", client_id),
                              ("DYNAMICS_365_CLIENT_SECRET", secret),
                              ("DYNAMICS_365_RESOURCE", resource)] if not v]
    if missing:
        raise RuntimeError(f"local.settings.json is missing: {missing}")

    now = time.time()
    if (_TOKEN_CACHE["token"]
            and _TOKEN_CACHE["resource"] == resource
            and _TOKEN_CACHE["tenant"] == tenant
            and _TOKEN_CACHE["expires_at"] - 60 > now):
        return _TOKEN_CACHE["token"], _TOKEN_CACHE["expires_at"]

    url = f"https://login.microsoftonline.com/{tenant}/oauth2/v2.0/token"
    body = urllib.parse.urlencode({
        "grant_type":    "client_credentials",
        "client_id":     client_id,
        "client_secret": secret,
        "scope":         f"{resource}/.default",
    }).encode("utf-8")
    req = urllib.request.Request(url, data=body, method="POST",
                                 headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            data = json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            err_body = e.read().decode("utf-8", errors="replace")
        except Exception:
            err_body = ""
        # Surface AAD error code/description but never echo the secret
        try:
            err_json = json.loads(err_body)
            description = err_json.get("error_description", err_body)[:600]
            code = err_json.get("error", "http_error")
        except Exception:
            description = err_body[:600]
            code = "http_error"
        raise RuntimeError(f"AAD token error [{code}]: {description}")
    token = data["access_token"]
    expires_at = now + int(data.get("expires_in", 3600))
    _TOKEN_CACHE.update({"token": token, "expires_at": expires_at,
                         "resource": resource, "tenant": tenant})
    return token, expires_at

def _dataverse_get(values, rel_path, query=""):
    token, _ = _acquire_token(values)
    resource = _normalize_resource(values.get("DYNAMICS_365_RESOURCE", ""))
    # OData query strings often contain spaces (e.g. 'eq true') — quote them
    # while leaving OData syntax characters intact.
    if query:
        prefix = "?" if query.startswith("?") else ""
        q = query[1:] if prefix else query
        query = prefix + urllib.parse.quote(q, safe="$=&,()'/.: ").replace(" ", "%20")
    url = f"{resource}/api/data/v9.2/{rel_path.lstrip('/')}{query}"
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {token}",
        "Accept": "application/json",
        "OData-MaxVersion": "4.0",
        "OData-Version": "4.0",
    })
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.loads(r.read().decode("utf-8")), r.status
    except urllib.error.HTTPError as e:
        try:
            err_body = e.read().decode("utf-8", errors="replace")
        except Exception:
            err_body = ""
        return {"error": err_body[:1000], "status": e.code}, e.code

def _dataverse_post(values, rel_path, payload):
    token, _ = _acquire_token(values)
    resource = _normalize_resource(values.get("DYNAMICS_365_RESOURCE", ""))
    url = f"{resource}/api/data/v9.2/{rel_path.lstrip('/')}"
    body = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
        "Accept": "application/json",
        "OData-MaxVersion": "4.0",
        "OData-Version": "4.0",
    })
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            text = r.read().decode("utf-8")
            try:
                return json.loads(text) if text else {}, r.status
            except Exception:
                return {"raw": text}, r.status
    except urllib.error.HTTPError as e:
        try:
            err_body = e.read().decode("utf-8", errors="replace")
        except Exception:
            err_body = ""
        return {"error": err_body[:1000], "status": e.code}, e.code

def _find_t3_template():
    """The canonical CS solution shape we clone from. The Tier 3 zip in
    installer/ exported cleanly from CS once and is our ground truth for
    layout (botcomponents/, solution.xml shape, [Content_Types].xml)."""
    repo_root = os.path.dirname(_brainstem_dir())
    candidates = sorted(glob.glob(
        os.path.join(repo_root, "installer", "MSFTAIBASMultiAgentCopilot_*.zip")))
    return candidates[-1] if candidates else None

def _action_auth_test():
    values, settings_path = _read_local_settings()
    if values is None:
        return {"status": "error",
                "message": f"local.settings.json not found at {settings_path}. "
                           f"Place your Tier 2 settings file in rapp_brainstem/."}

    summary = _settings_summary(values)
    try:
        token, exp = _acquire_token(values)
    except Exception as e:
        return {"status": "error", "stage": "token",
                "message": str(e), "settings": summary}

    who, code = _dataverse_get(values, "WhoAmI")
    if code != 200:
        return {"status": "error", "stage": "whoami",
                "message": f"Dataverse WhoAmI failed: HTTP {code} — "
                           f"{(who or {}).get('error', '')[:300]}",
                "settings": summary,
                "hint": ("Token acquired but WhoAmI rejected. The SPN is "
                         "not registered as an Application User in this "
                         "Dataverse env, OR lacks a security role. Open "
                         "Power Platform Admin Center → Environments → "
                         "<env> → Settings → Users → Application Users → "
                         "+New app user, pick the SPN's app id, assign it "
                         "the System Customizer (or Solution Importer) role.")}

    return {
        "status": "ok",
        "action": "auth_test",
        "settings": summary,
        "token_expires_at_epoch": exp,
        "token_lifetime_sec": int(exp - time.time()),
        "whoami": who,
        "message": (
            f"SPN authenticated against {summary['resource']}. "
            f"BusinessUnitId={who.get('BusinessUnitId')}, "
            f"UserId={who.get('UserId')}, "
            f"OrganizationId={who.get('OrganizationId')}. "
            f"Token valid for {int(exp - time.time())}s."
        ),
    }

def _action_inspect_env():
    values, _ = _read_local_settings()
    if values is None:
        return {"status": "error",
                "message": "local.settings.json missing — run auth_test first."}

    # Solutions (publisher prefix is what we'll use for new components)
    solutions, code1 = _dataverse_get(
        values, "solutions",
        query="?$select=uniquename,friendlyname,version,ismanaged,publisherid"
              "&$expand=publisherid($select=uniquename,customizationprefix)"
              "&$filter=isvisible eq true&$top=50")
    if code1 != 200:
        return {"status": "error", "stage": "solutions",
                "message": f"List solutions failed: HTTP {code1}",
                "raw": solutions}

    # Existing bots in the env (so user sees what they're deploying alongside)
    bots, code2 = _dataverse_get(
        values, "bots",
        query="?$select=name,schemaname,solutionid,statecode&$top=50")

    # Publishers — useful to see prefixes available
    publishers, code3 = _dataverse_get(
        values, "publishers",
        query="?$select=uniquename,customizationprefix,friendlyname&$top=50")

    return {
        "status": "ok",
        "action": "inspect_env",
        "solutions_count": len(solutions.get("value", []))
            if isinstance(solutions, dict) else None,
        "solutions_sample": [
            {"uniquename": s.get("uniquename"),
             "friendlyname": s.get("friendlyname"),
             "version": s.get("version"),
             "managed": s.get("ismanaged"),
             "publisher": (s.get("publisherid") or {}).get("uniquename"),
             "prefix": (s.get("publisherid") or {}).get("customizationprefix")}
            for s in (solutions.get("value", [])[:20]
                      if isinstance(solutions, dict) else [])
        ],
        "bots_count": len(bots.get("value", []))
            if isinstance(bots, dict) and code2 == 200 else None,
        "bots_sample": [
            {"name": b.get("name"),
             "schemaname": b.get("schemaname"),
             "statecode": b.get("statecode")}
            for b in (bots.get("value", [])[:20]
                      if isinstance(bots, dict) and code2 == 200 else [])
        ],
        "publishers_sample": [
            {"uniquename": p.get("uniquename"),
             "prefix": p.get("customizationprefix"),
             "friendlyname": p.get("friendlyname")}
            for p in (publishers.get("value", [])[:20]
                      if isinstance(publishers, dict) and code3 == 200 else [])
        ],
    }

def _action_package(forge_dir, solution_unique_name, publisher_unique_name,
                     publisher_prefix, version):
    """Build a Power Platform solution zip from a forge output dir.

    Strategy: clone the Tier-3 zip's structure (solution.xml + customizations.xml
    + [Content_Types].xml + botcomponents/ layout), then swap the bot data
    files with our forged YAMLs. The schemanames are remapped to use the
    user-provided publisher prefix.

    NOTE: This is best-effort. Microsoft's Copilot Studio import has internal
    validators that may reject hand-crafted bundles that diverge from what
    its own export emits. The plan_deploy action surfaces the file diff so
    the user sees exactly what's about to be sent BEFORE deploy is called."""
    if not os.path.isdir(forge_dir):
        return {"status": "error",
                "message": f"forge_dir not found: {forge_dir}. "
                           f"Run CopilotStudioForge.forge first."}

    template = _find_t3_template()
    if not template:
        return {"status": "error",
                "message": "No Tier-3 template found in installer/. "
                           "Place an exported CS solution zip there first."}

    # Stage workspace
    out_root = os.path.join(_brainstem_dir(), ".brainstem_data", "packaged")
    os.makedirs(out_root, exist_ok=True)
    pkg_id = f"{solution_unique_name}-{int(time.time())}"
    stage = os.path.join(out_root, pkg_id)
    os.makedirs(stage, exist_ok=True)

    # Unzip template
    with zipfile.ZipFile(template, "r") as z:
        z.extractall(stage)

    # Identify the forge output: root agent + child agents
    root_yaml = os.path.join(forge_dir, "agent.mcs.yml")
    child_dir = os.path.join(forge_dir, "agents")
    if not os.path.exists(root_yaml):
        return {"status": "error",
                "message": f"forge_dir missing agent.mcs.yml: {forge_dir}"}

    children = []
    if os.path.isdir(child_dir):
        for sub in sorted(os.listdir(child_dir)):
            ch_yaml = os.path.join(child_dir, sub, "agent.mcs.yml")
            if os.path.exists(ch_yaml):
                children.append((sub, ch_yaml))

    # Compute schema name pattern matching Tier 3 conventions:
    #   <prefix>_<botname>            ← root bot
    #   <prefix>_<botname>.gpt.default← root agent component
    #   <prefix>_<botname>.<child>.<ChildName>
    bot_id = re.sub(r"[^a-z0-9]", "", solution_unique_name.lower()) or "swarm"
    bot_schema = f"{publisher_prefix}_{bot_id}"

    # Replace the bot data in cloned template
    bc_root = os.path.join(stage, "botcomponents")
    if os.path.isdir(bc_root):
        shutil.rmtree(bc_root)
    os.makedirs(bc_root)

    overrides_for_content_types = []

    def _write_botcomponent(schema, name, description, kind_xml, data_yaml,
                             componenttype):
        comp_dir = os.path.join(bc_root, schema)
        os.makedirs(comp_dir, exist_ok=True)
        xml = (
            f'<botcomponent schemaname="{schema}">\n'
            f'  <componenttype>{componenttype}</componenttype>\n'
            f'  <description>{_xml_escape(description)}</description>\n'
            f'  <iscustomizable>0</iscustomizable>\n'
            f'  <name>{_xml_escape(name)}</name>\n'
            f'  <parentbotid>\n'
            f'    <schemaname>{bot_schema}</schemaname>\n'
            f'  </parentbotid>\n'
            f'  <statecode>0</statecode>\n'
            f'  <statuscode>1</statuscode>\n'
            f'</botcomponent>\n'
        )
        with open(os.path.join(comp_dir, "botcomponent.xml"), "w") as f:
            f.write(xml)
        with open(os.path.join(comp_dir, "data"), "w") as f:
            f.write(data_yaml)
        overrides_for_content_types.append(f"/botcomponents/{schema}/data")

    # Root agent (componenttype 15 = gpt component, observed in Tier 3)
    with open(root_yaml) as f:
        root_data = f.read()
    _write_botcomponent(
        schema=f"{bot_schema}.gpt.default",
        name=os.path.basename(forge_dir),
        description=f"Forged from {os.path.basename(forge_dir)}",
        kind_xml="GptComponentMetadata",
        data_yaml=root_data,
        componenttype=15,
    )

    for child_name, ch_path in children:
        with open(ch_path) as f:
            ch_data = f.read()
        _write_botcomponent(
            schema=f"{bot_schema}.agent.{child_name}",
            name=child_name,
            description=f"Child agent {child_name}",
            kind_xml="AgentDialog",
            data_yaml=ch_data,
            componenttype=15,
        )

    # Rebuild [Content_Types].xml to match the new component list
    ct_path = os.path.join(stage, "[Content_Types].xml")
    with open(ct_path, "w") as f:
        parts = ['﻿<?xml version="1.0" encoding="utf-8"?>',
                 '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">',
                 '<Default Extension="xml" ContentType="application/octet-stream" />',
                 '<Default Extension="json" ContentType="application/octet-stream" />']
        for p in overrides_for_content_types:
            parts.append(f'<Override PartName="{p}" ContentType="application/octet-stream" />')
        parts.append('</Types>')
        f.write("".join(parts))

    # Rewrite solution.xml (uniquename, version, publisher prefix)
    sol_path = os.path.join(stage, "solution.xml")
    if os.path.exists(sol_path):
        with open(sol_path) as f:
            sol = f.read()
        sol = re.sub(r"<UniqueName>[^<]+</UniqueName>",
                     f"<UniqueName>{solution_unique_name}</UniqueName>", sol, count=1)
        sol = re.sub(r"<Version>[^<]+</Version>",
                     f"<Version>{version}</Version>", sol, count=1)
        sol = re.sub(r"(<Publisher>\s*<UniqueName>)[^<]+(</UniqueName>)",
                     rf"\1{publisher_unique_name}\2", sol, count=1)
        sol = re.sub(r"<CustomizationPrefix>[^<]+</CustomizationPrefix>",
                     f"<CustomizationPrefix>{publisher_prefix}</CustomizationPrefix>", sol, count=1)
        # Strip RootComponents — Microsoft will rebuild from the bot components
        # we ship; keeping the old GUIDs would import Tier-3's workflows.
        sol = re.sub(r"<RootComponents>.*?</RootComponents>",
                     "<RootComponents></RootComponents>", sol, flags=re.DOTALL)
        with open(sol_path, "w") as f:
            f.write(sol)

    # Drop Workflows/ + Assets/ — they referenced Tier-3's flows that aren't
    # in our scope. Then strip the <Workflows>...</Workflows> block from
    # customizations.xml so it doesn't have dangling references to files we
    # just deleted (Dataverse rejects the whole import on a single missing
    # workflow file).
    for d in ("Workflows", "Assets"):
        full = os.path.join(stage, d)
        if os.path.exists(full):
            shutil.rmtree(full)
    cust_path = os.path.join(stage, "customizations.xml")
    if os.path.exists(cust_path):
        with open(cust_path) as f:
            cust = f.read()
        cust = re.sub(r"<Workflows>.*?</Workflows>",
                      "<Workflows></Workflows>", cust, flags=re.DOTALL)
        # Also remove any other section that points at /Workflows or /Assets
        with open(cust_path, "w") as f:
            f.write(cust)

    # Re-zip
    zip_path = os.path.join(out_root, f"{pkg_id}.zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for root, _, fnames in os.walk(stage):
            for fn in fnames:
                full = os.path.join(root, fn)
                arc = os.path.relpath(full, stage)
                z.write(full, arc)

    return {
        "status": "ok",
        "action": "package",
        "package_dir": stage,
        "package_zip": zip_path,
        "package_zip_bytes": os.path.getsize(zip_path),
        "solution_unique_name": solution_unique_name,
        "publisher_prefix": publisher_prefix,
        "components": {
            "root_agent": f"{bot_schema}.gpt.default",
            "child_agents": [f"{bot_schema}.agent.{c}" for c, _ in children],
            "total": 1 + len(children),
        },
        "warning": (
            "Solution layout cloned from Tier-3 template. Microsoft's CS "
            "import has internal validators that may reject hand-crafted "
            "bundles. plan_deploy + deploy will surface any import errors."
        ),
    }

def _xml_escape(s):
    return (str(s).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;").replace("'", "&apos;"))

def _action_plan_deploy(package_zip):
    if not package_zip or not os.path.exists(package_zip):
        return {"status": "error",
                "message": f"package_zip not found: {package_zip}"}
    values, _ = _read_local_settings()
    if values is None:
        return {"status": "error", "message": "local.settings.json missing."}

    # Probe target env
    try:
        token, _ = _acquire_token(values)
    except Exception as e:
        return {"status": "error", "stage": "token", "message": str(e)}
    summary = _settings_summary(values)

    files = []
    with zipfile.ZipFile(package_zip, "r") as z:
        for info in z.infolist():
            files.append({"name": info.filename, "bytes": info.file_size})

    return {
        "status": "ok",
        "action": "plan_deploy",
        "would_post_to": f"{summary['resource']}/api/data/v9.2/ImportSolutionAsync",
        "package_zip": package_zip,
        "package_zip_bytes": os.path.getsize(package_zip),
        "files_in_package": files[:60],
        "files_total": len(files),
        "tenant": summary["tenant_id"],
        "destructive": True,
        "next_step": (
            "Re-run with action='deploy' and confirm=true to actually push. "
            "Polls the import job until completion or 5 minute timeout."
        ),
    }

def _ensure_parent_bot(values, package_zip):
    """Inspect the package zip to find the bot schemaname (everything before
    the first '.' in any botcomponent schemaname). If no bot record exists
    in the env with that schemaname, create one. This is the missing
    prerequisite for ImportSolutionAsync — child botcomponents reference
    `<parentbotid><schemaname>...</schemaname></parentbotid>` which fails
    to resolve unless the bot already exists.

    Returns dict with bot_schemaname, bot_id (existing or newly created),
    and creation_action ('existed' | 'created' | 'failed')."""
    bot_schema = None
    with zipfile.ZipFile(package_zip, "r") as z:
        for name in z.namelist():
            if name.startswith("botcomponents/") and name.endswith("/botcomponent.xml"):
                schema_part = name.split("/")[1]  # botcomponents/<schema>/botcomponent.xml
                # schemaname pattern: <bot>.<kind>.<name> — take before first '.'
                bot_schema = schema_part.split(".")[0]
                break
    if not bot_schema:
        return {"bot_schemaname": None, "creation_action": "skipped_no_components"}

    # Lookup existing
    existing, code = _dataverse_get(
        values, "bots",
        query=f"?$select=botid,name,schemaname&$filter=schemaname eq '{bot_schema}'&$top=1")
    if code == 200 and existing.get("value"):
        return {"bot_schemaname": bot_schema,
                "bot_id": existing["value"][0]["botid"],
                "creation_action": "existed"}

    # Create — minimal payload mirrored from a known-good rapp_* bot
    name = bot_schema.split("_", 1)[-1].replace("_", " ").title()
    config = {
        "$kind": "BotConfiguration",
        "channels": [],
        "publishOnImport": False,
        "settings": {"GenerativeActionsEnabled": True},
        "gPTSettings": {
            "$kind": "GPTSettings",
            "defaultSchemaName": f"{bot_schema}.gpt.default",
        },
        "isLightweightBot": False,
        "aISettings": {
            "$kind": "AISettings",
            "useModelKnowledge": True,
            "isSemanticSearchEnabled": True,
            "optInUseLatestModels": False,
        },
        "recognizer": {"$kind": "GenerativeAIRecognizer"},
    }
    payload = {
        "name": name,
        "schemaname": bot_schema,
        "template": "default-2.1.0",
        "language": 1033,
        "configuration": json.dumps(config),
    }
    body, c = _dataverse_post(values, "bots", payload)
    if c not in (200, 201, 204):
        return {"bot_schemaname": bot_schema,
                "creation_action": "failed",
                "create_status_code": c,
                "create_error": (body.get("error") if isinstance(body, dict) else str(body))[:600]}
    return {"bot_schemaname": bot_schema,
            "bot_id": (body or {}).get("botid"),
            "creation_action": "created",
            "name": name}

def _action_deploy(package_zip, confirm):
    if confirm is not True:
        return {"status": "error",
                "message": "deploy is destructive and requires confirm=true. "
                           "Run plan_deploy first to see what would be sent."}
    if not package_zip or not os.path.exists(package_zip):
        return {"status": "error", "message": f"package_zip not found: {package_zip}"}
    values, _ = _read_local_settings()
    if values is None:
        return {"status": "error", "message": "local.settings.json missing."}

    # Step 1: ensure parent bot exists (pre-req for ImportSolutionAsync)
    bot_step = _ensure_parent_bot(values, package_zip)
    if bot_step.get("creation_action") == "failed":
        return {"status": "error", "stage": "ensure_parent_bot",
                "bot_step": bot_step,
                "message": ("Could not pre-create the parent bot record. "
                            "Solution import would fail on parentbotid "
                            "resolution.")}

    import base64
    with open(package_zip, "rb") as f:
        zip_b64 = base64.b64encode(f.read()).decode("ascii")

    import_job_id = str(uuid.uuid4())
    payload = {
        "OverwriteUnmanagedCustomizations": True,
        "PublishWorkflows": True,
        "CustomizationFile": zip_b64,
        "ImportJobId": import_job_id,
    }
    body, code = _dataverse_post(values, "ImportSolutionAsync", payload)
    if code not in (200, 202, 204):
        return {"status": "error", "stage": "import_post",
                "message": f"ImportSolutionAsync rejected: HTTP {code}",
                "body": body}

    # Poll the import job
    deadline = time.time() + 300  # 5 min
    last_progress = -1
    while time.time() < deadline:
        job, c = _dataverse_get(values, f"importjobs({import_job_id})",
                                query="?$select=progress,completedon,solutionname,data")
        if c == 200 and isinstance(job, dict):
            progress = float(job.get("progress") or 0)
            if progress != last_progress:
                last_progress = progress
            if job.get("completedon"):
                return {
                    "status": "ok",
                    "action": "deploy",
                    "import_job_id": import_job_id,
                    "completed_at": job.get("completedon"),
                    "solution_name": job.get("solutionname"),
                    "progress": progress,
                    "bot_step": bot_step,
                    "message": f"Import job completed at {job.get('completedon')}.",
                }
        time.sleep(5)

    return {"status": "pending",
            "action": "deploy",
            "import_job_id": import_job_id,
            "last_progress": last_progress,
            "message": ("Import did not complete within 5 minutes. "
                        f"Poll {values.get('DYNAMICS_365_RESOURCE')}"
                        f"/api/data/v9.2/importjobs({import_job_id}) for status.")}

def _action_one_shot(swarm_name, publisher_prefix, publisher_unique_name, version):
    """Run the full chain up to (but NOT including) the destructive deploy.
    Calls the forge agent in-process to avoid duplicating its logic."""
    # 1. Forge
    try:
        from agents.copilot_studio_forge_agent import CopilotStudioForgeAgent
    except Exception as e:
        return {"status": "error", "stage": "import_forge",
                "message": f"Could not import the forge: {e}. "
                           f"Ensure copilot_studio_forge_agent.py is in agents/."}
    forge = CopilotStudioForgeAgent()
    forge_result = json.loads(forge.perform(action="forge", swarm_name=swarm_name))
    if forge_result.get("status") != "ok":
        return {"status": "error", "stage": "forge", "forge_result": forge_result}
    bundle_dir = forge_result["bundle_dir"]

    # 2. Package
    pkg = _action_package(bundle_dir,
                           solution_unique_name=re.sub(r"[^A-Za-z0-9]", "", swarm_name),
                           publisher_unique_name=publisher_unique_name,
                           publisher_prefix=publisher_prefix,
                           version=version)
    if pkg.get("status") != "ok":
        return {"status": "error", "stage": "package", "package_result": pkg}

    # 3. Plan
    plan = _action_plan_deploy(pkg["package_zip"])
    if plan.get("status") != "ok":
        return {"status": "error", "stage": "plan_deploy",
                "plan_result": plan,
                "package_result": pkg,
                "forge_result": forge_result}

    return {
        "status": "ok",
        "action": "one_shot",
        "forge": {"bundle_dir": forge_result.get("bundle_dir"),
                  "bundle_zip": forge_result.get("bundle_zip"),
                  "stats": (forge_result.get("plan") or {}).get("stats")},
        "package": {"package_zip": pkg["package_zip"],
                    "components": pkg["components"]},
        "plan_deploy": {"would_post_to": plan["would_post_to"],
                        "files_total": plan["files_total"]},
        "next_step": (
            f"Inspect the package at {pkg['package_zip']} and the plan above. "
            f"When ready, call action='deploy' with package_zip='{pkg['package_zip']}' "
            f"and confirm=true to push to {plan['would_post_to']}. "
            f"This is the only step that touches the env destructively."
        ),
    }

class _RestDeployEngine(_EngineBase):
    def __init__(self):
        self.name = "CopilotStudioDeploy"
        self.metadata = {
            "name": self.name,
            "description": (
                "Push a forged Copilot Studio bundle into a Dataverse / Power "
                "Platform environment via OAuth client_credentials + "
                "ImportSolutionAsync. Reads SPN creds from local.settings.json "
                "(DYNAMICS_365_TENANT_ID/CLIENT_ID/CLIENT_SECRET/RESOURCE).\n\n"
                "Run actions in order — each gates the next:\n"
                " 1. auth_test    — token + WhoAmI; non-destructive\n"
                " 2. inspect_env  — list bots, solutions, publishers; non-destructive\n"
                " 3. one_shot     — forge + package + plan_deploy in one call;\n"
                "                   STOPS before the destructive import\n"
                " 4. plan_deploy  — show what would be POSTed; non-destructive\n"
                " 5. deploy       — POST ImportSolutionAsync; DESTRUCTIVE,\n"
                "                   requires confirm=true\n\n"
                "Secrets are NEVER printed — token/client_secret are redacted "
                "in all output."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["auth_test", "inspect_env", "package",
                                 "plan_deploy", "deploy", "one_shot"],
                        "description": "auth_test (start here) | inspect_env | one_shot | package | plan_deploy | deploy",
                    },
                    "swarm_name": {
                        "type": "string",
                        "description": "For one_shot: the installed swarm to forge + deploy (e.g. 'BookFactory').",
                    },
                    "forge_dir": {
                        "type": "string",
                        "description": "For package: absolute path to a .brainstem_data/forged/<bundle> dir.",
                    },
                    "package_zip": {
                        "type": "string",
                        "description": "For plan_deploy/deploy: absolute path to a packaged solution .zip.",
                    },
                    "solution_unique_name": {
                        "type": "string",
                        "description": "Power Platform solution UniqueName (no spaces). Defaults from swarm_name.",
                    },
                    "publisher_prefix": {
                        "type": "string",
                        "description": "Publisher prefix for new components (e.g. 'rapp'). Must match an existing publisher in the env or be created beforehand.",
                    },
                    "publisher_unique_name": {
                        "type": "string",
                        "description": "Publisher UniqueName. Defaults to 'RAPP'.",
                    },
                    "version": {
                        "type": "string",
                        "description": "Solution version (e.g. '0.1.0.1'). Defaults to '0.1.0.0'.",
                    },
                    "confirm": {
                        "type": "boolean",
                        "description": "REQUIRED true for deploy action. Otherwise deploy refuses.",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(self.name, self.metadata)

    def run(self, action="auth_test", swarm_name="", forge_dir="",
                package_zip="", solution_unique_name="", publisher_prefix="rapp",
                publisher_unique_name="RAPP", version="0.1.0.0",
                confirm=False, **kwargs):
        try:
            if action == "auth_test":
                return json.dumps(_action_auth_test())
            if action == "inspect_env":
                return json.dumps(_action_inspect_env())
            if action == "package":
                if not solution_unique_name:
                    solution_unique_name = (
                        re.sub(r"[^A-Za-z0-9]", "", os.path.basename(forge_dir.rstrip("/")))
                        or "ForgedSwarm"
                    )
                return json.dumps(_action_package(
                    forge_dir, solution_unique_name, publisher_unique_name,
                    publisher_prefix, version))
            if action == "plan_deploy":
                return json.dumps(_action_plan_deploy(package_zip))
            if action == "deploy":
                return json.dumps(_action_deploy(package_zip, confirm))
            if action == "one_shot":
                if not swarm_name:
                    return json.dumps({"status": "error",
                                       "message": "one_shot requires swarm_name."})
                return json.dumps(_action_one_shot(
                    swarm_name, publisher_prefix, publisher_unique_name, version))
            return json.dumps({"status": "error",
                               "message": f"Unknown action {action!r}."})
        except Exception as e:
            return json.dumps({"status": "error",
                               "stage": "agent_dispatch",
                               "message": f"{type(e).__name__}: {e}"})

def _find_repo_root():
    here = Path(__file__).resolve().parent
    for cand in (here, *here.parents):
        if (cand / "rapp_brainstem").is_dir():
            return cand
    return here

def _which_pac():
    """Resolve pac binary. On Windows it's pac.cmd; shutil.which honors
    PATHEXT and returns the full path."""
    return shutil.which("pac") or shutil.which("pac.cmd")

def _tail(s, n=1500):
    if not s:
        return ""
    return s if len(s) <= n else s[-n:]

def _run_subproc(cmd, *, timeout=900):
    """Wrap subprocess.run with Windows .cmd handling + uniform return shape."""
    if os.name == "nt" and cmd and isinstance(cmd[0], str) and cmd[0].lower().endswith(".cmd"):
        cmd = ["cmd.exe", "/c"] + cmd
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"returncode": -1, "stdout": "", "stderr": f"timeout after {timeout}s"}
    except FileNotFoundError as e:
        return {"returncode": -1, "stdout": "", "stderr": f"file not found: {e}"}
    return {"returncode": proc.returncode, "stdout": proc.stdout, "stderr": proc.stderr}

class _InternalAnalyze:
    """Run the AIBAST analyzer over a directory of *_agent.py files."""

    def perform(self, *, input_path, output_dir, ir_dir=None, mode="openai",
                api_key=None, pattern="*.py"):
        script = _aibast_script("analyzer", "analyzer_agent.py")
        if script is None:
            return {"status": "error", "phase": "analyze",
                    "message": "AIBAST analyzer_agent.py not found. "
                               "Place AIBAST_RAPP/ at repo root or set AIBAST_DIR."}
        input_path = Path(input_path)
        if not input_path.exists():
            return {"status": "error", "phase": "analyze",
                    "message": f"input_path does not exist: {input_path}"}
        out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)
        ir = Path(ir_dir) if ir_dir else (out / "ir"); ir.mkdir(parents=True, exist_ok=True)

        if mode == "openai" and not api_key and not os.environ.get("OPENAI_API_KEY"):
            return {"status": "error", "phase": "analyze",
                    "message": "OPENAI_API_KEY not set. Set the env var, "
                               "pass api_key, or switch mode='azure' with AZURE_OPENAI_*."}

        cmd = [sys.executable, str(script), str(input_path),
               "--output", str(out),
               "--ir-dir", str(ir),
               "--mode", mode,
               "--pattern", pattern]
        if api_key:
            cmd.extend(["--api-key", api_key])

        r = _run_subproc(cmd, timeout=1800)
        produced = sorted(p.name for p in out.glob("*_analyzer_output.json"))
        if not produced:
            produced = [p.name for p in out.glob("*.json") if p.is_file()]
        ok = r["returncode"] == 0 and len(produced) > 0
        return {"status": "ok" if ok else "error",
                "phase": "analyze",
                "returncode": r["returncode"],
                "output_dir": str(out),
                "ir_dir": str(ir),
                "analyzer_outputs": produced,
                "count": len(produced),
                "stdout_tail": _tail(r["stdout"]),
                "stderr_tail": _tail(r["stderr"])}

class _InternalNormalize:
    """Run AIBAST normalizer, then post-process each blueprint so it
    conforms to: no Azure Functions, OOTB CDS connector only."""

    # Only this one native connector survives the policy filter.
    ALLOWED_NATIVE = {"shared_commondataserviceforapps"}

    def perform(self, *, input_path, output_dir, mode="openai",
                no_azure_function=True, ootb_dataverse_only=True):
        script = _aibast_script("normalizer", "normalizer_agent.py")
        if script is None:
            return {"status": "error", "phase": "normalize",
                    "message": "AIBAST normalizer_agent.py not found."}
        input_path = Path(input_path)
        if not input_path.exists():
            return {"status": "error", "phase": "normalize",
                    "message": f"input_path does not exist: {input_path}"}
        out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)

        cmd = [sys.executable, str(script), str(input_path),
               "--output", str(out), "--mode", mode]
        r = _run_subproc(cmd, timeout=900)

        # Find blueprints in the AIBAST output. AIBAST may write into
        # nested subdirs; collect recursively to be safe.
        blueprints = sorted(out.rglob("*_blueprint.json"))
        if not blueprints:
            blueprints = sorted(p for p in out.rglob("*.json")
                                if p.is_file() and "blueprint" in p.name.lower())

        # Apply policy
        policy_actions = []
        if no_azure_function or ootb_dataverse_only:
            for bp in blueprints:
                policy_actions.extend(self._apply_policy(
                    bp, no_azure_function, ootb_dataverse_only))

        ok = r["returncode"] == 0 and len(blueprints) > 0
        return {"status": "ok" if ok else "error",
                "phase": "normalize",
                "returncode": r["returncode"],
                "output_dir": str(out),
                "blueprints": [str(p.relative_to(out)) for p in blueprints],
                "count": len(blueprints),
                "policy_actions": policy_actions,
                "policy": {"no_azure_function": no_azure_function,
                           "ootb_dataverse_only": ootb_dataverse_only},
                "stdout_tail": _tail(r["stdout"]),
                "stderr_tail": _tail(r["stderr"])}

    def _apply_policy(self, blueprint_path, no_azure_function, ootb_only):
        """Mutate the blueprint in-place to honor the factory's policy.

        Why this lives here, not in AIBAST: the AIBAST normalizer is a
        general-purpose connector resolver. The factory has a stricter
        contract ('OOTB Dataverse only, no Azure Functions') that's a
        product decision, not a normalizer decision. So we layer the
        constraint here without forking the normalizer."""
        try:
            data = json.loads(blueprint_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            return [{"blueprint": str(blueprint_path), "action": "read_error",
                     "detail": str(e)}]

        actions = []

        if no_azure_function and data.get("azure_function_needed") is True:
            data["azure_function_needed"] = False
            actions.append({"blueprint": blueprint_path.name,
                            "action": "force_azure_function_off"})

        if ootb_only:
            rct = data.get("resolved_connector_type")
            # Reject 'custom' — that path leads to Azure Function or
            # custom connectors. Downgrade to 'none' so the wrapper
            # generator emits a topic-only agent (still useful: the GPT
            # component instructions remain).
            if rct == "custom":
                data["resolved_connector_type"] = "none"
                actions.append({"blueprint": blueprint_path.name,
                                "action": "downgrade_custom_to_none"})
            # For 'native' connectors, only CDS survives. Drop other native
            # candidates so the wrapper doesn't wire them up.
            cands = data.get("resolved_native_connectors") or []
            filtered = [c for c in cands
                        if c.get("platform_api_id") in self.ALLOWED_NATIVE]
            if len(filtered) != len(cands):
                dropped = [c.get("platform_api_id") for c in cands
                           if c.get("platform_api_id") not in self.ALLOWED_NATIVE]
                data["resolved_native_connectors"] = filtered
                actions.append({"blueprint": blueprint_path.name,
                                "action": "filter_native_to_cds_only",
                                "dropped": dropped})
            # If we dropped all natives, also drop the type to 'none'
            if (data.get("resolved_connector_type") == "native"
                    and not data.get("resolved_native_connectors")):
                data["resolved_connector_type"] = "none"
                actions.append({"blueprint": blueprint_path.name,
                                "action": "no_natives_remain_downgrade_to_none"})

        # Mark the blueprint as policy-stamped for traceability
        data.setdefault("_factory_policy", {})
        data["_factory_policy"].update({
            "no_azure_function": no_azure_function,
            "ootb_dataverse_only": ootb_only,
            "stamped_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        })

        try:
            blueprint_path.write_text(json.dumps(data, indent=2), encoding="utf-8")
        except OSError as e:
            actions.append({"blueprint": blueprint_path.name,
                            "action": "write_error", "detail": str(e)})
        return actions

class _InternalPackage:
    """Run AIBAST wrapper_generator over a directory of blueprints to
    produce one or more Power Platform solution .zip files."""

    def perform(self, *, input_path, output_dir, solution_version=None,
                publisher_prefix="rapp", publisher_name="RAPP",
                publisher_display="RAPP", managed=False, mode="openai"):
        script = _aibast_script("wrapper_generator", "wrapper_generator.py")
        if script is None:
            return {"status": "error", "phase": "package",
                    "message": "AIBAST wrapper_generator.py not found."}
        input_path = Path(input_path)
        if not input_path.exists():
            return {"status": "error", "phase": "package",
                    "message": f"input_path does not exist: {input_path}"}
        out = Path(output_dir); out.mkdir(parents=True, exist_ok=True)

        cmd = [sys.executable, str(script), str(input_path),
               "--output", str(out),
               "--publisher-prefix", publisher_prefix,
               "--publisher-name", publisher_name,
               "--publisher-display", publisher_display,
               "--mode", mode]
        if solution_version:
            cmd.extend(["--solution-version", solution_version])
        if managed:
            cmd.append("--managed")

        r = _run_subproc(cmd, timeout=900)
        zips = sorted(out.rglob("*.zip"))
        ok = r["returncode"] == 0 and len(zips) > 0
        return {"status": "ok" if ok else "error",
                "phase": "package",
                "returncode": r["returncode"],
                "output_dir": str(out),
                "zips": [str(z.relative_to(out)) for z in zips],
                "zip_count": len(zips),
                "stdout_tail": _tail(r["stdout"]),
                "stderr_tail": _tail(r["stderr"])}

class _InternalDeploy:
    """Import every .zip under `input_dir` (or a single zip_path) into the
    active pac auth profile's environment via `pac solution import`."""

    def perform(self, *, zip_path=None, input_dir=None, environment=None,
                force_overwrite=True, async_import=True, max_async_wait=15):
        pac = _which_pac()
        if not pac:
            return {"status": "error", "phase": "deploy",
                    "message": "pac CLI not found on PATH. Install: https://aka.ms/PowerPlatformCLI"}

        # Resolve the list of zips to import. Caller can pass a single
        # zip_path OR a directory; if neither, we error out.
        zips = []
        if zip_path:
            zips = [Path(zip_path)]
        elif input_dir:
            zips = sorted(Path(input_dir).rglob("*.zip"))
        if not zips:
            return {"status": "error", "phase": "deploy",
                    "message": "No zip(s) to deploy. Provide zip_path or input_dir."}

        results = []
        all_ok = True
        for z in zips:
            args = [pac, "solution", "import", "--path", str(z)]
            if environment:
                args.extend(["--environment", environment])
            if async_import:
                args.append("--async")
                args.extend(["--max-async-wait-time", str(max_async_wait)])
            if force_overwrite:
                args.append("--force-overwrite")
            r = _run_subproc(args, timeout=1800)
            imported_ok = (r["returncode"] == 0
                           and "Imported successfully" in (r["stdout"] + r["stderr"]))
            if not imported_ok:
                all_ok = False
            results.append({"zip": str(z),
                            "status": "ok" if imported_ok else "error",
                            "returncode": r["returncode"],
                            "stdout_tail": _tail(r["stdout"], 2000),
                            "stderr_tail": _tail(r["stderr"], 1000)})

        return {"status": "ok" if all_ok else "error",
                "phase": "deploy",
                "zip_count": len(zips),
                "imports": results}

class _PacPipelineEngine(_EngineBase):
    def __init__(self):
        self.name = "Rapp2McsFactory"
        self.metadata = {
            "name": self.name,
            "description": (
                "End-to-end RAPP→MCS conversion + deploy. Orchestrates "
                "AIBAST_RAPP/scripts (analyzer → normalizer → "
                "wrapper_generator) plus pac CLI. No Azure Functions, "
                "no custom connectors, no custom Dataverse tables — "
                "only OOTB CDS via shared_commondataserviceforapps.\n\n"
                "Actions:\n"
                " • 'scan' — list RAPP *_agent.py files in agents_dir (read-only).\n"
                " • 'analyze' — AIBAST analyzer over agents_dir.\n"
                " • 'normalize' — AIBAST normalizer + OOTB-only policy filter.\n"
                " • 'package' — AIBAST wrapper_generator → solution.zip(s).\n"
                " • 'deploy' — pac solution import to the active pac env.\n"
                " • 'pipeline' — analyze → normalize → package → deploy "
                "   end-to-end. Press one button; the factory decides each "
                "   intermediate step. The only required input is the "
                "   agents_dir (defaulted to rapp_brainstem/agents)."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["scan", "analyze", "normalize", "package", "deploy", "pipeline"],
                        "description": "Which phase(s) to run. 'pipeline' is the one-button option.",
                    },
                    "agents_dir": {
                        "type": "string",
                        "description": "RAPP agents directory. Default: rapp_brainstem/agents",
                    },
                    "workspace": {
                        "type": "string",
                        "description": "Where intermediates land. Default: build/factory/<timestamp>",
                    },
                    "environment": {
                        "type": "string",
                        "description": "Optional pac --environment override (URL or ID). "
                                       "Default: active pac auth profile.",
                    },
                    "mode": {
                        "type": "string",
                        "enum": ["openai", "azure"],
                        "description": "LLM provider for analyzer/normalizer. Default: openai.",
                    },
                    "api_key": {
                        "type": "string",
                        "description": "OpenAI API key. Defaults to OPENAI_API_KEY env var.",
                    },
                    "solution_version": {
                        "type": "string",
                        "description": "Power Platform solution version (e.g. 1.0.0.5). "
                                       "If omitted, AIBAST wrapper_generator picks one.",
                    },
                    "force_overwrite": {
                        "type": "boolean",
                        "description": "Pass --force-overwrite to pac solution import. Default: true.",
                    },
                    "publisher_prefix": {"type": "string"},
                    "publisher_name": {"type": "string"},
                    "publisher_display": {"type": "string"},
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def run(self, action="pipeline", **kwargs):
        try:
            ctx = self._context(kwargs)
            if action == "scan":
                return json.dumps(self._scan(ctx), indent=2)
            if action == "analyze":
                return json.dumps(_InternalAnalyze().perform(
                    input_path=ctx["agents_dir"],
                    output_dir=ctx["analyze_dir"],
                    ir_dir=ctx["ir_dir"],
                    mode=ctx["mode"],
                    api_key=ctx["api_key"]), indent=2)
            if action == "normalize":
                return json.dumps(_InternalNormalize().perform(
                    input_path=ctx["analyze_dir"],
                    output_dir=ctx["normalize_dir"],
                    mode=ctx["mode"]), indent=2)
            if action == "package":
                return json.dumps(_InternalPackage().perform(
                    input_path=ctx["normalize_dir"],
                    output_dir=ctx["package_dir"],
                    solution_version=ctx["solution_version"],
                    publisher_prefix=ctx["publisher_prefix"],
                    publisher_name=ctx["publisher_name"],
                    publisher_display=ctx["publisher_display"],
                    mode=ctx["mode"]), indent=2)
            if action == "deploy":
                return json.dumps(_InternalDeploy().perform(
                    input_dir=ctx["package_dir"],
                    environment=ctx["environment"],
                    force_overwrite=ctx["force_overwrite"]), indent=2)
            if action == "pipeline":
                return json.dumps(self._pipeline(ctx), indent=2)
            return json.dumps({"status": "error",
                               "message": f"Unknown action: {action}"})
        except Exception as e:
            return json.dumps({"status": "error",
                               "action": action,
                               "exception": type(e).__name__,
                               "message": str(e)})

    # — Context resolution ——————————————————————————————————

    def _context(self, k):
        repo = _find_repo_root()
        agents_dir = k.get("agents_dir") or str(repo / "rapp_brainstem" / "agents")
        ws = k.get("workspace") or str(
            repo / "build" / "factory" / time.strftime("%Y%m%d-%H%M%S"))
        ws_path = Path(ws); ws_path.mkdir(parents=True, exist_ok=True)
        return {
            "repo_root": str(repo),
            "agents_dir": agents_dir,
            "workspace": str(ws_path),
            "analyze_dir": str(ws_path / "analyzer"),
            "ir_dir": str(ws_path / "analyzer" / "ir"),
            "normalize_dir": str(ws_path / "normalizer"),
            "package_dir": str(ws_path / "solutions"),
            "environment": k.get("environment"),
            "mode": k.get("mode", "openai"),
            "api_key": k.get("api_key"),
            "solution_version": k.get("solution_version"),
            "force_overwrite": bool(k.get("force_overwrite", True)),
            "publisher_prefix": k.get("publisher_prefix", "rapp"),
            "publisher_name": k.get("publisher_name", "RAPP"),
            "publisher_display": k.get("publisher_display", "RAPP"),
        }

    # — scan (no LLM, no subprocess; just enumerate the agents/ dir) —

    def _scan(self, ctx):
        agents_dir = Path(ctx["agents_dir"])
        if not agents_dir.is_dir():
            return {"status": "error", "message": f"agents_dir not found: {agents_dir}"}
        files = sorted(p.name for p in agents_dir.glob("*_agent.py")
                       if p.name != "basic_agent.py")
        return {"status": "ok",
                "phase": "scan",
                "agents_dir": str(agents_dir),
                "agents": files,
                "count": len(files)}

    # — pipeline (the one-button action) ———————————————————————

    def _pipeline(self, ctx):
        scan = self._scan(ctx)
        if scan["status"] != "ok" or scan["count"] == 0:
            return {"status": "error", "stage": "scan", "scan": scan}

        analyze = _InternalAnalyze().perform(
            input_path=ctx["agents_dir"],
            output_dir=ctx["analyze_dir"],
            ir_dir=ctx["ir_dir"],
            mode=ctx["mode"],
            api_key=ctx["api_key"])
        if analyze["status"] != "ok":
            return {"status": "error", "stage": "analyze",
                    "scan": scan, "analyze": analyze}

        normalize = _InternalNormalize().perform(
            input_path=ctx["analyze_dir"],
            output_dir=ctx["normalize_dir"],
            mode=ctx["mode"],
            no_azure_function=True,
            ootb_dataverse_only=True)
        if normalize["status"] != "ok":
            return {"status": "error", "stage": "normalize",
                    "scan": scan, "analyze": analyze, "normalize": normalize}

        package = _InternalPackage().perform(
            input_path=ctx["normalize_dir"],
            output_dir=ctx["package_dir"],
            solution_version=ctx["solution_version"],
            publisher_prefix=ctx["publisher_prefix"],
            publisher_name=ctx["publisher_name"],
            publisher_display=ctx["publisher_display"],
            mode=ctx["mode"])
        if package["status"] != "ok":
            return {"status": "error", "stage": "package",
                    "scan": scan, "analyze": analyze,
                    "normalize": normalize, "package": package}

        deploy = _InternalDeploy().perform(
            input_dir=ctx["package_dir"],
            environment=ctx["environment"],
            force_overwrite=ctx["force_overwrite"])
        return {"status": deploy["status"],
                "workspace": ctx["workspace"],
                "scan": scan,
                "analyze": analyze,
                "normalize": normalize,
                "package": package,
                "deploy": deploy}

def _aibast_cache_dir():
    """Return the per-user cache dir for THIS singleton version. The
    directory is created on first call; the AIBAST bundle is extracted
    into it once and reused thereafter. Override via RAPP2MCS_AIBAST_CACHE.
    """
    override = os.environ.get("RAPP2MCS_AIBAST_CACHE")
    if override:
        return Path(override)
    tag = _AIBAST_BUNDLE_TAG  # short content hash baked at emit time
    return Path(_tempfile.gettempdir()) / "rapp2mcs_factory" / tag

def _ensure_aibast_extracted():
    """Idempotently extract the embedded AIBAST_RAPP bundle. Returns the
    path to the extracted scripts/ directory. Skips work if already done."""
    cache = _aibast_cache_dir()
    scripts_dir = cache / "scripts"
    sentinel = cache / ".extracted"
    if sentinel.is_file():
        return scripts_dir
    cache.mkdir(parents=True, exist_ok=True)
    raw = _gz.decompress(_b64.b64decode(_AIBAST_BUNDLE_GZ_B64))
    with _zipfile.ZipFile(_io.BytesIO(raw)) as zf:
        zf.extractall(cache)
    sentinel.write_text(_AIBAST_BUNDLE_TAG, encoding="utf-8")
    return scripts_dir

def _aibast_script(*parts):
    """Resolve an AIBAST script under the extracted bundle. Override the
    bundle source via the RAPP2MCS_AIBAST_DIR env var (points to a local
    AIBAST_RAPP/ dir if you want to dev against unbundled scripts)."""
    env_dir = os.environ.get("RAPP2MCS_AIBAST_DIR") or os.environ.get("AIBAST_DIR")
    if env_dir:
        cand = Path(env_dir) / "scripts" / Path(*parts)
        if cand.is_file():
            return cand
    scripts_dir = _ensure_aibast_extracted()
    cand = scripts_dir / Path(*parts)
    return cand if cand.is_file() else None

_AIBAST_BUNDLE_TAG = "H4sIADgVCWoC"

_AIBAST_BUNDLE_GZ_B64 = (
    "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"
    "8jn+eqnQUMgS5p4cRN2sJ1Vr6pNqyXqpCKMVQUEKmdMG05XFfEJkU4hft7MHGg3SHRTRwcveDz6W3+bsK9+M1UbRhIVVY+1j"
    "5sIlOZrTRbVFLMIktFRe6KlcwjyN33NuBCHTyjoHzIvOCbuEF0U7axdWf6xV9NpzOtZKla1myasPIkhM1ONUif53lKpmrlqT"
    "gakyYtb8EPyBKCPOcPIP/dA5Kx8XtOxNRs7CbOip4OXIOSntU6o9+myK3SNb0c3BWAYgbImLD4/vI05iKk07+qzjaUzl9yk/"
    "o1zjiiEu8CBeCO0Cz0rW2HuuCcoMEO6lM5/FWD3QSik7H4kFuU7/xzXe8M9mNKRWdWZ/2SY5cYQ9c3YhdXS56tIGwdSxiTAd"
    "f+Puj4O7yT5xuj5tMdypdKCrPnc67nfIcRFc8+1giAKqFJDuhwJqIeG81J0Tb8b6Su+/D/d/AgAggP9jlP/DcDsa2Nvr/U9C"
    "u8D/l1Du3KKoLNl/XuT/cY7/Z6H/LZarZ2PibGBs4GygZ+Lu7Ghg9H9geqlZCRo61f+t3fsgQyshLUEj4VxDQSkpTTdB33h4"
    "oggQCJQP9X81R8XYbPSFBwBAYAEAoP9/NjezcDZ3MdT7/5L/tbiwbeSORD+9fEey1cpjM9n5LVREZOqu6WjKk0VomlPYjWUO"
    "IR3WGnxyGQlP4m+XfvyXfgZ/E71yzUZf30nrrxUuHg0krjPMct/WNMYcPP8VaB4r+dEtWxMy0eu8hc7I3cXrSrr2+rmOvseE"
    "o3JpVYkgMWccb0jXe2AMXHmk0mCa3Qm6JMtpkC0Kh1JNrNKkGXgPLQs+7+N2jQfrf5mN4XlRG7sjR/lXBM+AfsMOSk8rN5sa"
    "wMS9PhTnBR8Cqn3vy5p4g+13696JNZgC3oTwNcmHStBs1DzfQ6QaH8hgPIVjJqZnmxhUHrePrcfrSPIvjwZ2cFmPFpXDm0mS"
    "uvcncuzzTjFj7kK9kkWg6hO+LO4oaVJ/gVwRfVAYokm6et4/DXBo3dOkkwLGP4zx/Q25Nx9aQcYDEDGKDrddp5r542cB9lJN"
    "JWClPkbTQ25zqAWKHCDFa/XTJUiMMg/4h26IAUBto7UBtWdAZgABCGTFHhF0wwbhXIAS1nPAF+Gozqt+MEorIcKoZ1O4F7kX"
    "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"
    "HRjlZ5he85oSj5M8GPmoBR8rhz3K+oWENL5Er1nbSASmrpYtEbNTxqnSNa1wqgCjb6fkzNwL9FakSnd3NbLfbfd0PAdpKK/n"
    "UZ7Eo61OLnTyE3HziIBnJyA36gM8TlggIbdvd0I5mQUFuzZhw7vO31Jv0zjJ8L7oTPPXJ+iD6euBt+QAD87CV0tZT/kxiQPT"
    "+VBwiq3Z/0LNLqRj5640gpqL9z+Lny4UF3lZsHrrCU26+rieamGhCPX0OYt4Jv0X3Dnsdcl7sXdhUDWwOX1ZdJpzkIyNfNtr"
    "ioeSnwj+jsgVOr533iZ/I/EmeUAO/HX7H9S87rv4BRK81G4pT+BSi/Q9pSn3//BtDuGZMAAOrm1jatt2p7Zt2/bUtm3btv3V"
    "tm1j/9s+e9lzbjkkbw6ByBC0CWbmOj0EB3Uj+bNWEsOgvZZohMfpSJtxDKLJ0ojn+DdYvtJ92EqiAkT5kqIBIvQSABeyGvSl"
    "a+qU+RJYFG8I/yars7aJpWJ127J3DZQ5eigkHKBgPT2njcNfzj5o2a0puU9sQ8YOC6AglnC2EOj1M6bKxU29G6bgV8yL+ZY8"
    "VubwoUO+NM0WOWtWMRbd30wEwIac6ygTtmNiJYCXPhghLD36yffAp1BiDJ8yEMW08WrLlVNWC6mpVuYVZRYA6SiwrJthw1GA"
    "SOPI4Sw9plBaTdYpPK4EEL45PG3eTHC2R9fe9Krof60cM5II3oKO7EtMmsCOGa5vW9bQ2LtGzq3pX45T0RiOgZvZm34+JS0u"
    "HcuQp5KPRShEUUlL4dDPxfJ8wYAPouZCYyGrAwGtp4KHg+dJK/ciUVeAxwWu8Oevw8JNeQJKo/qNpiSptFAzcedngTmi9YJN"
    "76wbMH+LDMRBjF2NksOO6Gbo1OknAxP+8mmReKUSK44aelN0aHQwr8cZFupn6mkqsN6Q+1Cm4srwsYoe0XEOf1inBc8inb69"
    "2moLYQmAGvAdMyFHaHh7MsC8vulAlU/JbTZPBwR7IT+xpyA2U2xtL18wCeYgM4ZksyyT/6yQye6mSFv1d7I8wVzMFooq5jXP"
    "S2tlTpYCbZU11S6UhONDTR/o78CPD3bYJ0CGZd5mBxIrVQYTBCGpCzihXmeFWIg9oljsRZFu00YPKnCJ8AD92Yf30r83Qboc"
    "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"
    "mZoMzBqns6nmw8B1wuaOEDX8imlkdaiPSzlbsPOyEsbA16enD/LvMKIHonaRa2xhpDFVF/U9rQ4i5L1InteO8YcvnFdZE7lP"
    "el/TFMufqVaxACfG/IeVoofdkYIAL8v2mZyD9FH8TNS2TCC/BZ8NiDMqgBM0M7JNJNdi0P/B4pSTM7rPhhPv6G/RdknrMRJC"
    "fFDVVm3vigooFcu+zUP3BXW/iqdDzN4OCeT6DSaaEWJfN5QZs0/Jb+s29UODjRUlhJW1FzjkQ00QA5wXXQ4IV/DyTMBdM7MG"
    "oMwkuUzgtOlszl/84q1Le9Z5Q6fAbXtyhxa6yiuq97LK1tjnOtBGbcqsb/Mz8/ntVg03QTgi5cz2qoSRvXrUsCjJl7VYc6tT"
    "OyVnZ8dKyAqSYaZu04vxqUKoG2Jk/tpqXV0QYRndyU72wN6VNp1f17KASp/1JBX7EOQRttdq7OElULCq6AtEbA5ZnQVFsgZR"
    "e7myUYMLZupSsxezLqBy/OXiPruRG7choPkXmvX6+g5iiq0G4Yi6qkwlsErRK1IwBo7T5adcHYLa/0oFSgiZfR7f+wZJ70O7"
    "inYcm6RND4Oi8rOdfKgU/atBPuoILCbfSy9HWxF5qY61ec6Air7f1xSYyBaR3G7/w3DZz7yEin0ZRxN12Fd3lrQ2c41V4BQR"
    "+puRdleX2rpmE1YvTliqqHLa6OkIasDBsGUy1WEtHxvjqsaQ4MFSRJnKTrrtSNXnwmsE/IQi9yEg/ccGn6z8XgOpqnpRd530"
    "790aNai6M3QQ/bN1dG8fNaAvoqzJ/z7dcccmjVW6aqVGr0FtrUrbFgR7/VL+qXt19vf03mrQtufkpDyBC05u/mGa8Io9ridp"
    "QiEk8KHjbthBKUHT6Eb8q4Z1pFqJjTnNb+OvU9ImWtHJzKCxwpSJLYWMsymBfcvRn3uVUpfJbvk78yJ9AorzZzY76bGbpG/L"
    "S7ViM9EmMbSMyhaTRwu8+sGvBe0fvTyF01N0j/r8rtB+y2pxZ/HlraC6r4nx3m/vG4pfECYQ/HQl3Fva4ypE/A3Z7eeqJXtd"
    "jpu2lUtbGKcte8mNWfNMyKtO6NvPunfVovUDK9WhgKNp6GbdlX41KzJWS3YKdas1GxXjby3vhkAArN/xaN3ONiHzLKLGpO0P"
    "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"
    "aKGyUQIA"
)



# ============================================================================
# FACTORY engine — quality-gated agent.py -> Copilot Studio pipeline chain
# (rich SYNTHETIC_DATA seeds, connector hygiene, MVP->generate->import->
#  activate->publish->verify). Assimilated from copilot_studio_factory.
# ============================================================================
import importlib.util
import json
import os
import re
import subprocess
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path


_FACTORY_METADATA = {
    "name": "copilot_studio_factory",
    "version": "1.0.0",
    "description": ("Factory for Microsoft Copilot Studio agents: quality-"
                    "gates brainstem agent.py files (rich SYNTHETIC_DATA "
                    "demo seeds, connector hygiene), then deploys them via "
                    "the RAPP pipeline: MVP -> generate LIVE+Demo "
                    "twins -> import -> activate -> publish -> verify. "
                    "Autonomous; returns the demo script and maker links."),
    "tags": ["rapp", "copilot-studio", "deploy", "pipeline", "dataverse"],
}

DEFAULT_PIPELINE_URL = os.environ.get("RAPP_PIPELINE_URL", "")
DEFAULT_RESOURCE = os.environ.get("RAPP_MCS_RESOURCE", "")
DEFAULT_ENVIRONMENT_ID = os.environ.get("RAPP_MCS_ENVIRONMENT_ID", "")
DEFAULT_AGENT_DIRS = [
    os.environ.get("BRAINSTEM_AGENTS_DIR", ""),
    str(Path.home() / ".brainstem" / "agents"),
    "agents",
]
DEPLOY_SETTINGS = Path.home() / ".rapp_deploy_settings.json"
ARTIFACT_ROOT = Path.home() / ".rapp_mcs_autodeploy"
AZ_SUBSCRIPTION = os.environ.get("RAPP_AZ_SUBSCRIPTION", "")
# Direct Line probe helper (optional; probe is skipped gracefully without it)
PIPELINE_REPO = Path(os.environ.get(
    "RAPP_PIPELINE_REPO",
    str(Path.home() / "MSFTAIBASTRAPP" / "RAPPtranscript2Prototype")))


def _truthy(value, default=False):
    if value is None or value == "":
        return default
    return str(value).strip().lower() in ("1", "true", "yes", "y", "on")


def _http(method, url, body=None, headers=None, timeout=120):
    data = None
    hdrs = dict(headers or {})
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        hdrs.setdefault("Content-Type", "application/json")
    request = urllib.request.Request(url, data=data, headers=hdrs,
                                     method=method)
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            raw = response.read().decode("utf-8", "replace")
            try:
                return response.status, (json.loads(raw) if raw.strip()
                                         else {})
            except Exception:
                return response.status, {"error": raw[:500]}
    except urllib.error.HTTPError as error:
        raw = error.read().decode("utf-8", "replace")
        try:
            return error.code, json.loads(raw)
        except Exception:
            return error.code, {"error": raw[:500]}
    except (urllib.error.URLError, OSError) as error:
        return 0, {"error": str(error)[:300]}


def _multipart(url, fields, files, bearer="", timeout=900):
    boundary = "----RappAutodeploy" + uuid.uuid4().hex
    body = bytearray()
    for name, value in fields.items():
        body.extend(f"--{boundary}\r\n".encode())
        body.extend(
            f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode())
        body.extend(str(value).encode("utf-8"))
        body.extend(b"\r\n")
    for path in files:
        body.extend(f"--{boundary}\r\n".encode())
        body.extend((f'Content-Disposition: form-data; name="files"; '
                     f'filename="{Path(path).name}"\r\n'
                     "Content-Type: text/x-python\r\n\r\n").encode())
        body.extend(Path(path).read_bytes())
        body.extend(b"\r\n")
    body.extend(f"--{boundary}--\r\n".encode())
    headers = {"Content-Type": f"multipart/form-data; boundary={boundary}"}
    if bearer:
        headers["Authorization"] = "Bearer " + bearer
    request = urllib.request.Request(url, data=bytes(body), headers=headers,
                                     method="POST")
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        raw = error.read().decode("utf-8", "replace")
        try:
            payload = json.loads(raw)
        except Exception:
            payload = {"error": raw[:400]}
        payload.setdefault("status", f"http {error.code}")
        return payload
    except (urllib.error.URLError, OSError) as error:
        return {"status": "unreachable", "error": str(error)[:300]}



# --------------------------------------------------------------------------
# QUALITY LAYER — the factory's preflight. Learned from side-by-side pattern
# tests (pipeline vs agent.py vs plugin): demo quality lives or dies on the
# seeds, and live-twin activation lives or dies on the connector words.
# --------------------------------------------------------------------------

_SCAFFOLD_WORDS = (  # description words that trigger NON-activating scaffold
    "sharepoint", "spo", "site list", "document library", "salesforce",
    "sfdc", "servicenow", "service now", "sql", "database", "warehouse",
    "synapse")

_CONTROL_PARAMS = {"view", "action", "accepted", "mode", "debug", "top",
                   "limit", "format"}

_NAME_POOL = ("Priya Sharma", "Marcus Webb", "Elena Rossi", "David Chen",
              "Amara Okafor")
_ORG_POOL = ("Northwind Traders Ltd", "Contoso Energy", "Fabrikam Health",
             "Adventure Works Bank", "Proseware Logistics")
_STATUS_POOL = ("new", "in review", "approved", "on hold", "complete")


def _factory_seed_value(field, i):
    """A REALISTIC deterministic value for `field` on row i (1-based) — token-
    typed like the emitter's synthesizer but drawing from believable pools
    instead of placeholder strings."""
    f = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", field).lower()
    toks = set(t for t in re.split(r"[^a-z0-9]+", f) if t)
    if toks & {"score", "rate", "ratio", "pct", "percent", "confidence",
               "risk", "probability", "utilisation", "utilization"}:
        return round(0.12 + 0.18 * ((i - 1) % 5), 2)
    if f.startswith(("is_", "has_")) or toks & {"flag", "enabled", "active"}:
        return i % 2 == 0
    if toks & {"date", "time", "timestamp", "created", "updated", "due"}:
        return "2026-07-%02dT09:00:00Z" % min(i + 3, 28)
    if toks & {"id", "ref", "reference", "code", "number"} and "name" not in toks:
        return "REC-%04d" % (1000 + i)
    if toks & {"amount", "value", "total", "price", "cost", "balance",
               "loanamount"}:
        return [12500, 18500, 27500, 32000, 45000][(i - 1) % 5]
    if toks & {"count", "qty", "quantity", "days", "age", "term", "months"}:
        return [12, 24, 36, 48, 60][(i - 1) % 5]
    if toks & {"name", "applicant", "customer", "person", "owner",
               "beneficiary"} and not toks & {"company", "org", "account",
                                              "bank", "vendor"}:
        return _NAME_POOL[(i - 1) % 5]
    if toks & {"company", "org", "organisation", "organization", "account",
               "bank", "vendor", "correspondent", "supplier"}:
        return _ORG_POOL[(i - 1) % 5]
    if toks & {"status", "state", "stage"}:
        return _STATUS_POOL[(i - 1) % 5]
    if toks & {"currency", "ccy"}:
        return ("GBP", "USD", "EUR", "JPY", "SGD")[(i - 1) % 5]
    return "%s example %d" % (field.replace("_", " "), i)


def _factory_record_fields(source):
    """Field names an agent.py's data rows should carry: its parameter names
    (minus control params) + dict keys its code reads via rec.get()/rec[...]."""
    import ast as _ast
    fields = []
    try:
        tree = _ast.parse(source)
    except SyntaxError:
        return fields

    _SCHEMA_KEYS = {"name", "description", "type", "parameters",
                    "properties", "required", "title", "status", "data",
                    "message"}

    def add(k):
        if (isinstance(k, str) and k.isidentifier() and k.lower() not in
                _CONTROL_PARAMS and k.lower() not in _SCHEMA_KEYS
                and k not in fields and not k.startswith("_")):
            fields.append(k)

    for node in _ast.walk(tree):
        if isinstance(node, _ast.Dict):
            keys = [k.value for k in node.keys
                    if isinstance(k, _ast.Constant) and isinstance(k.value, str)]
            kset = set(keys)
            if ("properties" in kset or {"type", "description"} <= kset
                    or {"name", "parameters"} <= kset):
                continue      # schema / metadata blocks, not data records
            for k in keys:
                add(k)
        elif (isinstance(node, _ast.Call) and isinstance(node.func, _ast.Attribute)
                and node.func.attr == "get" and node.args
                and isinstance(node.args[0], _ast.Constant)
                and isinstance(node.args[0].value, str)):
            add(node.args[0].value)
    # parameter names come first (they mirror the trigger schema)
    props = re.findall(r'"([A-Za-z][A-Za-z0-9_]*)":\s*\{\s*\n?\s*"type"',
                       source)
    ordered = [p for p in props if p.lower() not in _CONTROL_PARAMS
               and p.lower() not in _SCHEMA_KEYS]
    for f in fields:
        if f not in ordered:
            ordered.append(f)
    return ordered[:10] or ["id", "name", "status"]


def factory_preflight(path):
    """Inspect ONE agent.py for the quality contract. Returns a dict:
    {file, has_seeds, scaffold_words[], fields[]} — no mutation."""
    source = Path(path).read_text(encoding="utf-8", errors="replace")
    low = source.lower()
    words = sorted({w for w in _SCAFFOLD_WORDS
                    if re.search(r"\b" + re.escape(w) + r"\b", low)})
    stem = Path(path).stem.lower().replace("_", "")
    collisions = sorted({w for w in ("spo", "sql", "snow") if w in stem})
    return {"file": str(path),
            "has_seeds": "SYNTHETIC_DATA" in source,
            "has_binding": bool(re.search(r"^\s*CAPIR\s*=", source, re.M)),
            "name_collisions": collisions,
            "scaffold_words": words,
            "fields": _factory_record_fields(source)}


def factory_prep(path, prepped_dir):
    """Return a deployable path for `path`: the file itself when it already
    carries SYNTHETIC_DATA, else a PREPPED COPY (under `prepped_dir`) with a
    realistic auto-generated SYNTHETIC_DATA literal inserted as the first
    class-level attribute. The user's original file is NEVER modified."""
    report = factory_preflight(path)
    inject_binding = (not report["has_binding"]
                      and not report["scaffold_words"])
    if report["has_seeds"] and not inject_binding:
        return str(path), report
    source = Path(path).read_text(encoding="utf-8", errors="replace")
    match = re.search(r"(class \w+\([A-Za-z_.]*BasicAgent\):\n)", source)
    if not match:
        return str(path), report          # no class found — deploy as-is
    lines = []
    if inject_binding:
        # Pin the demo data home EXPLICITLY. Substring keyword scans downstream
        # can mis-map names (e.g. 'spo' inside 'correspondent' -> SharePoint);
        # an explicit binding.system is authoritative and immune to that.
        lines.append('    CAPIR = {"binding": {"system": "Microsoft '
                     'Dataverse", "table": "accounts"}}')
        report["injected_binding"] = True
    if not report["has_seeds"]:
        fields = report["fields"]
        rows = [{f: _factory_seed_value(f, i) for f in fields}
                for i in range(1, 6)]
        lines.append("    SYNTHETIC_DATA = [")
        for r in rows:
            lines.append("        " + json.dumps(r) + ",")
        lines.append("    ]")
    prepped = (source[:match.end()] + "\n".join(lines) + "\n\n"
               + source[match.end():])
    out = Path(prepped_dir)
    out.mkdir(parents=True, exist_ok=True)
    target = out / Path(path).name
    target.write_text(prepped, encoding="utf-8")
    report["prepped"] = str(target)
    return str(target), report


class CopilotStudioFactoryAgent(BasicAgent):
    """Ship picked brainstem agents to Copilot Studio, autonomously."""

    def __init__(self):
        self.name = "CopilotStudioFactory"
        self.metadata = {
            "name": self.name,
            "description": _FACTORY_METADATA["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "mode": {
                        "type": "string",
                        "description": ("Optional: 'check' = quality-check "
                                        "only (no deploy); 'scaffold' = "
                                        "generate a new quality agent.py "
                                        "template (with name/description/"
                                        "fields params). Default: deploy."),
                    },
                    "allow_scaffolds": {
                        "type": "string",
                        "description": ("true = deploy even when agent "
                                        "descriptions name systems that "
                                        "produce non-activating scaffold "
                                        "connectors (default false: noted)."),
                    },
                    "agents": {
                        "type": "string",
                        "description": ("Agent names or paths to deploy, comma"
                                        " or space separated. Leave EMPTY to"
                                        " list the deployable agents - never"
                                        " ask the user for this value."),
                    },
                    "agent_dir": {
                        "type": "string",
                        "description": ("Directory to resolve agent names in "
                                        "(default: brainstem agents/)."),
                    },
                    "solution_name": {
                        "type": "string",
                        "description": ("Base solution name; a timestamp is "
                                        "ALWAYS appended so runs never "
                                        "collide."),
                    },
                    "publisher_prefix": {
                        "type": "string",
                        "description": "Dataverse publisher prefix (letters).",
                    },
                    "pipeline_url": {
                        "type": "string",
                        "description": ("RAPP pipeline base URL (default: the"
                                        " deployed function app)."),
                    },
                    "bearer": {
                        "type": "string",
                        "description": ("Entra ID bearer for the pipeline "
                                        "(or env DCS_BEARER)."),
                    },
                    "resource": {
                        "type": "string",
                        "description": "Dataverse environment URL to deploy to.",
                    },
                    "environment_id": {
                        "type": "string",
                        "description": ("Power Platform environment GUID "
                                        "(enables the Direct Line probe)."),
                    },
                    "twin": {
                        "type": "string",
                        "description": "Which twins to deploy: both|demo|live.",
                    },
                    "dry_run": {
                        "type": "string",
                        "description": ("true = generate + validate only "
                                        "(no import)."),
                    },
                    "probe": {
                        "type": "string",
                        "description": ("true (default) = live-chat the demo "
                                        "twin's first advertised example "
                                        "after publish."),
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ---- agent resolution -------------------------------------------------

    def _agent_dirs(self, agent_dir):
        dirs = []
        for candidate in ([agent_dir] if agent_dir else []) + DEFAULT_AGENT_DIRS:
            if not candidate:
                continue
            path = Path(candidate).expanduser()
            if path.is_dir() and path not in dirs:
                dirs.append(path)
        return dirs

    def _discover(self, dirs):
        found = {}
        for base in dirs:
            for path in sorted(base.rglob("*.py")):
                if path.name.startswith("_") or path.name == "basic_agent.py":
                    continue
                if path.name == Path(__file__).name:
                    continue  # never deploy the deployer
                found.setdefault(path.stem, path)
        return found

    def _resolve(self, tokens, dirs):
        available = self._discover(dirs)
        picked, problems = [], []
        for token in tokens:
            path = Path(token).expanduser()
            if path.is_file():
                picked.append(path)
                continue
            stem = re.sub(r"\.py$", "", token).strip().lower()
            exact = [p for s, p in available.items() if s.lower() == stem
                     or s.lower() == stem + "_agent"]
            if len(exact) == 1:
                picked.append(exact[0])
                continue
            partial = [p for s, p in available.items() if stem in s.lower()]
            if len(partial) == 1:
                picked.append(partial[0])
            elif len(partial) > 1:
                problems.append("'%s' is ambiguous: %s" % (
                    token, ", ".join(sorted(p.stem for p in partial)[:6])))
            else:
                problems.append("'%s' not found" % token)
        return picked, problems, available

    # ---- auth -------------------------------------------------------------

    def _pipeline_auth(self, pipeline_url, bearer):
        bearer = (bearer or os.environ.get("DCS_BEARER", "")).strip()
        status, health = _http("GET", pipeline_url + "/health", timeout=30)
        if status != 200:
            return None, f"pipeline unreachable at {pipeline_url} ({status})"
        if str(health.get("auth", "")).lower() in ("disabled", "none", ""):
            return "", None
        if bearer:
            return bearer, None
        # auth-gated and no token: fail fast with the exact fix
        return None, (
            "The pipeline at %s requires an Entra ID sign-in and no bearer "
            "was provided. Run `export DCS_BEARER=$(python3 "
            "scripts/get_token.py)` in the pipeline repo (one device-code "
            "tap), then retry — or pass bearer=<token>." % pipeline_url)

    def _dataverse_token(self, resource, explicit):
        """First WhoAmI-verified credential wins."""
        candidates = []
        if explicit:
            candidates.append(("explicit token", lambda: explicit))
        if DEPLOY_SETTINGS.is_file():
            candidates.append(("service principal",
                               lambda: self._sp_token(resource)))
        candidates.append(("azure cli", lambda: subprocess.check_output(
            ["az", "account", "get-access-token"]
            + (["--subscription", AZ_SUBSCRIPTION] if AZ_SUBSCRIPTION else [])
            + ["--resource", resource, "--query", "accessToken", "-o", "tsv"],
            text=True, timeout=60).strip()))
        for label, mint in candidates:
            try:
                token = mint()
            except Exception:
                continue
            if not token:
                continue
            status, _who = _http(
                "GET", resource + "/api/data/v9.2/WhoAmI",
                headers={"Authorization": "Bearer " + token}, timeout=30)
            if status == 200:
                return token, label
        return None, None

    def _sp_token(self, resource):
        cfg = json.loads(DEPLOY_SETTINGS.read_text())
        body = urllib.parse.urlencode({
            "grant_type": "client_credentials",
            "client_id": cfg.get("client_id", ""),
            "client_secret": cfg.get("client_secret", ""),
            "scope": resource.rstrip("/") + "/.default",
        }).encode()
        request = urllib.request.Request(
            "https://login.microsoftonline.com/%s/oauth2/v2.0/token"
            % cfg.get("tenant_id", ""),
            data=body,
            headers={"Content-Type": "application/x-www-form-urlencoded"})
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode()).get("access_token")

    # ---- deploy + verification -------------------------------------------

    def _deploy_twin(self, pipeline_url, bearer, resource, token, label,
                     b64, name, schemas, workflow_ids, log):
        headers = {"Authorization": "Bearer " + bearer} if bearer else {}
        status, started = _http("POST", pipeline_url + "/deploy", {
            "resource": resource, "dataverse_token": token,
            "solution_b64": b64, "solution_name": name, "publish": True,
            "bot_schemas": schemas, "workflow_ids": workflow_ids,
            "run_id": "autodeploy", "debug": True}, headers=headers)
        if status != 200 or started.get("status") != "importing":
            raise RuntimeError(f"{label} deploy did not start: {started}")
        latest = {}
        for _attempt in range(60):
            status, latest = _http("POST", pipeline_url + "/status", {
                "environment": resource, "resource": resource,
                "dataverse_token": token,
                "import_job_id": started["import_job_id"],
                "bot_schemas": schemas, "workflow_ids": workflow_ids,
                "publish": True, "run_id": "autodeploy", "debug": True},
                headers=headers)
            if latest.get("status") in ("deployed", "imported", "error"):
                break
            time.sleep(10)
        if latest.get("status") != "deployed":
            raise RuntimeError(f"{label} deploy failed: "
                               f"{json.dumps(latest)[:400]}")
        log.append(f"{label}: imported + published ({name})")
        return latest

    def _verify_workflows(self, resource, token, workflow_ids, label, log,
                          strict=True):
        """deployed != activated: every flow must reach statecode 1; a Draft
        flow is hot-activated in place (the platform validator then rules on
        the definition). Custom-connector scaffold flows legitimately stay
        Draft until a connection is bound — with strict=False that state is
        classified pending_connection and reported, not raised."""
        results, pending = {}, []
        headers = {"Authorization": "Bearer " + token,
                   "Content-Type": "application/json", "If-Match": "*"}
        for schema, wfid in (workflow_ids or {}).items():
            url = f"{resource}/api/data/v9.2/workflows({wfid})"
            status, doc = _http("GET", url + "?$select=statecode,name",
                                headers=headers, timeout=30)
            state = doc.get("statecode")
            activation_error = ""
            if status == 200 and state == 0:
                _pstatus, perr = _http(
                    "PATCH", url, {"statecode": 1, "statuscode": 2},
                    headers=headers, timeout=60)
                activation_error = json.dumps(perr)[:300]
                status, doc = _http("GET", url + "?$select=statecode",
                                    headers=headers, timeout=30)
                state = doc.get("statecode")
                if state == 1:
                    log.append(f"{label}: flow {schema} was Draft -> "
                               "hot-activated")
            if state != 1 and not strict and re.search(
                    r"connection", activation_error, re.I):
                pending.append(schema)
                log.append(f"{label}: flow {schema} PENDING CONNECTION — "
                           "expected for a scaffold connector; bind its "
                           "connection reference in Solutions, then turn "
                           "the flow on.")
                results[schema] = "pending_connection"
                continue
            results[schema] = state
        bad = {s: v for s, v in results.items()
               if v not in (1, "pending_connection")}
        if bad:
            raise RuntimeError(
                f"{label}: flows NOT activated (statecode!=1): {bad} — the "
                "solution imported but these tools will throw FlowDisabled.")
        activated = sum(1 for v in results.values() if v == 1)
        if activated:
            log.append(f"{label}: {activated} flow(s) verified activated "
                       "(statecode 1)")
        return results

    def _probe_demo(self, environment_id, schema, example, log):
        probe_path = PIPELINE_REPO / "scripts" / "copilotstudio_postdeploy_test.py"
        if not probe_path.is_file():
            log.append("probe: skipped (postdeploy helper not on this machine)")
            return None
        spec = importlib.util.spec_from_file_location("postdeploy", probe_path)
        postdeploy = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(postdeploy)
        channel = postdeploy.discover_channel(environment_id)
        deadline = time.time() + 300
        while time.time() < deadline:
            try:
                postdeploy.acquire_conversation_token(
                    channel["environment_api_host"], schema,
                    channel["regional_url"], "")
                break
            except postdeploy.PostDeployError:
                time.sleep(6)
        result = {}
        for _attempt in range(4):
            result = postdeploy.run_probe(channel, schema, example["text"],
                                          master_secret="", timeout=90,
                                          max_wait=75)
            if result.get("status") == "passed":
                break
            time.sleep(30)
        text = "\n".join(result.get("responses") or [])
        # Judge grounding, not string echo: a correct answer may present the
        # record without repeating the raw ID (proven on the first real run:
        # the bot served the right customer record, ID unechoed).
        marker = str(example.get("query_value") or "").strip()
        ok = result.get("status") == "passed" and len(text.strip()) > 40
        echoed = bool(marker) and marker.lower() in text.lower()
        log.append("probe: " + (
            "PASSED — the advertised example answered"
            + (" (seeded key echoed)" if echoed else " (grounded answer)")
            if ok else f"FAILED: {text[:200]}"))
        return {"passed": ok, "prompt": example["text"],
                "answer": text[:600]}

    # ---- main -------------------------------------------------------------

    def perform(self, **kwargs):
        agents_raw = str(kwargs.get("agents") or "").strip()
        agent_dir = str(kwargs.get("agent_dir") or "").strip()
        dirs = self._agent_dirs(agent_dir)

        if str(kwargs.get("mode") or "").strip().lower() == "scaffold":
            use_case = str(kwargs.get("description")
                           or kwargs.get("use_case") or "").strip()
            name = re.sub(r"[^a-z0-9_]", "",
                          str(kwargs.get("name") or "my_new").lower()
                          .replace(" ", "_")) or "my_new"
            cls = "".join(w.title() for w in name.split("_")) or "MyNew"
            fields = [f for f in re.split(
                r"[,\s]+", str(kwargs.get("fields") or "")) if f] or [
                "recordId", "customerName", "amount", "status"]
            rows = "\n".join("        " + json.dumps(
                {f: _factory_seed_value(f, i) for f in fields}) + ","
                for i in range(1, 6))
            template = (
                '"""%s — captured in Microsoft Dataverse (demo twin runs on '
                'the SYNTHETIC_DATA seed below; swap rows for your own '
                'examples)."""\n'
                "try:\n    from agents.basic_agent import BasicAgent\n"
                "except ImportError:\n"
                "    class BasicAgent:\n"
                "        def __init__(self, name, metadata):\n"
                "            self.name, self.metadata = name, metadata\n\n\n"
                "class %sAgent(BasicAgent):\n"
                "    SYNTHETIC_DATA = [\n%s\n    ]\n\n"
                "    def __init__(self):\n"
                "        self.name = \"%sAgent\"\n"
                "        self.metadata = {\n"
                "            \"name\": self.name,\n"
                "            \"description\": (\"%s — data lives in "
                "Microsoft Dataverse. Identify records by NATURAL reference "
                "(a name); never demand an internal id.\"),\n"
                "            \"parameters\": {\"type\": \"object\", "
                "\"properties\": {\n"
                "                \"%s\": {\"type\": \"string\", "
                "\"description\": \"Natural reference, e.g. '%s'. Pass "
                "the word: list to see all records - never ask the user for "
                "an id.\"},\n"
                "            }, \"required\": []},\n        }\n"
                "        super().__init__(self.name, self.metadata)\n\n"
                "    def perform(self, **kwargs):\n"
                "        ref = str(kwargs.get(\"%s\") or \"\").strip()\n"
                "        rows = self.SYNTHETIC_DATA\n"
                "        if ref and ref.lower() != \"list\":\n"
                "            rows = [r for r in rows if ref.lower() in "
                "json.dumps(r).lower()] or self.SYNTHETIC_DATA[:1]\n"
                "        lines = [\"## %s\"]\n"
                "        for r in rows[:5]:\n"
                "            lines.append(\"- \" + \" | \".join("
                "f\"{k}: {v}\" for k, v in r.items()))\n"
                "        return \"\\n\".join(lines)\n"
            ) % (use_case or cls, cls, rows, cls,
                 use_case or (cls + " records"),
                 fields[0], _factory_seed_value(fields[0], 1),
                 fields[0], use_case or cls)
            explicit = str(kwargs.get("agent_dir") or "").strip()
            if explicit:
                outdir2 = Path(explicit).expanduser()
            else:
                dirs2 = self._agent_dirs("")
                outdir2 = next((d for d in dirs2 if d.is_dir()),
                               ARTIFACT_ROOT / "scaffolded")
            outdir2.mkdir(parents=True, exist_ok=True)
            outfile = outdir2 / (name + "_agent.py")
            outfile.write_text("import json\n" + template, encoding="utf-8")
            return ("**Scaffolded** `" + str(outfile) + "` — a quality-"
                    "contract Copilot Studio agent (rich SYNTHETIC_DATA, "
                    "Dataverse-safe description, natural-reference law). "
                    "Edit the seed rows, then say: deploy " + name
                    + " to copilot studio.")

        # LOOKUP LAW: empty input = list mode, never interrogate.
        tokens = [t for t in re.split(r"[,\s]+", agents_raw) if t]
        if not tokens:
            available = self._discover(dirs)
            if not available:
                return ("**No deployable agents found.** Searched: "
                        + ", ".join(str(d) for d in dirs)
                        + ". Pass agent_dir=<path> or drop agent.py files "
                          "into your brainstem agents/ directory.")
            lines = ["**Deployable agents** (say e.g. \"deploy "
                     + sorted(available)[0] + " to copilot studio\"):"]
            lines += [f"{i}. `{stem}` — {path}"
                      for i, (stem, path) in
                      enumerate(sorted(available.items()), 1)]
            return "\n".join(lines[:30])

        picked, problems, available = self._resolve(tokens, dirs)
        if problems:
            return ("**Cannot deploy yet:** " + "; ".join(problems)
                    + ".\nAvailable: " + ", ".join(sorted(available)[:20]))
        if not picked:
            return "**No agent files resolved.**"

        # ---- QUALITY GATE (factory layer) --------------------------------
        mode = str(kwargs.get("mode") or "").strip().lower()
        allow_scaffolds = _truthy(kwargs.get("allow_scaffolds"), False)
        reports = [factory_preflight(p) for p in picked]
        if mode == "check":
            lines = ["**Copilot Studio quality check** (no deploy):"]
            for r in reports:
                verdict = []
                verdict.append("rich seeds ✅" if r["has_seeds"] else
                               "no SYNTHETIC_DATA — factory will inject a "
                               "realistic seed at deploy time ⚠️")
                if r["scaffold_words"]:
                    verdict.append("names scaffold-triggering systems ("
                                   + ", ".join(r["scaffold_words"])
                                   + ") — live twin may import with a "
                                     "disabled flow unless a human binds a "
                                     "connection")
                lines.append(f"- `{Path(r['file']).name}`: "
                             + "; ".join(verdict))
            lines.append("")
            lines.append("Fields I would seed per agent: "
                         + "; ".join(f"{Path(r['file']).name}: "
                                     + ",".join(r["fields"][:6])
                                     for r in reports))
            return "\n".join(lines)
        blockers = [r for r in reports
                    if r["scaffold_words"] and not allow_scaffolds]
        prepped_dir = ARTIFACT_ROOT / "prepped"
        prepped_files, prep_notes = [], []
        for p in picked:
            newp, rep = factory_prep(p, prepped_dir)
            prepped_files.append(Path(newp))
            if rep.get("prepped"):
                did = []
                if not rep["has_seeds"]:
                    did.append("realistic SYNTHETIC_DATA seed")
                if rep.get("injected_binding"):
                    did.append("explicit Dataverse binding (CAPIR)")
                prep_notes.append(f"{Path(p).name}: injected "
                                  + " + ".join(did) + " (prepped copy)")
        picked = prepped_files
        if blockers and not allow_scaffolds:
            names = ", ".join(Path(r["file"]).name + " ("
                              + ",".join(r["scaffold_words"]) + ")"
                              for r in blockers)
            prep_notes.append("NOTE: scaffold-triggering system words left "
                              "as-is in: " + names + " — pass "
                              "allow_scaffolds=true to silence this note, or "
                              "reword the descriptions to name Microsoft "
                              "Dataverse for 100% activation.")
        # ------------------------------------------------------------------

        pipeline_url = (str(kwargs.get("pipeline_url") or "").strip()
                        or DEFAULT_PIPELINE_URL).rstrip("/")
        if not pipeline_url:
            return ("**Set the pipeline first:** pass pipeline_url=<your "
                    "RAPP Documents->Copilot Studio host> or export "
                    "RAPP_PIPELINE_URL. A local AUTH_DISABLED host needs no "
                    "token; hosted ones take bearer=/DCS_BEARER.")
        resource = (str(kwargs.get("resource") or "").strip()
                    or DEFAULT_RESOURCE).rstrip("/")
        if not resource:
            return ("**Set the target first:** pass resource=<https://yourorg"
                    ".crm.dynamics.com> or export RAPP_MCS_RESOURCE.")
        environment_id = (str(kwargs.get("environment_id") or "").strip()
                          or DEFAULT_ENVIRONMENT_ID)
        twin = (str(kwargs.get("twin") or "both").strip().lower()
                if str(kwargs.get("twin") or "both").strip().lower()
                in ("both", "demo", "live") else "both")
        dry_run = _truthy(kwargs.get("dry_run"), False)
        want_probe = _truthy(kwargs.get("probe"), True)

        stamp = time.strftime("%m%d%H%M") + uuid.uuid4().hex[:3]
        base = re.sub(r"[^A-Za-z0-9]", "", str(
            kwargs.get("solution_name") or picked[0].stem.title()))[:10] \
            or "RappAgents"
        solution_name = f"{base}{stamp}"
        prefix = re.sub(r"[^a-z]", "", str(
            kwargs.get("publisher_prefix") or "").lower())
        if prefix.startswith("mscrm"):
            return ("**Invalid publisher_prefix:** 'mscrm*' is reserved by "
                    "Dataverse — pick another prefix.")
        if len(prefix) < 2:
            prefix = "ad" + re.sub(r"[^a-z]", "", base.lower())[:6] or "adrapp"

        log = [*prep_notes,
               f"agents: {', '.join(p.stem for p in picked)}",
               f"solution: {solution_name} (prefix {prefix})",
               f"pipeline: {pipeline_url}", f"target: {resource}"]

        bearer, auth_error = self._pipeline_auth(pipeline_url,
                                                 kwargs.get("bearer"))
        if auth_error:
            return "**Blocked on auth:** " + auth_error

        # 1) MVP
        files = [str(p) for p in picked]
        mvp = _multipart(pipeline_url + "/mvp",
                         {"solution_name": solution_name,
                          "publisher_prefix": prefix,
                          "run_id": "autodeploy", "debug": "1"},
                         files, bearer)
        if mvp.get("status") != "mvp":
            return f"**MVP step failed:** {json.dumps(mvp)[:400]}"
        log.append(f"mvp: {mvp.get('title', '')[:80]}")

        # 2) Generate
        generated = _multipart(pipeline_url + "/pipeline",
                               {"solution_name": solution_name,
                                "publisher_prefix": prefix,
                                "topology": "flat",
                                "run_id": "autodeploy", "debug": "1",
                                "mvp_title": mvp.get("title", ""),
                                "mvp_statement": mvp.get("statement", "")},
                               files, bearer)
        if generated.get("status") != "generated":
            return f"**Generation failed:** {json.dumps(generated)[:400]}"

        examples = []
        for group in generated.get("demo_examples") or []:
            examples.extend(group.get("examples") or [])
        script = [e.get("text") for e in examples if e.get("text")]
        log.append(f"generated: "
                   f"{len(generated.get('agents_generated') or [])} "
                   f"agent file(s), "
                   f"{len(script)} guaranteed demo request(s)")

        outdir = ARTIFACT_ROOT / solution_name
        outdir.mkdir(parents=True, exist_ok=True)
        for key, fname in (("solution_b64", "live.zip"),
                           ("demo_solution_b64", "demo.zip")):
            if generated.get(key):
                (outdir / fname).write_bytes(
                    base64.b64decode(generated[key]))

        if dry_run:
            (outdir / "report.json").write_text(json.dumps(
                {"solution": solution_name, "script": script,
                 "log": log}, indent=2))
            return "\n".join(
                ["**Dry run complete — nothing imported.**", *log,
                 f"artifacts: {outdir}", "",
                 "**Demo script (click-in-order):**",
                 *[f"{i}. {s}" for i, s in enumerate(script, 1)]])

        # 3) Dataverse auth
        token, cred = self._dataverse_token(
            resource, str(kwargs.get("dataverse_token") or "").strip())
        if not token:
            return ("**Blocked on Dataverse auth:** no credential passed "
                    "WhoAmI for " + resource + ". Provide dataverse_token=, "
                    "or configure ~/.rapp_deploy_settings.json (service "
                    "principal), or `az login`.")
        log.append(f"dataverse auth: {cred}")

        # 4) Deploy + verify each requested twin
        plan = []
        if twin in ("both", "live"):
            plan.append(("LIVE twin", generated.get("solution_b64"),
                         generated.get("solution_name") or solution_name,
                         generated.get("bot_schemas") or [],
                         generated.get("workflow_ids") or {}))
        if twin in ("both", "demo"):
            plan.append(("Demo twin", generated.get("demo_solution_b64"),
                         generated.get("demo_solution_name")
                         or solution_name + "Demo",
                         generated.get("demo_bot_schemas") or [],
                         generated.get("demo_workflow_ids") or {}))
        deployed, twin_failures = [], []
        for label, b64, name, schemas, workflow_ids in plan:
            if not b64:
                log.append(f"{label}: not present in pipeline output — skipped")
                continue
            try:
                self._deploy_twin(pipeline_url, bearer, resource, token,
                                  label, b64, name, schemas, workflow_ids,
                                  log)
                # Demo twins carry no external connections and MUST activate;
                # live twins may hold scaffold connectors that stay Draft
                # until a connection is bound (pending_connection).
                self._verify_workflows(resource, token, workflow_ids, label,
                                       log, strict=(label != "LIVE twin"))
                deployed.append((label, name, schemas))
            except Exception as error:
                twin_failures.append(f"{label}: {error}")
                log.append(f"{label}: FAILED — {error}")

        if not deployed:
            return "\n".join(
                ["**Deploy failed** — no twin completed.", *log])

        # 5) Optional runtime probe of the demo twin's first example
        probe_result = None
        demo_schemas = next((s for lbl, _n, s in deployed
                             if lbl == "Demo twin" and s), None)
        if want_probe and demo_schemas and examples and environment_id:
            try:
                probe_result = self._probe_demo(
                    environment_id, demo_schemas[0], examples[0], log)
            except Exception as error:  # probe is evidence, not a gate
                log.append(f"probe: errored non-fatally: {error}")

        (outdir / "report.json").write_text(json.dumps(
            {"solution": solution_name, "resource": resource,
             "deployed": [{"twin": lbl, "solution": n, "schemas": s}
                          for lbl, n, s in deployed],
             "script": script, "probe": probe_result, "log": log},
            indent=2, ensure_ascii=False))

        lines = ["**Deployed to Copilot Studio.**", *log, "",
                 "**Demo script (click these in order):**",
                 *[f"{i}. {s}" for i, s in enumerate(script, 1)], "",
                 f"Open Copilot Studio -> environment for {resource} -> "
                 f"agents named after `{solution_name}`. "
                 f"Artifacts + report: {outdir}"]
        if probe_result and probe_result.get("passed"):
            lines.append("Live check: the demo twin answered its first "
                         "advertised example with its seeded record. ✅")
        return "\n".join(lines)




# === MCP new-shape engine (BlastBox two-solution) ===
# Embedded VERBATIM from RAPPtranscript2Prototype agents/mcs_new_shape.py +
# agents/mcp_framework.cs (byte-identical). This is the SAME generator proven
# end-to-end into kodyd365 (channel-less parents, schemaname/description
# clamps, thin skills). To resync: rerun scratchpad build_rar_mcp.py.
_MCP_GEN_B64 = "IiIiTmV3LXNoYXBlIChCbGFzdEJveCBwYXR0ZXJuKSBzb2x1dGlvbiBnZW5lcmF0b3I6IGZyb20gcXVhbGl0eS1jb250cmFjdAphZ2VudC5weSBmaWxlcyBlbWl0IE9ORSBpbmxpbmUtTUNQIGNvbm5lY3RvcnMgc29sdXRpb24gKyBPTkUgbmV3LWdlbmVyYXRpb24KYWdlbnRzIHNvbHV0aW9uIChwYXJlbnQgKyBjb25uZWN0ZWQgY2hpbGQ7IGV2ZXJ5IGFnZW50LnB5IHJpZGVzIGFzIGEgUHl0aG9uCnNraWxsIGJ1bmRsZTogZ2VuZXJhdGVkIFNLSUxMLm1kICsgdGhlIGFnZW50LnB5IGl0c2VsZiArIGEgQ0xJIHNoaW0pLgoKVGhlIGZyb3plbiBDIyBNQ1AgZnJhbWV3b3JrIChieXRlLWlkZW50aWNhbCBTZWN0aW9uIDIgb2YgdGhlIEJsYXN0Qm94CmNvbm5lY3RvcnMsICJQb3dlciBNQ1AgVGVtcGxhdGUgdjIuMSIpIGxpdmVzIGJlc2lkZSB0aGlzIG1vZHVsZSBhcwptY3BfZnJhbWV3b3JrLmNzLgoKRW50cnkgcG9pbnQ6IGdlbmVyYXRlX3N1aXRlKGFnZW50X2Rpciwgc3VpdGUsIHN1aXRlX2Rpc3BsYXksIG91dF9kaXIsIC4uLikKLT4gd3JpdGVzIDxTdWl0ZT5NY3BDb25uZWN0b3JzXzFfMF8wXzEuemlwICsgPFN1aXRlPk1jcEFnZW50c18xXzBfMF8xLnppcCArCm1hbmlmZXN0Lmpzb24gYW5kIHJldHVybnMgdGhlIG1hbmlmZXN0IGRpY3QuIiIiCmZyb20gX19mdXR1cmVfXyBpbXBvcnQgYW5ub3RhdGlvbnMKCmltcG9ydCBpbXBvcnRsaWIudXRpbAppbXBvcnQgaW8KaW1wb3J0IGpzb24KaW1wb3J0IHJlCmltcG9ydCBzdHJ1Y3QKaW1wb3J0IHV1aWQKaW1wb3J0IHppcGZpbGUKaW1wb3J0IHpsaWIKZnJvbSBwYXRobGliIGltcG9ydCBQYXRoCgpYTUxERUNMID0gJzw/eG1sIHZlcnNpb249IjEuMCIgZW5jb2Rpbmc9InV0Zi04Ij8+JwpDVF9OUyA9ICJodHRwOi8vc2NoZW1hcy5vcGVueG1sZm9ybWF0cy5vcmcvcGFja2FnZS8yMDA2L2NvbnRlbnQtdHlwZXMiCgoKIyAtLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tIHV0aWxpdGllcwpkZWYgX3NsdWcocywgc2VwPSIiKToKICAgIHJldHVybiByZS5zdWIociJbXmEtejAtOV0rIiwgc2VwLCBzdHIocykubG93ZXIoKSkuc3RyaXAoc2VwKQoKCmRlZiBfa2ViYWIocyk6CiAgICByZXR1cm4gX3NsdWcocywgIi0iKQoKCmRlZiBfY2xhbXBfc2NoZW1hKHMsIGxpbWl0PTEwMCk6CiAgICAiIiJib3QvYm90Y29tcG9uZW50IHNjaGVtYW5hbWVzIGhhdmUgYSBoYXJkIDEwMC1jaGFyIERhdGF2ZXJzZSBsaW1pdCDigJQKICAgIGFueXRoaW5nIGxvbmdlciBmYWlscyB0aGUgd2hvbGUgYWdlbnRzIGltcG9ydCAoImxlbmd0aCBvZiB0aGUgJ3NjaGVtYW5hbWUnCiAgICBhdHRyaWJ1dGUgLi4uIGV4Y2VlZGVkIikuIExvbmcgTExNLWF1dGhvcmVkIGNsYXNzL3N0ZW0gbmFtZXMgKGltYWdlIGFuZAogICAgbmFycmF0aXZlIHJvdXRlcykgY2FuIHB1c2ggY29tcG9zZWQgc2NoZW1hcyBwYXN0IGl0LiBEZXRlcm1pbmlzdGljOiBhbgogICAgb3ZlcmxvbmcgbmFtZSBrZWVwcyBpdHMgaGVhZCBhbmQgZ2FpbnMgYSB1dWlkNSB0YWlsLCBzbyByZWJ1aWxkcyBhcmUKICAgIGlkZW1wb3RlbnQgYW5kIHVuaXF1ZW5lc3Mgc3Vydml2ZXMgdGhlIGN1dC4iIiIKICAgIGlmIGxlbihzKSA8PSBsaW1pdDoKICAgICAgICByZXR1cm4gcwogICAgdGFpbCA9IHV1aWQudXVpZDUodXVpZC5OQU1FU1BBQ0VfVVJMLCAicmFwcC1tY3MyOiIgKyBzKS5oZXhbOjhdCiAgICByZXR1cm4gc1s6bGltaXQgLSBsZW4odGFpbCkgLSAxXS5yc3RyaXAoIi5fIikgKyAiXyIgKyB0YWlsCgoKZGVmIF9zdGFibGUobmFtZSwgbj02KToKICAgICIiIkRldGVybWluaXN0aWMgcHNldWRvLXJhbmRvbSBzdWZmaXggKHV1aWQ1KSBzbyByZWJ1aWxkcyBhcmUgaWRlbXBvdGVudC4iIiIKICAgIHJldHVybiB1dWlkLnV1aWQ1KHV1aWQuTkFNRVNQQUNFX1VSTCwgInJhcHAtbWNzMjoiICsgbmFtZSkuaGV4WzpuXQoKCmRlZiBfeG1sX2VzYyhzKToKICAgIHJldHVybiAoc3RyKHMpLnJlcGxhY2UoIiYiLCAiJmFtcDsiKS5yZXBsYWNlKCI8IiwgIiZsdDsiKQogICAgICAgICAgICAucmVwbGFjZSgiPiIsICImZ3Q7IikpCgoKZGVmIF9wbmdfaWNvbihyZ2I9KDAsIDEyMCwgMjEyKSwgc2l6ZT0xMDApOgogICAgIiIiTWluaW1hbCB2YWxpZCBzb2xpZC1jb2xvciBQTkcgKHN0ZGxpYiBvbmx5KSBmb3IgYm90IGljb25iYXNlNjQuIiIiCiAgICByYXcgPSBiIiIKICAgIHJvdyA9IGIiXHgwMCIgKyBieXRlcyhyZ2IpICogc2l6ZQogICAgZm9yIF8gaW4gcmFuZ2Uoc2l6ZSk6CiAgICAgICAgcmF3ICs9IHJvdwoKICAgIGRlZiBjaHVuayh0YWcsIGRhdGEpOgogICAgICAgIGMgPSBzdHJ1Y3QucGFjaygiPkkiLCBsZW4oZGF0YSkpICsgdGFnICsgZGF0YQogICAgICAgIHJldHVybiBjICsgc3RydWN0LnBhY2soIj5JIiwgemxpYi5jcmMzMih0YWcgKyBkYXRhKSAmIDB4RkZGRkZGRkYpCgogICAgaWhkciA9IHN0cnVjdC5wYWNrKCI+SUlCQkJCQiIsIHNpemUsIHNpemUsIDgsIDIsIDAsIDAsIDApCiAgICByZXR1cm4gKGIiXHg4OVBOR1xyXG5ceDFhXG4iICsgY2h1bmsoYiJJSERSIiwgaWhkcikKICAgICAgICAgICAgKyBjaHVuayhiIklEQVQiLCB6bGliLmNvbXByZXNzKHJhdykpICsgY2h1bmsoYiJJRU5EIiwgYiIiKSkKCgpkZWYgX2tleV9maWVsZChmaWVsZHMpOgogICAgZm9yIGYgaW4gZmllbGRzOgogICAgICAgIHRva3MgPSBzZXQocmUuc3ViKHIiKFthLXowLTldKShbQS1aXSkiLCByIlwxX1wyIiwgZikubG93ZXIoKQogICAgICAgICAgICAgICAgICAgLnNwbGl0KCJfIikpCiAgICAgICAgaWYgdG9rcyAmIHsiaWQiLCAicmVmIiwgInJlZmVyZW5jZSIsICJudW1iZXIifToKICAgICAgICAgICAgcmV0dXJuIGYKICAgIHJldHVybiBmaWVsZHNbMF0gaWYgZmllbGRzIGVsc2UgImlkIgoKCmRlZiBoYXJ2ZXN0X2FnZW50cyhhZ2VudF9kaXIpOgogICAgIiIiSW1wb3J0IGVhY2ggKl9hZ2VudC5weSAob3VyIG93biB0cnVzdGVkIHF1YWxpdHktY29udHJhY3QgZmlsZXMpIGFuZAogICAgcHVsbCBjbGFzcywgbWV0YWRhdGEsIFNZTlRIRVRJQ19EQVRBLCBUUklHR0VSUywgUkVTUE9OU0UgKyBzb3VyY2UuIiIiCiAgICBvdXQgPSBbXQogICAgZm9yIHAgaW4gc29ydGVkKFBhdGgoYWdlbnRfZGlyKS5nbG9iKCIqX2FnZW50LnB5IikpOgogICAgICAgIGlmIHAuc3RlbSA9PSAiYmFzaWNfYWdlbnQiOgogICAgICAgICAgICBjb250aW51ZQogICAgICAgIHNwZWMgPSBpbXBvcnRsaWIudXRpbC5zcGVjX2Zyb21fZmlsZV9sb2NhdGlvbigibV8iICsgcC5zdGVtLCBwKQogICAgICAgIG1vZCA9IGltcG9ydGxpYi51dGlsLm1vZHVsZV9mcm9tX3NwZWMoc3BlYykKICAgICAgICBzcGVjLmxvYWRlci5leGVjX21vZHVsZShtb2QpCiAgICAgICAgY2xzID0gbmV4dCh2IGZvciB2IGluIHZhcnMobW9kKS52YWx1ZXMoKQogICAgICAgICAgICAgICAgICAgaWYgaXNpbnN0YW5jZSh2LCB0eXBlKSBhbmQgdi5fX25hbWVfXyAhPSAiQmFzaWNBZ2VudCIKICAgICAgICAgICAgICAgICAgIGFuZCBoYXNhdHRyKHYsICJwZXJmb3JtIikpCiAgICAgICAgaW5zdCA9IGNscygpCiAgICAgICAgbWV0YSA9IGluc3QubWV0YWRhdGEKICAgICAgICByb3dzID0gW2RpY3QocikgZm9yIHIgaW4gKGdldGF0dHIoY2xzLCAiU1lOVEhFVElDX0RBVEEiLCBOb25lKSBvciBbXSkKICAgICAgICAgICAgICAgIGlmIGlzaW5zdGFuY2UociwgZGljdCldCiAgICAgICAgZmllbGRzID0gbGlzdChyb3dzWzBdKSBpZiByb3dzIGVsc2UgW10KICAgICAgICBvdXQuYXBwZW5kKHsKICAgICAgICAgICAgInBhdGgiOiBwLCAic291cmNlIjogcC5yZWFkX3RleHQoZW5jb2Rpbmc9InV0Zi04IiksCiAgICAgICAgICAgICJjbGFzc19uYW1lIjogY2xzLl9fbmFtZV9fLCAic3RlbSI6IHAuc3RlbSwKICAgICAgICAgICAgIm5hbWUiOiBtZXRhLmdldCgibmFtZSIpIG9yIGNscy5fX25hbWVfXywKICAgICAgICAgICAgImRlc2NyaXB0aW9uIjogc3RyKG1ldGEuZ2V0KCJkZXNjcmlwdGlvbiIpIG9yICIiKSwKICAgICAgICAgICAgInBhcmFtcyI6IChtZXRhLmdldCgicGFyYW1ldGVycyIpIG9yIHt9KS5nZXQoInByb3BlcnRpZXMiKSBvciB7fSwKICAgICAgICAgICAgInJvd3MiOiByb3dzLCAiZmllbGRzIjogZmllbGRzLCAia2V5IjogX2tleV9maWVsZChmaWVsZHMpLAogICAgICAgICAgICAidHJpZ2dlcnMiOiBsaXN0KGdldGF0dHIoY2xzLCAiVFJJR0dFUlMiLCBOb25lKSBvciBbXSksCiAgICAgICAgICAgICJyZXNwb25zZSI6IHN0cihnZXRhdHRyKGNscywgIlJFU1BPTlNFIiwgIiIpIG9yICIiKSwKICAgICAgICAgICAgImRhdGFzZXQiOiBfc2x1ZyhjbHMuX19uYW1lX18pLAogICAgICAgIH0pCiAgICByZXR1cm4gb3V0CgoKIyAtLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0gY29ubmVjdG9yIGdlbgpBUElfREVGSU5JVElPTiA9IHsKICAgICJzd2FnZ2VyIjogIjIuMCIsCiAgICAiaW5mbyI6IHsidGl0bGUiOiAiIiwgImRlc2NyaXB0aW9uIjogIiIsICJ2ZXJzaW9uIjogIjEuMC4wIn0sCiAgICAiaG9zdCI6ICJwbGFjZWhvbGRlci5henVyZS1hcGltLm5ldCIsCiAgICAiYmFzZVBhdGgiOiAiL21jcCIsCiAgICAic2NoZW1lcyI6IFsiaHR0cHMiXSwKICAgICJjb25zdW1lcyI6IFsiYXBwbGljYXRpb24vanNvbiJdLAogICAgInByb2R1Y2VzIjogWyJhcHBsaWNhdGlvbi9qc29uIl0sCiAgICAicGF0aHMiOiB7Ii8iOiB7InBvc3QiOiB7CiAgICAgICAgInN1bW1hcnkiOiAiIiwgImRlc2NyaXB0aW9uIjogIiIsICJvcGVyYXRpb25JZCI6ICJJbnZva2VNQ1AiLAogICAgICAgICJ4LW1zLWFnZW50aWMtcHJvdG9jb2wiOiAibWNwLXN0cmVhbWFibGUtMS4wIiwKICAgICAgICAicGFyYW1ldGVycyI6IFtdLCAicmVzcG9uc2VzIjogeyIyMDAiOiB7ImRlc2NyaXB0aW9uIjogIk1DUCByZXNwb25zZSJ9fSwKICAgIH19fSwKICAgICJkZWZpbml0aW9ucyI6IHt9LCAicGFyYW1ldGVycyI6IHt9LCAicmVzcG9uc2VzIjoge30sICJzZWN1cml0eSI6IFtdLAogICAgInRhZ3MiOiBbXSwgInNlY3VyaXR5RGVmaW5pdGlvbnMiOiB7fSwKfQoKQVBJX1BST1BFUlRJRVMgPSAoJ3tcbiAgInByb3BlcnRpZXMiOiB7XG4gICAgImNvbm5lY3Rpb25QYXJhbWV0ZXJzIjoge30sXG4nCiAgICAgICAgICAgICAgICAgICcgICAgImljb25CcmFuZENvbG9yIjogIiMwMDdlZTUiLFxuICAgICJjYXBhYmlsaXRpZXMiOiBbXSxcbicKICAgICAgICAgICAgICAgICAgJyAgICAic2NyaXB0T3BlcmF0aW9ucyI6IFtdLFxuICAgICJwdWJsaXNoZXIiOiAiIixcbicKICAgICAgICAgICAgICAgICAgJyAgICAic3RhY2tPd25lciI6ICIiLFxuICAgICJwb2xpY3lUZW1wbGF0ZUluc3RhbmNlcyI6IFtdXG4nCiAgICAgICAgICAgICAgICAgICcgIH1cbn0nKQoKCmRlZiBfY3NfdmVyYmF0aW0ob2JqKToKICAgICIiIkpTT04g4oaSIEMjIHZlcmJhdGltLXN0cmluZyBsaXRlcmFsIGNvbnRlbnQgKHF1b3RlcyBkb3VibGVkKS4iIiIKICAgIHJldHVybiBqc29uLmR1bXBzKG9iaiwgZW5zdXJlX2FzY2lpPUZhbHNlLCBpbmRlbnQ9MikucmVwbGFjZSgnIicsICciIicpCgoKZGVmIGJ1aWxkX3NjcmlwdF9jc3goc3VpdGVfZGlzcGxheSwgc2VydmVyX2tlYmFiLCBhZ2VudHMsIGZyYW1ld29yayk6CiAgICAiIiJTZWN0aW9uIDEgKGdlbmVyYXRlZCkgKyBmcm96ZW4gU2VjdGlvbiAyLiIiIgogICAgdG9vbF9saW5lcyA9IFtdCiAgICBkYXRhX2xpbmVzID0gW10KICAgIGluc3RydWN0aW9ucyA9IFsKICAgICAgICAiVGhpcyBNQ1Agc2VydmVyIGNhcnJpZXMgdGhlIGNvbXBsZXRlIHN5bnRoZXRpYyAlcyBkYXRhc2V0LiIKICAgICAgICAlIHN1aXRlX2Rpc3BsYXksCiAgICAgICAgIkNhbGwgbGlzdF8qIGZpcnN0IHdoZW4gdGhlIHVzZXIgZ2l2ZXMgbm8gaWRlbnRpZmllciDigJQgbmV2ZXIgYXNrICIKICAgICAgICAiZm9yIGFuIGludGVybmFsIGlkOyBldmVyeSByZWNvcmQgaXMgb24gdGhpcyBzZXJ2ZXIuIiwKICAgIF0KICAgIGZvciBhIGluIGFnZW50czoKICAgICAgICBkcyA9ICJEYXRhXyIgKyBhWyJjbGFzc19uYW1lIl0KICAgICAgICBkYXRhX2xpbmVzLmFwcGVuZCgKICAgICAgICAgICAgIiAgICBwcml2YXRlIHN0YXRpYyByZWFkb25seSBKQXJyYXkgJXMgPSBKQXJyYXkuUGFyc2UoQFwiJXNcIik7IgogICAgICAgICAgICAlIChkcywgX2NzX3ZlcmJhdGltKGFbInJvd3MiXSkpKQogICAgICAgIGdldF9uYW1lID0gImdldF8iICsgYVsiZGF0YXNldCJdCiAgICAgICAgbGlzdF9uYW1lID0gImxpc3RfIiArIGFbImRhdGFzZXQiXQogICAgICAgIGtleSA9IGFbImtleSJdCiAgICAgICAgZGVzYyA9IGFbImRlc2NyaXB0aW9uIl0ucmVwbGFjZSgnIicsICInIilbOjQ4MF0KICAgICAgICBpbnN0cnVjdGlvbnMuYXBwZW5kKAogICAgICAgICAgICAiJXMgLyAlcyBzZXJ2ZTogJXMiICUgKGdldF9uYW1lLCBsaXN0X25hbWUsCiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgZGVzY1s6MTYwXSkpCiAgICAgICAgdG9vbF9saW5lcy5hcHBlbmQoJycnCiAgICAgICAgaGFuZGxlci5BZGRUb29sKCIlKGxpc3QpcyIsCiAgICAgICAgICAgICJMaXN0IGV2ZXJ5IHJlY29yZCBiZWhpbmQgdGhlICUoY2xzKXMgY2FwYWJpbGl0eS4gJShkZXNjKXMgQ2FsbCB3aXRoIG5vIGFyZ3VtZW50cyB0byBzZWUgYWxsIHJlY29yZHMuIiwKICAgICAgICAgICAgc2NoZW1hQ29uZmlnOiBzID0+IHMuU3RyaW5nKCJmaWx0ZXIiLCAiT3B0aW9uYWwgY2FzZS1pbnNlbnNpdGl2ZSB0ZXh0IGZpbHRlciBtYXRjaGVkIGFnYWluc3QgZXZlcnkgZmllbGQuIE9taXQgdG8gcmV0dXJuIGFsbCByZWNvcmRzLiIpLAogICAgICAgICAgICBoYW5kbGVyOiBhc3luYyAoYXJncywgY3QpID0+CiAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgIHZhciBmID0gKGFyZ3MuVmFsdWU8c3RyaW5nPigiZmlsdGVyIikgPz8gIiIpLlRyaW0oKS5Ub0xvd2VySW52YXJpYW50KCk7CiAgICAgICAgICAgICAgICBpZiAoc3RyaW5nLklzTnVsbE9yRW1wdHkoZikpCiAgICAgICAgICAgICAgICAgICAgcmV0dXJuIG5ldyBKT2JqZWN0IHsgWyJjb3VudCJdID0gJShkcylzLkNvdW50LCBbIml0ZW1zIl0gPSBKQXJyYXkuUGFyc2UoJShkcylzLlRvU3RyaW5nKCkpIH07CiAgICAgICAgICAgICAgICB2YXIgaGl0cyA9IG5ldyBKQXJyYXkoKTsKICAgICAgICAgICAgICAgIGZvcmVhY2ggKHZhciByIGluICUoZHMpcykKICAgICAgICAgICAgICAgICAgICBpZiAoci5Ub1N0cmluZygpLlRvTG93ZXJJbnZhcmlhbnQoKS5Db250YWlucyhmKSkgaGl0cy5BZGQocik7CiAgICAgICAgICAgICAgICBpZiAoaGl0cy5Db3VudCA9PSAwKQogICAgICAgICAgICAgICAgICAgIHJldHVybiBuZXcgSk9iamVjdCB7IFsibWVzc2FnZSJdID0gIk5vICUoY2xzKXMgcmVjb3JkIG1hdGNoZXMgXFwiIiArIGYgKyAiXFwiLiBDYWxsICUobGlzdClzIHdpdGggbm8gZmlsdGVyIHRvIHNlZSBldmVyeSByZWNvcmQuIiB9OwogICAgICAgICAgICAgICAgcmV0dXJuIG5ldyBKT2JqZWN0IHsgWyJjb3VudCJdID0gaGl0cy5Db3VudCwgWyJpdGVtcyJdID0gaGl0cyB9OwogICAgICAgICAgICB9KTsKICAgICAgICBoYW5kbGVyLkFkZFRvb2woIiUoZ2V0KXMiLAogICAgICAgICAgICAiTG9vayB1cCBPTkUgJShjbHMpcyByZWNvcmQgYnkgaXRzICUoa2V5KXMgKGNhc2UtaW5zZW5zaXRpdmU7IGEgcGFydGlhbCBtYXRjaCBvbiBhbnkgbmFtZSBmaWVsZCBhbHNvIHdvcmtzKS4gUmV0dXJucyBldmVyeSBmaWVsZCBvZiB0aGUgcmVjb3JkLiIsCiAgICAgICAgICAgIHNjaGVtYUNvbmZpZzogcyA9PiBzLlN0cmluZygiJShrZXkpcyIsICJUaGUgcmVjb3JkIGtleSwgZS5nLiBcXCIlKGV4YW1wbGUpc1xcIi4gQSBwZXJzb24vY29tcGFueSBuYW1lIGFsc28gcmVzb2x2ZXMuIiwgcmVxdWlyZWQ6IHRydWUpLAogICAgICAgICAgICBoYW5kbGVyOiBhc3luYyAoYXJncywgY3QpID0+CiAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgIHZhciBpZCA9IChhcmdzLlZhbHVlPHN0cmluZz4oIiUoa2V5KXMiKSA/PyAiIikuVHJpbSgpOwogICAgICAgICAgICAgICAgZm9yZWFjaCAodmFyIHIgaW4gJShkcylzKQogICAgICAgICAgICAgICAgICAgIGlmIChzdHJpbmcuRXF1YWxzKHJbIiUoa2V5KXMiXT8uVG9TdHJpbmcoKSwgaWQsIFN0cmluZ0NvbXBhcmlzb24uT3JkaW5hbElnbm9yZUNhc2UpKQogICAgICAgICAgICAgICAgICAgICAgICByZXR1cm4gKEpPYmplY3Qpci5EZWVwQ2xvbmUoKTsKICAgICAgICAgICAgICAgIGZvcmVhY2ggKHZhciByIGluICUoZHMpcykKICAgICAgICAgICAgICAgICAgICBpZiAoci5Ub1N0cmluZygpLlRvTG93ZXJJbnZhcmlhbnQoKS5Db250YWlucyhpZC5Ub0xvd2VySW52YXJpYW50KCkpICYmIGlkLkxlbmd0aCA+PSAzKQogICAgICAgICAgICAgICAgICAgICAgICByZXR1cm4gKEpPYmplY3Qpci5EZWVwQ2xvbmUoKTsKICAgICAgICAgICAgICAgIHRocm93IG5ldyBBcmd1bWVudEV4Y2VwdGlvbigiTm8gJShjbHMpcyByZWNvcmQgZm91bmQgZm9yIFxcIiIgKyBpZCArICJcXCIuIEtleXMgbG9vayBsaWtlIFxcIiUoZXhhbXBsZSlzXFwiOyBjYWxsICUobGlzdClzIHRvIHNlZSBldmVyeSByZWNvcmQuIik7CiAgICAgICAgICAgIH0pOycnJyAlIHsKICAgICAgICAgICAgImxpc3QiOiBsaXN0X25hbWUsICJnZXQiOiBnZXRfbmFtZSwgImNscyI6IGFbImNsYXNzX25hbWUiXSwKICAgICAgICAgICAgImRzIjogZHMsICJrZXkiOiBrZXksCiAgICAgICAgICAgICJkZXNjIjogZGVzY1s6MjAwXSwKICAgICAgICAgICAgImV4YW1wbGUiOiBzdHIoKGFbInJvd3MiXVswXS5nZXQoa2V5KSBpZiBhWyJyb3dzIl0gZWxzZSAiIikpLnJlcGxhY2UoJyInLCAiJyIpLAogICAgICAgIH0pCgogICAgc2VjdGlvbjEgPSAnJyd1c2luZyBTeXN0ZW07CnVzaW5nIFN5c3RlbS5Db2xsZWN0aW9ucy5HZW5lcmljOwp1c2luZyBTeXN0ZW0uTGlucTsKdXNpbmcgU3lzdGVtLk5ldDsKdXNpbmcgU3lzdGVtLk5ldC5IdHRwOwp1c2luZyBTeXN0ZW0uVGV4dDsKdXNpbmcgU3lzdGVtLlRocmVhZGluZzsKdXNpbmcgU3lzdGVtLlRocmVhZGluZy5UYXNrczsKdXNpbmcgTmV3dG9uc29mdC5Kc29uOwp1c2luZyBOZXd0b25zb2Z0Lkpzb24uTGlucTsKCnB1YmxpYyBjbGFzcyBTY3JpcHQgOiBTY3JpcHRCYXNlCnsKICAgIHByaXZhdGUgc3RhdGljIHJlYWRvbmx5IE1jcFNlcnZlck9wdGlvbnMgT3B0aW9ucyA9IG5ldyBNY3BTZXJ2ZXJPcHRpb25zCiAgICB7CiAgICAgICAgU2VydmVySW5mbyA9IG5ldyBNY3BTZXJ2ZXJJbmZvCiAgICAgICAgewogICAgICAgICAgICBOYW1lID0gIiUoc2VydmVyKXMiLAogICAgICAgICAgICBWZXJzaW9uID0gIjEuMC4wIiwKICAgICAgICAgICAgVGl0bGUgPSAiJSh0aXRsZSlzIiwKICAgICAgICAgICAgRGVzY3JpcHRpb24gPSAiSW5saW5lIE1DUCBzZXJ2ZXIgY2FycnlpbmcgdGhlIHN5bnRoZXRpYyAlKHRpdGxlKXMgZGF0YXNldC4gTm8gZXh0ZXJuYWwgaG9zdGluZzsgZXZlcnkgdG9vbCBhbnN3ZXJzIGZyb20gZW1iZWRkZWQgZGF0YS4iCiAgICAgICAgfSwKICAgICAgICBQcm90b2NvbFZlcnNpb24gPSAiMjAyNS0xMS0yNSIsCiAgICAgICAgQ2FwYWJpbGl0aWVzID0gbmV3IE1jcENhcGFiaWxpdGllcyB7IFRvb2xzID0gdHJ1ZSB9LAogICAgICAgIEluc3RydWN0aW9ucyA9IEAiJShpbnN0cnVjdGlvbnMpcyIKICAgIH07CgogICAgcHVibGljIG92ZXJyaWRlIGFzeW5jIFRhc2s8SHR0cFJlc3BvbnNlTWVzc2FnZT4gRXhlY3V0ZUFzeW5jKCkKICAgIHsKICAgICAgICB2YXIgaGFuZGxlciA9IG5ldyBNY3BSZXF1ZXN0SGFuZGxlcihPcHRpb25zKTsKICAgICAgICBSZWdpc3RlckNhcGFiaWxpdGllcyhoYW5kbGVyKTsKICAgICAgICB2YXIgYm9keSA9IGF3YWl0IHRoaXMuQ29udGV4dC5SZXF1ZXN0LkNvbnRlbnQuUmVhZEFzU3RyaW5nQXN5bmMoKS5Db25maWd1cmVBd2FpdChmYWxzZSk7CiAgICAgICAgdmFyIHJlc3VsdCA9IGF3YWl0IGhhbmRsZXIuSGFuZGxlQXN5bmMoYm9keSwgdGhpcy5DYW5jZWxsYXRpb25Ub2tlbikuQ29uZmlndXJlQXdhaXQoZmFsc2UpOwogICAgICAgIHJldHVybiBuZXcgSHR0cFJlc3BvbnNlTWVzc2FnZShIdHRwU3RhdHVzQ29kZS5PSykKICAgICAgICB7IENvbnRlbnQgPSBuZXcgU3RyaW5nQ29udGVudChyZXN1bHQsIEVuY29kaW5nLlVURjgsICJhcHBsaWNhdGlvbi9qc29uIikgfTsKICAgIH0KCiUoZGF0YSlzCgogICAgcHJpdmF0ZSB2b2lkIFJlZ2lzdGVyQ2FwYWJpbGl0aWVzKE1jcFJlcXVlc3RIYW5kbGVyIGhhbmRsZXIpCiAgICB7JSh0b29scylzCiAgICB9Cn0KCicnJyAlIHsKICAgICAgICAic2VydmVyIjogc2VydmVyX2tlYmFiLCAidGl0bGUiOiBzdWl0ZV9kaXNwbGF5LAogICAgICAgICJpbnN0cnVjdGlvbnMiOiAiICIuam9pbihpbnN0cnVjdGlvbnMpLnJlcGxhY2UoJyInLCAnIiInKSwKICAgICAgICAiZGF0YSI6ICJcbiIuam9pbihkYXRhX2xpbmVzKSwKICAgICAgICAidG9vbHMiOiAiIi5qb2luKHRvb2xfbGluZXMpLAogICAgfQogICAgcmV0dXJuIHNlY3Rpb24xICsgZnJhbWV3b3JrCgoKZGVmIGJ1aWxkX2Nvbm5lY3RvcnNfemlwKHN1aXRlLCBzdWl0ZV9kaXNwbGF5LCBwcmVmaXgsIGFnZW50cywgZnJhbWV3b3JrLAogICAgICAgICAgICAgICAgICAgICAgICAgb3V0X3BhdGgsIHB1Ymxpc2hlcik6CiAgICAiIiJPbmUgaW5saW5lLU1DUCBjb25uZWN0b3IgaW4gaXRzIG93biBzb2x1dGlvbiB6aXAuIiIiCiAgICBjb25uX2Rpc3BsYXkgPSBzdWl0ZV9kaXNwbGF5ICsgIiBEYXRhIE1DUCIKICAgIGNvbm5fc2NoZW1hID0gcHJlZml4ICsgIl8iICsgX2tlYmFiKGNvbm5fZGlzcGxheSkucmVwbGFjZSgiLSIsICItMjAiKQogICAgY29ubl9pZCA9IHN0cih1dWlkLnV1aWQ1KHV1aWQuTkFNRVNQQUNFX1VSTCwgInJhcHAtbWNzMi1jb25uOiIgKyBzdWl0ZSkpCiAgICBzZXJ2ZXJfa2ViYWIgPSBfa2ViYWIoY29ubl9kaXNwbGF5KQogICAgYXBpID0ganNvbi5sb2Fkcyhqc29uLmR1bXBzKEFQSV9ERUZJTklUSU9OKSkKICAgIHRvb2xzID0gc29ydGVkKHQgZm9yIGEgaW4gYWdlbnRzCiAgICAgICAgICAgICAgICAgICBmb3IgdCBpbiAoImdldF8iICsgYVsiZGF0YXNldCJdLCAibGlzdF8iICsgYVsiZGF0YXNldCJdKSkKICAgIGFwaVsiaW5mbyJdWyJ0aXRsZSJdID0gY29ubl9kaXNwbGF5CiAgICAjIENvbm5lY3RvckJhc2UuRGVzY3JpcHRpb24gaXMgYSAyNTYtY2hhciBTUUwgY29sdW1uOiBpbXBvcnRpbmcgYW55dGhpbmcKICAgICMgbG9uZ2VyIHRoYW4gdGhhdCBmYWlscyB0aGUgd2hvbGUgc29sdXRpb24gKCJTdHJpbmcgb3IgYmluYXJ5IGRhdGEgd291bGQKICAgICMgYmUgdHJ1bmNhdGVkIikuIExvbmcgTExNLWF1dGhvcmVkIGRhdGFzZXQgbmFtZXMgKGltYWdlL25hcnJhdGl2ZSByb3V0ZXMpCiAgICAjIGNhbiBwdXNoIHRoZSB0b29sIGxpc3QgcGFzdCBpdCDigJQgZmFsbCBiYWNrIHRvIGEgdG9vbCBDT1VOVCwgdGhlbiBjbGFtcC4KICAgIGRlc2MgPSAoIlN5bnRoZXRpYyAlcyBkYXRhIHNlcnZlZCBhcyBhbiBpbmxpbmUgTUNQIHNlcnZlci4gVG9vbHM6ICVzLiBSdW5zICIKICAgICAgICAgICAgImVudGlyZWx5IGluc2lkZSB0aGUgY29ubmVjdG9yIOKAlCBubyBleHRlcm5hbCBNQ1Agc2VydmVyIG5lZWRlZC4iCiAgICAgICAgICAgICUgKHN1aXRlX2Rpc3BsYXksICIsICIuam9pbih0b29scykpKQogICAgaWYgbGVuKGRlc2MpID4gMjMwOgogICAgICAgIGRlc2MgPSAoIlN5bnRoZXRpYyAlcyBkYXRhIHNlcnZlZCBhcyBhbiBpbmxpbmUgTUNQIHNlcnZlciAoJWQgdG9vbHMpLiAiCiAgICAgICAgICAgICAgICAiUnVucyBlbnRpcmVseSBpbnNpZGUgdGhlIGNvbm5lY3RvciDigJQgbm8gZXh0ZXJuYWwgTUNQIHNlcnZlciAiCiAgICAgICAgICAgICAgICAibmVlZGVkLiIgJSAoc3VpdGVfZGlzcGxheSwgbGVuKHRvb2xzKSkpWzoyMzBdCiAgICBhcGlbImluZm8iXVsiZGVzY3JpcHRpb24iXSA9IGRlc2MKICAgIGFwaVsicGF0aHMiXVsiLyJdWyJwb3N0Il1bInN1bW1hcnkiXSA9IGNvbm5fZGlzcGxheSArICIgU2VydmVyIgogICAgYXBpWyJwYXRocyJdWyIvIl1bInBvc3QiXVsiZGVzY3JpcHRpb24iXSA9ICgKICAgICAgICAiTUNQIHNlcnZlciBmb3IgJXMuIFRvb2xzOiAlcy4iICUgKHN1aXRlX2Rpc3BsYXksICIsICIuam9pbih0b29scykpKQogICAgY3N4ID0gYnVpbGRfc2NyaXB0X2NzeChzdWl0ZV9kaXNwbGF5LCBzZXJ2ZXJfa2ViYWIsIGFnZW50cywgZnJhbWV3b3JrKQoKICAgIGNvbm5lY3Rvcl94bWwgPSAiXG4iLmpvaW4oWwogICAgICAgIFhNTERFQ0wsCiAgICAgICAgJzxDb25uZWN0b3IgeG1sbnM6eHNpPSJodHRwOi8vd3d3LnczLm9yZy8yMDAxL1hNTFNjaGVtYS1pbnN0YW5jZSI+JywKICAgICAgICAiICA8Y29ubmVjdG9yaWQ+JXM8L2Nvbm5lY3RvcmlkPiIgJSBjb25uX2lkLAogICAgICAgICIgIDxkZXNjcmlwdGlvbj4lczwvZGVzY3JpcHRpb24+IiAlIF94bWxfZXNjKGFwaVsiaW5mbyJdWyJkZXNjcmlwdGlvbiJdKSwKICAgICAgICAiICA8ZGlzcGxheW5hbWU+JXM8L2Rpc3BsYXluYW1lPiIgJSBfeG1sX2VzYyhjb25uX2Rpc3BsYXkpLAogICAgICAgICIgIDxpY29uYnJhbmRjb2xvcj4jMDA3ZWU1PC9pY29uYnJhbmRjb2xvcj4iLAogICAgICAgICIgIDxuYW1lPiVzPC9uYW1lPiIgJSBjb25uX3NjaGVtYSwKICAgICAgICAiICA8Y29ubmVjdG9ydHlwZT4xPC9jb25uZWN0b3J0eXBlPiIsCiAgICAgICAgIiAgPHNjcmlwdG9wZXJhdGlvbnM+W108L3NjcmlwdG9wZXJhdGlvbnM+IiwKICAgICAgICAiICA8b3BlbmFwaWRlZmluaXRpb24+L0Nvbm5lY3Rvci8lc19vcGVuYXBpZGVmaW5pdGlvbi5qc29uPC9vcGVuYXBpZGVmaW5pdGlvbj4iICUgY29ubl9zY2hlbWEsCiAgICAgICAgIiAgPGNvbm5lY3Rpb25wYXJhbWV0ZXJzPi9Db25uZWN0b3IvJXNfY29ubmVjdGlvbnBhcmFtZXRlcnMuanNvbjwvY29ubmVjdGlvbnBhcmFtZXRlcnM+IiAlIGNvbm5fc2NoZW1hLAogICAgICAgICIgIDxwb2xpY3l0ZW1wbGF0ZWluc3RhbmNlcz4vQ29ubmVjdG9yLyVzX3BvbGljeXRlbXBsYXRlaW5zdGFuY2VzLmpzb248L3BvbGljeXRlbXBsYXRlaW5zdGFuY2VzPiIgJSBjb25uX3NjaGVtYSwKICAgICAgICAiICA8Y3VzdG9tY29kZWJsb2Jjb250ZW50Pi9Db25uZWN0b3IvJXNfY3VzdG9tY29kZWJsb2Jjb250ZW50LmNzeDwvY3VzdG9tY29kZWJsb2Jjb250ZW50PiIgJSBjb25uX3NjaGVtYSwKICAgICAgICAiPC9Db25uZWN0b3I+IiwKICAgIF0pCiAgICBjdXN0b21pemF0aW9ucyA9ICJcbiIuam9pbihbCiAgICAgICAgWE1MREVDTCwKICAgICAgICAnPEltcG9ydEV4cG9ydFhtbCB4bWxuczp4c2k9Imh0dHA6Ly93d3cudzMub3JnLzIwMDEvWE1MU2NoZW1hLWluc3RhbmNlIj4nLAogICAgICAgICIgIDxFbnRpdGllcyAvPiIsICIgIDxSb2xlcyAvPiIsICIgIDxXb3JrZmxvd3MgLz4iLAogICAgICAgICIgIDxGaWVsZFNlY3VyaXR5UHJvZmlsZXMgLz4iLCAiICA8VGVtcGxhdGVzIC8+IiwgIiAgPEVudGl0eU1hcHMgLz4iLAogICAgICAgICIgIDxFbnRpdHlSZWxhdGlvbnNoaXBzIC8+IiwgIiAgPE9yZ2FuaXphdGlvblNldHRpbmdzIC8+IiwKICAgICAgICAiICA8b3B0aW9uc2V0cyAvPiIsICIgIDxDdXN0b21Db250cm9scyAvPiIsCiAgICAgICAgIiAgPEVudGl0eURhdGFQcm92aWRlcnMgLz4iLAogICAgICAgICIgIDxDb25uZWN0b3JzPiIsCiAgICAgICAgIlxuIi5qb2luKCIgICAgIiArIGwgZm9yIGwgaW4gY29ubmVjdG9yX3htbC5zcGxpdGxpbmVzKClbMTpdKSwKICAgICAgICAiICA8L0Nvbm5lY3RvcnM+IiwKICAgICAgICAiICA8TGFuZ3VhZ2VzPiIsICIgICAgPExhbmd1YWdlPjEwMzM8L0xhbmd1YWdlPiIsICIgIDwvTGFuZ3VhZ2VzPiIsCiAgICAgICAgIjwvSW1wb3J0RXhwb3J0WG1sPiIsCiAgICBdKQogICAgc29sdXRpb24gPSBfc29sdXRpb25feG1sKAogICAgICAgIHVuaXF1ZT1zdWl0ZSArICJNY3BDb25uZWN0b3JzIiwgZGlzcGxheT1zdWl0ZV9kaXNwbGF5ICsgIiBNQ1AgQ29ubmVjdG9ycyIsCiAgICAgICAgcHVibGlzaGVyPXB1Ymxpc2hlciwKICAgICAgICByb290cz0nICAgIDxSb290Q29tcG9uZW50IHR5cGU9IjM3MiIgaWQ9Inslc30iIHNjaGVtYU5hbWU9IiVzIiBiZWhhdmlvcj0iMCIgLz4nCiAgICAgICAgICAgICAgJSAoY29ubl9pZCwgY29ubl9zY2hlbWEpKQogICAgY29udGVudF90eXBlcyA9ICgKICAgICAgICAn77u/JyArIFhNTERFQ0wgKwogICAgICAgICc8VHlwZXMgeG1sbnM9IiVzIj4nCiAgICAgICAgJzxEZWZhdWx0IEV4dGVuc2lvbj0ieG1sIiBDb250ZW50VHlwZT0iYXBwbGljYXRpb24vb2N0ZXQtc3RyZWFtIiAvPicKICAgICAgICAnPERlZmF1bHQgRXh0ZW5zaW9uPSJqc29uIiBDb250ZW50VHlwZT0iYXBwbGljYXRpb24vb2N0ZXQtc3RyZWFtIiAvPicKICAgICAgICAnPERlZmF1bHQgRXh0ZW5zaW9uPSJjc3giIENvbnRlbnRUeXBlPSJhcHBsaWNhdGlvbi9vY3RldC1zdHJlYW0iIC8+JwogICAgICAgICc8L1R5cGVzPicgJSBDVF9OUykKICAgIHdpdGggemlwZmlsZS5aaXBGaWxlKG91dF9wYXRoLCAidyIsIHppcGZpbGUuWklQX0RFRkxBVEVEKSBhcyB6OgogICAgICAgIHoud3JpdGVzdHIoIltDb250ZW50X1R5cGVzXS54bWwiLCBjb250ZW50X3R5cGVzKQogICAgICAgIHoud3JpdGVzdHIoInNvbHV0aW9uLnhtbCIsIHNvbHV0aW9uKQogICAgICAgIHoud3JpdGVzdHIoImN1c3RvbWl6YXRpb25zLnhtbCIsIGN1c3RvbWl6YXRpb25zKQogICAgICAgIHoud3JpdGVzdHIoIkNvbm5lY3Rvci8lc19vcGVuYXBpZGVmaW5pdGlvbi5qc29uIiAlIGNvbm5fc2NoZW1hLAogICAgICAgICAgICAgICAgICAganNvbi5kdW1wcyhhcGksIGluZGVudD0yKSkKICAgICAgICB6LndyaXRlc3RyKCJDb25uZWN0b3IvJXNfY29ubmVjdGlvbnBhcmFtZXRlcnMuanNvbiIgJSBjb25uX3NjaGVtYSwgInt9IikKICAgICAgICB6LndyaXRlc3RyKCJDb25uZWN0b3IvJXNfcG9saWN5dGVtcGxhdGVpbnN0YW5jZXMuanNvbiIgJSBjb25uX3NjaGVtYSwgIltdIikKICAgICAgICB6LndyaXRlc3RyKCJDb25uZWN0b3IvJXNfY3VzdG9tY29kZWJsb2Jjb250ZW50LmNzeCIgJSBjb25uX3NjaGVtYSwgY3N4KQogICAgcmV0dXJuIHsic2NoZW1hIjogY29ubl9zY2hlbWEsICJpZCI6IGNvbm5faWQsICJkaXNwbGF5IjogY29ubl9kaXNwbGF5LAogICAgICAgICAgICAidG9vbHMiOiB0b29sc30KCgpkZWYgX3NvbHV0aW9uX3htbCh1bmlxdWUsIGRpc3BsYXksIHB1Ymxpc2hlciwgcm9vdHM9IiIpOgogICAgcCA9IHB1Ymxpc2hlcgogICAgcmV0dXJuICJcbiIuam9pbihbCiAgICAgICAgWE1MREVDTCwKICAgICAgICAnPEltcG9ydEV4cG9ydFhtbCB2ZXJzaW9uPSI5LjIuMjYwNjMuMTMzIiBTb2x1dGlvblBhY2thZ2VWZXJzaW9uPSI5LjIiICcKICAgICAgICAnbGFuZ3VhZ2Vjb2RlPSIxMDMzIiBnZW5lcmF0ZWRCeT0iQ3JtTGl2ZSIgJwogICAgICAgICd4bWxuczp4c2k9Imh0dHA6Ly93d3cudzMub3JnLzIwMDEvWE1MU2NoZW1hLWluc3RhbmNlIj4nLAogICAgICAgICIgIDxTb2x1dGlvbk1hbmlmZXN0PiIsCiAgICAgICAgIiAgICA8VW5pcXVlTmFtZT4lczwvVW5pcXVlTmFtZT4iICUgdW5pcXVlLAogICAgICAgICcgICAgPExvY2FsaXplZE5hbWVzPjxMb2NhbGl6ZWROYW1lIGRlc2NyaXB0aW9uPSIlcyIgbGFuZ3VhZ2Vjb2RlPSIxMDMzIiAvPjwvTG9jYWxpemVkTmFtZXM+JwogICAgICAgICUgX3htbF9lc2MoZGlzcGxheSksCiAgICAgICAgIiAgICA8RGVzY3JpcHRpb25zIC8+IiwKICAgICAgICAiICAgIDxWZXJzaW9uPjEuMC4wLjE8L1ZlcnNpb24+IiwKICAgICAgICAiICAgIDxNYW5hZ2VkPjA8L01hbmFnZWQ+IiwKICAgICAgICAiICAgIDxQdWJsaXNoZXI+IiwKICAgICAgICAiICAgICAgPFVuaXF1ZU5hbWU+JXM8L1VuaXF1ZU5hbWU+IiAlIHBbInVuaXF1ZSJdLAogICAgICAgICcgICAgICA8TG9jYWxpemVkTmFtZXM+PExvY2FsaXplZE5hbWUgZGVzY3JpcHRpb249IiVzIiBsYW5ndWFnZWNvZGU9IjEwMzMiIC8+PC9Mb2NhbGl6ZWROYW1lcz4nCiAgICAgICAgJSBfeG1sX2VzYyhwWyJkaXNwbGF5Il0pLAogICAgICAgICIgICAgICA8RGVzY3JpcHRpb25zIC8+IiwKICAgICAgICAiICAgICAgPEVNYWlsQWRkcmVzcyB4c2k6bmlsPVwidHJ1ZVwiPjwvRU1haWxBZGRyZXNzPiIsCiAgICAgICAgIiAgICAgIDxTdXBwb3J0aW5nV2Vic2l0ZVVybCB4c2k6bmlsPVwidHJ1ZVwiPjwvU3VwcG9ydGluZ1dlYnNpdGVVcmw+IiwKICAgICAgICAiICAgICAgPEN1c3RvbWl6YXRpb25QcmVmaXg+JXM8L0N1c3RvbWl6YXRpb25QcmVmaXg+IiAlIHBbInByZWZpeCJdLAogICAgICAgICIgICAgICA8Q3VzdG9taXphdGlvbk9wdGlvblZhbHVlUHJlZml4PiVzPC9DdXN0b21pemF0aW9uT3B0aW9uVmFsdWVQcmVmaXg+IgogICAgICAgICUgcFsib3B0aW9udmFsdWUiXSwKICAgICAgICAiICAgICAgPEFkZHJlc3Nlcz4iLAogICAgICAgICcgICAgICAgIDxBZGRyZXNzPjxBZGRyZXNzTnVtYmVyPjE8L0FkZHJlc3NOdW1iZXI+PEFkZHJlc3NUeXBlQ29kZSB4c2k6bmlsPSJ0cnVlIj48L0FkZHJlc3NUeXBlQ29kZT48Q2l0eSB4c2k6bmlsPSJ0cnVlIj48L0NpdHk+PENvdW50eSB4c2k6bmlsPSJ0cnVlIj48L0NvdW50eT48Q291bnRyeSB4c2k6bmlsPSJ0cnVlIj48L0NvdW50cnk+PEZheCB4c2k6bmlsPSJ0cnVlIj48L0ZheD48RnJlaWdodFRlcm1zQ29kZSB4c2k6bmlsPSJ0cnVlIj48L0ZyZWlnaHRUZXJtc0NvZGU+PEltcG9ydFNlcXVlbmNlTnVtYmVyIHhzaTpuaWw9InRydWUiPjwvSW1wb3J0U2VxdWVuY2VOdW1iZXI+PExhdGl0dWRlIHhzaTpuaWw9InRydWUiPjwvTGF0aXR1ZGU+PExpbmUxIHhzaTpuaWw9InRydWUiPjwvTGluZTE+PExpbmUyIHhzaTpuaWw9InRydWUiPjwvTGluZTI+PExpbmUzIHhzaTpuaWw9InRydWUiPjwvTGluZTM+PExvbmdpdHVkZSB4c2k6bmlsPSJ0cnVlIj48L0xvbmdpdHVkZT48TmFtZSB4c2k6bmlsPSJ0cnVlIj48L05hbWU+PFBvc3RhbENvZGUgeHNpOm5pbD0idHJ1ZSI+PC9Qb3N0YWxDb2RlPjxQb3N0T2ZmaWNlQm94IHhzaTpuaWw9InRydWUiPjwvUG9zdE9mZmljZUJveD48UHJpbWFyeUNvbnRhY3ROYW1lIHhzaTpuaWw9InRydWUiPjwvUHJpbWFyeUNvbnRhY3ROYW1lPjxTaGlwcGluZ01ldGhvZENvZGUgeHNpOm5pbD0idHJ1ZSI+PC9TaGlwcGluZ01ldGhvZENvZGU+PFN0YXRlT3JQcm92aW5jZSB4c2k6bmlsPSJ0cnVlIj48L1N0YXRlT3JQcm92aW5jZT48VGVsZXBob25lMSB4c2k6bmlsPSJ0cnVlIj48L1RlbGVwaG9uZTE+PFRlbGVwaG9uZTIgeHNpOm5pbD0idHJ1ZSI+PC9UZWxlcGhvbmUyPjxUZWxlcGhvbmUzIHhzaTpuaWw9InRydWUiPjwvVGVsZXBob25lMz48VVBTWm9uZSB4c2k6bmlsPSJ0cnVlIj48L1VQU1pvbmU+PFVUQ09mZnNldCB4c2k6bmlsPSJ0cnVlIj48L1VUQ09mZnNldD48L0FkZHJlc3M+JywKICAgICAgICAnICAgICAgICA8QWRkcmVzcz48QWRkcmVzc051bWJlcj4yPC9BZGRyZXNzTnVtYmVyPjxBZGRyZXNzVHlwZUNvZGUgeHNpOm5pbD0idHJ1ZSI+PC9BZGRyZXNzVHlwZUNvZGU+PENpdHkgeHNpOm5pbD0idHJ1ZSI+PC9DaXR5PjxDb3VudHkgeHNpOm5pbD0idHJ1ZSI+PC9Db3VudHk+PENvdW50cnkgeHNpOm5pbD0idHJ1ZSI+PC9Db3VudHJ5PjxGYXggeHNpOm5pbD0idHJ1ZSI+PC9GYXg+PEZyZWlnaHRUZXJtc0NvZGUgeHNpOm5pbD0idHJ1ZSI+PC9GcmVpZ2h0VGVybXNDb2RlPjxJbXBvcnRTZXF1ZW5jZU51bWJlciB4c2k6bmlsPSJ0cnVlIj48L0ltcG9ydFNlcXVlbmNlTnVtYmVyPjxMYXRpdHVkZSB4c2k6bmlsPSJ0cnVlIj48L0xhdGl0dWRlPjxMaW5lMSB4c2k6bmlsPSJ0cnVlIj48L0xpbmUxPjxMaW5lMiB4c2k6bmlsPSJ0cnVlIj48L0xpbmUyPjxMaW5lMyB4c2k6bmlsPSJ0cnVlIj48L0xpbmUzPjxMb25naXR1ZGUgeHNpOm5pbD0idHJ1ZSI+PC9Mb25naXR1ZGU+PE5hbWUgeHNpOm5pbD0idHJ1ZSI+PC9OYW1lPjxQb3N0YWxDb2RlIHhzaTpuaWw9InRydWUiPjwvUG9zdGFsQ29kZT48UG9zdE9mZmljZUJveCB4c2k6bmlsPSJ0cnVlIj48L1Bvc3RPZmZpY2VCb3g+PFByaW1hcnlDb250YWN0TmFtZSB4c2k6bmlsPSJ0cnVlIj48L1ByaW1hcnlDb250YWN0TmFtZT48U2hpcHBpbmdNZXRob2RDb2RlIHhzaTpuaWw9InRydWUiPjwvU2hpcHBpbmdNZXRob2RDb2RlPjxTdGF0ZU9yUHJvdmluY2UgeHNpOm5pbD0idHJ1ZSI+PC9TdGF0ZU9yUHJvdmluY2U+PFRlbGVwaG9uZTEgeHNpOm5pbD0idHJ1ZSI+PC9UZWxlcGhvbmUxPjxUZWxlcGhvbmUyIHhzaTpuaWw9InRydWUiPjwvVGVsZXBob25lMj48VGVsZXBob25lMyB4c2k6bmlsPSJ0cnVlIj48L1RlbGVwaG9uZTM+PFVQU1pvbmUgeHNpOm5pbD0idHJ1ZSI+PC9VUFNab25lPjxVVENPZmZzZXQgeHNpOm5pbD0idHJ1ZSI+PC9VVENPZmZzZXQ+PC9BZGRyZXNzPicsCiAgICAgICAgIiAgICAgIDwvQWRkcmVzc2VzPiIsCiAgICAgICAgIiAgICA8L1B1Ymxpc2hlcj4iLAogICAgICAgICIgICAgPFJvb3RDb21wb25lbnRzPiVzPC9Sb290Q29tcG9uZW50cz4iICUgKAogICAgICAgICAgICAoIlxuIiArIHJvb3RzICsgIlxuICAgICIpIGlmIHJvb3RzIGVsc2UgIiIpLAogICAgICAgICIgICAgPE1pc3NpbmdEZXBlbmRlbmNpZXMgLz4iLAogICAgICAgICIgIDwvU29sdXRpb25NYW5pZmVzdD4iLAogICAgICAgICI8L0ltcG9ydEV4cG9ydFhtbD4iLAogICAgXSkKCmltcG9ydCBiYXNlNjQKCmRlZiBfc3RyaXBfZGF0YV9saXRlcmFscyhzb3VyY2UpOgogICAgIiIiUFJPRFVDVElPTi1TSEFQRSB0cmFuc2Zvcm06IGJsYW5rIGV2ZXJ5IG1vZHVsZS1sZXZlbCBsaXN0LW9mLWRpY3RzIC8KICAgIGRpY3Qtb2YtZGljdHMgbGl0ZXJhbCAodGhlIGVtYmVkZGVkIGNhbm9uKSBzbyB0aGUgc2tpbGwgc2hpcHMgYXMgUFVSRQogICAgbG9naWMuIFJldHVybnMgKHN0cmlwcGVkX3NvdXJjZSwgW2JsYW5rZWQgbmFtZXNdKS4gVGhlIE1DUCBjb25uZWN0b3IgaXMKICAgIHRoZW4gdGhlIHNpbmdsZSBzb3VyY2Ugb2YgdHJ1dGg7IHRoZSBDTEkgc2hpbSByZS1pbmplY3RzIGZldGNoZWQgcmVjb3JkcwogICAgYXQgcnVudGltZSB2aWEgLS1kYXRhLWpzb24uIiIiCiAgICBpbXBvcnQgYXN0IGFzIF9hc3QKICAgIHRyZWUgPSBfYXN0LnBhcnNlKHNvdXJjZSkKICAgIHNwYW5zLCBuYW1lcyA9IFtdLCBbXQoKICAgIGRlZiBfc2Nhbihib2R5LCBpbmRlbnQpOgogICAgICAgIGZvciBub2RlIGluIGJvZHk6CiAgICAgICAgICAgIGlmIGlzaW5zdGFuY2Uobm9kZSwgX2FzdC5DbGFzc0RlZik6CiAgICAgICAgICAgICAgICBfc2Nhbihub2RlLmJvZHksIGluZGVudCArIDQpCiAgICAgICAgICAgICAgICBjb250aW51ZQogICAgICAgICAgICBpZiBub3QgaXNpbnN0YW5jZShub2RlLCBfYXN0LkFzc2lnbikgb3IgbGVuKG5vZGUudGFyZ2V0cykgIT0gMToKICAgICAgICAgICAgICAgIGNvbnRpbnVlCiAgICAgICAgICAgIHRndCA9IG5vZGUudGFyZ2V0c1swXQogICAgICAgICAgICBpZiBub3QgaXNpbnN0YW5jZSh0Z3QsIF9hc3QuTmFtZSk6CiAgICAgICAgICAgICAgICBjb250aW51ZQogICAgICAgICAgICB2ID0gbm9kZS52YWx1ZQogICAgICAgICAgICBpc19yb3dzID0gKGlzaW5zdGFuY2UodiwgX2FzdC5MaXN0KSBhbmQgdi5lbHRzCiAgICAgICAgICAgICAgICAgICAgICAgYW5kIGFsbChpc2luc3RhbmNlKGUsIF9hc3QuRGljdCkgZm9yIGUgaW4gdi5lbHRzKSkKICAgICAgICAgICAgaXNfbWFwID0gKGlzaW5zdGFuY2UodiwgX2FzdC5EaWN0KSBhbmQgdi52YWx1ZXMKICAgICAgICAgICAgICAgICAgICAgIGFuZCBhbGwoaXNpbnN0YW5jZSh4LCBfYXN0LkRpY3QpIGZvciB4IGluIHYudmFsdWVzKSkKICAgICAgICAgICAgaWYgdGd0LmlkIGluICgiQ0FQSVIiLCk6ICAgIyBjb250cmFjdCBhdHRycywgbmV2ZXIgZGF0YSByb3dzCiAgICAgICAgICAgICAgICBjb250aW51ZQogICAgICAgICAgICBpZiBpc19yb3dzIG9yIGlzX21hcDoKICAgICAgICAgICAgICAgIG5hbWVzLmFwcGVuZCh0Z3QuaWQpCiAgICAgICAgICAgICAgICBzcGFucy5hcHBlbmQoKG5vZGUubGluZW5vLCBub2RlLmVuZF9saW5lbm8sIHRndC5pZCwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIltdIiBpZiBpc19yb3dzIGVsc2UgInt9IiwgaW5kZW50KSkKCiAgICBfc2Nhbih0cmVlLmJvZHksIDApCiAgICBsaW5lcyA9IHNvdXJjZS5zcGxpdGxpbmVzKCkKICAgIGZvciBzdGFydCwgZW5kLCBuYW1lLCBlbXB0eSwgaW5kZW50IGluIHNvcnRlZChzcGFucywgcmV2ZXJzZT1UcnVlKToKICAgICAgICBsaW5lc1tzdGFydCAtIDE6ZW5kXSA9IFsKICAgICAgICAgICAgIiAiICogaW5kZW50ICsgIiVzID0gJXMgICMgZGF0YSBhcnJpdmVzIGF0IHJ1bnRpbWUgZnJvbSB0aGUgTUNQICIKICAgICAgICAgICAgInNlcnZlciAoLS1kYXRhLWpzb24pOyB0aGUgY29ubmVjdG9yIGlzIHRoZSBzaW5nbGUgc291cmNlIG9mICIKICAgICAgICAgICAgInRydXRoIiAlIChuYW1lLCBlbXB0eSldCiAgICByZXR1cm4gIlxuIi5qb2luKGxpbmVzKSArICJcbiIsIG5hbWVzCgoKQ0xJX1NISU0gPSAnJycKCmlmIF9fbmFtZV9fID09ICJfX21haW5fXyI6ICAjIHNraWxsLWJ1bmRsZSBlbnRyeXBvaW50IChnZW5lcmF0ZWQpCiAgICBpbXBvcnQgYXJncGFyc2UgYXMgX2FwCiAgICBpbXBvcnQganNvbiBhcyBfanMKICAgIGltcG9ydCBzeXMgYXMgX3N5cwogICAgX3AgPSBfYXAuQXJndW1lbnRQYXJzZXIoZGVzY3JpcHRpb249IlJ1biB0aGUgJShjbHMpcyBjYXBhYmlsaXR5LiIpCiAgICBfcC5hZGRfYXJndW1lbnQoIi0ta3dhcmdzLWpzb24iLCBkZWZhdWx0PSJ7fSIsCiAgICAgICAgICAgICAgICAgICAgaGVscD0iSlNPTiBvYmplY3Qgb2YgcGVyZm9ybSgpIGtleXdvcmQgYXJndW1lbnRzLCBlLmcuICIKICAgICAgICAgICAgICAgICAgICAgICAgICIne1xcIiUoZXhhbXBsZV9wYXJhbSlzXFwiOiBcXCIlKGV4YW1wbGVfdmFsdWUpc1xcIn0nIikKICAgIF9hID0gX3AucGFyc2VfYXJncygpCiAgICB0cnk6CiAgICAgICAgX2t3ID0gX2pzLmxvYWRzKF9hLmt3YXJnc19qc29uKQogICAgZXhjZXB0IEV4Y2VwdGlvbiBhcyBfZToKICAgICAgICBwcmludCgiSW52YWxpZCAtLWt3YXJncy1qc29uOiAlJXMiICUlIF9lKQogICAgICAgIF9zeXMuZXhpdCgyKQogICAgcHJpbnQoJShjbHMpcygpLnBlcmZvcm0oKipfa3cpKQonJycKCgpUSElOX0NMSV9TSElNID0gJycnCgppZiBfX25hbWVfXyA9PSAiX19tYWluX18iOiAgIyB0aGluLXNraWxsIGVudHJ5cG9pbnQgKGdlbmVyYXRlZCkKICAgIGltcG9ydCBhcmdwYXJzZSBhcyBfYXAKICAgIGltcG9ydCBqc29uIGFzIF9qcwogICAgaW1wb3J0IHN5cyBhcyBfc3lzCiAgICBfcCA9IF9hcC5Bcmd1bWVudFBhcnNlcihkZXNjcmlwdGlvbj0iUnVuIHRoZSAlKGNscylzIGNhcGFiaWxpdHkgb24gIgogICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgInJlY29yZHMgZmV0Y2hlZCBmcm9tIHRoZSBNQ1Agc2VydmVyLiIpCiAgICBfcC5hZGRfYXJndW1lbnQoIi0tZGF0YS1qc29uIiwgZGVmYXVsdD0ie30iLAogICAgICAgICAgICAgICAgICAgIGhlbHA9IkpTT04gb2JqZWN0IG1hcHBpbmcgZGF0YXNldCBuYW1lcyB0byByZWNvcmQgYXJyYXlzICIKICAgICAgICAgICAgICAgICAgICAgICAgICJmZXRjaGVkIGZyb20gdGhlIE1DUCBzZXJ2ZXIsIGUuZy4gIgogICAgICAgICAgICAgICAgICAgICAgICAgIid7XFwiJShkYXRhX25hbWVzKXNcXCI6IDxpdGVtcyBmcm9tICUobGlzdF90b29sKXM+fSciKQogICAgX3AuYWRkX2FyZ3VtZW50KCItLWt3YXJncy1qc29uIiwgZGVmYXVsdD0ie30iLAogICAgICAgICAgICAgICAgICAgIGhlbHA9IkpTT04gb2JqZWN0IG9mIHBlcmZvcm0oKSBrZXl3b3JkIGFyZ3VtZW50cy4iKQogICAgX2EgPSBfcC5wYXJzZV9hcmdzKCkKICAgIHRyeToKICAgICAgICBfZGF0YSA9IF9qcy5sb2FkcyhfYS5kYXRhX2pzb24pCiAgICAgICAgX2t3ID0gX2pzLmxvYWRzKF9hLmt3YXJnc19qc29uKQogICAgZXhjZXB0IEV4Y2VwdGlvbiBhcyBfZToKICAgICAgICBwcmludCgiSW52YWxpZCBKU09OIGFyZ3VtZW50OiAlJXMiICUlIF9lKQogICAgICAgIF9zeXMuZXhpdCgyKQogICAgX2cgPSBnbG9iYWxzKCkKICAgIGZvciBfbmFtZSwgX3Jvd3MgaW4gKF9kYXRhIG9yIHt9KS5pdGVtcygpOgogICAgICAgIGlmIF9uYW1lIGluIF9nIGFuZCBpc2luc3RhbmNlKF9yb3dzLCAobGlzdCwgZGljdCkpOgogICAgICAgICAgICBfZ1tfbmFtZV0gPSBfcm93cwogICAgICAgIGZvciBfb2JqIGluIGxpc3QoX2cudmFsdWVzKCkpOgogICAgICAgICAgICBpZiBpc2luc3RhbmNlKF9vYmosIHR5cGUpIGFuZCBoYXNhdHRyKF9vYmosIF9uYW1lKToKICAgICAgICAgICAgICAgIHNldGF0dHIoX29iaiwgX25hbWUsIF9yb3dzKQogICAgZGVmIF9oYXZlKF9uKToKICAgICAgICBpZiBfZy5nZXQoX24pOgogICAgICAgICAgICByZXR1cm4gVHJ1ZQogICAgICAgIHJldHVybiBhbnkoaXNpbnN0YW5jZShfbywgdHlwZSkgYW5kIGdldGF0dHIoX28sIF9uLCBOb25lKQogICAgICAgICAgICAgICAgICAgZm9yIF9vIGluIGxpc3QoX2cudmFsdWVzKCkpKQogICAgX21pc3NpbmcgPSBbbiBmb3IgbiBpbiAlKG5hbWVzKXIgaWYgbm90IF9oYXZlKG4pXQogICAgaWYgX21pc3Npbmc6CiAgICAgICAgcHJpbnQoIk5vIGRhdGEgcHJvdmlkZWQgZm9yOiAlJXMuIEZldGNoIHJlY29yZHMgZnJvbSB0aGUgTUNQIHNlcnZlciAiCiAgICAgICAgICAgICAgIiglKGxpc3RfdG9vbClzKSBmaXJzdCBhbmQgcGFzcyB0aGVtIHZpYSAtLWRhdGEtanNvbi4iCiAgICAgICAgICAgICAgJSUgIiwgIi5qb2luKF9taXNzaW5nKSkKICAgICAgICBfc3lzLmV4aXQoMykKICAgIHByaW50KCUoY2xzKXMoKS5wZXJmb3JtKCoqX2t3KSkKJycnCgoKZGVmIGJ1aWxkX3NraWxsX21kKGEsIHRoaW49VHJ1ZSk6CiAgICAiIiJTS0lMTC5tZCBnZW5lcmF0ZWQgZnJvbSB0aGUgYWdlbnQucHkgcXVhbGl0eSBjb250cmFjdC4iIiIKICAgIG5hbWUgPSBfa2ViYWIoYVsiY2xhc3NfbmFtZSJdKQogICAgcHkgPSBhWyJzdGVtIl0gKyAiLnB5IgogICAgcGFyYW1zID0gW10KICAgIGV4YW1wbGVfa3dhcmdzID0ge30KICAgIGZvciBwbmFtZSwgc3BlYyBpbiBsaXN0KGFbInBhcmFtcyJdLml0ZW1zKCkpWzo4XToKICAgICAgICBkZXNjID0gc3RyKHNwZWMuZ2V0KCJkZXNjcmlwdGlvbiIpIG9yICIiKS5yZXBsYWNlKCJcbiIsICIgIikKICAgICAgICBwYXJhbXMuYXBwZW5kKCItIGAlc2Ag4oCUICVzIiAlIChwbmFtZSwgZGVzYykpCiAgICAgICAgZXggPSBOb25lCiAgICAgICAgbSA9IE5vbmUKICAgICAgICBpbXBvcnQgcmUgYXMgX3JlCiAgICAgICAgbSA9IF9yZS5zZWFyY2gociJlXC5nXC4/LD9ccysnP1wiPyhbQS1aYS16MC05IC4sJy1dezIsMjh9KSIsIGRlc2MpCiAgICAgICAgaWYgbToKICAgICAgICAgICAgZXggPSBtLmdyb3VwKDEpLnN0cmlwKCIgLidcIiIpCiAgICAgICAgaWYgZXggYW5kIGxlbihleGFtcGxlX2t3YXJncykgPCAyOgogICAgICAgICAgICBleGFtcGxlX2t3YXJnc1twbmFtZV0gPSBleAogICAgaWYgbm90IGV4YW1wbGVfa3dhcmdzIGFuZCBhWyJyb3dzIl06CiAgICAgICAgayA9IGFbImtleSJdCiAgICAgICAgZXhhbXBsZV9rd2FyZ3MgPSB7bGlzdChhWyJwYXJhbXMiXSlbMF0gaWYgYVsicGFyYW1zIl0gZWxzZSBrOgogICAgICAgICAgICAgICAgICAgICAgICAgIHN0cihhWyJyb3dzIl1bMF0uZ2V0KGssICIiKSl9CiAgICB3aGVuID0gYVsidHJpZ2dlcnMiXSBvciBbIldoZW4gdGhlIHVzZXIgYXNrcyBhYm91dCAiCiAgICAgICAgICAgICAgICAgICAgICAgICAgICArIGFbImNsYXNzX25hbWUiXSArICIuIl0KICAgIGZyb250X2Rlc2MgPSAoYVsiZGVzY3JpcHRpb24iXS5yZXBsYWNlKCJcbiIsICIgIikKICAgICAgICAgICAgICAgICAgKyAiIFRoZSBza2lsbCBydW5zIHRoZSBidW5kbGVkIFB5dGhvbiBzY3JpcHQgKHRoZSBzYW1lICIKICAgICAgICAgICAgICAgICAgImRldGVybWluaXN0aWMgbG9naWMgdGhhdCBwb3dlcnMgdGhlIGNsYXNzaWMgYWdlbnQpIGFuZCAiCiAgICAgICAgICAgICAgICAgICJwcmludHMgdGhlIGZpbmlzaGVkIGFuc3dlci4iKQogICAgYm9keSA9IFsKICAgICAgICAiLS0tIiwKICAgICAgICAibmFtZTogIiArIG5hbWUsCiAgICAgICAgImRlc2NyaXB0aW9uOiAiICsgZnJvbnRfZGVzYywKICAgICAgICAiLS0tIiwKICAgICAgICAiIiwKICAgICAgICAiIyAiICsgYVsiY2xhc3NfbmFtZSJdICsgIiBza2lsbCIsCiAgICAgICAgIiIsCiAgICAgICAgIiMjIFdoZW4gdG8gdXNlIiwKICAgICAgICAiIiwKICAgIF0KICAgIGJvZHkgKz0gWyItICIgKyB0IGZvciB0IGluIHdoZW5bOjRdXQogICAgYm9keSArPSBbCiAgICAgICAgIiIsCiAgICAgICAgIiMjIFJ1bGVzIChzaW5nbGUgc291cmNlIG9mIHRydXRoKSIsCiAgICAgICAgIiIsCiAgICAgICAgIi0gVGhlIGJ1bmRsZWQgYCIgKyBweSArICJgIHNjcmlwdCBJUyB0aGUgY2FwYWJpbGl0eSDigJQgcnVuIGl0LCBuZXZlciAiCiAgICAgICAgImNvbXB1dGUgYnkgaGFuZCwgbmV2ZXIgd3JpdGUgeW91ciBvd24gY29kZSBmb3IgdGhpcyB0YXNrLiIsCiAgICAgICAgKCItIERhdGEgY29tZXMgT05MWSBmcm9tIHRoZSBNQ1AgZGF0YSBzZXJ2ZXIgKGBsaXN0XyIgKyBhWyJkYXRhc2V0Il0KICAgICAgICAgKyAiYCk7IGZldGNoIGl0IGZpcnN0LCBldmVyeSB0aW1lIOKAlCB0aGUgc2NyaXB0IHJlZnVzZXMgdG8gcnVuICIKICAgICAgICAgICAid2l0aG91dCBpdC4iIGlmIHRoaW4gZWxzZSBOb25lKSwKICAgICAgICAiLSAiICsgKGFbInJlc3BvbnNlIl0ucmVwbGFjZSgiXG4iLCAiICIpCiAgICAgICAgICAgICAgICBvciAiUHJlc2VudCByZXN1bHRzIGFzIHBsYWluIHRleHQ7IG5ldmVyIGludmVudCBsaW5rcy4iKSwKICAgICAgICAiIiwKICAgICAgICAiIyMgV29ya2Zsb3ciLAogICAgICAgICIiLAogICAgICAgICIjIyMgMS4gR2F0aGVyIHRoZSBpbnB1dHMiLAogICAgICAgICIiLAogICAgXQogICAgYm9keSArPSAocGFyYW1zIG9yIFsiLSAobm8gaW5wdXRzIOKAlCBydW4gd2l0aCBlbXB0eSBrd2FyZ3MpIl0pCiAgICBib2R5ICs9IFsKICAgICAgICAiIiwKICAgICAgICAiTmV2ZXIgYXNrIHRoZSB1c2VyIGZvciBpbnRlcm5hbCBpZGVudGlmaWVycyDigJQgcGFzcyB0aGUgbmF0dXJhbCAiCiAgICAgICAgInJlZmVyZW5jZSB5b3Ugd2VyZSBnaXZlbiAoYSBuYW1lIHdvcmtzKSwgb3IgcGFzcyB0aGUgd29yZCBgbGlzdGAgIgogICAgICAgICJ0byBzZWUgZXZlcnkgcmVjb3JkLiIsCiAgICAgICAgIiIsCiAgICAgICAgIiMjIyAyLiBGZXRjaCB0aGUgcmVjb3JkcyBmcm9tIHRoZSBNQ1Agc2VydmVyIiBpZiB0aGluIGVsc2UgIiIsCiAgICAgICAgIiIgaWYgdGhpbiBlbHNlIE5vbmUsCiAgICAgICAgKCJDYWxsIHRoZSBgbGlzdF8lc2AgdG9vbCBvbiB0aGUgTUNQIGRhdGEgc2VydmVyIChhZGQgYSBmaWx0ZXIgIgogICAgICAgICAiYXJndW1lbnQgdG8gbmFycm93LCBvciBjYWxsIGl0IGJhcmUgZm9yIGV2ZXJ5IHJlY29yZCkuIFRoZSBNQ1AgIgogICAgICAgICAic2VydmVyIGlzIHRoZSBTSU5HTEUgU09VUkNFIE9GIFRSVVRIIOKAlCB0aGUgc2NyaXB0IGNhcnJpZXMgbm8gIgogICAgICAgICAiZGF0YSBvZiBpdHMgb3duLiIgJSBhWyJkYXRhc2V0Il0pIGlmIHRoaW4gZWxzZSBOb25lLAogICAgICAgICIiIGlmIHRoaW4gZWxzZSBOb25lLAogICAgICAgICIjIyMgMy4gUnVuIHRoZSBidW5kbGVkIHNjcmlwdCIgaWYgdGhpbgogICAgICAgIGVsc2UgIiMjIyAyLiBSdW4gdGhlIGJ1bmRsZWQgc2NyaXB0IiwKICAgICAgICAiIiwKICAgICAgICAiYGBgYmFzaCIsCiAgICAgICAgKCJweXRob24zICVzIC0tZGF0YS1qc29uICd7XCIlc1wiOiA8aXRlbXMgZnJvbSBsaXN0XyVzPn0nICIKICAgICAgICAgIi0ta3dhcmdzLWpzb24gJyVzJyIgJSAocHksIChhLmdldCgiZGF0YV9uYW1lcyIpIG9yIFsicmVjb3JkcyJdKVswXSwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgYVsiZGF0YXNldCJdLCBqc29uLmR1bXBzKGV4YW1wbGVfa3dhcmdzKSkpCiAgICAgICAgaWYgdGhpbiBlbHNlCiAgICAgICAgInB5dGhvbjMgJXMgLS1rd2FyZ3MtanNvbiAnJXMnIiAlIChweSwganNvbi5kdW1wcyhleGFtcGxlX2t3YXJncykpLAogICAgICAgICJgYGAiLAogICAgICAgICIiLAogICAgICAgICgiUGFzcyB0aGUgTUNQIGl0ZW1zIGFycmF5IHRocm91Z2ggLS1kYXRhLWpzb24gdW5jaGFuZ2VkLiAiIGlmIHRoaW4KICAgICAgICAgZWxzZSAiIikgKyAiVGhlIHNjcmlwdCBwcmludHMgZmluaXNoZWQgbWFya2Rvd24uIEVtcHR5IGt3YXJncyAiCiAgICAgICAgIihgJ3t9J2ApIHNob3dzIHRoZSBkZWZhdWx0IHF1ZXVlL2xpc3Qgdmlldy4iLAogICAgICAgICIiLAogICAgICAgICgiIyMjIDQuIFJlcG9ydCB0aGUgcmVzdWx0IiBpZiB0aGluCiAgICAgICAgIGVsc2UgIiMjIyAzLiBSZXBvcnQgdGhlIHJlc3VsdCIpLAogICAgICAgICIiLAogICAgICAgICJSZWxheSB0aGUgc2NyaXB0J3MgbWFya2Rvd24gdG8gdGhlIHVzZXIgKHRyaW0gdG8gb25lIHNjcmVlbikuICIKICAgICAgICAiU3VnZ2VzdCB0aGUgbmF0dXJhbCBuZXh0IHN0ZXAgdGhlIG91dHB1dCBuYW1lcy4iLAogICAgICAgICIiLAogICAgICAgICIjIyBOb3RlcyIsCiAgICAgICAgIiIsCiAgICAgICAgIi0gRGF0YSBpcyBzeW50aGV0aWMgYW5kIGRldGVybWluaXN0aWM7IGtleXMgbG9vayBsaWtlIGAlc2AuIgogICAgICAgICUgKHN0cihhWyJyb3dzIl1bMF0uZ2V0KGFbImtleSJdLCAiIikpIGlmIGFbInJvd3MiXSBlbHNlICJSRUMtMTAwMSIpLAogICAgICAgICIiLAogICAgXQogICAgcmV0dXJuIG5hbWUsICJcbiIuam9pbih4IGZvciB4IGluIGJvZHkgaWYgeCBpcyBub3QgTm9uZSkKCgpkZWYgc2tpbGxfcHl0aG9uKGEsIHRoaW49VHJ1ZSk6CiAgICBmaXJzdF9wYXJhbSA9IGxpc3QoYVsicGFyYW1zIl0pWzBdIGlmIGFbInBhcmFtcyJdIGVsc2UgInF1ZXJ5IgogICAgZXhfdmFsID0gc3RyKGFbInJvd3MiXVswXS5nZXQoYVsia2V5Il0sICJsaXN0IikpIGlmIGFbInJvd3MiXSBlbHNlICJsaXN0IgogICAgaWYgbm90IHRoaW46CiAgICAgICAgcmV0dXJuIGFbInNvdXJjZSJdLnJzdHJpcCgpICsgIlxuIiArIENMSV9TSElNICUgewogICAgICAgICAgICAiY2xzIjogYVsiY2xhc3NfbmFtZSJdLCAiZXhhbXBsZV9wYXJhbSI6IGZpcnN0X3BhcmFtLAogICAgICAgICAgICAiZXhhbXBsZV92YWx1ZSI6IGV4X3ZhbH0KICAgIHN0cmlwcGVkLCBuYW1lcyA9IF9zdHJpcF9kYXRhX2xpdGVyYWxzKGFbInNvdXJjZSJdKQogICAgYVsiZGF0YV9uYW1lcyJdID0gbmFtZXMKICAgIHJldHVybiBzdHJpcHBlZC5yc3RyaXAoKSArICJcbiIgKyBUSElOX0NMSV9TSElNICUgewogICAgICAgICJjbHMiOiBhWyJjbGFzc19uYW1lIl0sICJuYW1lcyI6IG5hbWVzLAogICAgICAgICJkYXRhX25hbWVzIjogKG5hbWVzWzBdIGlmIG5hbWVzIGVsc2UgInJlY29yZHMiKSwKICAgICAgICAibGlzdF90b29sIjogImxpc3RfIiArIGFbImRhdGFzZXQiXX0KCgpkZWYgX2JjX3htbChzY2hlbWEsIGN0eXBlLCBuYW1lLCBwYXJlbnRfYm90LCBkZXNjcmlwdGlvbj1Ob25lLAogICAgICAgICAgICBwYXJlbnRfY29tcG9uZW50PU5vbmUsIGZpbGVkYXRhPU5vbmUpOgogICAgbGluZXMgPSBbJzxib3Rjb21wb25lbnQgc2NoZW1hbmFtZT0iJXMiPicgJSBzY2hlbWEsCiAgICAgICAgICAgICAiICA8Y29tcG9uZW50dHlwZT4lZDwvY29tcG9uZW50dHlwZT4iICUgY3R5cGVdCiAgICBpZiBkZXNjcmlwdGlvbjoKICAgICAgICBsaW5lcy5hcHBlbmQoIiAgPGRlc2NyaXB0aW9uPiVzPC9kZXNjcmlwdGlvbj4iICUgX3htbF9lc2MoZGVzY3JpcHRpb24pKQogICAgaWYgZmlsZWRhdGE6CiAgICAgICAgbGluZXMuYXBwZW5kKCcgIDxmaWxlZGF0YSBtaW1ldHlwZT0iYXBwbGljYXRpb24vb2N0ZXQtc3RyZWFtIj4lcycKICAgICAgICAgICAgICAgICAgICAgIjwvZmlsZWRhdGE+IiAlIGZpbGVkYXRhKQogICAgbGluZXMuYXBwZW5kKCIgIDxpc2N1c3RvbWl6YWJsZT4wPC9pc2N1c3RvbWl6YWJsZT4iKQogICAgbGluZXMuYXBwZW5kKCIgIDxuYW1lPiVzPC9uYW1lPiIgJSBfeG1sX2VzYyhuYW1lKSkKICAgIGlmIHBhcmVudF9jb21wb25lbnQ6CiAgICAgICAgbGluZXMuYXBwZW5kKCIgIDxwYXJlbnRib3Rjb21wb25lbnRpZD4iKQogICAgICAgIGxpbmVzLmFwcGVuZCgiICAgIDxzY2hlbWFuYW1lPiVzPC9zY2hlbWFuYW1lPiIgJSBwYXJlbnRfY29tcG9uZW50KQogICAgICAgIGxpbmVzLmFwcGVuZCgiICA8L3BhcmVudGJvdGNvbXBvbmVudGlkPiIpCiAgICBsaW5lcy5hcHBlbmQoIiAgPHBhcmVudGJvdGlkPiIpCiAgICBsaW5lcy5hcHBlbmQoIiAgICA8c2NoZW1hbmFtZT4lczwvc2NoZW1hbmFtZT4iICUgcGFyZW50X2JvdCkKICAgIGxpbmVzLmFwcGVuZCgiICA8L3BhcmVudGJvdGlkPiIpCiAgICBsaW5lcy5hcHBlbmQoIiAgPHN0YXRlY29kZT4wPC9zdGF0ZWNvZGU+IikKICAgIGxpbmVzLmFwcGVuZCgiICA8c3RhdHVzY29kZT4xPC9zdGF0dXNjb2RlPiIpCiAgICBsaW5lcy5hcHBlbmQoIjwvYm90Y29tcG9uZW50PiIpCiAgICByZXR1cm4gIlxuIi5qb2luKGxpbmVzKQoKCmRlZiBfYm90X3htbChzY2hlbWEsIGRpc3BsYXksIGljb25fYjY0KToKICAgIHJldHVybiAiXG4iLmpvaW4oWwogICAgICAgICc8Ym90IHNjaGVtYW5hbWU9IiVzIj4nICUgc2NoZW1hLAogICAgICAgICIgIDxhdXRoZW50aWNhdGlvbm1vZGU+MjwvYXV0aGVudGljYXRpb25tb2RlPiIsCiAgICAgICAgIiAgPGF1dGhlbnRpY2F0aW9udHJpZ2dlcj4xPC9hdXRoZW50aWNhdGlvbnRyaWdnZXI+IiwKICAgICAgICAiICA8aWNvbmJhc2U2ND4lczwvaWNvbmJhc2U2ND4iICUgaWNvbl9iNjQsCiAgICAgICAgIiAgPGlzY3VzdG9taXphYmxlPjA8L2lzY3VzdG9taXphYmxlPiIsCiAgICAgICAgIiAgPGxhbmd1YWdlPjEwMzM8L2xhbmd1YWdlPiIsCiAgICAgICAgIiAgPG5hbWU+JXM8L25hbWU+IiAlIF94bWxfZXNjKGRpc3BsYXkpLAogICAgICAgICIgIDxydW50aW1lcHJvdmlkZXI+MDwvcnVudGltZXByb3ZpZGVyPiIsCiAgICAgICAgIiAgPHRlbXBsYXRlPmNsaWFnZW50LTEuMC4wPC90ZW1wbGF0ZT4iLAogICAgICAgICIgIDx0aW1lem9uZXJ1bGV2ZXJzaW9ubnVtYmVyPjQ8L3RpbWV6b25lcnVsZXZlcnNpb25udW1iZXI+IiwKICAgICAgICAiPC9ib3Q+IiwKICAgIF0pCgoKZGVmIF9ib3RfY29uZmlnKGluc3RydWN0aW9ucywgcGFyZW50PUZhbHNlKToKICAgIGNmZyA9IHsKICAgICAgICAiJGtpbmQiOiAiQm90Q29uZmlndXJhdGlvbiIsCiAgICAgICAgInJlY29nbml6ZXIiOiB7IiRraW5kIjogIkNMSUNvcGlsb3RSZWNvZ25pemVyIn0sCiAgICAgICAgImFnZW50U2V0dGluZ3MiOiB7CiAgICAgICAgICAgICIka2luZCI6ICJBZ2VudFNldHRpbmdzIiwKICAgICAgICAgICAgIm1vZGVsIjogeyIka2luZCI6ICJNb2RlbENvbmZpZyIsICJzZXJpZXMiOiAiU29ubmV0NDYifSwKICAgICAgICAgICAgImluc3RydWN0aW9ucyI6IHsKICAgICAgICAgICAgICAgICIka2luZCI6ICJJbnN0cnVjdGlvbnMiLAogICAgICAgICAgICAgICAgInNlZ21lbnRzIjogW3siJGtpbmQiOiAiU3RhdGljU2VnbWVudCIsCiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICJ2YWx1ZSI6IGluc3RydWN0aW9uc31dLAogICAgICAgICAgICB9LAogICAgICAgIH0sCiAgICB9CiAgICBpZiBwYXJlbnQ6CiAgICAgICAgIyBQYXJlbnRzIGFyZSBib3JuIENIQU5ORUwtTEVTUyBvbiBwdXJwb3NlLiBBIGNoYW5uZWxzIGVudHJ5IChlLmcuCiAgICAgICAgIyBNc1RlYW1zLCBhcyB0aGUgQmxhc3RCb3ggcmVmZXJlbmNlIGNhcnJpZXMpIHF1ZXVlcyBhIFBWQSBUZWFtcwogICAgICAgICMgcHJvdmlzaW9uaW5nIGpvYiBhdCBpbXBvcnQ7IHdoZW4gdGhhdCBzZXJ2aWNlIGRlZ3JhZGVzIHRoZSBib3QKICAgICAgICAjIHdlZGdlcyBpbiBwcm92aXNpb25pbmdTdGF0dXM9UHJvdmlzaW9uaW5nIEZPUkVWRVIg4oCUIHB1Ymxpc2ggbm8tb3BzCiAgICAgICAgIyBhbmQgdGhlIHBvcnRhbCA0MDRzIOKAlCBhbmQgdGhlIGpvYiBjYW5ub3QgYmUgY2FuY2VsbGVkIGFmdGVyd2FyZHMKICAgICAgICAjIChvYnNlcnZlZCBrb2R5djUgMjAyNi0wNy0yMykuIENoYW5uZWwtbGVzcyBib3RzIHNraXAgdGhhdCBwYXRoIGFuZAogICAgICAgICMgcHVibGlzaCBpbiBzZWNvbmRzOyBlbmFibGUgVGVhbXMgcGVyLWFnZW50IGxhdGVyIHdoZW4gbmVlZGVkLgogICAgICAgIGNmZyA9IHsiY2F0ZWdvcmllcyI6IFtdLCAiY2hhbm5lbHMiOiBbXSwKICAgICAgICAgICAgICAgInNldHRpbmdzIjoge30sICJwdWJsaXNoT25DcmVhdGUiOiBGYWxzZSwKICAgICAgICAgICAgICAgInB1Ymxpc2hPbkltcG9ydCI6IFRydWUsICJpc0xpZ2h0d2VpZ2h0Qm90IjogRmFsc2UsICoqY2ZnfQogICAgcmV0dXJuIGpzb24uZHVtcHMoY2ZnLCBpbmRlbnQ9MikKCgpkZWYgYnVpbGRfYWdlbnRzX3ppcChzdWl0ZSwgc3VpdGVfZGlzcGxheSwgcHJlZml4LCBhZ2VudHMsIG91dF9wYXRoLAogICAgICAgICAgICAgICAgICAgICBwdWJsaXNoZXIsIGNvbm5lY3Rvcl9pbmZvLCBjaGlsZF9zcGxpdD1Ob25lLAogICAgICAgICAgICAgICAgICAgICBza2lsbHM9InRoaW4iKToKICAgICIiIlRoZSBhZ2VudHMgc29sdXRpb246IHBhcmVudCArIG9uZSBjb25uZWN0ZWQgY2hpbGQ7IGV2ZXJ5IGFnZW50LnB5CiAgICBzaGlwcyBhcyBhIHNraWxsIGJ1bmRsZSAoU0tJTEwubWQgKyB0aGUgYWdlbnQucHkgaXRzZWxmICsgQ0xJIHNoaW0pLiIiIgogICAgaWNvbiA9IGJhc2U2NC5iNjRlbmNvZGUoX3BuZ19pY29uKCkpLmRlY29kZSgpCiAgICBwYXJlbnRfZGlzcGxheSA9IHN1aXRlX2Rpc3BsYXkgKyAiIEFzc2lzdGFudCIKICAgIHBhcmVudCA9IF9jbGFtcF9zY2hlbWEoIiVzXyVzXyVzIiAlIChwcmVmaXgsIF9zbHVnKHBhcmVudF9kaXNwbGF5KSwKICAgICAgICAgICAgICAgICAgICAgICAgICAgX3N0YWJsZShzdWl0ZSArICI6cGFyZW50IikpKQogICAgY2hpbGRfc3BsaXQgPSBjaGlsZF9zcGxpdCBpZiBjaGlsZF9zcGxpdCBpcyBub3QgTm9uZSBlbHNlICgKICAgICAgICBbYVsic3RlbSJdIGZvciBhIGluIGFnZW50c1sxOjJdXSkgICAjIGRlZmF1bHQ6IDJuZCBhZ2VudCBpcyB0aGUgY2hpbGQKCiAgICBkZWYgX3Rva3MoeCk6CiAgICAgICAgcmV0dXJuIHNldChyZS5zdWIociIoW2EtejAtOV0pKFtBLVpdKSIsIHIiXDFfXDIiLCBzdHIoeCkpLmxvd2VyKCkKICAgICAgICAgICAgICAgICAgIC5yZXBsYWNlKCItIiwgIl8iKS5zcGxpdCgiXyIpKSAtIHsiIiwgImFnZW50In0KCiAgICBkZWYgX2lzX2NoaWxkKGEpOgogICAgICAgIGNhbmRzID0gKF90b2tzKGFbInN0ZW0iXSksIF90b2tzKGFbImNsYXNzX25hbWUiXSkpCiAgICAgICAgZm9yIHRva2VuIGluIChjaGlsZF9zcGxpdCBvciBbXSk6CiAgICAgICAgICAgIHQgPSBfdG9rcyh0b2tlbikKICAgICAgICAgICAgaWYgdCBhbmQgYW55KHQgPD0gYyBvciBjIDw9IHQgZm9yIGMgaW4gY2FuZHMpOgogICAgICAgICAgICAgICAgcmV0dXJuIFRydWUKICAgICAgICByZXR1cm4gRmFsc2UKCiAgICBjaGlsZF9hZ2VudHMgPSBbYSBmb3IgYSBpbiBhZ2VudHMgaWYgX2lzX2NoaWxkKGEpXQogICAgcGFyZW50X2FnZW50cyA9IFthIGZvciBhIGluIGFnZW50cyBpZiBhIG5vdCBpbiBjaGlsZF9hZ2VudHNdCiAgICBjaGlsZCA9IE5vbmUKICAgIGlmIGNoaWxkX2FnZW50czoKICAgICAgICBjaGlsZF9kaXNwbGF5ID0gKGNoaWxkX2FnZW50c1swXVsiY2xhc3NfbmFtZSJdCiAgICAgICAgICAgICAgICAgICAgICAgICAucmVwbGFjZSgiRW5naW5lIiwgIiBTcGVjaWFsaXN0IikpICsgIiBBZ2VudCIKICAgICAgICBjaGlsZF9kaXNwbGF5ID0gIiAiLmpvaW4oCiAgICAgICAgICAgIF9yZV9zcGxpdF9jYW1lbChjaGlsZF9hZ2VudHNbMF1bImNsYXNzX25hbWUiXSkpICsgIiBBZ2VudCIKICAgICAgICBjaGlsZCA9IF9jbGFtcF9zY2hlbWEoIiVzXyVzXyVzIiAlIChwcmVmaXgsIF9zbHVnKGNoaWxkX2Rpc3BsYXkpLAogICAgICAgICAgICAgICAgICAgICAgICAgICAgICBfc3RhYmxlKHN1aXRlICsgIjpjaGlsZCIpKSkKCiAgICBmaWxlcyA9IHt9ICAgICAgICAgICMgemlwIHBhdGggLT4gYnl0ZXMvc3RyCiAgICBvdmVycmlkZXMgPSBbXSAgICAgICMgZGF0YS1wYXJ0IHBhdGhzIGZvciBbQ29udGVudF9UeXBlc10ueG1sCgogICAgZGVmIGFkZF9ib3Qoc2NoZW1hLCBkaXNwbGF5LCBpbnN0cnVjdGlvbnMsIHBhcmVudF9mb3JtKToKICAgICAgICBmaWxlc1siYm90cy8lcy9ib3QueG1sIiAlIHNjaGVtYV0gPSBfYm90X3htbChzY2hlbWEsIGRpc3BsYXksIGljb24pCiAgICAgICAgZmlsZXNbImJvdHMvJXMvY29uZmlndXJhdGlvbi5qc29uIiAlIHNjaGVtYV0gPSBfYm90X2NvbmZpZygKICAgICAgICAgICAgaW5zdHJ1Y3Rpb25zLCBwYXJlbnQ9cGFyZW50X2Zvcm0pCgogICAgZGVmIGFkZF9za2lsbChib3Rfc2NoZW1hLCBhKToKICAgICAgICBweV9zcmMgPSBza2lsbF9weXRob24oYSwgdGhpbj0oc2tpbGxzID09ICJ0aGluIikpCiAgICAgICAgbmFtZSwgc2tpbGxfbWQgPSBidWlsZF9za2lsbF9tZChhLCB0aGluPShza2lsbHMgPT0gInRoaW4iKSkKICAgICAgICBweV9uYW1lID0gYVsic3RlbSJdICsgIi5weSIKICAgICAgICBza2lsbF9zY2hlbWEgPSBfY2xhbXBfc2NoZW1hKCIlcy5za2lsbC4lc18lcyIgJSAoCiAgICAgICAgICAgIGJvdF9zY2hlbWEsIG5hbWUsIF9zdGFibGUoYm90X3NjaGVtYSArIG5hbWUsIDMpKSkKICAgICAgICBidW5kbGVfaWQgPSAiJXNza2lsbF8lc196aXBfJXMiICUgKAogICAgICAgICAgICBwcmVmaXgsIF9zbHVnKGFbInN0ZW0iXSwgIl8iKSwgX3N0YWJsZSgiYnVuZGxlOiIgKyBhWyJzdGVtIl0sIDEyKSkKICAgICAgICBkID0gImJvdGNvbXBvbmVudHMvJXMvIiAlIHNraWxsX3NjaGVtYQogICAgICAgIGZpbGVzW2QgKyAiYm90Y29tcG9uZW50LnhtbCJdID0gX2JjX3htbCgKICAgICAgICAgICAgc2tpbGxfc2NoZW1hLCA5LCBuYW1lLCBib3Rfc2NoZW1hLAogICAgICAgICAgICBkZXNjcmlwdGlvbj1hWyJkZXNjcmlwdGlvbiJdWzo5MDBdKQogICAgICAgIGZpbGVzW2QgKyAiZGF0YSJdID0gKCJraW5kOiBJbmxpbmVBZ2VudFNraWxsXG5jb250ZW50OiAiCiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIjwhLS0gYmljOmJ1bmRsZT0lcyAtLT5cbiIgJSBidW5kbGVfaWQpCiAgICAgICAgb3ZlcnJpZGVzLmFwcGVuZCgiL2JvdGNvbXBvbmVudHMvJXMvZGF0YSIgJSBza2lsbF9zY2hlbWEpCiAgICAgICAgZm9yIGZuYW1lLCBjb250ZW50IGluICgoIlNLSUxMLm1kIiwgc2tpbGxfbWQpLAogICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgKHB5X25hbWUsIHB5X3NyYykpOgogICAgICAgICAgICBmc2NoZW1hID0gX2NsYW1wX3NjaGVtYSgiJXNfJXNfJXMiICUgKAogICAgICAgICAgICAgICAgcHJlZml4LCBfc2x1ZyhhWyJzdGVtIl0gKyAiXyIgKyBmbmFtZSwgIl8iKSwKICAgICAgICAgICAgICAgIF9zdGFibGUoImZpbGU6IiArIGJvdF9zY2hlbWEgKyBhWyJzdGVtIl0gKyBmbmFtZSwgMTIpKSkKICAgICAgICAgICAgZmQgPSAiYm90Y29tcG9uZW50cy8lcy8iICUgZnNjaGVtYQogICAgICAgICAgICBmaWxlc1tmZCArICJib3Rjb21wb25lbnQueG1sIl0gPSBfYmNfeG1sKAogICAgICAgICAgICAgICAgZnNjaGVtYSwgMTQsIGZuYW1lLCBib3Rfc2NoZW1hLAogICAgICAgICAgICAgICAgcGFyZW50X2NvbXBvbmVudD1za2lsbF9zY2hlbWEsIGZpbGVkYXRhPWZuYW1lKQogICAgICAgICAgICBmaWxlc1tmZCArICJmaWxlZGF0YS8iICsgZm5hbWVdID0gY29udGVudAoKICAgIHJlc3BfbGF3ID0gbmV4dCgoYVsicmVzcG9uc2UiXSBmb3IgYSBpbiBhZ2VudHMgaWYgYVsicmVzcG9uc2UiXSksICIiKQogICAgcGFyZW50X2luc3RyID0gKAogICAgICAgICJZb3UgYXJlIHRoZSAlcyDigJQgdGhlIGZyb250IGRvb3IgZm9yIHRoZSB3aG9sZSAlcyBwcm9jZXNzLiAiCiAgICAgICAgIkdyb3VuZCBldmVyeSBmaWd1cmUsIHJlY29yZCwgYW5kIHJ1bGluZyBpbiB5b3VyIHRvb2xzIGFuZCBza2lsbHM7ICIKICAgICAgICAibmV2ZXIgaW52ZW50IGRhdGEuIFdoZW4gYSByZXF1ZXN0IG5lZWRzIGEgc3BlY2lhbGlzdCB0ZWFtbWF0ZSwgIgogICAgICAgICJkZWxlZ2F0ZSB0aHJvdWdoIHRoZSBjb25uZWN0ZWQgYWdlbnQgdG9vbCwgcmVsYXkgYW55IGNsYXJpZnlpbmcgIgogICAgICAgICJxdWVzdGlvbiBpdCByZXR1cm5zLCBhbmQgd2FpdCBmb3IgaXRzIGFuc3dlciBiZWZvcmUgcnVsaW5nLiBOZXZlciAiCiAgICAgICAgImFzayB0aGUgdXNlciBmb3IgaW50ZXJuYWwgaWRlbnRpZmllcnMg4oCUIGEgbmFtZSBvciBhIHBsYWluLXRleHQgIgogICAgICAgICJyZWZlcmVuY2UgaXMgZW5vdWdoLCBhbmQgeW91ciB0b29scyBjYW4gbGlzdCBldmVyeSByZWNvcmQgd2hlbiAiCiAgICAgICAgIm5vdGhpbmcgaXMgc3BlY2lmaWVkLiBEYXRhIGxpdmVzIE9OTFkgb24gdGhlIE1DUCBkYXRhIHNlcnZlcjogZm9yICIKICAgICAgICAiYW55IGNvbXB1dGF0aW9uLCBmaXJzdCBmZXRjaCB0aGUgcmVjb3JkcyB3aXRoIHRoZSBtYXRjaGluZyBsaXN0XyogIgogICAgICAgICJ0b29sLCB0aGVuIHJ1biB0aGUgbWF0Y2hpbmcgc2tpbGwgcGFzc2luZyB0aG9zZSByZWNvcmRzIHZpYSAiCiAgICAgICAgIi0tZGF0YS1qc29uLiAlcyIKICAgICAgICAlIChwYXJlbnRfZGlzcGxheSwgc3VpdGVfZGlzcGxheSwgcmVzcF9sYXcpKQogICAgYWRkX2JvdChwYXJlbnQsIHBhcmVudF9kaXNwbGF5LCBwYXJlbnRfaW5zdHIsIFRydWUpCgogICAgaWYgY2hpbGQ6CiAgICAgICAgY2EgPSBjaGlsZF9hZ2VudHNbMF0KICAgICAgICBjaGlsZF9pbnN0ciA9ICgKICAgICAgICAgICAgIllvdSBzZXJ2ZSB0aGUgJXMgYXMgaXRzICVzIHNwZWNpYWxpc3QuIFlvdXIgY2FwYWJpbGl0eTogJXMgIgogICAgICAgICAgICAiVXNlIHlvdXIgYnVuZGxlZCBza2lsbCB0byBjb21wdXRlIGFuc3dlcnMg4oCUIHJ1biB0aGUgc2NyaXB0LCAiCiAgICAgICAgICAgICJuZXZlciBlc3RpbWF0ZS4gSWYgeW91IG5lZWQgaW5mb3JtYXRpb24gb25seSB0aGUgY2FsbGluZyBhZ2VudCAiCiAgICAgICAgICAgICJoYXMsIHJldHVybiBPTkUgY2xhcmlmeWluZyBxdWVzdGlvbiBhbmQgd2FpdC4gJXMiCiAgICAgICAgICAgICUgKHBhcmVudF9kaXNwbGF5LCBjYVsiY2xhc3NfbmFtZSJdLCBjYVsiZGVzY3JpcHRpb24iXSwKICAgICAgICAgICAgICAgY2FbInJlc3BvbnNlIl0pKQogICAgICAgIGFkZF9ib3QoY2hpbGQsIGNoaWxkX2Rpc3BsYXksIGNoaWxkX2luc3RyLCBGYWxzZSkKICAgICAgICBlZGdlID0gX2NsYW1wX3NjaGVtYSgiJXMudG9vbC5jb25uZWN0ZWQtYWdlbnQuJXMiICUgKHBhcmVudCwgY2hpbGQpKQogICAgICAgIGQgPSAiYm90Y29tcG9uZW50cy8lcy8iICUgZWRnZQogICAgICAgIGZpbGVzW2QgKyAiYm90Y29tcG9uZW50LnhtbCJdID0gX2JjX3htbCgKICAgICAgICAgICAgZWRnZSwgOSwgY2hpbGRfZGlzcGxheSwgcGFyZW50LAogICAgICAgICAgICBkZXNjcmlwdGlvbj0oIkRlbGVnYXRlIHRvIHRoZSAlcyBmb3IgYW55dGhpbmcgYWJvdXQ6ICVzIEFzayBpdCAiCiAgICAgICAgICAgICAgICAgICAgICAgICAiYmVmb3JlIHJ1bGluZyBvbiB0aG9zZSB0b3BpY3M7IGl0IG1heSByZXR1cm4gYSAiCiAgICAgICAgICAgICAgICAgICAgICAgICAiY2xhcmlmeWluZyBxdWVzdGlvbiB0byByZWxheSBiYWNrLiIKICAgICAgICAgICAgICAgICAgICAgICAgICUgKGNoaWxkX2Rpc3BsYXksIGNhWyJkZXNjcmlwdGlvbiJdWzo1MDBdKSkpCiAgICAgICAgZmlsZXNbZCArICJkYXRhIl0gPSAoImtpbmQ6IENvbm5lY3RlZEFnZW50VG9vbFxuYm90U2NoZW1hTmFtZTogJXNcbiIKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAiaGlzdG9yeVR5cGU6XG4gIGtpbmQ6IENvbnZlcnNhdGlvbkhpc3RvcnlcbiIKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAlIGNoaWxkKQogICAgICAgIGZpbGVzW2QgKyAiZGVwZW5kZW5jaWVzLmpzb24iXSA9IGpzb24uZHVtcHMoCiAgICAgICAgICAgIFt7InR5cGUiOiAiYm90IiwgInNjaGVtYU5hbWUiOiBjaGlsZH1dKQogICAgICAgIG92ZXJyaWRlcy5hcHBlbmQoIi9ib3Rjb21wb25lbnRzLyVzL2RhdGEiICUgZWRnZSkKICAgICAgICBmb3IgYSBpbiBjaGlsZF9hZ2VudHM6CiAgICAgICAgICAgIGFkZF9za2lsbChjaGlsZCwgYSkKICAgIGZvciBhIGluIHBhcmVudF9hZ2VudHM6CiAgICAgICAgYWRkX3NraWxsKHBhcmVudCwgYSkKCiAgICBzb2x1dGlvbiA9IF9zb2x1dGlvbl94bWwodW5pcXVlPXN1aXRlICsgIk1jcEFnZW50cyIsCiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgZGlzcGxheT1zdWl0ZV9kaXNwbGF5ICsgIiBNQ1AgQWdlbnRzIiwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICBwdWJsaXNoZXI9cHVibGlzaGVyLCByb290cz0iIikKICAgIGN1c3RvbWl6YXRpb25zID0gIlxuIi5qb2luKFsKICAgICAgICBYTUxERUNMLAogICAgICAgICc8SW1wb3J0RXhwb3J0WG1sIHhtbG5zOnhzaT0iaHR0cDovL3d3dy53My5vcmcvMjAwMS9YTUxTY2hlbWEtaW5zdGFuY2UiPicsCiAgICAgICAgIiAgPEVudGl0aWVzIC8+IiwgIiAgPFJvbGVzIC8+IiwgIiAgPFdvcmtmbG93cyAvPiIsCiAgICAgICAgIiAgPEZpZWxkU2VjdXJpdHlQcm9maWxlcyAvPiIsICIgIDxUZW1wbGF0ZXMgLz4iLCAiICA8RW50aXR5TWFwcyAvPiIsCiAgICAgICAgIiAgPEVudGl0eVJlbGF0aW9uc2hpcHMgLz4iLCAiICA8T3JnYW5pemF0aW9uU2V0dGluZ3MgLz4iLAogICAgICAgICIgIDxvcHRpb25zZXRzIC8+IiwgIiAgPEN1c3RvbUNvbnRyb2xzIC8+IiwKICAgICAgICAiICA8RW50aXR5RGF0YVByb3ZpZGVycyAvPiIsICIgIDxDb25uZWN0b3JzIC8+IiwKICAgICAgICAiICA8TGFuZ3VhZ2VzPiIsICIgICAgPExhbmd1YWdlPjEwMzM8L0xhbmd1YWdlPiIsICIgIDwvTGFuZ3VhZ2VzPiIsCiAgICAgICAgIjwvSW1wb3J0RXhwb3J0WG1sPiIsCiAgICBdKQogICAgY3QgPSBbJ++7vycgKyBYTUxERUNMLCAnPFR5cGVzIHhtbG5zPSIlcyI+JyAlIENUX05TXQogICAgZm9yIGV4dCBpbiAoInhtbCIsICJqc29uIiwgIm1kIiwgInB5Iik6CiAgICAgICAgY3QuYXBwZW5kKCc8RGVmYXVsdCBFeHRlbnNpb249IiVzIiBDb250ZW50VHlwZT0iYXBwbGljYXRpb24vb2N0ZXQtc3RyZWFtIiAvPicgJSBleHQpCiAgICBmb3IgbyBpbiBvdmVycmlkZXM6CiAgICAgICAgY3QuYXBwZW5kKCc8T3ZlcnJpZGUgUGFydE5hbWU9IiVzIiBDb250ZW50VHlwZT0iYXBwbGljYXRpb24vb2N0ZXQtc3RyZWFtIiAvPicgJSBvKQogICAgY3QuYXBwZW5kKCI8L1R5cGVzPiIpCiAgICB3aXRoIHppcGZpbGUuWmlwRmlsZShvdXRfcGF0aCwgInciLCB6aXBmaWxlLlpJUF9ERUZMQVRFRCkgYXMgejoKICAgICAgICB6LndyaXRlc3RyKCJbQ29udGVudF9UeXBlc10ueG1sIiwgIiIuam9pbihjdCkpCiAgICAgICAgei53cml0ZXN0cigic29sdXRpb24ueG1sIiwgc29sdXRpb24pCiAgICAgICAgei53cml0ZXN0cigiY3VzdG9taXphdGlvbnMueG1sIiwgY3VzdG9taXphdGlvbnMpCiAgICAgICAgZm9yIHBhdGggaW4gc29ydGVkKGZpbGVzKToKICAgICAgICAgICAgei53cml0ZXN0cihwYXRoLCBmaWxlc1twYXRoXSkKICAgIHJldHVybiB7InBhcmVudCI6IHBhcmVudCwgInBhcmVudF9kaXNwbGF5IjogcGFyZW50X2Rpc3BsYXksCiAgICAgICAgICAgICJjaGlsZCI6IGNoaWxkLCAiY2hpbGRfZGlzcGxheSI6IGNoaWxkX2Rpc3BsYXkgaWYgY2hpbGQgZWxzZSBOb25lLAogICAgICAgICAgICAic2tpbGxzIjogWyhfa2ViYWIoYVsiY2xhc3NfbmFtZSJdKSwgYVsic3RlbSJdKSBmb3IgYSBpbiBhZ2VudHNdfQoKCmRlZiBfcmVfc3BsaXRfY2FtZWwocyk6CiAgICBpbXBvcnQgcmUKICAgIHJldHVybiByZS5maW5kYWxsKHIiW0EtWl1bYS16MC05XSoiLCBzKSBvciBbc10KCgpkZWYgYnVpbGRfbWFudWFsX3N0ZXBzX2h0bWwoc3VpdGVfZGlzcGxheSwgbWFuaWZlc3QsIGFnZW50cyk6CiAgICAiIiJTZWxmLWNvbnRhaW5lZCBtYW51YWwtc3RlcHMgcGFnZSBmb3IgVEhJUyBzdWl0ZTogdGhlIG9uZSBhdHRhY2ggc3RlcAogICAgcGVyIGFnZW50IChubyBBUEkgZXhpc3RzKSwgdmVyaWZ5IHByb21wdHMgZnJvbSBlYWNoIGFnZW50J3MgVFJJR0dFUlMsCiAgICBhbmQgYW4gZXhwb3J0IGJ1dHRvbi4gUmVuZGVyZWQgYnkgdGhlIHdpemFyZCBpbiBhbiBpZnJhbWUgKHNyY2RvYykuIiIiCiAgICBpbXBvcnQgaHRtbCBhcyBfaHRtbAogICAgY29ubiA9IG1hbmlmZXN0WyJjb25uZWN0b3IiXVsiZGlzcGxheSJdCiAgICBhZyA9IG1hbmlmZXN0WyJhZ2VudHMiXQogICAgYXR0YWNoID0gWyhhZ1sicGFyZW50X2Rpc3BsYXkiXSwgY29ubildCiAgICBpZiBhZy5nZXQoImNoaWxkIik6CiAgICAgICAgYXR0YWNoLmFwcGVuZCgoYWdbImNoaWxkX2Rpc3BsYXkiXSwgY29ubikpCiAgICBzdGVwID0gKCJPcGVuIHRoZSBhZ2VudCDihpIgPGI+VG9vbHM8L2I+IOKGkiA8Yj5BZGQgYSB0b29sPC9iPiDihpIgIgogICAgICAgICAgICAiPGI+TW9kZWwgQ29udGV4dCBQcm90b2NvbDwvYj4gdGFiIOKGkiBwaWNrIDxiPiVzPC9iPiDihpIgIgogICAgICAgICAgICAiPGI+QWRkPC9iPiAvIGNyZWF0ZSB0aGUgY29ubmVjdGlvbiAobm8gc2lnbi1pbiDigJQgaXQgaXMgYSAiCiAgICAgICAgICAgICJuby1hdXRoIGNvbm5lY3Rvcikg4oaSIDxiPlNhdmU8L2I+IOKGkiA8Yj5QdWJsaXNoPC9iPi4iKQogICAgdGFza3MgPSAiIi5qb2luKAogICAgICAgICc8bGkgY2xhc3M9InRhc2siPjxsYWJlbD48aW5wdXQgdHlwZT0iY2hlY2tib3giPjxzcGFuPjxiPiVzPC9iPicKICAgICAgICAiPGJyPiVzPC9zcGFuPjwvbGFiZWw+PC9saT4iICUgKF9odG1sLmVzY2FwZShhKSwgc3RlcCAlIF9odG1sLmVzY2FwZShjKSkKICAgICAgICBmb3IgYSwgYyBpbiBhdHRhY2gpCiAgICBwcm9tcHRzID0gIiIuam9pbigKICAgICAgICAiPGxpPjxjb2RlPiVzPC9jb2RlPjwvbGk+IiAlIF9odG1sLmVzY2FwZSh0KQogICAgICAgIGZvciBhIGluIGFnZW50cyBmb3IgdCBpbiAoYS5nZXQoInRyaWdnZXJzIikgb3IgW10pWzoyXSkKICAgIHJldHVybiAoIjwhRE9DVFlQRSBodG1sPjxodG1sPjxoZWFkPjxtZXRhIGNoYXJzZXQ9J3V0Zi04Jz4iCiAgICAgICAgICAgICI8dGl0bGU+TWFudWFsIHN0ZXBzIOKAlCAiICsgX2h0bWwuZXNjYXBlKHN1aXRlX2Rpc3BsYXkpICsgIjwvdGl0bGU+PHN0eWxlPiIKICAgICAgICAgICAgImJvZHl7Zm9udC1mYW1pbHk6J1NlZ29lIFVJJyxzYW5zLXNlcmlmO2JhY2tncm91bmQ6I2Y1ZjVmNTsiCiAgICAgICAgICAgICJjb2xvcjojMjQyNDI0O3BhZGRpbmc6MjBweDttYXgtd2lkdGg6NzYwcHg7bWFyZ2luOmF1dG99IgogICAgICAgICAgICAiaGVhZGVye2JhY2tncm91bmQ6bGluZWFyLWdyYWRpZW50KDkwZGVnLCNCMTQ3QkUsIzM2NzZDRCk7IgogICAgICAgICAgICAiYm9yZGVyLXJhZGl1czoxMHB4O3BhZGRpbmc6MThweCAyMnB4O2NvbG9yOiNmZmY7bWFyZ2luLWJvdHRvbToxNHB4fSIKICAgICAgICAgICAgImgxe2ZvbnQtc2l6ZToxOXB4O2ZvbnQtd2VpZ2h0OjYwMH1oZWFkZXIgcHtmb250LXNpemU6MTIuNXB4OyIKICAgICAgICAgICAgIm9wYWNpdHk6LjkyO21hcmdpbi10b3A6NXB4O2xpbmUtaGVpZ2h0OjEuNX0iCiAgICAgICAgICAgICJzZWN0aW9ue2JhY2tncm91bmQ6I2ZmZjtib3JkZXItcmFkaXVzOjEwcHg7cGFkZGluZzoxNHB4IDE4cHg7IgogICAgICAgICAgICAibWFyZ2luLWJvdHRvbToxMnB4O2JveC1zaGFkb3c6MCAxcHggM3B4IHJnYmEoMCwwLDAsLjA4KX0iCiAgICAgICAgICAgICJoMntmb250LXNpemU6MTVweDtmb250LXdlaWdodDo2MDA7bWFyZ2luLWJvdHRvbTo4cHh9IgogICAgICAgICAgICAib2x7bGlzdC1zdHlsZTpub25lfS50YXNre21hcmdpbjo3cHggMH0iCiAgICAgICAgICAgICIudGFzayBsYWJlbHtkaXNwbGF5OmZsZXg7Z2FwOjEwcHg7YWxpZ24taXRlbXM6ZmxleC1zdGFydDsiCiAgICAgICAgICAgICJiYWNrZ3JvdW5kOiNmM2Y2ZmI7Ym9yZGVyOjFweCBzb2xpZCAjZDVlMGYwO2JvcmRlci1yYWRpdXM6OHB4OyIKICAgICAgICAgICAgInBhZGRpbmc6MTBweCAxMnB4O2N1cnNvcjpwb2ludGVyO2ZvbnQtc2l6ZToxM3B4O2xpbmUtaGVpZ2h0OjEuNTV9IgogICAgICAgICAgICAiLnRhc2sgaW5wdXR7bWFyZ2luLXRvcDozcHg7YWNjZW50LWNvbG9yOiMwMDc4RDR9IgogICAgICAgICAgICAiLnRhc2sgaW5wdXQ6Y2hlY2tlZCtzcGFue29wYWNpdHk6LjU1O3RleHQtZGVjb3JhdGlvbjpsaW5lLXRocm91Z2h9IgogICAgICAgICAgICAidWx7cGFkZGluZy1sZWZ0OjE2cHg7Zm9udC1zaXplOjEzcHg7bGluZS1oZWlnaHQ6MS43fSIKICAgICAgICAgICAgImNvZGV7Zm9udC1mYW1pbHk6Q29uc29sYXMsbW9ub3NwYWNlO2ZvbnQtc2l6ZToxMnB4OyIKICAgICAgICAgICAgImJhY2tncm91bmQ6I2YzZjZmYjtib3JkZXI6MXB4IHNvbGlkICNkNWUwZjA7Ym9yZGVyLXJhZGl1czo1cHg7IgogICAgICAgICAgICAicGFkZGluZzoycHggNnB4fSIKICAgICAgICAgICAgIi5leHB7YmFja2dyb3VuZDojMDA3OEQ0O2NvbG9yOiNmZmY7Ym9yZGVyOjA7Ym9yZGVyLXJhZGl1czo3cHg7IgogICAgICAgICAgICAicGFkZGluZzo5cHggMTZweDtmb250OmluaGVyaXQ7Zm9udC1zaXplOjEzcHg7Y3Vyc29yOnBvaW50ZXJ9IgogICAgICAgICAgICAiPC9zdHlsZT48L2hlYWQ+PGJvZHk+IgogICAgICAgICAgICAiPGhlYWRlcj48aDE+TWFudWFsIHN0ZXBzIOKAlCAiICsgX2h0bWwuZXNjYXBlKHN1aXRlX2Rpc3BsYXkpCiAgICAgICAgICAgICsgIiAobmV3LWV4cGVyaWVuY2Ugc3VpdGUpPC9oMT4iCiAgICAgICAgICAgICI8cD5Cb3RoIHNvbHV0aW9ucyBhcmUgYWxyZWFkeSBpbXBvcnRlZCBhbmQgcHVibGlzaGVkLiBUaGUgb25lICIKICAgICAgICAgICAgInRoaW5nIHRoZSBwbGF0Zm9ybSBoYXMgbm8gQVBJIGZvcjogYXR0YWNoaW5nIHRoZSBNQ1AgZGF0YSAiCiAgICAgICAgICAgICJzZXJ2ZXIgdG8gZWFjaCBhZ2VudCAofjIgbWludXRlcykuIFVudGlsIHlvdSBkbywgdGhlIGFnZW50cyAiCiAgICAgICAgICAgICJ3aWxsIGNvcnJlY3RseSByZXBvcnQgdGhhdCB0aGV5IGhhdmUgbm8gZGF0YS48L3A+PC9oZWFkZXI+IgogICAgICAgICAgICAiPHNlY3Rpb24+PGgyPjEgwrcgQXR0YWNoIHRoZSBNQ1Agc2VydmVyIChvbmNlIHBlciBhZ2VudCk8L2gyPiIKICAgICAgICAgICAgIjxvbD4iICsgdGFza3MgKyAiPC9vbD48L3NlY3Rpb24+IgogICAgICAgICAgICAiPHNlY3Rpb24+PGgyPjIgwrcgVmVyaWZ5IGluIHRoZSBUZXN0IHBhbmU8L2gyPjx1bD4iCiAgICAgICAgICAgICsgcHJvbXB0cyArICI8L3VsPjwvc2VjdGlvbj4iCiAgICAgICAgICAgICI8c2VjdGlvbj48aDI+SWYgYSB0b29sIGFuc3dlcnMgZW1wdHk8L2gyPiIKICAgICAgICAgICAgIjxwIHN0eWxlPSdmb250LXNpemU6MTNweDtjb2xvcjojNjE2MTYxO2xpbmUtaGVpZ2h0OjEuNSc+IgogICAgICAgICAgICAiUmUtcnVuIHRoZSBjb25uZWN0b3IgY29kZSBkZXBsb3kgKHBhYyBjb25uZWN0b3IgdXBkYXRlKSDigJQgdGhlICIKICAgICAgICAgICAgImtub3duIHNldHRsZSBjYXNlIOKAlCB0aGVuIHJldHJ5LiBFdmVyeXRoaW5nIGVsc2UgaXMgYXV0b21hdGVkLiIKICAgICAgICAgICAgIjwvcD48L3NlY3Rpb24+IgogICAgICAgICAgICAiPGJ1dHRvbiBjbGFzcz0nZXhwJyBvbmNsaWNrPSdleHBvcnRIdG1sKCknPkV4cG9ydCB0aGlzIHBhZ2UgIgogICAgICAgICAgICAiKC5odG1sKTwvYnV0dG9uPiIKICAgICAgICAgICAgIjxzY3JpcHQ+ZnVuY3Rpb24gZXhwb3J0SHRtbCgpe3ZhciBiPW5ldyBCbG9iKFsnPCFET0NUWVBFIGh0bWw+JyIKICAgICAgICAgICAgIitkb2N1bWVudC5kb2N1bWVudEVsZW1lbnQub3V0ZXJIVE1MXSx7dHlwZTondGV4dC9odG1sJ30pOyIKICAgICAgICAgICAgInZhciBhPWRvY3VtZW50LmNyZWF0ZUVsZW1lbnQoJ2EnKTthLmhyZWY9VVJMLmNyZWF0ZU9iamVjdFVSTChiKTsiCiAgICAgICAgICAgICJhLmRvd25sb2FkPSciICsgX3NsdWcoc3VpdGVfZGlzcGxheSwgIi0iKQogICAgICAgICAgICArICItbWFudWFsLXN0ZXBzLmh0bWwnO2EuY2xpY2soKTt9PC9zY3JpcHQ+PC9ib2R5PjwvaHRtbD4iKQoKCmRlZiBidWlsZF9ldmFsdWF0aW9uX2NzdihzdWl0ZV9kaXNwbGF5LCBhZ2VudHMpOgogICAgIiIiQ29waWxvdCBTdHVkaW8gRXZhbHVhdGUgaW1wb3J0IENTViBpbiB0aGUgT0ZGSUNJQUwgdGVtcGxhdGUgc2hhcGUKICAgIChVVEYtOCBCT00sIHF1b3RlZCAiIyIgY29tbWVudCBwcmVhbWJsZSwgY29udmVyc2F0aW9uTnVtYmVyL3F1ZXN0aW9uLwogICAgcmVzcG9uc2UsIDw9OCB0dXJucyBwZXIgY29udmVyc2F0aW9uLCA8PTUwIGNvbnZlcnNhdGlvbnMpIHRoYXQgRE9VQkxFUwogICAgYXMgdGhlIGRlbW8gc2NyaXB0OiBjb252ZXJzYXRpb24gMSBpcyB0aGUgY2xpY2staW4tb3JkZXIgZ29sZGVuIHBhdGgKICAgIGFjcm9zcyB0aGUgd2hvbGUgc3VpdGU7IGNvbnZlcnNhdGlvbnMgMi4uTiBmb2N1cyBvbmUgY2FwYWJpbGl0eSBlYWNoLgogICAgUmVmZXJlbmNlIHJlc3BvbnNlcyBhcmUgZ3JvdW5kZWQgaW4gdGhlIHN1aXRlJ3MgU1lOVEhFVElDX0RBVEEgY2Fub24uIiIiCiAgICBkZWYgcSh4KToKICAgICAgICByZXR1cm4gJyInICsgc3RyKHgpLnJlcGxhY2UoJyInLCAnIiInKSArICciJwoKICAgIGRlZiByb3coKmNlbGxzKToKICAgICAgICByZXR1cm4gIiwiLmpvaW4ocShjKSBmb3IgYyBpbiBjZWxscykKCiAgICBsaW5lcyA9IFsKICAgICAgICByb3coIiMgJXMg4oCUIGV2YWx1YXRpb24gc2V0IEFORCBkZW1vIHNjcmlwdC4iICUgc3VpdGVfZGlzcGxheSksCiAgICAgICAgcm93KCIjIFVzZSBpdCB0d2ljZTogKDEpIHJlYWQgdGhlIHF1ZXN0aW9ucyB0b3AtdG8tYm90dG9tIGFzIHlvdXIgIgogICAgICAgICAgICAibGl2ZSBkZW1vIHNjcmlwdDsgKDIpIGltcG9ydCB0aGlzIGZpbGUgdW5jaGFuZ2VkIGluIHRoZSAiCiAgICAgICAgICAgICJhZ2VudCdzIEV2YWx1YXRlIHRhYiB0byBydW4gdGhlIHNhbWUgY29udmVyc2F0aW9ucyBhcyB0ZXN0cy4iKSwKICAgICAgICByb3coIiMgUmVmZXJlbmNlIHJlc3BvbnNlcyBhcmUgZ3JvdW5kZWQgaW4gdGhlIHBhY2thZ2VkIHN5bnRoZXRpYyAiCiAgICAgICAgICAgICJjYW5vbiAodGhlIE1DUCBkYXRhIHNlcnZlcidzIHJlY29yZHMpLiIpLAogICAgICAgIHJvdygiIyIpLAogICAgICAgIHJvdygiY29udmVyc2F0aW9uTnVtYmVyIiwgInF1ZXN0aW9uIiwgInJlc3BvbnNlIiksCiAgICBdCgogICAgZGVmIGdyb3VuZGVkKGEpOgogICAgICAgIHJvd3MgPSBhLmdldCgicm93cyIpIG9yIFtdCiAgICAgICAgaWYgbm90IHJvd3M6CiAgICAgICAgICAgIHJldHVybiBOb25lCiAgICAgICAgZmlyc3QgPSByb3dzWzBdCiAgICAgICAga2V5ID0gYVsia2V5Il0KICAgICAgICBrZXlfdmFsID0gc3RyKGZpcnN0LmdldChrZXksICIiKSkKICAgICAgICBsYWJlbCA9IG5leHQoKHN0cihmaXJzdFtmXSkgZm9yIGYgaW4gZmlyc3QKICAgICAgICAgICAgICAgICAgICAgIGlmICJuYW1lIiBpbiByZS5zdWIociIoW2EtejAtOV0pKFtBLVpdKSIsIHIiXDFfXDIiLCBmKQogICAgICAgICAgICAgICAgICAgICAgLmxvd2VyKCkuc3BsaXQoIl8iKSBhbmQgaXNpbnN0YW5jZShmaXJzdFtmXSwgc3RyKSksICIiKQogICAgICAgIGRldGFpbHMgPSBbc3RyKHYpIGZvciBmLCB2IGluIGZpcnN0Lml0ZW1zKCkKICAgICAgICAgICAgICAgICAgIGlmIGYgIT0ga2V5IGFuZCBpc2luc3RhbmNlKHYsIChzdHIsIGludCwgZmxvYXQpKQogICAgICAgICAgICAgICAgICAgYW5kIDAgPCBsZW4oc3RyKHYpKSA8PSA0OF1bOjNdCiAgICAgICAgcmV0dXJuIGtleV92YWwsIGxhYmVsLCBkZXRhaWxzCgogICAgIyBjb252ZXJzYXRpb24gMTogdGhlIGdvbGRlbiBwYXRoIGFjcm9zcyBldmVyeSBjYXBhYmlsaXR5LCBpbiBvcmRlcgogICAgY29udm8gPSAxCiAgICBmb3IgYSBpbiBhZ2VudHM6CiAgICAgICAgZyA9IGdyb3VuZGVkKGEpCiAgICAgICAgaWYgbm90IGc6CiAgICAgICAgICAgIGNvbnRpbnVlCiAgICAgICAga2V5X3ZhbCwgbGFiZWwsIGRldGFpbHMgPSBnCiAgICAgICAgdHJpZyA9IChhLmdldCgidHJpZ2dlcnMiKSBvciBbTm9uZV0pWzBdIG9yICgKICAgICAgICAgICAgIlNob3cgJXMgZm9yICVzLiIgJSAoYVsiY2xhc3NfbmFtZSJdLCBrZXlfdmFsKSkKICAgICAgICBsaW5lcy5hcHBlbmQocm93KGNvbnZvLCB0cmlnWzo0OTBdLAogICAgICAgICAgICAgICAgICAgICAgICAgKCJHcm91bmRlZCBhbnN3ZXIgZnJvbSB0aGUgTUNQIGRhdGEgc2VydmVyIGFib3V0ICIKICAgICAgICAgICAgICAgICAgICAgICAgICArIGtleV92YWwgKyAoKCIgKCIgKyBsYWJlbCArICIpIikgaWYgbGFiZWwgZWxzZSAiIikKICAgICAgICAgICAgICAgICAgICAgICAgICArICI6ICIgKyAiOyAiLmpvaW4oZGV0YWlscykpWzo0OTBdKSkKICAgICMgY29udmVyc2F0aW9ucyAyLi5OOiBvbmUgZm9jdXNlZCBjb252ZXJzYXRpb24gcGVyIGNhcGFiaWxpdHkKICAgIGZvciBhIGluIGFnZW50czoKICAgICAgICBnID0gZ3JvdW5kZWQoYSkKICAgICAgICBpZiBub3QgZzoKICAgICAgICAgICAgY29udGludWUKICAgICAgICBjb252byArPSAxCiAgICAgICAga2V5X3ZhbCwgbGFiZWwsIGRldGFpbHMgPSBnCiAgICAgICAgdHJpZ2dlcnMgPSBhLmdldCgidHJpZ2dlcnMiKSBvciBbXQogICAgICAgIGxpc3RfcSA9IG5leHQoKHQgZm9yIHQgaW4gdHJpZ2dlcnMgaWYgImxpc3QiIGluIHQubG93ZXIoKQogICAgICAgICAgICAgICAgICAgICAgIG9yICI/IiBpbiB0KSwgIldoYXQgcmVjb3JkcyBkbyB5b3UgaG9sZCBmb3IgIgogICAgICAgICAgICAgICAgICAgICAgKyBhWyJjbGFzc19uYW1lIl0gKyAiPyIpCiAgICAgICAgbGluZXMuYXBwZW5kKHJvdyhjb252bywgbGlzdF9xWzo0OTBdLAogICAgICAgICAgICAgICAgICAgICAgICAgIkxpc3RzIHRoaXMgY2FwYWJpbGl0eSdzIHJlY29yZHMgZnJvbSB0aGUgTUNQICIKICAgICAgICAgICAgICAgICAgICAgICAgICJkYXRhIHNlcnZlciwgaW5jbHVkaW5nICIgKyBrZXlfdmFsCiAgICAgICAgICAgICAgICAgICAgICAgICArICgoIiAoIiArIGxhYmVsICsgIikiKSBpZiBsYWJlbCBlbHNlICIiKQogICAgICAgICAgICAgICAgICAgICAgICAgKyAiLCB3aXRob3V0IGFza2luZyBmb3IgaW50ZXJuYWwgaWRlbnRpZmllcnMuIikpCiAgICAgICAgbGluZXMuYXBwZW5kKHJvdyhjb252bywKICAgICAgICAgICAgICAgICAgICAgICAgICh0cmlnZ2Vyc1swXSBpZiB0cmlnZ2VycyBlbHNlCiAgICAgICAgICAgICAgICAgICAgICAgICAgIlNob3cgJXMgZm9yICVzLiIgJSAoYVsiY2xhc3NfbmFtZSJdLCBrZXlfdmFsKSlbOjQ5MF0sCiAgICAgICAgICAgICAgICAgICAgICAgICAoIkZ1bGwgcmVjb3JkIGZvciAiICsga2V5X3ZhbCArICI6ICIKICAgICAgICAgICAgICAgICAgICAgICAgICArICI7ICIuam9pbihkZXRhaWxzKQogICAgICAgICAgICAgICAgICAgICAgICAgICsgIi4gUGxhaW4gdGV4dCBvbmx5LCBubyBmYWJyaWNhdGVkIGxpbmtzLiIpWzo0OTBdKSkKICAgICAgICBsaW5lcy5hcHBlbmQocm93KGNvbnZvLCAiV2hhdCBzaG91bGQgSSBkbyBuZXh0PyIsCiAgICAgICAgICAgICAgICAgICAgICAgICAiU3VnZ2VzdHMgdGhlIG5hdHVyYWwgbmV4dCBzdGVwIGluIHRoZSAiCiAgICAgICAgICAgICAgICAgICAgICAgICArIHN1aXRlX2Rpc3BsYXkgKyAiIHByb2Nlc3Mgd2l0aG91dCBpbnZlbnRpbmcgIgogICAgICAgICAgICAgICAgICAgICAgICAgImRhdGEgb3IgbGlua3MuIikpCiAgICByZXR1cm4gIlx1ZmVmZiIgKyAiXG4iLmpvaW4obGluZXMpICsgIlxuIgoKCkZSQU1FV09SS19QQVRIID0gUGF0aChfX2ZpbGVfXykud2l0aF9uYW1lKCJtY3BfZnJhbWV3b3JrLmNzIikKCgpkZWYgZ2VuZXJhdGVfc3VpdGUoYWdlbnRfZGlyLCBzdWl0ZSwgc3VpdGVfZGlzcGxheSwgb3V0X2RpciwKICAgICAgICAgICAgICAgICAgIHByZWZpeD0iZnNpIiwgcHVibGlzaGVyPU5vbmUsIGNoaWxkX3NwbGl0PU5vbmUsCiAgICAgICAgICAgICAgICAgICBza2lsbHM9InRoaW4iKToKICAgICIiIk9uZSBjYWxsOiBoYXJ2ZXN0IGFnZW50LnB5cyAtPiBib3RoIHNvbHV0aW9uIHppcHMgKyBtYW5pZmVzdC4iIiIKICAgIG91dCA9IFBhdGgob3V0X2RpcikKICAgIG91dC5ta2RpcihwYXJlbnRzPVRydWUsIGV4aXN0X29rPVRydWUpCiAgICBwdWJsaXNoZXIgPSBwdWJsaXNoZXIgb3IgeyJ1bmlxdWUiOiAiRGVmYXVsdFB1Ymxpc2hlciIsCiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICJkaXNwbGF5IjogIkRlZmF1bHQgUHVibGlzaGVyIiwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgInByZWZpeCI6IHByZWZpeCwgIm9wdGlvbnZhbHVlIjogMTAwMDB9CiAgICBmcmFtZXdvcmsgPSBGUkFNRVdPUktfUEFUSC5yZWFkX3RleHQoZW5jb2Rpbmc9InV0Zi04IikKICAgIGFnZW50cyA9IGhhcnZlc3RfYWdlbnRzKGFnZW50X2RpcikKICAgIGlmIG5vdCBhZ2VudHM6CiAgICAgICAgcmFpc2UgVmFsdWVFcnJvcigibm8gKl9hZ2VudC5weSBmaWxlcyBmb3VuZCBpbiAlcyIgJSBhZ2VudF9kaXIpCiAgICBjb25uX3ppcCA9IG91dCAvICgiJXNNY3BDb25uZWN0b3JzXzFfMF8wXzEuemlwIiAlIHN1aXRlKQogICAgYWdfemlwID0gb3V0IC8gKCIlc01jcEFnZW50c18xXzBfMF8xLnppcCIgJSBzdWl0ZSkKICAgIGNvbm4gPSBidWlsZF9jb25uZWN0b3JzX3ppcChzdWl0ZSwgc3VpdGVfZGlzcGxheSwgcHJlZml4LCBhZ2VudHMsCiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgZnJhbWV3b3JrLCBjb25uX3ppcCwgcHVibGlzaGVyKQogICAgYWcgPSBidWlsZF9hZ2VudHNfemlwKHN1aXRlLCBzdWl0ZV9kaXNwbGF5LCBwcmVmaXgsIGFnZW50cywgYWdfemlwLAogICAgICAgICAgICAgICAgICAgICAgICAgIHB1Ymxpc2hlciwgY29ubiwgY2hpbGRfc3BsaXQ9Y2hpbGRfc3BsaXQsCiAgICAgICAgICAgICAgICAgICAgICAgICAgc2tpbGxzPXNraWxscykKICAgIG1hbmlmZXN0ID0gewogICAgICAgICJzdWl0ZSI6IHN1aXRlLCAiZGlzcGxheSI6IHN1aXRlX2Rpc3BsYXksCiAgICAgICAgInNvbHV0aW9ucyI6IFt7Im5hbWUiOiBzdWl0ZSArICJNY3BDb25uZWN0b3JzIiwgInppcCI6IGNvbm5femlwLm5hbWUsCiAgICAgICAgICAgICAgICAgICAgICAgImtpbmQiOiAiY29ubmVjdG9ycyJ9LAogICAgICAgICAgICAgICAgICAgICAgeyJuYW1lIjogc3VpdGUgKyAiTWNwQWdlbnRzIiwgInppcCI6IGFnX3ppcC5uYW1lLAogICAgICAgICAgICAgICAgICAgICAgICJraW5kIjogImFnZW50cyJ9XSwKICAgICAgICAiY29ubmVjdG9yIjogY29ubiwgImFnZW50cyI6IGFnLCAic2tpbGxzX21vZGUiOiBza2lsbHMsCiAgICAgICAgIm1hbnVhbF9zdGVwIjogKCJDb3BpbG90IFN0dWRpbyAtPiAlcyAtPiBUb29scyAtPiBBZGQgYSB0b29sIC0+ICIKICAgICAgICAgICAgICAgICAgICAgICAgIk1vZGVsIENvbnRleHQgUHJvdG9jb2wgLT4gJyVzJyAtPiBjcmVhdGUgdGhlICIKICAgICAgICAgICAgICAgICAgICAgICAgIihuby1hdXRoKSBjb25uZWN0aW9uIC0+IFNhdmUgLT4gUHVibGlzaC4gTm8gQVBJICIKICAgICAgICAgICAgICAgICAgICAgICAgImV4aXN0cyBmb3IgdGhpcyBhdHRhY2guIiAlIChhZ1sicGFyZW50X2Rpc3BsYXkiXSwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICBjb25uWyJkaXNwbGF5Il0pKSwKICAgIH0KICAgIG1hbnVhbF9odG1sID0gYnVpbGRfbWFudWFsX3N0ZXBzX2h0bWwoc3VpdGVfZGlzcGxheSwgbWFuaWZlc3QsIGFnZW50cykKICAgIChvdXQgLyAiTUFOVUFMX1NURVBTLmh0bWwiKS53cml0ZV90ZXh0KG1hbnVhbF9odG1sKQogICAgbWFuaWZlc3RbIm1hbnVhbF9zdGVwc19odG1sX2ZpbGUiXSA9ICJNQU5VQUxfU1RFUFMuaHRtbCIKICAgIGV2YWxfY3N2ID0gYnVpbGRfZXZhbHVhdGlvbl9jc3Yoc3VpdGVfZGlzcGxheSwgYWdlbnRzKQogICAgKG91dCAvICJFVkFMVUFUSU9OLmNzdiIpLndyaXRlX3RleHQoZXZhbF9jc3YpCiAgICBtYW5pZmVzdFsiZXZhbHVhdGlvbl9jc3ZfZmlsZSJdID0gIkVWQUxVQVRJT04uY3N2IgogICAgKG91dCAvICJtYW5pZmVzdC5qc29uIikud3JpdGVfdGV4dChqc29uLmR1bXBzKG1hbmlmZXN0LCBpbmRlbnQ9MSkpCiAgICByZXR1cm4gbWFuaWZlc3QK"
_MCP_FRAMEWORK_B64 = "Ly8g4pWRICBTRUNUSU9OIDI6IE1DUCBGUkFNRVdPUksgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIOKVkQovLyDilZEgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAg4pWRCi8vIOKVkSAgQnVpbHQtaW4gTWNwUmVxdWVzdEhhbmRsZXIgdGhhdCBicmluZ3MgTUNQIEMjIFNESyBwYXR0ZXJucyB0byBQb3dlciAgICAgICDilZEKLy8g4pWRICBQbGF0Zm9ybS4gSWYgTWljcm9zb2Z0IGVuYWJsZXMgdGhlIG9mZmljaWFsIFNESyBuYW1lc3BhY2VzLCB0aGlzIHNlY3Rpb24gICDilZEKLy8g4pWRICBiZWNvbWVzIGEgdXNpbmcgc3RhdGVtZW50IGluc3RlYWQgb2YgaW5saW5lIGNvZGUuICAgICAgICAgICAgICAgICAgICAgICAgICDilZEKLy8g4pWRICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIOKVkQovLyDilZEgIFNwZWMgY292ZXJhZ2U6IE1DUCAyMDI1LTExLTI1ICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAg4pWRCi8vIOKVkSAgSGFuZGxlczogaW5pdGlhbGl6ZSwgcGluZywgdG9vbHMvKiwgcmVzb3VyY2VzLyosIHByb21wdHMvKiwgICAgICAgICAgICAgICDilZEKLy8g4pWRICAgICAgICAgICBjb21wbGV0aW9uL2NvbXBsZXRlLCBsb2dnaW5nL3NldExldmVsLCBhbGwgbm90aWZpY2F0aW9ucyAgICAgICAgICDilZEKLy8g4pWRICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIOKVkQovLyDilZEgIFN0YXRlbGVzcyBsaW1pdGF0aW9ucyAoUG93ZXIgUGxhdGZvcm0gY2Fubm90IHNlbmQgYXN5bmMgbm90aWZpY2F0aW9ucyk6ICAg4pWRCi8vIOKVkSAgIC0gVGFza3MgKGV4cGVyaW1lbnRhbCwgcmVxdWlyZXMgcGVyc2lzdGVudCBzdGF0ZSBiZXR3ZWVuIHJlcXVlc3RzKSAgICAgICDilZEKLy8g4pWRICAgLSBTZXJ2ZXLihpJjbGllbnQgcmVxdWVzdHMgKHNhbXBsaW5nLCBlbGljaXRhdGlvbiwgcm9vdHMvbGlzdCkgICAgICAgICAgICAg4pWRCi8vIOKVkSAgIC0gU2VydmVy4oaSY2xpZW50IG5vdGlmaWNhdGlvbnMgKHByb2dyZXNzLCBsb2dnaW5nL21lc3NhZ2UsIGxpc3RfY2hhbmdlZCkgIOKVkQovLyDilZEgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAg4pWRCi8vIOKVkSAgRG8gbm90IG1vZGlmeSB1bmxlc3MgZXh0ZW5kaW5nIHRoZSBmcmFtZXdvcmsgaXRzZWxmLiAgICAgICAgICAgICAgICAgICAgICDilZEKLy8g4pWa4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWQ4pWdCgovLyDilIDilIAgQ29uZmlndXJhdGlvbiBUeXBlcyDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIAKCi8vLyA8c3VtbWFyeT5TZXJ2ZXIgaWRlbnRpdHkgcmVwb3J0ZWQgaW4gaW5pdGlhbGl6ZSByZXNwb25zZS48L3N1bW1hcnk+CnB1YmxpYyBjbGFzcyBNY3BTZXJ2ZXJJbmZvCnsKICAgIHB1YmxpYyBzdHJpbmcgTmFtZSB7IGdldDsgc2V0OyB9ID0gIm1jcC1zZXJ2ZXIiOwogICAgcHVibGljIHN0cmluZyBWZXJzaW9uIHsgZ2V0OyBzZXQ7IH0gPSAiMS4wLjAiOwogICAgcHVibGljIHN0cmluZyBUaXRsZSB7IGdldDsgc2V0OyB9CiAgICBwdWJsaWMgc3RyaW5nIERlc2NyaXB0aW9uIHsgZ2V0OyBzZXQ7IH0KfQoKLy8vIDxzdW1tYXJ5PkNhcGFiaWxpdGllcyBkZWNsYXJlZCBkdXJpbmcgaW5pdGlhbGl6YXRpb24uPC9zdW1tYXJ5PgpwdWJsaWMgY2xhc3MgTWNwQ2FwYWJpbGl0aWVzCnsKICAgIHB1YmxpYyBib29sIFRvb2xzIHsgZ2V0OyBzZXQ7IH0gPSB0cnVlOwogICAgcHVibGljIGJvb2wgUmVzb3VyY2VzIHsgZ2V0OyBzZXQ7IH0KICAgIHB1YmxpYyBib29sIFByb21wdHMgeyBnZXQ7IHNldDsgfQogICAgcHVibGljIGJvb2wgTG9nZ2luZyB7IGdldDsgc2V0OyB9CiAgICBwdWJsaWMgYm9vbCBDb21wbGV0aW9ucyB7IGdldDsgc2V0OyB9Cn0KCi8vLyA8c3VtbWFyeT5Ub3AtbGV2ZWwgY29uZmlndXJhdGlvbiBmb3IgdGhlIE1DUCBoYW5kbGVyLjwvc3VtbWFyeT4KcHVibGljIGNsYXNzIE1jcFNlcnZlck9wdGlvbnMKewogICAgcHVibGljIE1jcFNlcnZlckluZm8gU2VydmVySW5mbyB7IGdldDsgc2V0OyB9ID0gbmV3IE1jcFNlcnZlckluZm8oKTsKICAgIHB1YmxpYyBzdHJpbmcgUHJvdG9jb2xWZXJzaW9uIHsgZ2V0OyBzZXQ7IH0gPSAiMjAyNS0xMS0yNSI7CiAgICBwdWJsaWMgTWNwQ2FwYWJpbGl0aWVzIENhcGFiaWxpdGllcyB7IGdldDsgc2V0OyB9ID0gbmV3IE1jcENhcGFiaWxpdGllcygpOwogICAgcHVibGljIHN0cmluZyBJbnN0cnVjdGlvbnMgeyBnZXQ7IHNldDsgfQp9CgovLyDilIDilIAgRXJyb3IgSGFuZGxpbmcg4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSACgovLy8gPHN1bW1hcnk+U3RhbmRhcmQgSlNPTi1SUEMgMi4wIGVycm9yIGNvZGVzIHVzZWQgYnkgTUNQLjwvc3VtbWFyeT4KcHVibGljIGVudW0gTWNwRXJyb3JDb2RlCnsKICAgIFJlcXVlc3RUaW1lb3V0ID0gLTMyMDAwLAogICAgUGFyc2VFcnJvciA9IC0zMjcwMCwKICAgIEludmFsaWRSZXF1ZXN0ID0gLTMyNjAwLAogICAgTWV0aG9kTm90Rm91bmQgPSAtMzI2MDEsCiAgICBJbnZhbGlkUGFyYW1zID0gLTMyNjAyLAogICAgSW50ZXJuYWxFcnJvciA9IC0zMjYwMwp9CgovLy8gPHN1bW1hcnk+Ci8vLyBUaHJvdyBmcm9tIHRvb2wgbWV0aG9kcyB0byBzdXJmYWNlIGEgc3RydWN0dXJlZCBNQ1AgZXJyb3IuCi8vLyBNaXJyb3JzIE1vZGVsQ29udGV4dFByb3RvY29sLk1jcEV4Y2VwdGlvbiBmcm9tIHRoZSBvZmZpY2lhbCBTREsuCi8vLyA8L3N1bW1hcnk+CnB1YmxpYyBjbGFzcyBNY3BFeGNlcHRpb24gOiBFeGNlcHRpb24KewogICAgcHVibGljIE1jcEVycm9yQ29kZSBDb2RlIHsgZ2V0OyB9CiAgICBwdWJsaWMgTWNwRXhjZXB0aW9uKE1jcEVycm9yQ29kZSBjb2RlLCBzdHJpbmcgbWVzc2FnZSkgOiBiYXNlKG1lc3NhZ2UpID0+IENvZGUgPSBjb2RlOwp9CgovLyDilIDilIAgU2NoZW1hIEJ1aWxkZXIgKEZsdWVudCBBUEkpIOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgAoKLy8vIDxzdW1tYXJ5PkZsdWVudCBidWlsZGVyIGZvciBKU09OIFNjaGVtYSBvYmplY3RzIHVzZWQgaW4gdG9vbCBpbnB1dFNjaGVtYS48L3N1bW1hcnk+CnB1YmxpYyBjbGFzcyBNY3BTY2hlbWFCdWlsZGVyCnsKICAgIHByaXZhdGUgcmVhZG9ubHkgSk9iamVjdCBfcHJvcGVydGllcyA9IG5ldyBKT2JqZWN0KCk7CiAgICBwcml2YXRlIHJlYWRvbmx5IEpBcnJheSBfcmVxdWlyZWQgPSBuZXcgSkFycmF5KCk7CgogICAgcHVibGljIE1jcFNjaGVtYUJ1aWxkZXIgU3RyaW5nKHN0cmluZyBuYW1lLCBzdHJpbmcgZGVzY3JpcHRpb24sIGJvb2wgcmVxdWlyZWQgPSBmYWxzZSwgc3RyaW5nIGZvcm1hdCA9IG51bGwsIHN0cmluZ1tdIGVudW1WYWx1ZXMgPSBudWxsKQogICAgewogICAgICAgIHZhciBwcm9wID0gbmV3IEpPYmplY3QgeyBbInR5cGUiXSA9ICJzdHJpbmciLCBbImRlc2NyaXB0aW9uIl0gPSBkZXNjcmlwdGlvbiB9OwogICAgICAgIGlmIChmb3JtYXQgIT0gbnVsbCkgcHJvcFsiZm9ybWF0Il0gPSBmb3JtYXQ7CiAgICAgICAgaWYgKGVudW1WYWx1ZXMgIT0gbnVsbCkgcHJvcFsiZW51bSJdID0gbmV3IEpBcnJheShlbnVtVmFsdWVzKTsKICAgICAgICBfcHJvcGVydGllc1tuYW1lXSA9IHByb3A7CiAgICAgICAgaWYgKHJlcXVpcmVkKSBfcmVxdWlyZWQuQWRkKG5hbWUpOwogICAgICAgIHJldHVybiB0aGlzOwogICAgfQoKICAgIHB1YmxpYyBNY3BTY2hlbWFCdWlsZGVyIEludGVnZXIoc3RyaW5nIG5hbWUsIHN0cmluZyBkZXNjcmlwdGlvbiwgYm9vbCByZXF1aXJlZCA9IGZhbHNlLCBpbnQ/IGRlZmF1bHRWYWx1ZSA9IG51bGwpCiAgICB7CiAgICAgICAgdmFyIHByb3AgPSBuZXcgSk9iamVjdCB7IFsidHlwZSJdID0gImludGVnZXIiLCBbImRlc2NyaXB0aW9uIl0gPSBkZXNjcmlwdGlvbiB9OwogICAgICAgIGlmIChkZWZhdWx0VmFsdWUuSGFzVmFsdWUpIHByb3BbImRlZmF1bHQiXSA9IGRlZmF1bHRWYWx1ZS5WYWx1ZTsKICAgICAgICBfcHJvcGVydGllc1tuYW1lXSA9IHByb3A7CiAgICAgICAgaWYgKHJlcXVpcmVkKSBfcmVxdWlyZWQuQWRkKG5hbWUpOwogICAgICAgIHJldHVybiB0aGlzOwogICAgfQoKICAgIHB1YmxpYyBNY3BTY2hlbWFCdWlsZGVyIE51bWJlcihzdHJpbmcgbmFtZSwgc3RyaW5nIGRlc2NyaXB0aW9uLCBib29sIHJlcXVpcmVkID0gZmFsc2UpCiAgICB7CiAgICAgICAgX3Byb3BlcnRpZXNbbmFtZV0gPSBuZXcgSk9iamVjdCB7IFsidHlwZSJdID0gIm51bWJlciIsIFsiZGVzY3JpcHRpb24iXSA9IGRlc2NyaXB0aW9uIH07CiAgICAgICAgaWYgKHJlcXVpcmVkKSBfcmVxdWlyZWQuQWRkKG5hbWUpOwogICAgICAgIHJldHVybiB0aGlzOwogICAgfQoKICAgIHB1YmxpYyBNY3BTY2hlbWFCdWlsZGVyIEJvb2xlYW4oc3RyaW5nIG5hbWUsIHN0cmluZyBkZXNjcmlwdGlvbiwgYm9vbCByZXF1aXJlZCA9IGZhbHNlKQogICAgewogICAgICAgIF9wcm9wZXJ0aWVzW25hbWVdID0gbmV3IEpPYmplY3QgeyBbInR5cGUiXSA9ICJib29sZWFuIiwgWyJkZXNjcmlwdGlvbiJdID0gZGVzY3JpcHRpb24gfTsKICAgICAgICBpZiAocmVxdWlyZWQpIF9yZXF1aXJlZC5BZGQobmFtZSk7CiAgICAgICAgcmV0dXJuIHRoaXM7CiAgICB9CgogICAgcHVibGljIE1jcFNjaGVtYUJ1aWxkZXIgQXJyYXkoc3RyaW5nIG5hbWUsIHN0cmluZyBkZXNjcmlwdGlvbiwgSk9iamVjdCBpdGVtU2NoZW1hLCBib29sIHJlcXVpcmVkID0gZmFsc2UpCiAgICB7CiAgICAgICAgX3Byb3BlcnRpZXNbbmFtZV0gPSBuZXcgSk9iamVjdAogICAgICAgIHsKICAgICAgICAgICAgWyJ0eXBlIl0gPSAiYXJyYXkiLAogICAgICAgICAgICBbImRlc2NyaXB0aW9uIl0gPSBkZXNjcmlwdGlvbiwKICAgICAgICAgICAgWyJpdGVtcyJdID0gaXRlbVNjaGVtYQogICAgICAgIH07CiAgICAgICAgaWYgKHJlcXVpcmVkKSBfcmVxdWlyZWQuQWRkKG5hbWUpOwogICAgICAgIHJldHVybiB0aGlzOwogICAgfQoKICAgIHB1YmxpYyBNY3BTY2hlbWFCdWlsZGVyIE9iamVjdChzdHJpbmcgbmFtZSwgc3RyaW5nIGRlc2NyaXB0aW9uLCBBY3Rpb248TWNwU2NoZW1hQnVpbGRlcj4gbmVzdGVkQ29uZmlnLCBib29sIHJlcXVpcmVkID0gZmFsc2UpCiAgICB7CiAgICAgICAgdmFyIG5lc3RlZCA9IG5ldyBNY3BTY2hlbWFCdWlsZGVyKCk7CiAgICAgICAgbmVzdGVkQ29uZmlnPy5JbnZva2UobmVzdGVkKTsKICAgICAgICB2YXIgb2JqID0gbmVzdGVkLkJ1aWxkKCk7CiAgICAgICAgb2JqWyJkZXNjcmlwdGlvbiJdID0gZGVzY3JpcHRpb247CiAgICAgICAgX3Byb3BlcnRpZXNbbmFtZV0gPSBvYmo7CiAgICAgICAgaWYgKHJlcXVpcmVkKSBfcmVxdWlyZWQuQWRkKG5hbWUpOwogICAgICAgIHJldHVybiB0aGlzOwogICAgfQoKICAgIHB1YmxpYyBKT2JqZWN0IEJ1aWxkKCkKICAgIHsKICAgICAgICB2YXIgc2NoZW1hID0gbmV3IEpPYmplY3QKICAgICAgICB7CiAgICAgICAgICAgIFsidHlwZSJdID0gIm9iamVjdCIsCiAgICAgICAgICAgIFsicHJvcGVydGllcyJdID0gX3Byb3BlcnRpZXMKICAgICAgICB9OwogICAgICAgIGlmIChfcmVxdWlyZWQuQ291bnQgPiAwKSBzY2hlbWFbInJlcXVpcmVkIl0gPSBfcmVxdWlyZWQ7CiAgICAgICAgcmV0dXJuIHNjaGVtYTsKICAgIH0KfQoKLy8g4pSA4pSAIEludGVybmFsIFRvb2wgUmVnaXN0cmF0aW9uIOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgAoKaW50ZXJuYWwgY2xhc3MgTWNwVG9vbERlZmluaXRpb24KewogICAgcHVibGljIHN0cmluZyBOYW1lIHsgZ2V0OyBzZXQ7IH0KICAgIHB1YmxpYyBzdHJpbmcgVGl0bGUgeyBnZXQ7IHNldDsgfQogICAgcHVibGljIHN0cmluZyBEZXNjcmlwdGlvbiB7IGdldDsgc2V0OyB9CiAgICBwdWJsaWMgSk9iamVjdCBJbnB1dFNjaGVtYSB7IGdldDsgc2V0OyB9CiAgICBwdWJsaWMgSk9iamVjdCBPdXRwdXRTY2hlbWEgeyBnZXQ7IHNldDsgfQogICAgcHVibGljIEpPYmplY3QgQW5ub3RhdGlvbnMgeyBnZXQ7IHNldDsgfQogICAgcHVibGljIEZ1bmM8Sk9iamVjdCwgQ2FuY2VsbGF0aW9uVG9rZW4sIFRhc2s8b2JqZWN0Pj4gSGFuZGxlciB7IGdldDsgc2V0OyB9Cn0KCi8vIOKUgOKUgCBJbnRlcm5hbCBSZXNvdXJjZSBSZWdpc3RyYXRpb24g4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSACgppbnRlcm5hbCBjbGFzcyBNY3BSZXNvdXJjZURlZmluaXRpb24KewogICAgcHVibGljIHN0cmluZyBVcmkgeyBnZXQ7IHNldDsgfQogICAgcHVibGljIHN0cmluZyBOYW1lIHsgZ2V0OyBzZXQ7IH0KICAgIHB1YmxpYyBzdHJpbmcgRGVzY3JpcHRpb24geyBnZXQ7IHNldDsgfQogICAgcHVibGljIHN0cmluZyBNaW1lVHlwZSB7IGdldDsgc2V0OyB9CiAgICBwdWJsaWMgSk9iamVjdCBBbm5vdGF0aW9ucyB7IGdldDsgc2V0OyB9CiAgICBwdWJsaWMgRnVuYzxDYW5jZWxsYXRpb25Ub2tlbiwgVGFzazxKQXJyYXk+PiBIYW5kbGVyIHsgZ2V0OyBzZXQ7IH0KfQoKaW50ZXJuYWwgY2xhc3MgTWNwUmVzb3VyY2VUZW1wbGF0ZURlZmluaXRpb24KewogICAgcHVibGljIHN0cmluZyBVcmlUZW1wbGF0ZSB7IGdldDsgc2V0OyB9CiAgICBwdWJsaWMgc3RyaW5nIE5hbWUgeyBnZXQ7IHNldDsgfQogICAgcHVibGljIHN0cmluZyBEZXNjcmlwdGlvbiB7IGdldDsgc2V0OyB9CiAgICBwdWJsaWMgc3RyaW5nIE1pbWVUeXBlIHsgZ2V0OyBzZXQ7IH0KICAgIHB1YmxpYyBKT2JqZWN0IEFubm90YXRpb25zIHsgZ2V0OyBzZXQ7IH0KICAgIHB1YmxpYyBGdW5jPHN0cmluZywgQ2FuY2VsbGF0aW9uVG9rZW4sIFRhc2s8SkFycmF5Pj4gSGFuZGxlciB7IGdldDsgc2V0OyB9Cn0KCi8vIOKUgOKUgCBJbnRlcm5hbCBQcm9tcHQgUmVnaXN0cmF0aW9uIOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgAoKLy8vIDxzdW1tYXJ5PkRlc2NyaWJlcyBhIHNpbmdsZSBwcm9tcHQgYXJndW1lbnQuPC9zdW1tYXJ5PgpwdWJsaWMgY2xhc3MgTWNwUHJvbXB0QXJndW1lbnQKewogICAgcHVibGljIHN0cmluZyBOYW1lIHsgZ2V0OyBzZXQ7IH0KICAgIHB1YmxpYyBzdHJpbmcgRGVzY3JpcHRpb24geyBnZXQ7IHNldDsgfQogICAgcHVibGljIGJvb2wgUmVxdWlyZWQgeyBnZXQ7IHNldDsgfQp9CgppbnRlcm5hbCBjbGFzcyBNY3BQcm9tcHREZWZpbml0aW9uCnsKICAgIHB1YmxpYyBzdHJpbmcgTmFtZSB7IGdldDsgc2V0OyB9CiAgICBwdWJsaWMgc3RyaW5nIERlc2NyaXB0aW9uIHsgZ2V0OyBzZXQ7IH0KICAgIHB1YmxpYyBMaXN0PE1jcFByb21wdEFyZ3VtZW50PiBBcmd1bWVudHMgeyBnZXQ7IHNldDsgfSA9IG5ldyBMaXN0PE1jcFByb21wdEFyZ3VtZW50PigpOwogICAgcHVibGljIEZ1bmM8Sk9iamVjdCwgQ2FuY2VsbGF0aW9uVG9rZW4sIFRhc2s8SkFycmF5Pj4gSGFuZGxlciB7IGdldDsgc2V0OyB9Cn0KCi8vIOKUgOKUgCBNY3BSZXF1ZXN0SGFuZGxlciDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIAKLy8KLy8gICAgVGhlIGNvcmUgYnJpZGdlIGNsYXNzLiBTdGF0ZWxlc3MsIG5vIERJLCBubyBBU1AuTkVUIENvcmUuCi8vICAgIFRha2VzIGEgSlNPTi1SUEMgc3RyaW5nIGluIOKGkiByZXR1cm5zIGEgSlNPTi1SUEMgc3RyaW5nIG91dC4KLy8gICAgVGhpcyBpcyB0aGUgY2xhc3MgdGhhdCBkb2VzIG5vdCBleGlzdCBpbiB0aGUgb2ZmaWNpYWwgU0RLIHRvZGF5LgovLwoKLy8vIDxzdW1tYXJ5PgovLy8gU3RhdGVsZXNzIE1DUCByZXF1ZXN0IGhhbmRsZXIgdGhhdCBicmlkZ2VzIHRoZSBvZmZpY2lhbCBTREsncyBwYXR0ZXJucwovLy8gdG8gUG93ZXIgUGxhdGZvcm0ncyBTY3JpcHRCYXNlLkV4ZWN1dGVBc3luYygpIG1vZGVsLgovLy8gCi8vLyBIYW5kbGVzIGFsbCBKU09OLVJQQyAyLjAgcm91dGluZywgcHJvdG9jb2wgbmVnb3RpYXRpb24sIHRvb2wgZGlzY292ZXJ5LAovLy8gcGFyYW1ldGVyIGJpbmRpbmcsIGFuZCByZXNwb25zZSBmb3JtYXR0aW5nIGludGVybmFsbHkuCi8vLyA8L3N1bW1hcnk+CnB1YmxpYyBjbGFzcyBNY3BSZXF1ZXN0SGFuZGxlcgp7CiAgICBwcml2YXRlIHJlYWRvbmx5IE1jcFNlcnZlck9wdGlvbnMgX29wdGlvbnM7CiAgICBwcml2YXRlIHJlYWRvbmx5IERpY3Rpb25hcnk8c3RyaW5nLCBNY3BUb29sRGVmaW5pdGlvbj4gX3Rvb2xzOwogICAgcHJpdmF0ZSByZWFkb25seSBEaWN0aW9uYXJ5PHN0cmluZywgTWNwUmVzb3VyY2VEZWZpbml0aW9uPiBfcmVzb3VyY2VzOwogICAgcHJpdmF0ZSByZWFkb25seSBMaXN0PE1jcFJlc291cmNlVGVtcGxhdGVEZWZpbml0aW9uPiBfcmVzb3VyY2VUZW1wbGF0ZXM7CiAgICBwcml2YXRlIHJlYWRvbmx5IERpY3Rpb25hcnk8c3RyaW5nLCBNY3BQcm9tcHREZWZpbml0aW9uPiBfcHJvbXB0czsKCiAgICAvLy8gPHN1bW1hcnk+CiAgICAvLy8gT3B0aW9uYWwgbG9nZ2luZyBjYWxsYmFjay4gV2lyZSB0aGlzIHVwIHRvIEFwcGxpY2F0aW9uIEluc2lnaHRzLAogICAgLy8vIENvbnRleHQuTG9nZ2VyLCBvciBhbnkgb3RoZXIgdGVsZW1ldHJ5IHNpbmsuCiAgICAvLy8gPC9zdW1tYXJ5PgogICAgcHVibGljIEFjdGlvbjxzdHJpbmcsIG9iamVjdD4gT25Mb2cgeyBnZXQ7IHNldDsgfQoKICAgIHB1YmxpYyBNY3BSZXF1ZXN0SGFuZGxlcihNY3BTZXJ2ZXJPcHRpb25zIG9wdGlvbnMpCiAgICB7CiAgICAgICAgX29wdGlvbnMgPSBvcHRpb25zID8/IHRocm93IG5ldyBBcmd1bWVudE51bGxFeGNlcHRpb24obmFtZW9mKG9wdGlvbnMpKTsKICAgICAgICBfdG9vbHMgPSBuZXcgRGljdGlvbmFyeTxzdHJpbmcsIE1jcFRvb2xEZWZpbml0aW9uPihTdHJpbmdDb21wYXJlci5PcmRpbmFsSWdub3JlQ2FzZSk7CiAgICAgICAgX3Jlc291cmNlcyA9IG5ldyBEaWN0aW9uYXJ5PHN0cmluZywgTWNwUmVzb3VyY2VEZWZpbml0aW9uPihTdHJpbmdDb21wYXJlci5PcmRpbmFsSWdub3JlQ2FzZSk7CiAgICAgICAgX3Jlc291cmNlVGVtcGxhdGVzID0gbmV3IExpc3Q8TWNwUmVzb3VyY2VUZW1wbGF0ZURlZmluaXRpb24+KCk7CiAgICAgICAgX3Byb21wdHMgPSBuZXcgRGljdGlvbmFyeTxzdHJpbmcsIE1jcFByb21wdERlZmluaXRpb24+KFN0cmluZ0NvbXBhcmVyLk9yZGluYWxJZ25vcmVDYXNlKTsKICAgIH0KCiAgICAvLyDilIDilIAgVG9vbCBSZWdpc3RyYXRpb24g4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSACgogICAgLy8vIDxzdW1tYXJ5PgogICAgLy8vIFJlZ2lzdGVyIGEgdG9vbCB1c2luZyB0aGUgZmx1ZW50IEFQSS4KICAgIC8vLyBEZWZpbmUgdGhlIHNjaGVtYSB3aXRoIE1jcFNjaGVtYUJ1aWxkZXIsIHByb3ZpZGUgYSBoYW5kbGVyLCBhbmQgb3B0aW9uYWxseSBzZXQgYW5ub3RhdGlvbnMuCiAgICAvLy8gPC9zdW1tYXJ5PgogICAgcHVibGljIE1jcFJlcXVlc3RIYW5kbGVyIEFkZFRvb2woCiAgICAgICAgc3RyaW5nIG5hbWUsCiAgICAgICAgc3RyaW5nIGRlc2NyaXB0aW9uLAogICAgICAgIEFjdGlvbjxNY3BTY2hlbWFCdWlsZGVyPiBzY2hlbWFDb25maWcsCiAgICAgICAgRnVuYzxKT2JqZWN0LCBDYW5jZWxsYXRpb25Ub2tlbiwgVGFzazxKT2JqZWN0Pj4gaGFuZGxlciwKICAgICAgICBBY3Rpb248Sk9iamVjdD4gYW5ub3RhdGlvbnNDb25maWcgPSBudWxsLAogICAgICAgIHN0cmluZyB0aXRsZSA9IG51bGwsCiAgICAgICAgQWN0aW9uPE1jcFNjaGVtYUJ1aWxkZXI+IG91dHB1dFNjaGVtYUNvbmZpZyA9IG51bGwpCiAgICB7CiAgICAgICAgdmFyIGJ1aWxkZXIgPSBuZXcgTWNwU2NoZW1hQnVpbGRlcigpOwogICAgICAgIHNjaGVtYUNvbmZpZz8uSW52b2tlKGJ1aWxkZXIpOwoKICAgICAgICBKT2JqZWN0IGFubm90YXRpb25zID0gbnVsbDsKICAgICAgICBpZiAoYW5ub3RhdGlvbnNDb25maWcgIT0gbnVsbCkKICAgICAgICB7CiAgICAgICAgICAgIGFubm90YXRpb25zID0gbmV3IEpPYmplY3QoKTsKICAgICAgICAgICAgYW5ub3RhdGlvbnNDb25maWcoYW5ub3RhdGlvbnMpOwogICAgICAgIH0KCiAgICAgICAgSk9iamVjdCBvdXRwdXRTY2hlbWEgPSBudWxsOwogICAgICAgIGlmIChvdXRwdXRTY2hlbWFDb25maWcgIT0gbnVsbCkKICAgICAgICB7CiAgICAgICAgICAgIHZhciBvdXRCdWlsZGVyID0gbmV3IE1jcFNjaGVtYUJ1aWxkZXIoKTsKICAgICAgICAgICAgb3V0cHV0U2NoZW1hQ29uZmlnKG91dEJ1aWxkZXIpOwogICAgICAgICAgICBvdXRwdXRTY2hlbWEgPSBvdXRCdWlsZGVyLkJ1aWxkKCk7CiAgICAgICAgfQoKICAgICAgICBfdG9vbHNbbmFtZV0gPSBuZXcgTWNwVG9vbERlZmluaXRpb24KICAgICAgICB7CiAgICAgICAgICAgIE5hbWUgPSBuYW1lLAogICAgICAgICAgICBUaXRsZSA9IHRpdGxlLAogICAgICAgICAgICBEZXNjcmlwdGlvbiA9IGRlc2NyaXB0aW9uLAogICAgICAgICAgICBJbnB1dFNjaGVtYSA9IGJ1aWxkZXIuQnVpbGQoKSwKICAgICAgICAgICAgT3V0cHV0U2NoZW1hID0gb3V0cHV0U2NoZW1hLAogICAgICAgICAgICBBbm5vdGF0aW9ucyA9IGFubm90YXRpb25zLAogICAgICAgICAgICBIYW5kbGVyID0gYXN5bmMgKGFyZ3MsIGN0KSA9PiBhd2FpdCBoYW5kbGVyKGFyZ3MsIGN0KS5Db25maWd1cmVBd2FpdChmYWxzZSkKICAgICAgICB9OwoKICAgICAgICByZXR1cm4gdGhpczsKICAgIH0KCiAgICAvLyDilIDilIAgUmVzb3VyY2UgUmVnaXN0cmF0aW9uIOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgAoKICAgIC8vLyA8c3VtbWFyeT4KICAgIC8vLyBSZWdpc3RlciBhIHN0YXRpYyByZXNvdXJjZS4gVGhlIGhhbmRsZXIgcmV0dXJucyB0aGUgcmVzb3VyY2UgY29udGVudHMKICAgIC8vLyBhcyBhIEpBcnJheSBvZiB7dXJpLCB0ZXh0LCBtaW1lVHlwZX0gb3Ige3VyaSwgYmxvYiwgbWltZVR5cGV9IG9iamVjdHMuCiAgICAvLy8gPC9zdW1tYXJ5PgogICAgcHVibGljIE1jcFJlcXVlc3RIYW5kbGVyIEFkZFJlc291cmNlKAogICAgICAgIHN0cmluZyB1cmksCiAgICAgICAgc3RyaW5nIG5hbWUsCiAgICAgICAgc3RyaW5nIGRlc2NyaXB0aW9uLAogICAgICAgIEZ1bmM8Q2FuY2VsbGF0aW9uVG9rZW4sIFRhc2s8SkFycmF5Pj4gaGFuZGxlciwKICAgICAgICBzdHJpbmcgbWltZVR5cGUgPSAiYXBwbGljYXRpb24vanNvbiIsCiAgICAgICAgQWN0aW9uPEpPYmplY3Q+IGFubm90YXRpb25zQ29uZmlnID0gbnVsbCkKICAgIHsKICAgICAgICBKT2JqZWN0IGFubm90YXRpb25zID0gbnVsbDsKICAgICAgICBpZiAoYW5ub3RhdGlvbnNDb25maWcgIT0gbnVsbCkKICAgICAgICB7CiAgICAgICAgICAgIGFubm90YXRpb25zID0gbmV3IEpPYmplY3QoKTsKICAgICAgICAgICAgYW5ub3RhdGlvbnNDb25maWcoYW5ub3RhdGlvbnMpOwogICAgICAgIH0KCiAgICAgICAgX3Jlc291cmNlc1t1cmldID0gbmV3IE1jcFJlc291cmNlRGVmaW5pdGlvbgogICAgICAgIHsKICAgICAgICAgICAgVXJpID0gdXJpLAogICAgICAgICAgICBOYW1lID0gbmFtZSwKICAgICAgICAgICAgRGVzY3JpcHRpb24gPSBkZXNjcmlwdGlvbiwKICAgICAgICAgICAgTWltZVR5cGUgPSBtaW1lVHlwZSwKICAgICAgICAgICAgQW5ub3RhdGlvbnMgPSBhbm5vdGF0aW9ucywKICAgICAgICAgICAgSGFuZGxlciA9IGhhbmRsZXIKICAgICAgICB9OwoKICAgICAgICByZXR1cm4gdGhpczsKICAgIH0KCiAgICAvLy8gPHN1bW1hcnk+CiAgICAvLy8gUmVnaXN0ZXIgYSByZXNvdXJjZSB0ZW1wbGF0ZS4gVGhlIGhhbmRsZXIgcmVjZWl2ZXMgdGhlIHJlc29sdmVkIFVSSQogICAgLy8vIGFuZCByZXR1cm5zIHRoZSByZXNvdXJjZSBjb250ZW50cyBhcyBhIEpBcnJheS4KICAgIC8vLyA8L3N1bW1hcnk+CiAgICBwdWJsaWMgTWNwUmVxdWVzdEhhbmRsZXIgQWRkUmVzb3VyY2VUZW1wbGF0ZSgKICAgICAgICBzdHJpbmcgdXJpVGVtcGxhdGUsCiAgICAgICAgc3RyaW5nIG5hbWUsCiAgICAgICAgc3RyaW5nIGRlc2NyaXB0aW9uLAogICAgICAgIEZ1bmM8c3RyaW5nLCBDYW5jZWxsYXRpb25Ub2tlbiwgVGFzazxKQXJyYXk+PiBoYW5kbGVyLAogICAgICAgIHN0cmluZyBtaW1lVHlwZSA9ICJhcHBsaWNhdGlvbi9qc29uIiwKICAgICAgICBBY3Rpb248Sk9iamVjdD4gYW5ub3RhdGlvbnNDb25maWcgPSBudWxsKQogICAgewogICAgICAgIEpPYmplY3QgYW5ub3RhdGlvbnMgPSBudWxsOwogICAgICAgIGlmIChhbm5vdGF0aW9uc0NvbmZpZyAhPSBudWxsKQogICAgICAgIHsKICAgICAgICAgICAgYW5ub3RhdGlvbnMgPSBuZXcgSk9iamVjdCgpOwogICAgICAgICAgICBhbm5vdGF0aW9uc0NvbmZpZyhhbm5vdGF0aW9ucyk7CiAgICAgICAgfQoKICAgICAgICBfcmVzb3VyY2VUZW1wbGF0ZXMuQWRkKG5ldyBNY3BSZXNvdXJjZVRlbXBsYXRlRGVmaW5pdGlvbgogICAgICAgIHsKICAgICAgICAgICAgVXJpVGVtcGxhdGUgPSB1cmlUZW1wbGF0ZSwKICAgICAgICAgICAgTmFtZSA9IG5hbWUsCiAgICAgICAgICAgIERlc2NyaXB0aW9uID0gZGVzY3JpcHRpb24sCiAgICAgICAgICAgIE1pbWVUeXBlID0gbWltZVR5cGUsCiAgICAgICAgICAgIEFubm90YXRpb25zID0gYW5ub3RhdGlvbnMsCiAgICAgICAgICAgIEhhbmRsZXIgPSBoYW5kbGVyCiAgICAgICAgfSk7CgogICAgICAgIHJldHVybiB0aGlzOwogICAgfQoKICAgIC8vIOKUgOKUgCBQcm9tcHQgUmVnaXN0cmF0aW9uIOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgOKUgAoKICAgIC8vLyA8c3VtbWFyeT4KICAgIC8vLyBSZWdpc3RlciBhIHByb21wdC4gVGhlIGhhbmRsZXIgcmVjZWl2ZXMgdGhlIGFyZ3VtZW50IHZhbHVlcyBhcyBhIEpPYmplY3QKICAgIC8vLyBhbmQgcmV0dXJucyBhIEpBcnJheSBvZiBtZXNzYWdlIG9iamVjdHMgKHtyb2xlLCBjb250ZW50OiB7dHlwZSwgdGV4dH19KS4KICAgIC8vLyA8L3N1bW1hcnk+CiAgICBwdWJsaWMgTWNwUmVxdWVzdEhhbmRsZXIgQWRkUHJvbXB0KAogICAgICAgIHN0cmluZyBuYW1lLAogICAgICAgIHN0cmluZyBkZXNjcmlwdGlvbiwKICAgICAgICBMaXN0PE1jcFByb21wdEFyZ3VtZW50PiBhcmd1bWVudHMsCiAgICAgICAgRnVuYzxKT2JqZWN0LCBDYW5jZWxsYXRpb25Ub2tlbiwgVGFzazxKQXJyYXk+PiBoYW5kbGVyKQogICAgewogICAgICAgIF9wcm9tcHRzW25hbWVdID0gbmV3IE1jcFByb21wdERlZmluaXRpb24KICAgICAgICB7CiAgICAgICAgICAgIE5hbWUgPSBuYW1lLAogICAgICAgICAgICBEZXNjcmlwdGlvbiA9IGRlc2NyaXB0aW9uLAogICAgICAgICAgICBBcmd1bWVudHMgPSBhcmd1bWVudHMgPz8gbmV3IExpc3Q8TWNwUHJvbXB0QXJndW1lbnQ+KCksCiAgICAgICAgICAgIEhhbmRsZXIgPSBoYW5kbGVyCiAgICAgICAgfTsKCiAgICAgICAgcmV0dXJuIHRoaXM7CiAgICB9CgogICAgLy8g4pSA4pSAIE1haW4gSGFuZGxlciDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIAKCiAgICAvLy8gPHN1bW1hcnk+CiAgICAvLy8gUHJvY2VzcyBhIHJhdyBKU09OLVJQQyAyLjAgcmVxdWVzdCBzdHJpbmcgYW5kIHJldHVybiBhIEpTT04tUlBDIHJlc3BvbnNlIHN0cmluZy4KICAgIC8vLyBUaGlzIGlzIHRoZSBzaW5nbGUgbWV0aG9kIHRoYXQgYnJpZGdlcyB0aGUgZ2FwLgogICAgLy8vIDwvc3VtbWFyeT4KICAgIHB1YmxpYyBhc3luYyBUYXNrPHN0cmluZz4gSGFuZGxlQXN5bmMoc3RyaW5nIGJvZHksIENhbmNlbGxhdGlvblRva2VuIGNhbmNlbGxhdGlvblRva2VuKQogICAgewogICAgICAgIGlmIChzdHJpbmcuSXNOdWxsT3JXaGl0ZVNwYWNlKGJvZHkpKQogICAgICAgICAgICByZXR1cm4gU2VyaWFsaXplRXJyb3IobnVsbCwgTWNwRXJyb3JDb2RlLkludmFsaWRSZXF1ZXN0LCAiRW1wdHkgcmVxdWVzdCBib2R5Iik7CgogICAgICAgIEpPYmplY3QgcmVxdWVzdDsKICAgICAgICB0cnkKICAgICAgICB7CiAgICAgICAgICAgIHJlcXVlc3QgPSBKT2JqZWN0LlBhcnNlKGJvZHkpOwogICAgICAgIH0KICAgICAgICBjYXRjaCAoSnNvbkV4Y2VwdGlvbikKICAgICAgICB7CiAgICAgICAgICAgIHJldHVybiBTZXJpYWxpemVFcnJvcihudWxsLCBNY3BFcnJvckNvZGUuUGFyc2VFcnJvciwgIkludmFsaWQgSlNPTiIpOwogICAgICAgIH0KCiAgICAgICAgdmFyIG1ldGhvZCA9IHJlcXVlc3QuVmFsdWU8c3RyaW5nPigibWV0aG9kIikgPz8gc3RyaW5nLkVtcHR5OwogICAgICAgIHZhciBpZCA9IHJlcXVlc3RbImlkIl07CgogICAgICAgIExvZygiTWNwUmVxdWVzdFJlY2VpdmVkIiwgbmV3IHsgTWV0aG9kID0gbWV0aG9kLCBIYXNJZCA9IGlkICE9IG51bGwgfSk7CgogICAgICAgIHRyeQogICAgICAgIHsKICAgICAgICAgICAgc3dpdGNoIChtZXRob2QpCiAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgIC8vIENvcmUgaW5pdGlhbGl6YXRpb24KICAgICAgICAgICAgICAgIGNhc2UgImluaXRpYWxpemUiOgogICAgICAgICAgICAgICAgICAgIHJldHVybiBIYW5kbGVJbml0aWFsaXplKGlkLCByZXF1ZXN0KTsKCiAgICAgICAgICAgICAgICAvLyBOb3RpZmljYXRpb25zIOKAlCBDb3BpbG90IFN0dWRpbyByZXF1aXJlcyB2YWxpZCBKU09OLVJQQyBmb3IgQUxMIHJlcXVlc3RzCiAgICAgICAgICAgICAgICBjYXNlICJpbml0aWFsaXplZCI6CiAgICAgICAgICAgICAgICBjYXNlICJub3RpZmljYXRpb25zL2luaXRpYWxpemVkIjoKICAgICAgICAgICAgICAgIGNhc2UgIm5vdGlmaWNhdGlvbnMvY2FuY2VsbGVkIjoKICAgICAgICAgICAgICAgIGNhc2UgIm5vdGlmaWNhdGlvbnMvcm9vdHMvbGlzdF9jaGFuZ2VkIjoKICAgICAgICAgICAgICAgICAgICByZXR1cm4gU2VyaWFsaXplU3VjY2VzcyhpZCwgbmV3IEpPYmplY3QoKSk7CgogICAgICAgICAgICAgICAgLy8gSGVhbHRoIGNoZWNrCiAgICAgICAgICAgICAgICBjYXNlICJwaW5nIjoKICAgICAgICAgICAgICAgICAgICByZXR1cm4gU2VyaWFsaXplU3VjY2VzcyhpZCwgbmV3IEpPYmplY3QoKSk7CgogICAgICAgICAgICAgICAgLy8gVG9vbHMKICAgICAgICAgICAgICAgIGNhc2UgInRvb2xzL2xpc3QiOgogICAgICAgICAgICAgICAgICAgIHJldHVybiBIYW5kbGVUb29sc0xpc3QoaWQpOwoKICAgICAgICAgICAgICAgIGNhc2UgInRvb2xzL2NhbGwiOgogICAgICAgICAgICAgICAgICAgIHJldHVybiBhd2FpdCBIYW5kbGVUb29sc0NhbGxBc3luYyhpZCwgcmVxdWVzdCwgY2FuY2VsbGF0aW9uVG9rZW4pLkNvbmZpZ3VyZUF3YWl0KGZhbHNlKTsKCiAgICAgICAgICAgICAgICAvLyBSZXNvdXJjZXMKICAgICAgICAgICAgICAgIGNhc2UgInJlc291cmNlcy9saXN0IjoKICAgICAgICAgICAgICAgICAgICByZXR1cm4gSGFuZGxlUmVzb3VyY2VzTGlzdChpZCk7CgogICAgICAgICAgICAgICAgY2FzZSAicmVzb3VyY2VzL3RlbXBsYXRlcy9saXN0IjoKICAgICAgICAgICAgICAgICAgICByZXR1cm4gSGFuZGxlUmVzb3VyY2VUZW1wbGF0ZXNMaXN0KGlkKTsKCiAgICAgICAgICAgICAgICBjYXNlICJyZXNvdXJjZXMvcmVhZCI6CiAgICAgICAgICAgICAgICAgICAgcmV0dXJuIGF3YWl0IEhhbmRsZVJlc291cmNlc1JlYWRBc3luYyhpZCwgcmVxdWVzdCwgY2FuY2VsbGF0aW9uVG9rZW4pLkNvbmZpZ3VyZUF3YWl0KGZhbHNlKTsKCiAgICAgICAgICAgICAgICBjYXNlICJyZXNvdXJjZXMvc3Vic2NyaWJlIjoKICAgICAgICAgICAgICAgIGNhc2UgInJlc291cmNlcy91bnN1YnNjcmliZSI6CiAgICAgICAgICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIG5ldyBKT2JqZWN0KCkpOwoKICAgICAgICAgICAgICAgIC8vIFByb21wdHMKICAgICAgICAgICAgICAgIGNhc2UgInByb21wdHMvbGlzdCI6CiAgICAgICAgICAgICAgICAgICAgcmV0dXJuIEhhbmRsZVByb21wdHNMaXN0KGlkKTsKCiAgICAgICAgICAgICAgICBjYXNlICJwcm9tcHRzL2dldCI6CiAgICAgICAgICAgICAgICAgICAgcmV0dXJuIGF3YWl0IEhhbmRsZVByb21wdHNHZXRBc3luYyhpZCwgcmVxdWVzdCwgY2FuY2VsbGF0aW9uVG9rZW4pLkNvbmZpZ3VyZUF3YWl0KGZhbHNlKTsKCiAgICAgICAgICAgICAgICAvLyBDb21wbGV0aW9ucwogICAgICAgICAgICAgICAgY2FzZSAiY29tcGxldGlvbi9jb21wbGV0ZSI6CiAgICAgICAgICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIG5ldyBKT2JqZWN0CiAgICAgICAgICAgICAgICAgICAgewogICAgICAgICAgICAgICAgICAgICAgICBbImNvbXBsZXRpb24iXSA9IG5ldyBKT2JqZWN0CiAgICAgICAgICAgICAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgICAgICAgICAgICAgIFsidmFsdWVzIl0gPSBuZXcgSkFycmF5KCksCiAgICAgICAgICAgICAgICAgICAgICAgICAgICBbInRvdGFsIl0gPSAwLAogICAgICAgICAgICAgICAgICAgICAgICAgICAgWyJoYXNNb3JlIl0gPSBmYWxzZQogICAgICAgICAgICAgICAgICAgICAgICB9CiAgICAgICAgICAgICAgICAgICAgfSk7CgogICAgICAgICAgICAgICAgLy8gTG9nZ2luZyBsZXZlbAogICAgICAgICAgICAgICAgY2FzZSAibG9nZ2luZy9zZXRMZXZlbCI6CiAgICAgICAgICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIG5ldyBKT2JqZWN0KCkpOwoKICAgICAgICAgICAgICAgIGRlZmF1bHQ6CiAgICAgICAgICAgICAgICAgICAgTG9nKCJNY3BNZXRob2ROb3RGb3VuZCIsIG5ldyB7IE1ldGhvZCA9IG1ldGhvZCB9KTsKICAgICAgICAgICAgICAgICAgICByZXR1cm4gU2VyaWFsaXplRXJyb3IoaWQsIE1jcEVycm9yQ29kZS5NZXRob2ROb3RGb3VuZCwgIk1ldGhvZCBub3QgZm91bmQiLCBtZXRob2QpOwogICAgICAgICAgICB9CiAgICAgICAgfQogICAgICAgIGNhdGNoIChNY3BFeGNlcHRpb24gZXgpCiAgICAgICAgewogICAgICAgICAgICBMb2coIk1jcEVycm9yIiwgbmV3IHsgTWV0aG9kID0gbWV0aG9kLCBDb2RlID0gKGludClleC5Db2RlLCBNZXNzYWdlID0gZXguTWVzc2FnZSB9KTsKICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZUVycm9yKGlkLCBleC5Db2RlLCBleC5NZXNzYWdlKTsKICAgICAgICB9CiAgICAgICAgY2F0Y2ggKEV4Y2VwdGlvbiBleCkKICAgICAgICB7CiAgICAgICAgICAgIExvZygiTWNwRXJyb3IiLCBuZXcgeyBNZXRob2QgPSBtZXRob2QsIEVycm9yID0gZXguTWVzc2FnZSB9KTsKICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZUVycm9yKGlkLCBNY3BFcnJvckNvZGUuSW50ZXJuYWxFcnJvciwgZXguTWVzc2FnZSk7CiAgICAgICAgfQogICAgfQoKICAgIC8vIOKUgOKUgCBQcm90b2NvbCBIYW5kbGVycyDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIAKCiAgICBwcml2YXRlIHN0cmluZyBIYW5kbGVJbml0aWFsaXplKEpUb2tlbiBpZCwgSk9iamVjdCByZXF1ZXN0KQogICAgewogICAgICAgIHZhciBjbGllbnRQcm90b2NvbFZlcnNpb24gPSByZXF1ZXN0WyJwYXJhbXMiXT9bInByb3RvY29sVmVyc2lvbiJdPy5Ub1N0cmluZygpCiAgICAgICAgICAgID8/IF9vcHRpb25zLlByb3RvY29sVmVyc2lvbjsKCiAgICAgICAgdmFyIGNhcGFiaWxpdGllcyA9IG5ldyBKT2JqZWN0KCk7CiAgICAgICAgaWYgKF9vcHRpb25zLkNhcGFiaWxpdGllcy5Ub29scykKICAgICAgICAgICAgY2FwYWJpbGl0aWVzWyJ0b29scyJdID0gbmV3IEpPYmplY3QgeyBbImxpc3RDaGFuZ2VkIl0gPSBmYWxzZSB9OwogICAgICAgIGlmIChfb3B0aW9ucy5DYXBhYmlsaXRpZXMuUmVzb3VyY2VzKQogICAgICAgICAgICBjYXBhYmlsaXRpZXNbInJlc291cmNlcyJdID0gbmV3IEpPYmplY3QgeyBbInN1YnNjcmliZSJdID0gZmFsc2UsIFsibGlzdENoYW5nZWQiXSA9IGZhbHNlIH07CiAgICAgICAgaWYgKF9vcHRpb25zLkNhcGFiaWxpdGllcy5Qcm9tcHRzKQogICAgICAgICAgICBjYXBhYmlsaXRpZXNbInByb21wdHMiXSA9IG5ldyBKT2JqZWN0IHsgWyJsaXN0Q2hhbmdlZCJdID0gZmFsc2UgfTsKICAgICAgICBpZiAoX29wdGlvbnMuQ2FwYWJpbGl0aWVzLkxvZ2dpbmcpCiAgICAgICAgICAgIGNhcGFiaWxpdGllc1sibG9nZ2luZyJdID0gbmV3IEpPYmplY3QoKTsKICAgICAgICBpZiAoX29wdGlvbnMuQ2FwYWJpbGl0aWVzLkNvbXBsZXRpb25zKQogICAgICAgICAgICBjYXBhYmlsaXRpZXNbImNvbXBsZXRpb25zIl0gPSBuZXcgSk9iamVjdCgpOwoKICAgICAgICB2YXIgc2VydmVySW5mbyA9IG5ldyBKT2JqZWN0CiAgICAgICAgewogICAgICAgICAgICBbIm5hbWUiXSA9IF9vcHRpb25zLlNlcnZlckluZm8uTmFtZSwKICAgICAgICAgICAgWyJ2ZXJzaW9uIl0gPSBfb3B0aW9ucy5TZXJ2ZXJJbmZvLlZlcnNpb24KICAgICAgICB9OwogICAgICAgIGlmICghc3RyaW5nLklzTnVsbE9yV2hpdGVTcGFjZShfb3B0aW9ucy5TZXJ2ZXJJbmZvLlRpdGxlKSkKICAgICAgICAgICAgc2VydmVySW5mb1sidGl0bGUiXSA9IF9vcHRpb25zLlNlcnZlckluZm8uVGl0bGU7CiAgICAgICAgaWYgKCFzdHJpbmcuSXNOdWxsT3JXaGl0ZVNwYWNlKF9vcHRpb25zLlNlcnZlckluZm8uRGVzY3JpcHRpb24pKQogICAgICAgICAgICBzZXJ2ZXJJbmZvWyJkZXNjcmlwdGlvbiJdID0gX29wdGlvbnMuU2VydmVySW5mby5EZXNjcmlwdGlvbjsKCiAgICAgICAgdmFyIHJlc3VsdCA9IG5ldyBKT2JqZWN0CiAgICAgICAgewogICAgICAgICAgICBbInByb3RvY29sVmVyc2lvbiJdID0gY2xpZW50UHJvdG9jb2xWZXJzaW9uLAogICAgICAgICAgICBbImNhcGFiaWxpdGllcyJdID0gY2FwYWJpbGl0aWVzLAogICAgICAgICAgICBbInNlcnZlckluZm8iXSA9IHNlcnZlckluZm8KICAgICAgICB9OwoKICAgICAgICBpZiAoIXN0cmluZy5Jc051bGxPcldoaXRlU3BhY2UoX29wdGlvbnMuSW5zdHJ1Y3Rpb25zKSkKICAgICAgICAgICAgcmVzdWx0WyJpbnN0cnVjdGlvbnMiXSA9IF9vcHRpb25zLkluc3RydWN0aW9uczsKCiAgICAgICAgTG9nKCJNY3BJbml0aWFsaXplZCIsIG5ldwogICAgICAgIHsKICAgICAgICAgICAgU2VydmVyID0gX29wdGlvbnMuU2VydmVySW5mby5OYW1lLAogICAgICAgICAgICBWZXJzaW9uID0gX29wdGlvbnMuU2VydmVySW5mby5WZXJzaW9uLAogICAgICAgICAgICBQcm90b2NvbFZlcnNpb24gPSBjbGllbnRQcm90b2NvbFZlcnNpb24KICAgICAgICB9KTsKCiAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIHJlc3VsdCk7CiAgICB9CgogICAgcHJpdmF0ZSBzdHJpbmcgSGFuZGxlVG9vbHNMaXN0KEpUb2tlbiBpZCkKICAgIHsKICAgICAgICB2YXIgdG9vbHNBcnJheSA9IG5ldyBKQXJyYXkoKTsKICAgICAgICBmb3JlYWNoICh2YXIgdG9vbCBpbiBfdG9vbHMuVmFsdWVzKQogICAgICAgIHsKICAgICAgICAgICAgdmFyIHRvb2xPYmogPSBuZXcgSk9iamVjdAogICAgICAgICAgICB7CiAgICAgICAgICAgICAgICBbIm5hbWUiXSA9IHRvb2wuTmFtZSwKICAgICAgICAgICAgICAgIFsiZGVzY3JpcHRpb24iXSA9IHRvb2wuRGVzY3JpcHRpb24sCiAgICAgICAgICAgICAgICBbImlucHV0U2NoZW1hIl0gPSB0b29sLklucHV0U2NoZW1hCiAgICAgICAgICAgIH07CiAgICAgICAgICAgIGlmICghc3RyaW5nLklzTnVsbE9yV2hpdGVTcGFjZSh0b29sLlRpdGxlKSkKICAgICAgICAgICAgICAgIHRvb2xPYmpbInRpdGxlIl0gPSB0b29sLlRpdGxlOwogICAgICAgICAgICBpZiAodG9vbC5PdXRwdXRTY2hlbWEgIT0gbnVsbCkKICAgICAgICAgICAgICAgIHRvb2xPYmpbIm91dHB1dFNjaGVtYSJdID0gdG9vbC5PdXRwdXRTY2hlbWE7CiAgICAgICAgICAgIGlmICh0b29sLkFubm90YXRpb25zICE9IG51bGwgJiYgdG9vbC5Bbm5vdGF0aW9ucy5Db3VudCA+IDApCiAgICAgICAgICAgICAgICB0b29sT2JqWyJhbm5vdGF0aW9ucyJdID0gdG9vbC5Bbm5vdGF0aW9uczsKICAgICAgICAgICAgdG9vbHNBcnJheS5BZGQodG9vbE9iaik7CiAgICAgICAgfQoKICAgICAgICBMb2coIk1jcFRvb2xzTGlzdGVkIiwgbmV3IHsgQ291bnQgPSBfdG9vbHMuQ291bnQgfSk7CiAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIG5ldyBKT2JqZWN0IHsgWyJ0b29scyJdID0gdG9vbHNBcnJheSB9KTsKICAgIH0KCiAgICBwcml2YXRlIHN0cmluZyBIYW5kbGVSZXNvdXJjZXNMaXN0KEpUb2tlbiBpZCkKICAgIHsKICAgICAgICB2YXIgcmVzb3VyY2VzQXJyYXkgPSBuZXcgSkFycmF5KCk7CiAgICAgICAgZm9yZWFjaCAodmFyIHJlcyBpbiBfcmVzb3VyY2VzLlZhbHVlcykKICAgICAgICB7CiAgICAgICAgICAgIHZhciBvYmogPSBuZXcgSk9iamVjdAogICAgICAgICAgICB7CiAgICAgICAgICAgICAgICBbInVyaSJdID0gcmVzLlVyaSwKICAgICAgICAgICAgICAgIFsibmFtZSJdID0gcmVzLk5hbWUKICAgICAgICAgICAgfTsKICAgICAgICAgICAgaWYgKCFzdHJpbmcuSXNOdWxsT3JXaGl0ZVNwYWNlKHJlcy5EZXNjcmlwdGlvbikpCiAgICAgICAgICAgICAgICBvYmpbImRlc2NyaXB0aW9uIl0gPSByZXMuRGVzY3JpcHRpb247CiAgICAgICAgICAgIGlmICghc3RyaW5nLklzTnVsbE9yV2hpdGVTcGFjZShyZXMuTWltZVR5cGUpKQogICAgICAgICAgICAgICAgb2JqWyJtaW1lVHlwZSJdID0gcmVzLk1pbWVUeXBlOwogICAgICAgICAgICBpZiAocmVzLkFubm90YXRpb25zICE9IG51bGwgJiYgcmVzLkFubm90YXRpb25zLkNvdW50ID4gMCkKICAgICAgICAgICAgICAgIG9ialsiYW5ub3RhdGlvbnMiXSA9IHJlcy5Bbm5vdGF0aW9uczsKICAgICAgICAgICAgcmVzb3VyY2VzQXJyYXkuQWRkKG9iaik7CiAgICAgICAgfQoKICAgICAgICBMb2coIk1jcFJlc291cmNlc0xpc3RlZCIsIG5ldyB7IENvdW50ID0gX3Jlc291cmNlcy5Db3VudCB9KTsKICAgICAgICByZXR1cm4gU2VyaWFsaXplU3VjY2VzcyhpZCwgbmV3IEpPYmplY3QgeyBbInJlc291cmNlcyJdID0gcmVzb3VyY2VzQXJyYXkgfSk7CiAgICB9CgogICAgcHJpdmF0ZSBzdHJpbmcgSGFuZGxlUmVzb3VyY2VUZW1wbGF0ZXNMaXN0KEpUb2tlbiBpZCkKICAgIHsKICAgICAgICB2YXIgdGVtcGxhdGVzQXJyYXkgPSBuZXcgSkFycmF5KCk7CiAgICAgICAgZm9yZWFjaCAodmFyIHRtcGwgaW4gX3Jlc291cmNlVGVtcGxhdGVzKQogICAgICAgIHsKICAgICAgICAgICAgdmFyIG9iaiA9IG5ldyBKT2JqZWN0CiAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgIFsidXJpVGVtcGxhdGUiXSA9IHRtcGwuVXJpVGVtcGxhdGUsCiAgICAgICAgICAgICAgICBbIm5hbWUiXSA9IHRtcGwuTmFtZQogICAgICAgICAgICB9OwogICAgICAgICAgICBpZiAoIXN0cmluZy5Jc051bGxPcldoaXRlU3BhY2UodG1wbC5EZXNjcmlwdGlvbikpCiAgICAgICAgICAgICAgICBvYmpbImRlc2NyaXB0aW9uIl0gPSB0bXBsLkRlc2NyaXB0aW9uOwogICAgICAgICAgICBpZiAoIXN0cmluZy5Jc051bGxPcldoaXRlU3BhY2UodG1wbC5NaW1lVHlwZSkpCiAgICAgICAgICAgICAgICBvYmpbIm1pbWVUeXBlIl0gPSB0bXBsLk1pbWVUeXBlOwogICAgICAgICAgICBpZiAodG1wbC5Bbm5vdGF0aW9ucyAhPSBudWxsICYmIHRtcGwuQW5ub3RhdGlvbnMuQ291bnQgPiAwKQogICAgICAgICAgICAgICAgb2JqWyJhbm5vdGF0aW9ucyJdID0gdG1wbC5Bbm5vdGF0aW9uczsKICAgICAgICAgICAgdGVtcGxhdGVzQXJyYXkuQWRkKG9iaik7CiAgICAgICAgfQoKICAgICAgICBMb2coIk1jcFJlc291cmNlVGVtcGxhdGVzTGlzdGVkIiwgbmV3IHsgQ291bnQgPSBfcmVzb3VyY2VUZW1wbGF0ZXMuQ291bnQgfSk7CiAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIG5ldyBKT2JqZWN0IHsgWyJyZXNvdXJjZVRlbXBsYXRlcyJdID0gdGVtcGxhdGVzQXJyYXkgfSk7CiAgICB9CgogICAgcHJpdmF0ZSBhc3luYyBUYXNrPHN0cmluZz4gSGFuZGxlUmVzb3VyY2VzUmVhZEFzeW5jKEpUb2tlbiBpZCwgSk9iamVjdCByZXF1ZXN0LCBDYW5jZWxsYXRpb25Ub2tlbiBjdCkKICAgIHsKICAgICAgICB2YXIgcGFyYW1zT2JqID0gcmVxdWVzdFsicGFyYW1zIl0gYXMgSk9iamVjdDsKICAgICAgICB2YXIgdXJpID0gcGFyYW1zT2JqPy5WYWx1ZTxzdHJpbmc+KCJ1cmkiKTsKCiAgICAgICAgaWYgKHN0cmluZy5Jc051bGxPcldoaXRlU3BhY2UodXJpKSkKICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZUVycm9yKGlkLCBNY3BFcnJvckNvZGUuSW52YWxpZFBhcmFtcywgIlJlc291cmNlIFVSSSBpcyByZXF1aXJlZCIpOwoKICAgICAgICAvLyAxLiBUcnkgZXhhY3QgbWF0Y2ggb24gcmVnaXN0ZXJlZCBzdGF0aWMgcmVzb3VyY2VzCiAgICAgICAgaWYgKF9yZXNvdXJjZXMuVHJ5R2V0VmFsdWUodXJpLCBvdXQgdmFyIHJlc291cmNlKSkKICAgICAgICB7CiAgICAgICAgICAgIExvZygiTWNwUmVzb3VyY2VSZWFkU3RhcnRlZCIsIG5ldyB7IFVyaSA9IHVyaSB9KTsKICAgICAgICAgICAgdHJ5CiAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgIHZhciBjb250ZW50cyA9IGF3YWl0IHJlc291cmNlLkhhbmRsZXIoY3QpLkNvbmZpZ3VyZUF3YWl0KGZhbHNlKTsKICAgICAgICAgICAgICAgIExvZygiTWNwUmVzb3VyY2VSZWFkQ29tcGxldGVkIiwgbmV3IHsgVXJpID0gdXJpIH0pOwogICAgICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIG5ldyBKT2JqZWN0IHsgWyJjb250ZW50cyJdID0gY29udGVudHMgfSk7CiAgICAgICAgICAgIH0KICAgICAgICAgICAgY2F0Y2ggKEV4Y2VwdGlvbiBleCkKICAgICAgICAgICAgewogICAgICAgICAgICAgICAgTG9nKCJNY3BSZXNvdXJjZVJlYWRFcnJvciIsIG5ldyB7IFVyaSA9IHVyaSwgRXJyb3IgPSBleC5NZXNzYWdlIH0pOwogICAgICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZUVycm9yKGlkLCBNY3BFcnJvckNvZGUuSW50ZXJuYWxFcnJvciwgZXguTWVzc2FnZSk7CiAgICAgICAgICAgIH0KICAgICAgICB9CgogICAgICAgIC8vIDIuIFRyeSBtYXRjaGluZyBhZ2FpbnN0IHJlZ2lzdGVyZWQgcmVzb3VyY2UgdGVtcGxhdGVzCiAgICAgICAgZm9yZWFjaCAodmFyIHRtcGwgaW4gX3Jlc291cmNlVGVtcGxhdGVzKQogICAgICAgIHsKICAgICAgICAgICAgaWYgKE1hdGNoZXNVcmlUZW1wbGF0ZSh0bXBsLlVyaVRlbXBsYXRlLCB1cmkpKQogICAgICAgICAgICB7CiAgICAgICAgICAgICAgICBMb2coIk1jcFJlc291cmNlUmVhZFN0YXJ0ZWQiLCBuZXcgeyBVcmkgPSB1cmksIFRlbXBsYXRlID0gdG1wbC5VcmlUZW1wbGF0ZSB9KTsKICAgICAgICAgICAgICAgIHRyeQogICAgICAgICAgICAgICAgewogICAgICAgICAgICAgICAgICAgIHZhciBjb250ZW50cyA9IGF3YWl0IHRtcGwuSGFuZGxlcih1cmksIGN0KS5Db25maWd1cmVBd2FpdChmYWxzZSk7CiAgICAgICAgICAgICAgICAgICAgTG9nKCJNY3BSZXNvdXJjZVJlYWRDb21wbGV0ZWQiLCBuZXcgeyBVcmkgPSB1cmkgfSk7CiAgICAgICAgICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIG5ldyBKT2JqZWN0IHsgWyJjb250ZW50cyJdID0gY29udGVudHMgfSk7CiAgICAgICAgICAgICAgICB9CiAgICAgICAgICAgICAgICBjYXRjaCAoRXhjZXB0aW9uIGV4KQogICAgICAgICAgICAgICAgewogICAgICAgICAgICAgICAgICAgIExvZygiTWNwUmVzb3VyY2VSZWFkRXJyb3IiLCBuZXcgeyBVcmkgPSB1cmksIEVycm9yID0gZXguTWVzc2FnZSB9KTsKICAgICAgICAgICAgICAgICAgICByZXR1cm4gU2VyaWFsaXplRXJyb3IoaWQsIE1jcEVycm9yQ29kZS5JbnRlcm5hbEVycm9yLCBleC5NZXNzYWdlKTsKICAgICAgICAgICAgICAgIH0KICAgICAgICAgICAgfQogICAgICAgIH0KCiAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZUVycm9yKGlkLCBNY3BFcnJvckNvZGUuSW52YWxpZFBhcmFtcywgJCJSZXNvdXJjZSBub3QgZm91bmQ6IHt1cml9Iik7CiAgICB9CgogICAgLy8vIDxzdW1tYXJ5PgogICAgLy8vIFNpbXBsZSBVUkkgdGVtcGxhdGUgbWF0Y2hlci4gQ2hlY2tzIGlmIGEgY29uY3JldGUgVVJJIG1hdGNoZXMgYSB0ZW1wbGF0ZQogICAgLy8vIHdpdGgge3BhcmFtfSBwbGFjZWhvbGRlcnMgKGUuZy4sICJkYXRhOi8vcmVjb3Jkcy97aWR9IiBtYXRjaGVzICJkYXRhOi8vcmVjb3Jkcy8xMjMiKS4KICAgIC8vLyA8L3N1bW1hcnk+CiAgICBwcml2YXRlIHN0YXRpYyBib29sIE1hdGNoZXNVcmlUZW1wbGF0ZShzdHJpbmcgdGVtcGxhdGUsIHN0cmluZyB1cmkpCiAgICB7CiAgICAgICAgLy8gU3BsaXQgYm90aCBvbiAnLycgYW5kIGNvbXBhcmUgc2VnbWVudHMKICAgICAgICB2YXIgdGVtcGxhdGVQYXJ0cyA9IHRlbXBsYXRlLlNwbGl0KCcvJyk7CiAgICAgICAgdmFyIHVyaVBhcnRzID0gdXJpLlNwbGl0KCcvJyk7CgogICAgICAgIGlmICh0ZW1wbGF0ZVBhcnRzLkxlbmd0aCAhPSB1cmlQYXJ0cy5MZW5ndGgpIHJldHVybiBmYWxzZTsKCiAgICAgICAgZm9yIChpbnQgaSA9IDA7IGkgPCB0ZW1wbGF0ZVBhcnRzLkxlbmd0aDsgaSsrKQogICAgICAgIHsKICAgICAgICAgICAgdmFyIHNlZyA9IHRlbXBsYXRlUGFydHNbaV07CiAgICAgICAgICAgIGlmIChzZWcuU3RhcnRzV2l0aCgieyIpICYmIHNlZy5FbmRzV2l0aCgifSIpKSBjb250aW51ZTsgLy8gd2lsZGNhcmQKICAgICAgICAgICAgaWYgKCFzdHJpbmcuRXF1YWxzKHNlZywgdXJpUGFydHNbaV0sIFN0cmluZ0NvbXBhcmlzb24uT3JkaW5hbElnbm9yZUNhc2UpKSByZXR1cm4gZmFsc2U7CiAgICAgICAgfQogICAgICAgIHJldHVybiB0cnVlOwogICAgfQoKICAgIC8vLyA8c3VtbWFyeT4KICAgIC8vLyBFeHRyYWN0IG5hbWVkIHBhcmFtZXRlcnMgZnJvbSBhIFVSSSBnaXZlbiBhIHRlbXBsYXRlIHBhdHRlcm4uCiAgICAvLy8gRS5nLiwgdGVtcGxhdGUgImRhdGE6Ly9yZWNvcmRzL3tpZH0iIHdpdGggdXJpICJkYXRhOi8vcmVjb3Jkcy8xMjMiIHJldHVybnMgeyAiaWQiOiAiMTIzIiB9LgogICAgLy8vIDwvc3VtbWFyeT4KICAgIHB1YmxpYyBzdGF0aWMgRGljdGlvbmFyeTxzdHJpbmcsIHN0cmluZz4gRXh0cmFjdFVyaVBhcmFtZXRlcnMoc3RyaW5nIHRlbXBsYXRlLCBzdHJpbmcgdXJpKQogICAgewogICAgICAgIHZhciByZXN1bHQgPSBuZXcgRGljdGlvbmFyeTxzdHJpbmcsIHN0cmluZz4oU3RyaW5nQ29tcGFyZXIuT3JkaW5hbElnbm9yZUNhc2UpOwogICAgICAgIHZhciB0ZW1wbGF0ZVBhcnRzID0gdGVtcGxhdGUuU3BsaXQoJy8nKTsKICAgICAgICB2YXIgdXJpUGFydHMgPSB1cmkuU3BsaXQoJy8nKTsKCiAgICAgICAgaWYgKHRlbXBsYXRlUGFydHMuTGVuZ3RoICE9IHVyaVBhcnRzLkxlbmd0aCkgcmV0dXJuIHJlc3VsdDsKCiAgICAgICAgZm9yIChpbnQgaSA9IDA7IGkgPCB0ZW1wbGF0ZVBhcnRzLkxlbmd0aDsgaSsrKQogICAgICAgIHsKICAgICAgICAgICAgdmFyIHNlZyA9IHRlbXBsYXRlUGFydHNbaV07CiAgICAgICAgICAgIGlmIChzZWcuU3RhcnRzV2l0aCgieyIpICYmIHNlZy5FbmRzV2l0aCgifSIpKQogICAgICAgICAgICB7CiAgICAgICAgICAgICAgICB2YXIgcGFyYW1OYW1lID0gc2VnLlN1YnN0cmluZygxLCBzZWcuTGVuZ3RoIC0gMik7CiAgICAgICAgICAgICAgICByZXN1bHRbcGFyYW1OYW1lXSA9IHVyaVBhcnRzW2ldOwogICAgICAgICAgICB9CiAgICAgICAgfQogICAgICAgIHJldHVybiByZXN1bHQ7CiAgICB9CgogICAgcHJpdmF0ZSBzdHJpbmcgSGFuZGxlUHJvbXB0c0xpc3QoSlRva2VuIGlkKQogICAgewogICAgICAgIHZhciBwcm9tcHRzQXJyYXkgPSBuZXcgSkFycmF5KCk7CiAgICAgICAgZm9yZWFjaCAodmFyIHByb21wdCBpbiBfcHJvbXB0cy5WYWx1ZXMpCiAgICAgICAgewogICAgICAgICAgICB2YXIgb2JqID0gbmV3IEpPYmplY3QKICAgICAgICAgICAgewogICAgICAgICAgICAgICAgWyJuYW1lIl0gPSBwcm9tcHQuTmFtZQogICAgICAgICAgICB9OwogICAgICAgICAgICBpZiAoIXN0cmluZy5Jc051bGxPcldoaXRlU3BhY2UocHJvbXB0LkRlc2NyaXB0aW9uKSkKICAgICAgICAgICAgICAgIG9ialsiZGVzY3JpcHRpb24iXSA9IHByb21wdC5EZXNjcmlwdGlvbjsKCiAgICAgICAgICAgIGlmIChwcm9tcHQuQXJndW1lbnRzLkNvdW50ID4gMCkKICAgICAgICAgICAgewogICAgICAgICAgICAgICAgdmFyIGFyZ3NBcnJheSA9IG5ldyBKQXJyYXkoKTsKICAgICAgICAgICAgICAgIGZvcmVhY2ggKHZhciBhcmcgaW4gcHJvbXB0LkFyZ3VtZW50cykKICAgICAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgICAgICB2YXIgYXJnT2JqID0gbmV3IEpPYmplY3QgeyBbIm5hbWUiXSA9IGFyZy5OYW1lIH07CiAgICAgICAgICAgICAgICAgICAgaWYgKCFzdHJpbmcuSXNOdWxsT3JXaGl0ZVNwYWNlKGFyZy5EZXNjcmlwdGlvbikpCiAgICAgICAgICAgICAgICAgICAgICAgIGFyZ09ialsiZGVzY3JpcHRpb24iXSA9IGFyZy5EZXNjcmlwdGlvbjsKICAgICAgICAgICAgICAgICAgICBpZiAoYXJnLlJlcXVpcmVkKQogICAgICAgICAgICAgICAgICAgICAgICBhcmdPYmpbInJlcXVpcmVkIl0gPSB0cnVlOwogICAgICAgICAgICAgICAgICAgIGFyZ3NBcnJheS5BZGQoYXJnT2JqKTsKICAgICAgICAgICAgICAgIH0KICAgICAgICAgICAgICAgIG9ialsiYXJndW1lbnRzIl0gPSBhcmdzQXJyYXk7CiAgICAgICAgICAgIH0KCiAgICAgICAgICAgIHByb21wdHNBcnJheS5BZGQob2JqKTsKICAgICAgICB9CgogICAgICAgIExvZygiTWNwUHJvbXB0c0xpc3RlZCIsIG5ldyB7IENvdW50ID0gX3Byb21wdHMuQ291bnQgfSk7CiAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIG5ldyBKT2JqZWN0IHsgWyJwcm9tcHRzIl0gPSBwcm9tcHRzQXJyYXkgfSk7CiAgICB9CgogICAgcHJpdmF0ZSBhc3luYyBUYXNrPHN0cmluZz4gSGFuZGxlUHJvbXB0c0dldEFzeW5jKEpUb2tlbiBpZCwgSk9iamVjdCByZXF1ZXN0LCBDYW5jZWxsYXRpb25Ub2tlbiBjdCkKICAgIHsKICAgICAgICB2YXIgcGFyYW1zT2JqID0gcmVxdWVzdFsicGFyYW1zIl0gYXMgSk9iamVjdDsKICAgICAgICB2YXIgcHJvbXB0TmFtZSA9IHBhcmFtc09iaj8uVmFsdWU8c3RyaW5nPigibmFtZSIpOwogICAgICAgIHZhciBhcmd1bWVudHMgPSBwYXJhbXNPYmo/WyJhcmd1bWVudHMiXSBhcyBKT2JqZWN0ID8/IG5ldyBKT2JqZWN0KCk7CgogICAgICAgIGlmIChzdHJpbmcuSXNOdWxsT3JXaGl0ZVNwYWNlKHByb21wdE5hbWUpKQogICAgICAgICAgICByZXR1cm4gU2VyaWFsaXplRXJyb3IoaWQsIE1jcEVycm9yQ29kZS5JbnZhbGlkUGFyYW1zLCAiUHJvbXB0IG5hbWUgaXMgcmVxdWlyZWQiKTsKCiAgICAgICAgaWYgKCFfcHJvbXB0cy5UcnlHZXRWYWx1ZShwcm9tcHROYW1lLCBvdXQgdmFyIHByb21wdCkpCiAgICAgICAgICAgIHJldHVybiBTZXJpYWxpemVFcnJvcihpZCwgTWNwRXJyb3JDb2RlLkludmFsaWRQYXJhbXMsICQiUHJvbXB0IG5vdCBmb3VuZDoge3Byb21wdE5hbWV9Iik7CgogICAgICAgIExvZygiTWNwUHJvbXB0R2V0U3RhcnRlZCIsIG5ldyB7IFByb21wdCA9IHByb21wdE5hbWUgfSk7CgogICAgICAgIHRyeQogICAgICAgIHsKICAgICAgICAgICAgdmFyIG1lc3NhZ2VzID0gYXdhaXQgcHJvbXB0LkhhbmRsZXIoYXJndW1lbnRzLCBjdCkuQ29uZmlndXJlQXdhaXQoZmFsc2UpOwogICAgICAgICAgICBMb2coIk1jcFByb21wdEdldENvbXBsZXRlZCIsIG5ldyB7IFByb21wdCA9IHByb21wdE5hbWUsIE1lc3NhZ2VDb3VudCA9IG1lc3NhZ2VzLkNvdW50IH0pOwoKICAgICAgICAgICAgdmFyIHJlc3VsdCA9IG5ldyBKT2JqZWN0IHsgWyJtZXNzYWdlcyJdID0gbWVzc2FnZXMgfTsKICAgICAgICAgICAgaWYgKCFzdHJpbmcuSXNOdWxsT3JXaGl0ZVNwYWNlKHByb21wdC5EZXNjcmlwdGlvbikpCiAgICAgICAgICAgICAgICByZXN1bHRbImRlc2NyaXB0aW9uIl0gPSBwcm9tcHQuRGVzY3JpcHRpb247CgogICAgICAgICAgICByZXR1cm4gU2VyaWFsaXplU3VjY2VzcyhpZCwgcmVzdWx0KTsKICAgICAgICB9CiAgICAgICAgY2F0Y2ggKEV4Y2VwdGlvbiBleCkKICAgICAgICB7CiAgICAgICAgICAgIExvZygiTWNwUHJvbXB0R2V0RXJyb3IiLCBuZXcgeyBQcm9tcHQgPSBwcm9tcHROYW1lLCBFcnJvciA9IGV4Lk1lc3NhZ2UgfSk7CiAgICAgICAgICAgIHJldHVybiBTZXJpYWxpemVFcnJvcihpZCwgTWNwRXJyb3JDb2RlLkludGVybmFsRXJyb3IsIGV4Lk1lc3NhZ2UpOwogICAgICAgIH0KICAgIH0KCiAgICBwcml2YXRlIGFzeW5jIFRhc2s8c3RyaW5nPiBIYW5kbGVUb29sc0NhbGxBc3luYyhKVG9rZW4gaWQsIEpPYmplY3QgcmVxdWVzdCwgQ2FuY2VsbGF0aW9uVG9rZW4gY3QpCiAgICB7CiAgICAgICAgdmFyIHBhcmFtc09iaiA9IHJlcXVlc3RbInBhcmFtcyJdIGFzIEpPYmplY3Q7CiAgICAgICAgdmFyIHRvb2xOYW1lID0gcGFyYW1zT2JqPy5WYWx1ZTxzdHJpbmc+KCJuYW1lIik7CiAgICAgICAgdmFyIGFyZ3VtZW50cyA9IHBhcmFtc09iaj9bImFyZ3VtZW50cyJdIGFzIEpPYmplY3QgPz8gbmV3IEpPYmplY3QoKTsKCiAgICAgICAgaWYgKHN0cmluZy5Jc051bGxPcldoaXRlU3BhY2UodG9vbE5hbWUpKQogICAgICAgICAgICByZXR1cm4gU2VyaWFsaXplRXJyb3IoaWQsIE1jcEVycm9yQ29kZS5JbnZhbGlkUGFyYW1zLCAiVG9vbCBuYW1lIGlzIHJlcXVpcmVkIik7CgogICAgICAgIGlmICghX3Rvb2xzLlRyeUdldFZhbHVlKHRvb2xOYW1lLCBvdXQgdmFyIHRvb2wpKQogICAgICAgICAgICByZXR1cm4gU2VyaWFsaXplRXJyb3IoaWQsIE1jcEVycm9yQ29kZS5JbnZhbGlkUGFyYW1zLCAkIlVua25vd24gdG9vbDoge3Rvb2xOYW1lfSIpOwoKICAgICAgICBMb2coIk1jcFRvb2xDYWxsU3RhcnRlZCIsIG5ldyB7IFRvb2wgPSB0b29sTmFtZSB9KTsKCiAgICAgICAgdHJ5CiAgICAgICAgewogICAgICAgICAgICB2YXIgcmVzdWx0ID0gYXdhaXQgdG9vbC5IYW5kbGVyKGFyZ3VtZW50cywgY3QpLkNvbmZpZ3VyZUF3YWl0KGZhbHNlKTsKCiAgICAgICAgICAgIEpPYmplY3QgY2FsbFJlc3VsdDsKCiAgICAgICAgICAgIC8vIFN1cHBvcnQgcHJlLWZvcm1hdHRlZCBNQ1AgdG9vbCByZXN1bHRzIHdpdGggcmljaCBjb250ZW50IHR5cGVzCiAgICAgICAgICAgIC8vIChpbWFnZSwgYXVkaW8sIHJlc291cmNlLCBvciBtaXhlZCBjb250ZW50IGFycmF5cykuCiAgICAgICAgICAgIC8vIElmIHRoZSBoYW5kbGVyIHJldHVybnMgeyAiY29udGVudCI6IFsgeyAidHlwZSI6ICIuLi4iIH0gXSwgLi4uIH0sCiAgICAgICAgICAgIC8vIHBhc3MgaXQgdGhyb3VnaCBkaXJlY3RseSBpbnN0ZWFkIG9mIHdyYXBwaW5nIGluIHRleHQuCiAgICAgICAgICAgIGlmIChyZXN1bHQgaXMgSk9iamVjdCBqb2JqICYmIGpvYmpbImNvbnRlbnQiXSBpcyBKQXJyYXkgY29udGVudEFycmF5CiAgICAgICAgICAgICAgICAmJiBjb250ZW50QXJyYXkuQ291bnQgPiAwICYmIGNvbnRlbnRBcnJheVswXT9bInR5cGUiXSAhPSBudWxsKQogICAgICAgICAgICB7CiAgICAgICAgICAgICAgICBjYWxsUmVzdWx0ID0gbmV3IEpPYmplY3QKICAgICAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgICAgICBbImNvbnRlbnQiXSA9IGNvbnRlbnRBcnJheSwKICAgICAgICAgICAgICAgICAgICBbImlzRXJyb3IiXSA9IGpvYmouVmFsdWU8Ym9vbD8+KCJpc0Vycm9yIikgPz8gZmFsc2UKICAgICAgICAgICAgICAgIH07CiAgICAgICAgICAgICAgICBpZiAoam9ialsic3RydWN0dXJlZENvbnRlbnQiXSBpcyBKT2JqZWN0IHN0cnVjdHVyZWQpCiAgICAgICAgICAgICAgICAgICAgY2FsbFJlc3VsdFsic3RydWN0dXJlZENvbnRlbnQiXSA9IHN0cnVjdHVyZWQ7CiAgICAgICAgICAgIH0KICAgICAgICAgICAgZWxzZQogICAgICAgICAgICB7CiAgICAgICAgICAgICAgICBzdHJpbmcgdGV4dDsKICAgICAgICAgICAgICAgIGlmIChyZXN1bHQgaXMgSk9iamVjdCBwbGFpbk9iaikKICAgICAgICAgICAgICAgICAgICB0ZXh0ID0gcGxhaW5PYmouVG9TdHJpbmcoTmV3dG9uc29mdC5Kc29uLkZvcm1hdHRpbmcuSW5kZW50ZWQpOwogICAgICAgICAgICAgICAgZWxzZSBpZiAocmVzdWx0IGlzIHN0cmluZyBzKQogICAgICAgICAgICAgICAgICAgIHRleHQgPSBzOwogICAgICAgICAgICAgICAgZWxzZSBpZiAocmVzdWx0ID09IG51bGwpCiAgICAgICAgICAgICAgICAgICAgdGV4dCA9ICJ7fSI7CiAgICAgICAgICAgICAgICBlbHNlCiAgICAgICAgICAgICAgICAgICAgdGV4dCA9IEpzb25Db252ZXJ0LlNlcmlhbGl6ZU9iamVjdChyZXN1bHQsIE5ld3RvbnNvZnQuSnNvbi5Gb3JtYXR0aW5nLkluZGVudGVkKTsKCiAgICAgICAgICAgICAgICBjYWxsUmVzdWx0ID0gbmV3IEpPYmplY3QKICAgICAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgICAgICBbImNvbnRlbnQiXSA9IG5ldyBKQXJyYXkgeyBuZXcgSk9iamVjdCB7IFsidHlwZSJdID0gInRleHQiLCBbInRleHQiXSA9IHRleHQgfSB9LAogICAgICAgICAgICAgICAgICAgIFsiaXNFcnJvciJdID0gZmFsc2UKICAgICAgICAgICAgICAgIH07CiAgICAgICAgICAgIH0KCiAgICAgICAgICAgIExvZygiTWNwVG9vbENhbGxDb21wbGV0ZWQiLCBuZXcgeyBUb29sID0gdG9vbE5hbWUsIElzRXJyb3IgPSBjYWxsUmVzdWx0LlZhbHVlPGJvb2w+KCJpc0Vycm9yIikgfSk7CiAgICAgICAgICAgIHJldHVybiBTZXJpYWxpemVTdWNjZXNzKGlkLCBjYWxsUmVzdWx0KTsKICAgICAgICB9CiAgICAgICAgY2F0Y2ggKEFyZ3VtZW50RXhjZXB0aW9uIGV4KQogICAgICAgIHsKICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIG5ldyBKT2JqZWN0CiAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgIFsiY29udGVudCJdID0gbmV3IEpBcnJheQogICAgICAgICAgICAgICAgewogICAgICAgICAgICAgICAgICAgIG5ldyBKT2JqZWN0IHsgWyJ0eXBlIl0gPSAidGV4dCIsIFsidGV4dCJdID0gJCJJbnZhbGlkIGFyZ3VtZW50czoge2V4Lk1lc3NhZ2V9IiB9CiAgICAgICAgICAgICAgICB9LAogICAgICAgICAgICAgICAgWyJpc0Vycm9yIl0gPSB0cnVlCiAgICAgICAgICAgIH0pOwogICAgICAgIH0KICAgICAgICBjYXRjaCAoTWNwRXhjZXB0aW9uIGV4KQogICAgICAgIHsKICAgICAgICAgICAgcmV0dXJuIFNlcmlhbGl6ZVN1Y2Nlc3MoaWQsIG5ldyBKT2JqZWN0CiAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgIFsiY29udGVudCJdID0gbmV3IEpBcnJheQogICAgICAgICAgICAgICAgewogICAgICAgICAgICAgICAgICAgIG5ldyBKT2JqZWN0IHsgWyJ0eXBlIl0gPSAidGV4dCIsIFsidGV4dCJdID0gJCJUb29sIGVycm9yOiB7ZXguTWVzc2FnZX0iIH0KICAgICAgICAgICAgICAgIH0sCiAgICAgICAgICAgICAgICBbImlzRXJyb3IiXSA9IHRydWUKICAgICAgICAgICAgfSk7CiAgICAgICAgfQogICAgICAgIGNhdGNoIChFeGNlcHRpb24gZXgpCiAgICAgICAgewogICAgICAgICAgICBMb2coIk1jcFRvb2xDYWxsRXJyb3IiLCBuZXcgeyBUb29sID0gdG9vbE5hbWUsIEVycm9yID0gZXguTWVzc2FnZSB9KTsKCiAgICAgICAgICAgIHJldHVybiBTZXJpYWxpemVTdWNjZXNzKGlkLCBuZXcgSk9iamVjdAogICAgICAgICAgICB7CiAgICAgICAgICAgICAgICBbImNvbnRlbnQiXSA9IG5ldyBKQXJyYXkKICAgICAgICAgICAgICAgIHsKICAgICAgICAgICAgICAgICAgICBuZXcgSk9iamVjdCB7IFsidHlwZSJdID0gInRleHQiLCBbInRleHQiXSA9ICQiVG9vbCBleGVjdXRpb24gZmFpbGVkOiB7ZXguTWVzc2FnZX0iIH0KICAgICAgICAgICAgICAgIH0sCiAgICAgICAgICAgICAgICBbImlzRXJyb3IiXSA9IHRydWUKICAgICAgICAgICAgfSk7CiAgICAgICAgfQogICAgfQoKICAgIC8vIOKUgOKUgCBDb250ZW50IEhlbHBlcnMg4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSA4pSACiAgICAvLwogICAgLy8gICAgVXNlIHRoZXNlIHRvIGJ1aWxkIHJpY2ggdG9vbCByZXN1bHRzIHdpdGggaW1hZ2UsIGF1ZGlvLCBvciByZXNvdXJjZQogICAgLy8gICAgY29udGVudC4gUmV0dXJuIE1jcFJlcXVlc3RIYW5kbGVyLlRvb2xSZXN1bHQoLi4uKSBmcm9tIHlvdXIgaGFuZGxlcgogICAgLy8gICAgdG8gYnlwYXNzIGF1dG9tYXRpYyB0ZXh0IHdyYXBwaW5nLgogICAgLy8KCiAgICAvLy8gPHN1bW1hcnk+Q3JlYXRlIGEgdGV4dCBjb250ZW50IGl0ZW0uPC9zdW1tYXJ5PgogICAgcHVibGljIHN0YXRpYyBKT2JqZWN0IFRleHRDb250ZW50KHN0cmluZyB0ZXh0KSA9PgogICAgICAgIG5ldyBKT2JqZWN0IHsgWyJ0eXBlIl0gPSAidGV4dCIsIFsidGV4dCJdID0gdGV4dCB9OwoKICAgIC8vLyA8c3VtbWFyeT5DcmVhdGUgYW4gaW1hZ2UgY29udGVudCBpdGVtIChiYXNlNjQtZW5jb2RlZCkuPC9zdW1tYXJ5PgogICAgcHVibGljIHN0YXRpYyBKT2JqZWN0IEltYWdlQ29udGVudChzdHJpbmcgYmFzZTY0RGF0YSwgc3RyaW5nIG1pbWVUeXBlKSA9PgogICAgICAgIG5ldyBKT2JqZWN0IHsgWyJ0eXBlIl0gPSAiaW1hZ2UiLCBbImRhdGEiXSA9IGJhc2U2NERhdGEsIFsibWltZVR5cGUiXSA9IG1pbWVUeXBlIH07CgogICAgLy8vIDxzdW1tYXJ5PkNyZWF0ZSBhbiBhdWRpbyBjb250ZW50IGl0ZW0gKGJhc2U2NC1lbmNvZGVkKS48L3N1bW1hcnk+CiAgICBwdWJsaWMgc3RhdGljIEpPYmplY3QgQXVkaW9Db250ZW50KHN0cmluZyBiYXNlNjREYXRhLCBzdHJpbmcgbWltZVR5cGUpID0+CiAgICAgICAgbmV3IEpPYmplY3QgeyBbInR5cGUiXSA9ICJhdWRpbyIsIFsiZGF0YSJdID0gYmFzZTY0RGF0YSwgWyJtaW1lVHlwZSJdID0gbWltZVR5cGUgfTsKCiAgICAvLy8gPHN1bW1hcnk+Q3JlYXRlIGFuIGVtYmVkZGVkIHJlc291cmNlIGNvbnRlbnQgaXRlbS48L3N1bW1hcnk+CiAgICBwdWJsaWMgc3RhdGljIEpPYmplY3QgUmVzb3VyY2VDb250ZW50KHN0cmluZyB1cmksIHN0cmluZyB0ZXh0LCBzdHJpbmcgbWltZVR5cGUgPSAidGV4dC9wbGFpbiIpID0+CiAgICAgICAgbmV3IEpPYmplY3QKICAgICAgICB7CiAgICAgICAgICAgIFsidHlwZSJdID0gInJlc291cmNlIiwKICAgICAgICAgICAgWyJyZXNvdXJjZSJdID0gbmV3IEpPYmplY3QgeyBbInVyaSJdID0gdXJpLCBbInRleHQiXSA9IHRleHQsIFsibWltZVR5cGUiXSA9IG1pbWVUeXBlIH0KICAgICAgICB9OwoKICAgIC8vLyA8c3VtbWFyeT4KICAgIC8vLyBCdWlsZCBhIHByZS1mb3JtYXR0ZWQgdG9vbCByZXN1bHQgd2l0aCBtaXhlZCBjb250ZW50IHR5cGVzLgogICAgLy8vIFJldHVybiB0aGlzIGZyb20gYSB0b29sIGhhbmRsZXIgdG8gYnlwYXNzIGF1dG9tYXRpYyB0ZXh0IHdyYXBwaW5nLgogICAgLy8vIDwvc3VtbWFyeT4KICAgIHB1YmxpYyBzdGF0aWMgSk9iamVjdCBUb29sUmVzdWx0KEpBcnJheSBjb250ZW50LCBKT2JqZWN0IHN0cnVjdHVyZWRDb250ZW50ID0gbnVsbCwgYm9vbCBpc0Vycm9yID0gZmFsc2UpCiAgICB7CiAgICAgICAgdmFyIHJlc3VsdCA9IG5ldyBKT2JqZWN0IHsgWyJjb250ZW50Il0gPSBjb250ZW50LCBbImlzRXJyb3IiXSA9IGlzRXJyb3IgfTsKICAgICAgICBpZiAoc3RydWN0dXJlZENvbnRlbnQgIT0gbnVsbCkgcmVzdWx0WyJzdHJ1Y3R1cmVkQ29udGVudCJdID0gc3RydWN0dXJlZENvbnRlbnQ7CiAgICAgICAgcmV0dXJuIHJlc3VsdDsKICAgIH0KCiAgICAvLyDilIDilIAgSlNPTi1SUEMgU2VyaWFsaXphdGlvbiDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIDilIAKCiAgICBwcml2YXRlIHN0cmluZyBTZXJpYWxpemVTdWNjZXNzKEpUb2tlbiBpZCwgSk9iamVjdCByZXN1bHQpCiAgICB7CiAgICAgICAgcmV0dXJuIG5ldyBKT2JqZWN0CiAgICAgICAgewogICAgICAgICAgICBbImpzb25ycGMiXSA9ICIyLjAiLAogICAgICAgICAgICBbImlkIl0gPSBpZCwKICAgICAgICAgICAgWyJyZXN1bHQiXSA9IHJlc3VsdAogICAgICAgIH0uVG9TdHJpbmcoTmV3dG9uc29mdC5Kc29uLkZvcm1hdHRpbmcuTm9uZSk7CiAgICB9CgogICAgcHJpdmF0ZSBzdHJpbmcgU2VyaWFsaXplRXJyb3IoSlRva2VuIGlkLCBNY3BFcnJvckNvZGUgY29kZSwgc3RyaW5nIG1lc3NhZ2UsIHN0cmluZyBkYXRhID0gbnVsbCkKICAgIHsKICAgICAgICByZXR1cm4gU2VyaWFsaXplRXJyb3IoaWQsIChpbnQpY29kZSwgbWVzc2FnZSwgZGF0YSk7CiAgICB9CgogICAgcHJpdmF0ZSBzdHJpbmcgU2VyaWFsaXplRXJyb3IoSlRva2VuIGlkLCBpbnQgY29kZSwgc3RyaW5nIG1lc3NhZ2UsIHN0cmluZyBkYXRhID0gbnVsbCkKICAgIHsKICAgICAgICB2YXIgZXJyb3IgPSBuZXcgSk9iamVjdAogICAgICAgIHsKICAgICAgICAgICAgWyJjb2RlIl0gPSBjb2RlLAogICAgICAgICAgICBbIm1lc3NhZ2UiXSA9IG1lc3NhZ2UKICAgICAgICB9OwogICAgICAgIGlmICghc3RyaW5nLklzTnVsbE9yV2hpdGVTcGFjZShkYXRhKSkKICAgICAgICAgICAgZXJyb3JbImRhdGEiXSA9IGRhdGE7CgogICAgICAgIHJldHVybiBuZXcgSk9iamVjdAogICAgICAgIHsKICAgICAgICAgICAgWyJqc29ucnBjIl0gPSAiMi4wIiwKICAgICAgICAgICAgWyJpZCJdID0gaWQsCiAgICAgICAgICAgIFsiZXJyb3IiXSA9IGVycm9yCiAgICAgICAgfS5Ub1N0cmluZyhOZXd0b25zb2Z0Lkpzb24uRm9ybWF0dGluZy5Ob25lKTsKICAgIH0KCiAgICBwcml2YXRlIHZvaWQgTG9nKHN0cmluZyBldmVudE5hbWUsIG9iamVjdCBkYXRhKQogICAgewogICAgICAgIE9uTG9nPy5JbnZva2UoZXZlbnROYW1lLCBkYXRhKTsKICAgIH0KfQo="
_MCP_MOD_CACHE = {"mod": None}


def _mcp_gen_module():
    """Load the embedded generator into an isolated module namespace, with the
    frozen C# framework injected in place of its on-disk read. Cached."""
    if _MCP_MOD_CACHE["mod"] is not None:
        return _MCP_MOD_CACHE["mod"]
    import types as _types
    src = _b64.b64decode(_MCP_GEN_B64).decode("utf-8")
    fw = _b64.b64decode(_MCP_FRAMEWORK_B64).decode("utf-8")
    # Replace the on-disk framework read with the embedded constant.
    src = src.replace(
        'FRAMEWORK_PATH = Path(__file__).with_name("mcp_framework.cs")',
        '_EMBEDDED_FRAMEWORK = ' + repr(fw) + '\nFRAMEWORK_PATH = None')
    src = src.replace(
        'framework = FRAMEWORK_PATH.read_text(encoding="utf-8")',
        'framework = _EMBEDDED_FRAMEWORK')
    mod = _types.ModuleType("_mcs_new_shape_embedded")
    exec(compile(src, "_mcs_new_shape_embedded", "exec"), mod.__dict__)
    _MCP_MOD_CACHE["mod"] = mod
    return mod


class _McpShapeEngine(_EngineBase):
    """NEW Copilot Studio experience (BlastBox two-solution MCP shape): from a
    directory of quality-contract agent.py files, generate ONE inline-MCP
    connectors solution + ONE new-generation agents solution (cliagent parent +
    ConnectedAgentTool child, each agent.py a Python skill bundle), then deploy
    connectors -> agents -> finalize (PublishAllXml + PvaPublish children-first)
    with publish VERIFICATION (publishedon must flip; a PvaPublish 200 alone is
    not proof on provisioning-slow envs).

    Hardening baked into the embedded generator (proven into kodyd365 2026-07):
      * parents born channel-less (channels: []) — a Teams channel entry wedges
        bots in PVA provisioning forever when that service degrades;
      * connector Description clamped to 256 chars, bot/botcomponent schemanames
        clamped to 100 (deterministic uuid5 tails) — long LLM-authored names
        otherwise fail the import;
      * thin skills (data lives only in the MCP connector).

    actions:
      help                         this text
      generate  agent_dir= suite= [suite_display=] [prefix=fsi] [out_dir=]
                                   -> write both solution zips + MANUAL_STEPS.html
                                      + EVALUATION.csv + manifest.json. NO deploy.
      deploy    (generate args) + environment= [creds...] confirm=true
                                   -> generate, then import + publish into Dataverse.
      verify    environment= schema_or_prefix= [creds...]
                                   -> report each bot's publishedon + provisioning.
    Creds: kwargs (client_id/client_secret/tenant_id) else local.settings.json
    (Values.DYNAMICS_365_*) else env. `deploy` is DESTRUCTIVE -> confirm=true.
    """

    def __init__(self):
        self.name = "McpShapeEngine"

    # ---- creds / dataverse helpers (self-contained; no external deps) ----
    def _creds(self, kwargs):
        cid = kwargs.get("client_id")
        sec = kwargs.get("client_secret")
        tid = kwargs.get("tenant_id")
        res = kwargs.get("environment") or kwargs.get("resource")
        if not (cid and sec and tid):
            for p in (kwargs.get("settings_path"), "local.settings.json",
                      os.path.expanduser("~/.rapp_deploy_settings.json")):
                if p and os.path.exists(p):
                    try:
                        v = json.load(open(p)).get("Values", {})
                    except Exception:
                        continue
                    cid = cid or v.get("DYNAMICS_365_CLIENT_ID")
                    sec = sec or v.get("DYNAMICS_365_CLIENT_SECRET")
                    tid = tid or v.get("DYNAMICS_365_TENANT_ID")
                    res = res or v.get("DYNAMICS_365_RESOURCE")
                    if cid and sec and tid:
                        break
        cid = cid or os.environ.get("DYNAMICS_365_CLIENT_ID")
        sec = sec or os.environ.get("DYNAMICS_365_CLIENT_SECRET")
        tid = tid or os.environ.get("DYNAMICS_365_TENANT_ID")
        res = res or os.environ.get("DYNAMICS_365_RESOURCE")
        return cid, sec, tid, res

    def _token(self, cid, sec, tid, res):
        body = urllib.parse.urlencode({
            "client_id": cid, "client_secret": sec,
            "grant_type": "client_credentials",
            "scope": res.rstrip("/") + "/.default"}).encode()
        r = urllib.request.urlopen(urllib.request.Request(
            "https://login.microsoftonline.com/%s/oauth2/v2.0/token" % tid,
            data=body), timeout=60)
        return json.loads(r.read())["access_token"]

    def _dv(self, res, tok, path, method="GET", data=None):
        req = urllib.request.Request(
            res.rstrip("/") + "/api/data/v9.2/" + path,
            headers={"Authorization": "Bearer " + tok,
                     "Content-Type": "application/json",
                     "OData-MaxVersion": "4.0", "OData-Version": "4.0",
                     "Accept": "application/json"},
            method=method, data=(json.dumps(data).encode() if data is not None else None))
        try:
            r = urllib.request.urlopen(req, timeout=120)
            raw = r.read()
            return r.status, (json.loads(raw) if raw else None)
        except urllib.error.HTTPError as e:
            return e.code, {"error": e.read().decode()[:600]}

    def _import(self, res, tok, zip_path, label):
        b64 = _b64.b64encode(Path(zip_path).read_bytes()).decode()
        code, r = self._dv(res, tok, "ImportSolutionAsync", "POST", {
            "OverwriteUnmanagedCustomizations": True,
            "PublishWorkflows": False, "CustomizationFile": b64,
            "ImportJobId": str(uuid.uuid4())})
        if code not in (200, 204) or not (r or {}).get("AsyncOperationId"):
            msg = str((r or {}).get("error") or r)[:400]
            if "duplicate" in msg.lower():
                return "duplicate"
            raise RuntimeError("%s import submit failed (%s): %s" % (label, code, msg))
        op = r["AsyncOperationId"]
        for _ in range(90):
            time.sleep(6)
            _c, job = self._dv(res, tok, "asyncoperations(%s)?$select=statuscode,message" % op)
            sc = (job or {}).get("statuscode")
            if sc == 30:
                return "succeeded"
            if sc in (31, 32):
                m = str((job or {}).get("message"))[:400]
                if "duplicate" in m.lower():
                    return "duplicate"
                raise RuntimeError("%s import failed: %s" % (label, m))
        raise RuntimeError("%s import timed out" % label)

    def _publish_and_verify(self, res, tok, bot_schemas):
        steps = []
        c, _ = self._dv(res, tok, "PublishAllXml", "POST", {})
        steps.append({"step": "PublishAllXml", "status": str(c)})
        for schema in [x for x in (bot_schemas or []) if x]:
            _c, rows = self._dv(res, tok, "bots?$select=botid&$filter=schemaname eq '%s'"
                                % urllib.parse.quote(schema))
            vals = (rows or {}).get("value") or []
            if not vals:
                steps.append({"step": "PvaPublish " + schema, "status": "bot not found"})
                continue
            bid = vals[0]["botid"]
            pc, _ = self._dv(res, tok, "bots(%s)/Microsoft.Dynamics.CRM.PvaPublish" % bid, "POST", {})
            published = False
            for _ in range(30):  # up to ~5 min: slow envs provision for minutes
                time.sleep(10)
                _c2, brow = self._dv(res, tok, "bots(%s)?$select=publishedon" % bid)
                if (brow or {}).get("publishedon"):
                    published = True
                    break
            steps.append({"step": "PvaPublish " + schema,
                          "status": ("%s published" % pc) if published
                          else "%s NOT published (still provisioning)" % pc})
        return steps

    # ---- actions ----
    def run(self, action="help", **kwargs):
        a = str(action or "help").strip().lower()
        if a in ("help", "", "usage"):
            return self.__doc__
        gen = _mcp_gen_module()
        if a in ("generate", "package", "build"):
            return self._generate(gen, kwargs)
        if a in ("deploy", "import"):
            return self._deploy(gen, kwargs)
        if a == "verify":
            return self._verify(kwargs)
        return "McpShapeEngine: unknown action '%s' (help|generate|deploy|verify)" % action

    def _generate(self, gen, kwargs):
        agent_dir = kwargs.get("agent_dir") or kwargs.get("input_dir")
        suite = kwargs.get("suite") or kwargs.get("swarm_name")
        if not agent_dir or not suite:
            return "McpShapeEngine.generate needs agent_dir= and suite="
        suite = re.sub(r"[^A-Za-z0-9]", "", str(suite)) or "Suite"
        out_dir = kwargs.get("out_dir") or _tempfile.mkdtemp(prefix="mcp_" + suite + "_")
        man = gen.generate_suite(
            agent_dir, suite, kwargs.get("suite_display") or suite, out_dir,
            prefix=(kwargs.get("prefix") or "fsi"),
            child_split=kwargs.get("child_agents"),
            skills=(kwargs.get("skills") or "thin"))
        return {"status": "generated", "out_dir": out_dir,
                "solutions": [s["zip"] for s in man["solutions"]],
                "bot_schemas": [man["agents"]["parent"]]
                + ([man["agents"]["child"]] if man["agents"].get("child") else []),
                "manual_step": man["manual_step"],
                "artifacts": ["MANUAL_STEPS.html", "EVALUATION.csv", "manifest.json"]}

    def _deploy(self, gen, kwargs):
        if str(kwargs.get("confirm")).lower() not in ("true", "1", "yes"):
            return ("REFUSED (destructive): engine=mcp action=deploy imports into "
                    "Dataverse. Re-run with confirm=true.")
        cid, sec, tid, res = self._creds(kwargs)
        if not (cid and sec and tid and res):
            return "McpShapeEngine.deploy needs environment= + client_id/secret/tenant_id (or local.settings.json)."
        g = self._generate(gen, kwargs)
        if not isinstance(g, dict):
            return g
        out = Path(g["out_dir"])
        suite = re.sub(r"[^A-Za-z0-9]", "", str(kwargs.get("suite") or kwargs.get("swarm_name")))
        conn_zip = out / ("%sMcpConnectors_1_0_0_1.zip" % suite)
        ag_zip = out / ("%sMcpAgents_1_0_0_1.zip" % suite)
        tok = self._token(cid, sec, tid, res)
        result = {"status": "deployed", "environment": res, "out_dir": str(out),
                  "bot_schemas": g["bot_schemas"], "steps": []}
        result["steps"].append({"step": "import connectors",
                                "status": self._import(res, tok, conn_zip, "connectors")})
        result["steps"].append({"step": "import agents",
                                "status": self._import(res, tok, ag_zip, "agents")})
        result["steps"].extend(self._publish_and_verify(res, tok, g["bot_schemas"]))
        result["manual_step"] = g["manual_step"]
        result["publish_verified"] = all(
            "NOT published" not in s["status"] for s in result["steps"]
            if s["step"].startswith("PvaPublish"))
        return result

    def _verify(self, kwargs):
        cid, sec, tid, res = self._creds(kwargs)
        needle = re.sub(r"[^a-z0-9]", "", str(
            kwargs.get("schema_or_prefix") or kwargs.get("suite") or "").lower())
        if not (cid and sec and tid and res and needle):
            return "McpShapeEngine.verify needs environment= + schema_or_prefix= (+ creds)."
        tok = self._token(cid, sec, tid, res)
        _c, rows = self._dv(res, tok, "bots?$select=name,schemaname,publishedon&$filter="
                            + urllib.parse.quote("contains(schemaname,'%s')" % needle))
        out = []
        for b in (rows or {}).get("value", []):
            out.append({"schemaname": b["schemaname"], "name": b.get("name"),
                        "publishedon": b.get("publishedon"),
                        "published": bool(b.get("publishedon"))})
        return {"environment": res, "match": needle, "bots": out}


# ============================================================================
# Unified dispatcher
# ============================================================================
class CopilotStudioDeployAgent(BasicAgent):
    """One deploy surface for pushing Copilot Studio bundles into Dataverse.

    engine=
      "rest" (default) -> service-principal OAuth + POST ImportSolutionAsync (REST).
                          actions: auth_test, inspect_env, package, plan_deploy, deploy, one_shot
                          Reads local.settings.json for creds. `deploy` is DESTRUCTIVE (confirm=true).
      "pac"            -> AIBAST analyzer->normalizer->wrapper_generator + `pac solution import`.
                          actions: scan, pipeline, analyze, normalize, package, deploy
                          End-to-end RAPP brainstem agents/ dir -> deployed CS native agent (OOTB CDS only).
      "factory"        -> quality-gated agent.py -> RAPP pipeline chain: preflight (rich
                          SYNTHETIC_DATA demo seeds auto-injected into a prepped copy,
                          explicit Dataverse binding, connector-hygiene warnings), then
                          MVP -> LIVE+Demo twins -> import -> flow activation checks ->
                          publish -> runtime probe. modes: check (report only), scaffold
                          (generate a quality agent.py template). Needs RAPP_PIPELINE_URL
                          (or pipeline_url=) + Dataverse creds (SP file / az login / token).
    All other kwargs pass through to the selected engine unchanged.
    """

    def __init__(self):
        self.name = "CopilotStudioDeploy"
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "engine": {"type": "string", "enum": ["rest", "pac", "factory", "mcp", "help"],
                                "description": "rest = REST ImportSolutionAsync (service principal); pac = pac-CLI end-to-end pipeline; factory = quality-gated agent.py -> RAPP pipeline chain (SYNTHETIC_DATA seeds, connector hygiene, verified deploy; modes check/scaffold); mcp = NEW Copilot Studio experience (BlastBox two-solution MCP shape: inline-MCP connector + new-generation cliagent parent/connected child, channel-less, publish-verified). actions generate|deploy|verify."},
                    "action": {"type": "string", "description": "rest: auth_test|inspect_env|package|plan_deploy|deploy|one_shot ; pac: scan|pipeline|analyze|normalize|package|deploy."},
                    "swarm_name": {"type": "string", "description": "Swarm/agent set to package + deploy."},
                    "forge_dir": {"type": "string", "description": "rest engine: directory of forge output YAMLs to package."},
                    "package_zip": {"type": "string", "description": "rest engine: path to a prebuilt .solution.zip."},
                    "confirm": {"type": "boolean", "description": "Required true for the DESTRUCTIVE import/deploy step."},
                    "input_path": {"type": "string", "description": "pac engine: brainstem agents/ dir or blueprint."},
                    "output_dir": {"type": "string", "description": "Where to write packaged solution artifacts."},
                    "environment": {"type": "string", "description": "pac engine: target Dataverse environment URL."},
                },
                "required": [],
            },
        }
        super().__init__(self.name, self.metadata)
        self._e_rest = None
        self._e_pac = None
        self._e_factory = None
        self._e_mcp = None

    @property
    def rest(self):
        if self._e_rest is None:
            self._e_rest = _RestDeployEngine()
        return self._e_rest

    @property
    def pac(self):
        if self._e_pac is None:
            self._e_pac = _PacPipelineEngine()
        return self._e_pac

    @property
    def factory(self):
        if self._e_factory is None:
            self._e_factory = CopilotStudioFactoryAgent()
        return self._e_factory

    @property
    def mcp(self):
        if self._e_mcp is None:
            self._e_mcp = _McpShapeEngine()
        return self._e_mcp

    def _help(self, note=""):
        head = (note + "\n\n") if note else ""
        return (head +
                "CopilotStudioDeploy — one deploy surface (assimilates copilot_studio_deploy + rapp2mcs_factory).\n"
                "  engine=rest  action=auth_test|inspect_env|package|plan_deploy|deploy|one_shot  (confirm=true to import)\n"
                "  engine=pac   action=scan|pipeline|analyze|normalize|package|deploy             (pac CLI, OOTB CDS only)\n"
                "  engine=factory  agents=<names> [mode=check|scaffold]  quality-gated RAPP pipeline chain (seeds+hygiene -> twins -> verified deploy)\n"
                "  engine=mcp   action=generate|deploy|verify  agent_dir= suite= [environment= confirm=true]  NEW experience: BlastBox two-solution MCP shape (inline-MCP connector + new-gen connected agents, channel-less, publish-verified)\n"
                "DESTRUCTIVE import steps require confirm=true. All extra kwargs pass through to the chosen engine.")

    def perform(self, engine="help", **kwargs):
        e = str(engine or "help").strip().lower()
        try:
            if e in ("help", "", "usage"):
                return self._help()
            if e in ("rest", "deploy", "dataverse", "import"):
                return self.rest.run(**kwargs)
            if e in ("pac", "pipeline", "mcs"):
                return self.pac.run(**kwargs)
            if e == "factory":
                return self.factory.perform(**kwargs)
            if e in ("mcp", "newshape", "blastbox", "new-shape"):
                return self.mcp.run(**kwargs)
            return self._help("Unknown engine '%s'." % engine)
        except Exception as ex:  # noqa: BLE001
            return "CopilotStudioDeploy[%s] error: %s" % (engine, ex)

if __name__ == "__main__":
    import sys as _sys
    a = CopilotStudioDeployAgent()
    print(a.perform(_sys.argv[1] if len(_sys.argv) > 1 else "help"))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
