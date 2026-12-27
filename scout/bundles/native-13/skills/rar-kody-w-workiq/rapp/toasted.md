---
name: "rar-kody-w-workiq"
description: "Access Microsoft 365 through the official Work IQ CLI. For current Teams status, use operation='teams_live' or operation='fetch' instead of trusting a semantic 'no update' answer. Also supports ask, search_paths, and get_schema."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/workiq", "rar_sha256": "7f6de288bc1e6756834a22d68cf832b987c9d5a28ef3338e658a6948a5b18fab", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.2", "author": "Kody", "tags": ["m365", "microsoft", "email", "calendar", "teams", "sharepoint", "workiq"]}
---

WorkIQ Agent - Microsoft 365 Data Access via work-iq-mcp

This agent provides natural language access to Microsoft 365 data including:
- Emails and conversations
- Calendar meetings and events
- Documents (SharePoint, OneDrive)
- Teams messages and channels
- People and organizational contacts

Prerequisites:
    1. Install workiq CLI: npm install -g @microsoft/workiq
    2. Accept EULA: workiq accept-eula
    3. Authenticate: Run workiq ask once to complete Entra ID login

Usage:
    The agent supports semantic queries and direct Work IQ entity reads.
    Examples:
    - "What emails did I receive from my manager this week?"
    - "What meetings do I have tomorrow?"
    - "Find documents about project planning"
    - operation="teams_live", query="What changed in Teams?"
    - operation="fetch", entity_urls=["/me/chats"]

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "account": {
      "description": "Optional cached Work IQ account email. Leave empty to use the CLI default account.",
      "type": "string"
    },
    "data_type": {
      "description": "Optional filter to search only specific data types. Default is 'all' which searches across all Microsoft 365 data.",
      "enum": [
        "all",
        "email",
        "calendar",
        "documents",
        "teams",
        "people"
      ],
      "type": "string"
    },
    "entity_urls": {
      "description": "Relative Work IQ entity paths for operation='fetch', for example '/me/chats' or '/me/chats/{id}/messages'.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "operation": {
      "default": "auto",
      "description": "Operation to run. 'auto' uses direct Teams entity reads for Teams queries and semantic ask otherwise.",
      "enum": [
        "auto",
        "ask",
        "teams_live",
        "fetch",
        "search_paths",
        "get_schema"
      ],
      "type": "string"
    },
    "query": {
      "description": "The natural language query to search Microsoft 365 data. Examples: 'What emails did I receive from John this week?', 'What meetings do I have tomorrow?', 'Find documents about the Q4 budget', 'What did the team say about the deadline in Teams?'",
      "type": "string"
    },
    "schema_method": {
      "default": "get",
      "description": "Optional schema method filter.",
      "enum": [
        "get",
        "post",
        "patch",
        "delete"
      ],
      "type": "string"
    },
    "schema_path": {
      "description": "Relative Work IQ path for operation='get_schema'.",
      "type": "string"
    },
    "tenant_id": {
      "description": "Legacy compatibility field. Current Work IQ builds select cached identities with the account parameter.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `workiq_agent.py` and embedded as the fenced Python below (sha256 7f6de288bc1e6756…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `workiq_agent.py` first:

```bash
python3 workiq_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 workiq_agent.py   # or on stdin
python3 workiq_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/workiq_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/workiq_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/workiq/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
WorkIQ Agent - Microsoft 365 Data Access via work-iq-mcp

This agent provides natural language access to Microsoft 365 data including:
- Emails and conversations
- Calendar meetings and events
- Documents (SharePoint, OneDrive)
- Teams messages and channels
- People and organizational contacts

Prerequisites:
    1. Install workiq CLI: npm install -g @microsoft/workiq
    2. Accept EULA: workiq accept-eula
    3. Authenticate: Run workiq ask once to complete Entra ID login

Usage:
    The agent supports semantic queries and direct Work IQ entity reads.
    Examples:
    - "What emails did I receive from my manager this week?"
    - "What meetings do I have tomorrow?"
    - "Find documents about project planning"
    - operation="teams_live", query="What changed in Teams?"
    - operation="fetch", entity_urls=["/me/chats"]
"""

import html
import logging
import os
import re
import subprocess
import shutil
import json
import time
from agents.basic_agent import BasicAgent

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/workiq",
    "version": "1.1.2",
    "display_name": "WorkIQ",
    "description": "Queries Microsoft 365 through the official Work IQ CLI, including direct entity reads for live Teams data when semantic ask results are insufficient.",
    "author": "Kody",
    "tags": ["m365", "microsoft", "email", "calendar", "teams", "sharepoint", "workiq"],
    "category": "integrations",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "external_prereqs": [
        "npm install -g @microsoft/workiq",
        "workiq accept-eula",
        "Entra ID login (run `workiq ask` once)",
    ],
    "example_call": "What emails did I receive from my manager this week?",
}



_ANSI_RE = re.compile(r'\x1b(?:\[[0-9;?]*[a-zA-Z]|\][^\x07\x1b]*(?:\x07|\x1b\\))')


def _strip_ansi(text):
    return _ANSI_RE.sub('', text or '')


class WorkIQAgent(BasicAgent):
    def __init__(self):
        self.name = 'WorkIQ'
        self.metadata = {
            "name": self.name,
            "description": (
                "Access Microsoft 365 through the official Work IQ CLI. For "
                "current Teams status, use operation='teams_live' or "
                "operation='fetch' instead of trusting a semantic 'no update' "
                "answer. Also supports ask, search_paths, and get_schema."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": (
                            "The natural language query to search Microsoft 365 data. "
                            "Examples: 'What emails did I receive from John this week?', "
                            "'What meetings do I have tomorrow?', "
                            "'Find documents about the Q4 budget', "
                            "'What did the team say about the deadline in Teams?'"
                        )
                    },
                    "operation": {
                        "type": "string",
                        "enum": [
                            "auto",
                            "ask",
                            "teams_live",
                            "fetch",
                            "search_paths",
                            "get_schema"
                        ],
                        "description": (
                            "Operation to run. 'auto' uses direct Teams entity "
                            "reads for Teams queries and semantic ask otherwise."
                        ),
                        "default": "auto"
                    },
                    "entity_urls": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": (
                            "Relative Work IQ entity paths for operation='fetch', "
                            "for example '/me/chats' or "
                            "'/me/chats/{id}/messages'."
                        )
                    },
                    "schema_path": {
                        "type": "string",
                        "description": (
                            "Relative Work IQ path for operation='get_schema'."
                        )
                    },
                    "schema_method": {
                        "type": "string",
                        "enum": ["get", "post", "patch", "delete"],
                        "description": "Optional schema method filter.",
                        "default": "get"
                    },
                    "account": {
                        "type": "string",
                        "description": (
                            "Optional cached Work IQ account email. Leave empty "
                            "to use the CLI default account."
                        )
                    },
                    "tenant_id": {
                        "type": "string",
                        "description": (
                            "Legacy compatibility field. Current Work IQ builds "
                            "select cached identities with the account parameter."
                        )
                    },
                    "data_type": {
                        "type": "string",
                        "enum": ["all", "email", "calendar", "documents", "teams", "people"],
                        "description": (
                            "Optional filter to search only specific data types. "
                            "Default is 'all' which searches across all Microsoft 365 data."
                        )
                    }
                },
                "required": []
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        """Execute a WorkIQ query against Microsoft 365 data."""
        query = kwargs.get('query', '')
        operation = kwargs.get('operation', 'auto')
        account = kwargs.get('account', '')
        tenant_id = kwargs.get('tenant_id', '')
        data_type = kwargs.get('data_type', 'all')

        if not self._check_workiq_installed():
            return self._get_installation_instructions()

        if tenant_id:
            return (
                "Error: tenant_id is not supported by the current Work IQ CLI. "
                "Use the account parameter to select an explicitly cached "
                "Microsoft 365 identity; the agent will not silently fall back "
                "to a different tenant."
            )

        if operation == 'fetch':
            urls = kwargs.get('entity_urls') or []
            if not urls:
                return "Error: operation='fetch' requires entity_urls."
            return self._execute_entity_fetch(urls, account)

        if operation == 'search_paths':
            if not query:
                return "Error: operation='search_paths' requires query."
            return self._execute_search_paths(query, account)

        if operation == 'get_schema':
            path = kwargs.get('schema_path', '')
            if not path:
                return "Error: operation='get_schema' requires schema_path."
            return self._execute_get_schema(
                path,
                kwargs.get('schema_method', 'get'),
                account,
            )

        if not query:
            return "Error: No query provided. Please specify what information you want to find in Microsoft 365."

        if operation == 'teams_live' or (
            operation == 'auto'
            and data_type == 'teams'
            and re.search(
                r'\b(live|latest|current|recent|update|status|changed)\b',
                query,
                re.I,
            )
        ):
            return self._execute_live_teams_query(query, account)

        enhanced_query = self._build_enhanced_query(query, data_type)
        return self._execute_workiq_query(enhanced_query, account)

    def _check_workiq_installed(self):
        """Check if the workiq CLI is installed and available."""
        import sys as _sys
        if shutil.which('workiq'):
            return True
        if _sys.platform == 'win32':
            appdata_cmd = os.path.join(os.path.expanduser("~"), "AppData", "Roaming", "npm", "workiq.CMD")
            if os.path.isfile(appdata_cmd):
                return True
        if shutil.which('npx'):
            return True
        return False

    def _get_installation_instructions(self):
        """Return instructions for installing workiq."""
        return (
            "**WorkIQ CLI not found.** To use this agent, please install the WorkIQ CLI:\n\n"
            "**Option 1 - Global installation:**\n"
            "```bash\n"
            "npm install -g @microsoft/workiq\n"
            "workiq accept-eula\n"
            "```\n\n"
            "**Option 2 - Use without installation (via npx):**\n"
            "```bash\n"
            "npx -y @microsoft/workiq accept-eula\n"
            "```\n\n"
            "After installation, run `workiq ask 'test query'` once to complete Entra ID authentication."
            "\n\nOfficial source: https://github.com/microsoft/work-iq"
        )

    def _build_enhanced_query(self, query, data_type):
        """Build an enhanced query with data type context."""
        if data_type == 'all':
            return query

        context_hints = {
            'email': f"In my emails: {query}",
            'calendar': f"In my calendar/meetings: {query}",
            'documents': f"In my documents (SharePoint/OneDrive): {query}",
            'teams': f"In Teams messages: {query}",
            'people': f"About people/contacts: {query}"
        }

        return context_hints.get(data_type, query)

    def _command_prefix(self):
        """Resolve the official Work IQ CLI or its npx fallback."""
        import sys as _sys
        workiq_path = shutil.which('workiq')
        if not workiq_path and _sys.platform == 'win32':
            candidate = os.path.join(
                os.path.expanduser("~"),
                "AppData",
                "Roaming",
                "npm",
                "workiq.CMD",
            )
            if os.path.isfile(candidate):
                workiq_path = candidate
        return [workiq_path] if workiq_path else [
            'npx',
            '-y',
            '@microsoft/workiq',
        ]

    def _run_cli(self, args, account='', timeout=180, retries=1):
        """Run an official Work IQ command with bounded transient retries."""
        command = self._command_prefix() + list(args)
        if account:
            command.extend(['--account', account])
        last_output = ''
        for attempt in range(max(1, retries)):
            try:
                result = subprocess.run(
                    command,
                    capture_output=True,
                    text=True,
                    timeout=timeout,
                    shell=False,
                )
            except subprocess.TimeoutExpired as exc:
                if attempt + 1 == retries:
                    raise RuntimeError(
                        f"Work IQ command timed out after {timeout} seconds"
                    ) from exc
                time.sleep(2 ** attempt)
                continue
            output = _strip_ansi(result.stdout or result.stderr).strip()
            last_output = output
            if result.returncode == 0 and output:
                return output
            retryable = any(
                token in output.lower()
                for token in ('internal error', 'internalservererror', 'temporar')
            )
            if not retryable or attempt + 1 == retries:
                raise RuntimeError(output or 'Work IQ returned no content')
            time.sleep(2 ** attempt)
        raise RuntimeError(last_output or 'Work IQ command failed')

    def _fetch_json(self, entity_url, account=''):
        """Fetch one Work IQ entity and reject success-shaped error envelopes."""
        last_error = None
        for attempt in range(3):
            output = self._run_cli(
                ['fetch', '-u', entity_url],
                account,
                timeout=180,
            )
            try:
                value = json.loads(output)
            except json.JSONDecodeError as exc:
                raise RuntimeError(
                    f"Work IQ returned invalid JSON for {entity_url}"
                ) from exc
            if isinstance(value, dict) and 'results' in value:
                rows = value.get('results') or []
                first = rows[0] if rows else {}
                status = int(first.get('statusCode') or 500)
                if status < 400:
                    value = first.get('data') or {}
                else:
                    error = first.get('error')
                    last_error = (
                        f"Work IQ fetch failed for {entity_url}: "
                        f"{json.dumps(error)}"
                    )
                    retryable = (
                        status in (408, 429)
                        or status >= 500
                        or 'internal' in str(error).lower()
                        or 'temporar' in str(error).lower()
                    )
                    if not retryable:
                        raise RuntimeError(last_error)
                    value = None
            if isinstance(value, dict):
                return value
            if attempt < 2:
                time.sleep(2 ** attempt)
        raise RuntimeError(last_error or f"Work IQ fetch failed for {entity_url}")

    def _execute_workiq_query(self, query, account=''):
        """Execute a semantic Work IQ query."""
        try:
            logging.info("WorkIQ Agent executing semantic ask: %s...", query[:100])
            output = self._run_cli(
                ['ask', '--json', '-q', query],
                account,
                timeout=420,
            )
            try:
                value = json.loads(output)
            except json.JSONDecodeError:
                return self._format_output(output)
            if value.get('isError'):
                return f"Error querying Microsoft 365: {value.get('response')}"
            response = str(value.get('response') or '').strip()
            if not response:
                return (
                    "No source-backed semantic result was returned. For live "
                    "Teams status, use operation='teams_live' or 'fetch'."
                )
            return self._format_output(response)
        except FileNotFoundError:
            return self._get_installation_instructions()
        except Exception as exc:
            logging.error("WorkIQ Agent error: %s", exc)
            return f"Error executing Work IQ query: {exc}"

    def _execute_entity_fetch(self, entity_urls, account=''):
        """Fetch exact Microsoft 365 entities through Work IQ."""
        try:
            results = []
            for entity_url in entity_urls:
                if not isinstance(entity_url, str) or not entity_url.startswith('/'):
                    return "Error: Work IQ entity URLs must be relative paths beginning with '/'."
                results.append({
                    'entityUrl': entity_url,
                    'data': self._fetch_json(entity_url, account),
                })
            return (
                "**Microsoft 365 Direct Entity Results:**\n\n```json\n"
                + json.dumps({'results': results}, indent=2)
                + "\n```"
            )
        except Exception as exc:
            return f"Error fetching Microsoft 365 entities: {exc}"

    def _execute_search_paths(self, query, account=''):
        """Discover supported Work IQ entity paths."""
        try:
            output = self._run_cli(
                ['search-paths', '-f', query],
                account,
                timeout=120,
            )
            return f"**Work IQ Paths:**\n\n```text\n{output}\n```"
        except Exception as exc:
            return f"Error searching Work IQ paths: {exc}"

    def _execute_get_schema(self, path, method='get', account=''):
        """Read a Work IQ entity schema."""
        try:
            output = self._run_cli(
                ['get-schema', '-p', path, '-m', method],
                account,
                timeout=120,
            )
            return f"**Work IQ Schema:**\n\n```text\n{output}\n```"
        except Exception as exc:
            return f"Error reading Work IQ schema: {exc}"

    @staticmethod
    def _plain_text(value):
        text = html.unescape(re.sub(r'<[^>]+>', ' ', value or ''))
        return re.sub(r'\s+', ' ', text).strip()

    def _execute_live_teams_query(self, query, account=''):
        """Read live Teams chat previews through the Work IQ entity API."""
        try:
            entity_url = (
                "/me/chats?$top=50"
                "&$expand=lastMessagePreview"
            )
            value = self._fetch_json(entity_url, account)
            chats = [
                item
                for item in value.get('value', [])
                if isinstance(item, dict)
            ]
            count = value.get('@odata.count')
            if isinstance(count, int) and len(chats) < count:
                raise RuntimeError(
                    f"Work IQ returned only {len(chats)} of {count} chats"
                )
            stop = {
                'about', 'after', 'before', 'change', 'changed', 'current',
                'find', 'from', 'has', 'have', 'happened', 'latest',
                'message', 'messages', 'new', 'project', 'recent',
                'recently', 'said', 'show', 'status', 'team', 'teams', 'the',
                'this', 'update', 'updates', 'what', 'which', 'with',
            }
            terms = [
                token
                for token in re.findall(r'[a-z0-9][a-z0-9_-]+', query.lower())
                if len(token) >= 3 and token not in stop
            ]
            rows = []
            for chat in chats:
                preview = chat.get('lastMessagePreview') or {}
                sender = (
                    ((preview.get('from') or {}).get('user') or {}).get(
                        'displayName'
                    )
                    or ''
                )
                body = self._plain_text(
                    ((preview.get('body') or {}).get('content') or '')
                )
                haystack = ' '.join([
                    str(chat.get('topic') or ''),
                    sender,
                    body,
                ]).lower()
                if terms and not any(term in haystack for term in terms):
                    continue
                rows.append({
                    'chatId': chat.get('id'),
                    'topic': chat.get('topic'),
                    'chatType': chat.get('chatType'),
                    'previewCreatedDateTime': preview.get('createdDateTime'),
                    'sender': sender,
                    'preview': body,
                    'webUrl': chat.get('webUrl'),
                })
            rows.sort(
                key=lambda item: str(item.get('previewCreatedDateTime') or ''),
                reverse=True,
            )
            return (
                "**Microsoft 365 Live Teams Entity Results:**\n\n"
                "This result comes from `/me/chats` and `lastMessagePreview`, "
                "not semantic `ask`. Use operation='fetch' with the returned "
                "chat ID to inspect `/me/chats/{id}/messages`. A messages "
                "response with `@odata.nextLink` is page-capped and must not "
                "be treated as complete.\n\n```json\n"
                + json.dumps({
                    'queryTerms': terms,
                    'returnedChatCount': len(chats),
                    'partial': bool(value.get('@odata.nextLink')),
                    'partialWarning': (
                        "Work IQ returned @odata.nextLink; do not interpret "
                        "zero matches as proof that no update exists."
                        if value.get('@odata.nextLink')
                        else None
                    ),
                    'matchedCount': len(rows),
                    'chats': rows[:25],
                }, indent=2)
                + "\n```"
            )
        except Exception as exc:
            return f"Error reading live Teams entities: {exc}"

    def _format_output(self, output):
        """Format the workiq output for better readability."""
        if output.startswith('{') or output.startswith('['):
            try:
                data = json.loads(output)
                return f"**Microsoft 365 Query Results:**\n\n```json\n{json.dumps(data, indent=2)}\n```"
            except json.JSONDecodeError:
                pass

        return f"**Microsoft 365 Query Results:**\n\n{output}"
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
