---
name: "rar-kody-w-power-apps-code-app"
description: "Generates a complete Power Apps code app (vite + React + @microsoft/power-apps) from a structured spec, deploys it via the PAC CLI (pac code init / npm build / pac code push), and packages it for team sharing - a portable source zip with one-command deploy scripts, plus an ALM solution zip where the environment supports code-app solution components."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/power_apps_code_app_agent", "rar_sha256": "b080f45c3105b46c5b049ae7678e0b2844ec67ee52da6ed6a025f6ce1c45f074", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.1", "author": "kody-w", "tags": ["power-apps", "code-apps", "pac", "power-platform", "codegen", "deploy", "package", "alm", "vite", "react"]}
---

Power Apps Code App generator + deployer (RAPP brainstem).

Generates a complete Power Apps *code app* (the `pac code` path: vite +
React + @microsoft/power-apps SDK) from a structured spec supplied by the
host LLM, then deploys it to a Power Platform environment via the PAC CLI.

Operations:
  - status    readiness report: pac CLI, npm/node, pac auth profile, env
  - generate  scaffold a full buildable code app from the spec (offline-safe)
  - deploy    build an already-generated app and `pac code push` it
  - full      generate + deploy in one call (default)
  - list      list previously generated code apps and their state
  - package   emit shareable artifacts for other Power Platform environments:
              ALWAYS a portable source zip (project + deploy.sh/deploy.ps1 that
              re-init against the teammate's env), and — when solution_name is
              given — a native solution .zip via `pac code push --solutionName`
              + `pac solution export` for standard ALM import

Prototype doctrine: generated apps ship with real end-to-end UI logic and
mocked seed rows derived from the data entities (localStorage-persisted),
so the app is demoable the second it lands — swapping mock for live data
(Dataverse/connector) is a data-plane change, not a rewrite.

Apps live under .brainstem_data/code_apps/<slug>/ next to the brainstem.

Deployment prerequisites (reported by `status`, never assumed):
  - PAC CLI on PATH (`pac`) with the `pac code` command group
  - an authenticated profile: `pac auth create --environment <env-url>`
  - the target environment must have Code Apps enabled (admin setting)

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "accent_color": {
      "description": "Hex accent color for the app theme, e.g. '#4F46E5'.",
      "type": "string"
    },
    "app_name": {
      "description": "Display name of the app, e.g. 'Field Service Tracker'. Required for generate/deploy/full.",
      "type": "string"
    },
    "app_tsx": {
      "description": "OPTIONAL full custom src/App.tsx source (React+TS, default export). Overrides the generated UI when the user needs a bespoke experience beyond the standard record-management UI.",
      "type": "string"
    },
    "data_entities": {
      "description": "The record types the app manages, derived from the user's needs. Each: {name, fields:[{name, type, options?}]}. Field types: text, number, date, boolean, choice, email, currency. 'choice' fields may include an options array.",
      "items": {
        "properties": {
          "fields": {
            "items": {
              "properties": {
                "name": {
                  "type": "string"
                },
                "options": {
                  "items": {
                    "type": "string"
                  },
                  "type": "array"
                },
                "type": {
                  "enum": [
                    "text",
                    "number",
                    "date",
                    "boolean",
                    "choice",
                    "email",
                    "currency"
                  ],
                  "type": "string"
                }
              },
              "required": [
                "name"
              ],
              "type": "object"
            },
            "type": "array"
          },
          "name": {
            "type": "string"
          }
        },
        "required": [
          "name"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "description": {
      "description": "One-line description of what the app does, shown in the app header.",
      "type": "string"
    },
    "environment": {
      "description": "Power Platform environment URL or GUID to deploy into. Omit to use the PAC auth profile's currently selected environment.",
      "type": "string"
    },
    "operation": {
      "description": "status=readiness report; generate=scaffold only; deploy=build+push an existing app; full=generate then deploy (default); list=show generated apps; package=produce shareable zips for other Power Platform environments (portable source zip always; plus an ALM solution .zip when solution_name is set).",
      "enum": [
        "status",
        "generate",
        "deploy",
        "full",
        "list",
        "package"
      ],
      "type": "string"
    },
    "solution_name": {
      "description": "Dataverse solution unique name (no spaces, e.g. 'UnderwriterReferralWorkbench'). With operation=package, associates the code app via `pac code push --solutionName` and exports that solution as an importable .zip. Also honored by deploy/full to push into the solution.",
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `power_apps_code_app_agent.py` and embedded as the fenced Python below (sha256 b080f45c3105b46c…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `power_apps_code_app_agent.py` first:

```bash
python3 power_apps_code_app_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 power_apps_code_app_agent.py   # or on stdin
python3 power_apps_code_app_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

````python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/power_apps_code_app_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/power_apps_code_app_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/power_apps_code_app_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Power Apps Code App generator + deployer (RAPP brainstem).

Generates a complete Power Apps *code app* (the `pac code` path: vite +
React + @microsoft/power-apps SDK) from a structured spec supplied by the
host LLM, then deploys it to a Power Platform environment via the PAC CLI.

Operations:
  - status    readiness report: pac CLI, npm/node, pac auth profile, env
  - generate  scaffold a full buildable code app from the spec (offline-safe)
  - deploy    build an already-generated app and `pac code push` it
  - full      generate + deploy in one call (default)
  - list      list previously generated code apps and their state
  - package   emit shareable artifacts for other Power Platform environments:
              ALWAYS a portable source zip (project + deploy.sh/deploy.ps1 that
              re-init against the teammate's env), and — when solution_name is
              given — a native solution .zip via `pac code push --solutionName`
              + `pac solution export` for standard ALM import

Prototype doctrine: generated apps ship with real end-to-end UI logic and
mocked seed rows derived from the data entities (localStorage-persisted),
so the app is demoable the second it lands — swapping mock for live data
(Dataverse/connector) is a data-plane change, not a rewrite.

Apps live under .brainstem_data/code_apps/<slug>/ next to the brainstem.

Deployment prerequisites (reported by `status`, never assumed):
  - PAC CLI on PATH (`pac`) with the `pac code` command group
  - an authenticated profile: `pac auth create --environment <env-url>`
  - the target environment must have Code Apps enabled (admin setting)
"""

from __future__ import annotations


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/power_apps_code_app_agent",
    "version": "1.1.1",
    "display_name": "PowerAppsCodeApp",
    "description": "Generates a complete Power Apps code app (vite + React + @microsoft/power-apps) from a structured spec, deploys it via the PAC CLI (pac code init / npm build / pac code push), and packages it for team sharing - a portable source zip with one-command deploy scripts, plus an ALM solution zip where the environment supports code-app solution components.",
    "author": "kody-w",
    "tags": ["power-apps", "code-apps", "pac", "power-platform", "codegen", "deploy", "package", "alm", "vite", "react"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}


import json
import os
import re
import shutil
import subprocess
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except Exception:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata

APPS_ROOT = Path(__file__).resolve().parent.parent / ".brainstem_data" / "code_apps"

NPM_INSTALL_TIMEOUT = 600
BUILD_TIMEOUT = 300
PUSH_TIMEOUT = 600

FIELD_TYPES = ("text", "number", "date", "boolean", "choice", "email", "currency")


# ---------------------------------------------------------------- helpers

def _slug(name: str) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", (name or "").lower()).strip("-")
    return s or "code-app"


def _run(cmd, cwd=None, timeout=120):
    """Run a command, return (ok, combined_output). Never raises."""
    try:
        p = subprocess.run(
            cmd, cwd=str(cwd) if cwd else None, timeout=timeout,
            capture_output=True, text=True, shell=isinstance(cmd, str))
        out = ((p.stdout or "") + "\n" + (p.stderr or "")).strip()
        return p.returncode == 0, out
    except subprocess.TimeoutExpired:
        return False, f"TIMEOUT after {timeout}s: {cmd}"
    except FileNotFoundError:
        return False, f"NOT FOUND: {cmd[0] if isinstance(cmd, list) else cmd}"
    except Exception as e:
        return False, f"ERROR: {e}"


def _pac() -> str | None:
    return shutil.which("pac")


def _npm() -> str | None:
    return shutil.which("npm")


def _mock_value(field: dict, i: int):
    """Deterministic seed value for a field, by declared type."""
    name = field.get("name", "field")
    ftype = (field.get("type") or "text").lower()
    if ftype == "number":
        return (i + 1) * 7
    if ftype == "currency":
        return round(1250.0 * (i + 1), 2)
    if ftype == "date":
        return f"2026-0{(i % 9) + 1}-1{i % 3}"
    if ftype == "boolean":
        return i % 2 == 0
    if ftype == "choice":
        opts = field.get("options") or ["New", "Active", "Closed"]
        return opts[i % len(opts)]
    if ftype == "email":
        return f"contact{i + 1}@example.com"
    return f"Sample {name} {i + 1}"


def _normalize_entities(data_entities, description: str):
    """Accept list/JSON-string/None; always return a usable entity list."""
    if isinstance(data_entities, str):
        try:
            data_entities = json.loads(data_entities)
        except Exception:
            data_entities = None
    entities = []
    for e in data_entities or []:
        if not isinstance(e, dict) or not e.get("name"):
            continue
        fields = []
        for f in e.get("fields") or []:
            if isinstance(f, str):
                f = {"name": f, "type": "text"}
            if isinstance(f, dict) and f.get("name"):
                f.setdefault("type", "text")
                fields.append(f)
        if not fields:
            fields = [{"name": "title", "type": "text"},
                      {"name": "status", "type": "choice",
                       "options": ["New", "Active", "Closed"]},
                      {"name": "updated", "type": "date"}]
        entities.append({"name": e["name"], "fields": fields})
    if not entities:
        entities = [{"name": "Items", "fields": [
            {"name": "title", "type": "text"},
            {"name": "status", "type": "choice",
             "options": ["New", "In Progress", "Done"]},
            {"name": "due", "type": "date"},
        ]}]
    return entities


# ------------------------------------------------------------- templates

def _package_json(slug: str) -> str:
    return json.dumps({
        "name": slug,
        "private": True,
        "version": "0.1.0",
        "type": "module",
        "scripts": {
            # Code apps dev loop: vite on :3000 alongside `pac code run`
            "dev": "concurrently \"vite\" \"pac code run\"",
            "build": "vite build",
            "preview": "vite preview",
        },
        "dependencies": {
            "@microsoft/power-apps": "^0.3.1",
            "react": "^18.3.1",
            "react-dom": "^18.3.1",
        },
        "devDependencies": {
            "@types/react": "^18.3.3",
            "@types/react-dom": "^18.3.0",
            "@vitejs/plugin-react": "^4.3.1",
            "concurrently": "^9.0.0",
            "typescript": "^5.5.3",
            "vite": "^5.4.0",
        },
    }, indent=2)


VITE_CONFIG = """import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// Power Apps code apps require the dev server on port 3000 and relative asset paths.
export default defineConfig({
  plugins: [react()],
  base: './',
  server: { host: '::', port: 3000 },
})
"""

TSCONFIG = json.dumps({
    "compilerOptions": {
        "target": "ES2020", "useDefineForClassFields": True,
        "lib": ["ES2020", "DOM", "DOM.Iterable"], "module": "ESNext",
        "skipLibCheck": True, "moduleResolution": "bundler",
        "allowImportingTsExtensions": True, "resolveJsonModule": True,
        "isolatedModules": True, "noEmit": True, "jsx": "react-jsx",
        "strict": True,
    },
    "include": ["src"],
}, indent=2)


def _index_html(title: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{title}</title>
  </head>
  <body>
    <div id="root"></div>
    <script type="module" src="/src/main.tsx"></script>
  </body>
</html>
"""


POWER_PROVIDER = """import { initialize } from '@microsoft/power-apps/app';
import { useEffect, type ReactNode } from 'react';

interface PowerProviderProps { children: ReactNode }

export default function PowerProvider({ children }: PowerProviderProps) {
  useEffect(() => {
    const initApp = async () => {
      try {
        await initialize();
        console.log('Power Platform SDK initialized');
      } catch (error) {
        // Outside Power Apps (plain vite dev) initialize() rejects; the app
        // still runs on mock data so local dev is never blocked.
        console.warn('Power Platform SDK not initialized (running standalone):', error);
      }
    };
    initApp();
  }, []);

  return <>{children}</>;
}
"""

MAIN_TSX = """import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import PowerProvider from './PowerProvider.tsx'
import App from './App.tsx'

createRoot(document.getElementById('root')!).render(
  <StrictMode>
    <PowerProvider>
      <App />
    </PowerProvider>
  </StrictMode>,
)
"""


def _mock_data_ts(entities, slug: str) -> str:
    seeds = {}
    for e in entities:
        rows = []
        for i in range(4):
            row = {"id": f"{_slug(e['name'])}-{i + 1}"}
            for f in e["fields"]:
                row[f["name"]] = _mock_value(f, i)
            rows.append(row)
        seeds[e["name"]] = rows
    return (
        "// Seed data — real UI logic runs against these rows; swapping to a live\n"
        "// data source (Dataverse / connector) replaces only this module.\n"
        f"export const ENTITIES = {json.dumps(entities, indent=2)} as const;\n\n"
        f"export const SEED_DATA: Record<string, Record<string, unknown>[]> = "
        f"{json.dumps(seeds, indent=2)};\n\n"
        f"export const STORAGE_KEY = 'codeapp:{slug}:data';\n"
    )


def _app_tsx(title: str, description: str, accent: str) -> str:
    return """import { useEffect, useMemo, useState } from 'react'
import { ENTITIES, SEED_DATA, STORAGE_KEY } from './mockData'

type Row = Record<string, unknown>
type Store = Record<string, Row[]>

const ACCENT = '__ACCENT__'

function loadStore(): Store {
  try {
    const raw = localStorage.getItem(STORAGE_KEY)
    if (raw) return JSON.parse(raw) as Store
  } catch { /* fall through to seed */ }
  return JSON.parse(JSON.stringify(SEED_DATA)) as Store
}

export default function App() {
  const [store, setStore] = useState<Store>(loadStore)
  const [active, setActive] = useState<string>(ENTITIES[0].name)
  const [query, setQuery] = useState('')
  const [draft, setDraft] = useState<Row>({})
  const [showForm, setShowForm] = useState(false)

  useEffect(() => {
    try { localStorage.setItem(STORAGE_KEY, JSON.stringify(store)) } catch { /* quota */ }
  }, [store])

  const entity = ENTITIES.find(e => e.name === active) ?? ENTITIES[0]
  const rows = store[entity.name] ?? []
  const filtered = useMemo(() => {
    const q = query.trim().toLowerCase()
    if (!q) return rows
    return rows.filter(r => JSON.stringify(r).toLowerCase().includes(q))
  }, [rows, query])

  const addRow = () => {
    const row: Row = { id: `${entity.name.toLowerCase()}-${Date.now()}` }
    for (const f of entity.fields) row[f.name] = draft[f.name] ?? ''
    setStore(s => ({ ...s, [entity.name]: [row, ...(s[entity.name] ?? [])] }))
    setDraft({}); setShowForm(false)
  }

  const removeRow = (id: unknown) =>
    setStore(s => ({ ...s, [entity.name]: (s[entity.name] ?? []).filter(r => r.id !== id) }))

  const cell = (v: unknown) =>
    typeof v === 'boolean' ? (v ? 'Yes' : 'No') : String(v ?? '')

  return (
    <div style={{ fontFamily: 'Segoe UI, system-ui, sans-serif', minHeight: '100vh', background: '#f5f5f7', color: '#1a1a2e' }}>
      <header style={{ background: ACCENT, color: '#fff', padding: '20px 28px' }}>
        <h1 style={{ margin: 0, fontSize: 22, fontWeight: 600 }}>__TITLE__</h1>
        <p style={{ margin: '4px 0 0', opacity: 0.85, fontSize: 13 }}>__DESCRIPTION__</p>
      </header>

      <div style={{ display: 'flex', gap: 8, padding: '14px 28px', flexWrap: 'wrap', alignItems: 'center' }}>
        {ENTITIES.map(e => (
          <button key={e.name} onClick={() => { setActive(e.name); setShowForm(false) }}
            style={{ padding: '7px 16px', borderRadius: 18, border: 'none', cursor: 'pointer', fontSize: 13,
              background: e.name === active ? ACCENT : '#fff', color: e.name === active ? '#fff' : '#444',
              boxShadow: '0 1px 3px rgba(0,0,0,.12)' }}>
            {e.name} ({(store[e.name] ?? []).length})
          </button>
        ))}
        <span style={{ flex: 1 }} />
        <input value={query} onChange={e => setQuery(e.target.value)} placeholder="Search…"
          style={{ padding: '7px 12px', borderRadius: 8, border: '1px solid #ddd', fontSize: 13, minWidth: 180 }} />
        <button onClick={() => setShowForm(v => !v)}
          style={{ padding: '7px 16px', borderRadius: 8, border: 'none', cursor: 'pointer', fontSize: 13,
            background: ACCENT, color: '#fff' }}>
          {showForm ? 'Cancel' : `+ New ${entity.name.replace(/s$/, '')}`}
        </button>
      </div>

      {showForm && (
        <div style={{ margin: '0 28px 14px', padding: 16, background: '#fff', borderRadius: 10,
          boxShadow: '0 1px 4px rgba(0,0,0,.1)', display: 'flex', gap: 10, flexWrap: 'wrap', alignItems: 'flex-end' }}>
          {entity.fields.map(f => (
            <label key={f.name} style={{ fontSize: 12, color: '#555', display: 'flex', flexDirection: 'column', gap: 4 }}>
              {f.name}
              <input value={String(draft[f.name] ?? '')}
                onChange={e => setDraft(d => ({ ...d, [f.name]: e.target.value }))}
                style={{ padding: '6px 10px', borderRadius: 6, border: '1px solid #ddd', fontSize: 13 }} />
            </label>
          ))}
          <button onClick={addRow} style={{ padding: '8px 18px', borderRadius: 8, border: 'none',
            cursor: 'pointer', background: ACCENT, color: '#fff', fontSize: 13 }}>Save</button>
        </div>
      )}

      <main style={{ padding: '0 28px 40px' }}>
        <div style={{ background: '#fff', borderRadius: 10, boxShadow: '0 1px 4px rgba(0,0,0,.1)', overflowX: 'auto' }}>
          <table style={{ width: '100%', borderCollapse: 'collapse', fontSize: 13 }}>
            <thead>
              <tr>
                {entity.fields.map(f => (
                  <th key={f.name} style={{ textAlign: 'left', padding: '10px 14px', borderBottom: '2px solid #eee',
                    color: '#666', fontWeight: 600, textTransform: 'capitalize' }}>{f.name}</th>
                ))}
                <th style={{ width: 40 }} />
              </tr>
            </thead>
            <tbody>
              {filtered.map(r => (
                <tr key={String(r.id)}>
                  {entity.fields.map(f => (
                    <td key={f.name} style={{ padding: '9px 14px', borderBottom: '1px solid #f0f0f0' }}>{cell(r[f.name])}</td>
                  ))}
                  <td style={{ padding: '9px 8px', borderBottom: '1px solid #f0f0f0' }}>
                    <button onClick={() => removeRow(r.id)} title="Delete"
                      style={{ border: 'none', background: 'none', cursor: 'pointer', color: '#bbb' }}>✕</button>
                  </td>
                </tr>
              ))}
              {filtered.length === 0 && (
                <tr><td colSpan={entity.fields.length + 1}
                  style={{ padding: 24, textAlign: 'center', color: '#999' }}>No records</td></tr>
              )}
            </tbody>
          </table>
        </div>
      </main>
    </div>
  )
}
""".replace("__ACCENT__", accent).replace("__TITLE__", title).replace("__DESCRIPTION__", description)


# ------------------------------------------------------------------ agent

class PowerAppsCodeApp(BasicAgent):
    def __init__(self):
        self.name = "PowerAppsCodeApp"
        self.metadata = {
            "name": self.name,
            "description": (
                "Generate and deploy a Power Apps CODE APP (pac code path: "
                "vite + React + @microsoft/power-apps SDK) from what the user "
                "wants. Give it an app_name, a one-line description, and "
                "data_entities describing the records the app manages; it "
                "scaffolds a complete buildable app with a working UI and "
                "mocked seed data, then deploys via PAC CLI (pac code init / "
                "npm build / pac code push) and returns the live app URL. "
                "Call operation=status first to check deploy readiness; use "
                "operation=generate for scaffold-only (no cloud touch)."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "operation": {
                        "type": "string",
                        "enum": ["status", "generate", "deploy", "full", "list", "package"],
                        "description": ("status=readiness report; generate=scaffold only; "
                                        "deploy=build+push an existing app; full=generate "
                                        "then deploy (default); list=show generated apps; "
                                        "package=produce shareable zips for other Power "
                                        "Platform environments (portable source zip always; "
                                        "plus an ALM solution .zip when solution_name is set)."),
                    },
                    "app_name": {
                        "type": "string",
                        "description": "Display name of the app, e.g. 'Field Service Tracker'. Required for generate/deploy/full.",
                    },
                    "description": {
                        "type": "string",
                        "description": "One-line description of what the app does, shown in the app header.",
                    },
                    "data_entities": {
                        "type": "array",
                        "description": ("The record types the app manages, derived from the user's "
                                        "needs. Each: {name, fields:[{name, type, options?}]}. "
                                        f"Field types: {', '.join(FIELD_TYPES)}. 'choice' fields "
                                        "may include an options array."),
                        "items": {
                            "type": "object",
                            "properties": {
                                "name": {"type": "string"},
                                "fields": {
                                    "type": "array",
                                    "items": {
                                        "type": "object",
                                        "properties": {
                                            "name": {"type": "string"},
                                            "type": {"type": "string", "enum": list(FIELD_TYPES)},
                                            "options": {"type": "array", "items": {"type": "string"}},
                                        },
                                        "required": ["name"],
                                    },
                                },
                            },
                            "required": ["name"],
                        },
                    },
                    "app_tsx": {
                        "type": "string",
                        "description": ("OPTIONAL full custom src/App.tsx source (React+TS, default "
                                        "export). Overrides the generated UI when the user needs a "
                                        "bespoke experience beyond the standard record-management UI."),
                    },
                    "accent_color": {
                        "type": "string",
                        "description": "Hex accent color for the app theme, e.g. '#4F46E5'.",
                    },
                    "environment": {
                        "type": "string",
                        "description": ("Power Platform environment URL or GUID to deploy into. "
                                        "Omit to use the PAC auth profile's currently selected environment."),
                    },
                    "solution_name": {
                        "type": "string",
                        "description": ("Dataverse solution unique name (no spaces, e.g. "
                                        "'UnderwriterReferralWorkbench'). With operation=package, "
                                        "associates the code app via `pac code push --solutionName` "
                                        "and exports that solution as an importable .zip. Also "
                                        "honored by deploy/full to push into the solution."),
                    },
                },
                "required": [],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ------------------------------------------------------------- perform

    def perform(self, **kwargs):
        op = (kwargs.get("operation") or "full").lower()
        try:
            if op == "status":
                return self._status(kwargs.get("environment"))
            if op == "list":
                return self._list()
            app_name = (kwargs.get("app_name") or "").strip()
            if not app_name:
                return "ERROR: app_name is required for generate/deploy/full."
            if op == "generate":
                return self._generate(kwargs)[0]
            if op == "deploy":
                return self._deploy(_slug(app_name), app_name, kwargs.get("environment"),
                                    kwargs.get("solution_name"))
            if op == "full":
                gen_report, app_dir = self._generate(kwargs)
                dep_report = self._deploy(app_dir.name, app_name, kwargs.get("environment"),
                                          kwargs.get("solution_name"))
                return gen_report + "\n\n" + dep_report
            if op == "package":
                return self._package(_slug(app_name), app_name,
                                     kwargs.get("solution_name"), kwargs.get("environment"))
            return f"ERROR: unknown operation '{op}'. Use status|generate|deploy|full|list|package."
        except Exception as e:
            return f"ERROR: {type(e).__name__}: {e}"

    # -------------------------------------------------------------- status

    def _status(self, environment=None):
        lines = ["Power Apps Code App readiness:"]
        pac, npm = _pac(), _npm()
        lines.append(f"- pac CLI: {'OK (' + pac + ')' if pac else 'MISSING — install: dotnet tool install --global Microsoft.PowerApps.CLI.Tool'}")
        lines.append(f"- npm:     {'OK (' + npm + ')' if npm else 'MISSING — install Node.js (https://nodejs.org)'}")
        if pac:
            ok, out = _run([pac, "auth", "who"], timeout=60)
            if ok:
                lines.append("- pac auth: OK")
                for ln in out.splitlines():
                    if any(k in ln for k in ("User", "Environment", "Url", "Type")):
                        lines.append(f"    {ln.strip()}")
            else:
                lines.append("- pac auth: NOT AUTHENTICATED — run: pac auth create"
                             + (f" --environment {environment}" if environment else " --environment <env-url>"))
            # `pac code` rejects --help; probe by running the bare group and
            # checking its usage banner (exit code is unreliable here).
            _, out = _run([pac, "code"], timeout=60)
            has_code = "Usage: pac code" in out or "init" in out
            lines.append(f"- pac code command group: {'OK' if has_code else 'MISSING (update PAC CLI: pac install latest)'}")
        lines.append("- NOTE: the target environment must have Code Apps enabled "
                     "(Power Platform admin center > environment > settings > features).")
        return "\n".join(lines)

    # ---------------------------------------------------------------- list

    def _list(self):
        if not APPS_ROOT.exists():
            return "No code apps generated yet."
        rows = []
        for d in sorted(APPS_ROOT.iterdir()):
            if not d.is_dir():
                continue
            state = []
            if (d / "power.config.json").exists():
                state.append("pac-initialized")
            if (d / "dist").exists():
                state.append("built")
            if (d / "node_modules").exists():
                state.append("deps-installed")
            rows.append(f"- {d.name}  [{', '.join(state) or 'scaffold only'}]  {d}")
        return "Generated code apps:\n" + "\n".join(rows) if rows else "No code apps generated yet."

    # ------------------------------------------------------------ generate

    def _generate(self, kwargs):
        app_name = kwargs["app_name"].strip()
        slug = _slug(app_name)
        description = (kwargs.get("description") or f"{app_name} — built with RAPP brainstem").strip()
        accent = kwargs.get("accent_color") or "#4F46E5"
        if not re.fullmatch(r"#[0-9a-fA-F]{6}", accent):
            accent = "#4F46E5"
        entities = _normalize_entities(kwargs.get("data_entities"), description)

        app_dir = APPS_ROOT / slug
        src = app_dir / "src"
        src.mkdir(parents=True, exist_ok=True)

        (app_dir / "package.json").write_text(_package_json(slug))
        (app_dir / "vite.config.ts").write_text(VITE_CONFIG)
        (app_dir / "tsconfig.json").write_text(TSCONFIG)
        (app_dir / "index.html").write_text(_index_html(app_name))
        (app_dir / ".gitignore").write_text("node_modules/\ndist/\n")
        (src / "PowerProvider.tsx").write_text(POWER_PROVIDER)
        (src / "main.tsx").write_text(MAIN_TSX)
        (src / "mockData.ts").write_text(_mock_data_ts(entities, slug))

        custom = kwargs.get("app_tsx")
        if custom and "export default" in custom:
            (src / "App.tsx").write_text(custom)
            ui_note = "custom App.tsx supplied by caller"
        else:
            (src / "App.tsx").write_text(_app_tsx(app_name, description, accent))
            ui_note = f"generated record-management UI ({len(entities)} entit{'y' if len(entities) == 1 else 'ies'}: " \
                      + ", ".join(e["name"] for e in entities) + ")"

        report = (
            f"GENERATED code app '{app_name}' at {app_dir}\n"
            f"- UI: {ui_note}\n"
            f"- Seed data: 4 mocked rows per entity (localStorage-persisted; swap src/mockData.ts for live data later)\n"
            f"- Stack: vite + React 18 + @microsoft/power-apps (PowerProvider initializes the Power SDK)\n"
            f"- Local dev: cd {app_dir} && npm install && npm run dev  (vite on :3000 + pac code run)"
        )
        return report, app_dir

    # -------------------------------------------------------------- deploy

    def _deploy(self, slug, app_name, environment=None, solution_name=None):
        app_dir = APPS_ROOT / slug
        if not (app_dir / "package.json").exists():
            return (f"ERROR: no generated app at {app_dir}. "
                    "Run operation=generate (or full) first.")
        pac, npm = _pac(), _npm()
        if not pac:
            return "ERROR: pac CLI not found. Install: dotnet tool install --global Microsoft.PowerApps.CLI.Tool"
        if not npm:
            return "ERROR: npm not found. Install Node.js from https://nodejs.org"

        log = [f"DEPLOYING '{app_name}' from {app_dir}"]

        ok, out = _run([pac, "auth", "who"], timeout=60)
        if not ok:
            return (f"{log[0]}\nBLOCKED: no PAC auth profile. The user must run "
                    f"(interactive browser sign-in):\n  pac auth create"
                    + (f" --environment {environment}" if environment else " --environment <env-url>")
                    + "\nthen retry operation=deploy.")
        log.append("1. pac auth: OK")

        if environment:
            ok, out = _run([pac, "env", "select", "--environment", environment], timeout=90)
            log.append(f"2. pac env select {environment}: {'OK' if ok else 'FAILED — ' + out[-400:]}")
            if not ok:
                return "\n".join(log)

        if not (app_dir / "power.config.json").exists():
            ok, out = _run([pac, "code", "init", "--displayName", app_name],
                           cwd=app_dir, timeout=180)
            # PAC CLI exits 0 even on errors — the real success signal is the
            # power.config.json it writes.
            ok = ok and (app_dir / "power.config.json").exists()
            log.append(f"3. pac code init: {'OK' if ok else 'FAILED'}\n   {out[-600:]}")
            if not ok:
                log.append("   (Common causes: Code Apps not enabled on the environment, "
                           "or PAC CLI too old — try `pac install latest`.)")
                return "\n".join(log)
        else:
            log.append("3. pac code init: already initialized (power.config.json present)")

        if not (app_dir / "node_modules").exists():
            ok, out = _run([npm, "install", "--no-audit", "--no-fund"],
                           cwd=app_dir, timeout=NPM_INSTALL_TIMEOUT)
            log.append(f"4. npm install: {'OK' if ok else 'FAILED — ' + out[-600:]}")
            if not ok:
                return "\n".join(log)
        else:
            log.append("4. npm install: already installed")

        ok, out = _run([npm, "run", "build"], cwd=app_dir, timeout=BUILD_TIMEOUT)
        log.append(f"5. npm run build: {'OK' if ok else 'FAILED — ' + out[-800:]}")
        if not ok:
            return "\n".join(log)

        push_cmd = [pac, "code", "push"] + (["--solutionName", solution_name] if solution_name else [])
        ok, out = _run(push_cmd, cwd=app_dir, timeout=PUSH_TIMEOUT)
        # Exit code is unreliable; only a returned app URL proves the push landed.
        m = re.search(r"https://\S*powerapps\.com\S*", out)
        ok = ok and m is not None and not re.search(r"(?i)\berror\b|is required|not found", out)
        log.append(f"6. pac code push{' --solutionName ' + solution_name if solution_name else ''}: "
                   f"{'OK' if ok else 'FAILED'}\n   {out[-1000:]}")
        if ok and m:
            log.append(f"\nLIVE APP URL: {m.group(0).rstrip('.,)')}")
        return "\n".join(log)

    # -------------------------------------------------------------- package

    DEPLOY_SH = """#!/usr/bin/env bash
# Deploy this Power Apps code app into YOUR environment.
# Usage: ./deploy.sh [environment-url]   e.g. ./deploy.sh https://yourorg.crm.dynamics.com/
set -euo pipefail
ENV_URL="${1:-}"
command -v pac >/dev/null || { echo "Install PAC CLI: dotnet tool install --global Microsoft.PowerApps.CLI.Tool"; exit 1; }
command -v npm >/dev/null || { echo "Install Node.js: https://nodejs.org"; exit 1; }
pac auth who >/dev/null 2>&1 || pac auth create ${ENV_URL:+--environment "$ENV_URL"}
[ -n "$ENV_URL" ] && pac env select --environment "$ENV_URL"
rm -f power.config.json   # env-bound; re-init against YOUR environment
pac code init --displayName "__APP_NAME__"
npm install --no-audit --no-fund
npm run build
pac code push
"""

    DEPLOY_PS1 = """# Deploy this Power Apps code app into YOUR environment.
# Usage: ./deploy.ps1 [-EnvironmentUrl https://yourorg.crm.dynamics.com/]
param([string]$EnvironmentUrl = "")
$ErrorActionPreference = "Stop"
if (-not (Get-Command pac -ErrorAction SilentlyContinue)) { throw "Install PAC CLI: dotnet tool install --global Microsoft.PowerApps.CLI.Tool" }
if (-not (Get-Command npm -ErrorAction SilentlyContinue)) { throw "Install Node.js: https://nodejs.org" }
try { pac auth who | Out-Null } catch { if ($EnvironmentUrl) { pac auth create --environment $EnvironmentUrl } else { pac auth create } }
if ($EnvironmentUrl) { pac env select --environment $EnvironmentUrl }
Remove-Item power.config.json -ErrorAction SilentlyContinue   # env-bound; re-init against YOUR environment
pac code init --displayName "__APP_NAME__"
npm install --no-audit --no-fund
npm run build
pac code push
"""

    def _ensure_solution(self, pac, solution_name, app_name):
        """Create the unmanaged solution in Dataverse if missing (pac has no server-side
        create verb, so we import a minimal empty solution stub)."""
        import tempfile
        import zipfile
        ok, out = _run([pac, "solution", "list"], timeout=180)
        if ok and re.search(rf"^\s*{re.escape(solution_name)}\s", out, re.M):
            return True, "already exists"
        solution_xml = f"""<ImportExportXml version="9.2.0.0" SolutionPackageVersion="9.2" languagecode="1033" generatedBy="CrmLive" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">
 <SolutionManifest>
  <UniqueName>{solution_name}</UniqueName>
  <LocalizedNames><LocalizedName description="{app_name}" languagecode="1033" /></LocalizedNames>
  <Descriptions/>
  <Version>1.0.0.0</Version>
  <Managed>0</Managed>
  <Publisher>
   <UniqueName>rappbrainstem</UniqueName>
   <LocalizedNames><LocalizedName description="RAPP Brainstem" languagecode="1033" /></LocalizedNames>
   <Descriptions/>
   <EMailAddress xsi:nil="true"></EMailAddress>
   <SupportingWebsiteUrl xsi:nil="true"></SupportingWebsiteUrl>
   <CustomizationPrefix>rapp</CustomizationPrefix>
   <CustomizationOptionValuePrefix>10000</CustomizationOptionValuePrefix>
   <Addresses/>
  </Publisher>
  <RootComponents/>
  <MissingDependencies/>
 </SolutionManifest>
</ImportExportXml>"""
        customizations_xml = ('<?xml version="1.0" encoding="utf-8"?><ImportExportXml '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"><Entities/><Roles/><Workflows/>'
            '<FieldSecurityProfiles/><Templates/><EntityMaps/><EntityRelationships/>'
            '<OrganizationSettings/><optionsets/><CustomControls/><SolutionPluginAssemblies/>'
            '<EntityDataProviders/><Languages><Language>1033</Language></Languages></ImportExportXml>')
        content_types = ('<?xml version="1.0" encoding="utf-8"?><Types '
            'xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="xml" ContentType="text/xml" /></Types>')
        with tempfile.TemporaryDirectory() as td:
            stub = Path(td) / "stub_solution.zip"
            with zipfile.ZipFile(stub, "w", zipfile.ZIP_DEFLATED) as z:
                z.writestr("solution.xml", solution_xml)
                z.writestr("customizations.xml", customizations_xml)
                z.writestr("[Content_Types].xml", content_types)
            ok, out = _run([pac, "solution", "import", "--path", str(stub)], timeout=300)
        if not ok or re.search(r"(?i)\berror\b", out):
            return False, out[-500:]
        return True, "created via empty-solution import"

    def _package(self, slug, app_name, solution_name=None, environment=None):
        import zipfile
        app_dir = APPS_ROOT / slug
        if not (app_dir / "package.json").exists():
            return f"ERROR: no generated app at {app_dir}. Run operation=generate (or full) first."
        log = [f"PACKAGING '{app_name}' from {app_dir}"]
        desktop = Path.home() / "Desktop"
        out_dir = desktop if desktop.is_dir() else app_dir.parent

        # Portable source zip — teammates re-init against their own environment.
        (app_dir / "deploy.sh").write_text(self.DEPLOY_SH.replace("__APP_NAME__", app_name))
        (app_dir / "deploy.sh").chmod(0o755)
        (app_dir / "deploy.ps1").write_text(self.DEPLOY_PS1.replace("__APP_NAME__", app_name))
        (app_dir / "DEPLOY.md").write_text(
            f"# {app_name} — Power Apps code app (portable)\n\n"
            "Prereqs: PAC CLI, Node.js, a Power Platform environment with the **Code Apps** "
            "feature enabled (admin center > environment > Settings > Product > Features), "
            "Power Apps license.\n\n"
            "```bash\n./deploy.sh https://yourorg.crm.dynamics.com/   # macOS/Linux\n"
            "./deploy.ps1 -EnvironmentUrl https://yourorg.crm.dynamics.com/   # Windows\n```\n\n"
            "The script signs in, re-inits `power.config.json` against YOUR environment, "
            "builds, and pushes — then prints your live app URL.\n")
        src_zip = out_dir / f"{slug}-source.zip"
        EXCLUDE_DIRS = {"node_modules", "dist", ".git"}
        EXCLUDE_FILES = {"power.config.json"}  # env-bound; deploy script re-creates it
        with zipfile.ZipFile(src_zip, "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted(app_dir.rglob("*")):
                rel = p.relative_to(app_dir)
                if p.is_dir() or set(rel.parts) & EXCLUDE_DIRS or rel.name in EXCLUDE_FILES:
                    continue
                z.write(p, Path(slug) / rel)
        n_files = len(zipfile.ZipFile(src_zip).namelist())
        log.append(f"1. Portable source zip: {src_zip} ({n_files} files, "
                   f"{src_zip.stat().st_size // 1024} KB) — unzip, then ./deploy.sh <env-url>")

        # Native solution zip — standard ALM import path.
        if solution_name:
            pac = _pac()
            if not pac:
                log.append("2. Solution export SKIPPED: pac CLI not found.")
                return "\n".join(log)
            if environment:
                _run([pac, "env", "select", "--environment", environment], timeout=90)
            if not (app_dir / "dist").exists():
                ok, out = _run([_npm(), "run", "build"], cwd=app_dir, timeout=BUILD_TIMEOUT)
                if not ok:
                    log.append(f"2. Build FAILED before solution push — {out[-400:]}")
                    return "\n".join(log)
            ok, why = self._ensure_solution(pac, solution_name, app_name)
            log.append(f"2. Solution '{solution_name}': {'OK — ' + why if ok else 'FAILED — ' + why}")
            if not ok:
                return "\n".join(log)
            ok, out = _run([pac, "code", "push", "--solutionName", solution_name],
                           cwd=app_dir, timeout=PUSH_TIMEOUT)
            url = re.search(r"https://\S*powerapps\.com\S*", out)
            if not (ok and url):
                log.append(f"2b. pac code push --solutionName: FAILED — {out[-500:]}")
                return "\n".join(log)
            sol_zip = out_dir / f"{slug}-solution.zip"
            ok, out = _run([pac, "solution", "export", "--name", solution_name,
                            "--path", str(sol_zip), "--overwrite"], timeout=300)
            if not (ok and sol_zip.exists()):
                log.append(f"3. pac solution export FAILED — {out[-500:]}")
                return "\n".join(log)
            with zipfile.ZipFile(sol_zip) as z:
                n_components = z.read("solution.xml").decode("utf-8", "ignore").count("<RootComponent ")
            if n_components == 0:
                # Some environments/CLI versions don't yet register code apps as solution
                # components (no solutioncomponent row) — an empty solution zip would be
                # a lie, so remove it and say exactly what happened.
                sol_zip.unlink()
                log.append("3. Solution zip SKIPPED: this environment did not register the code "
                           "app as a solution component (pac code push --solutionName produced no "
                           "solutioncomponent row), so the export would be an empty shell. "
                           "Share the portable source zip instead — teammates deploy with one "
                           "command into their own environment.")
            else:
                log.append(f"3. Solution zip: {sol_zip} ({max(1, sol_zip.stat().st_size // 1024)} KB, "
                           f"{n_components} component{'s' if n_components != 1 else ''}) — import via "
                           "make.powerapps.com > Solutions > Import, or "
                           "`pac solution import --path <zip>` in the target environment.")
        else:
            log.append("2. No solution_name given — skipped the ALM solution zip "
                       "(pass solution_name to also export an importable solution).")
        return "\n".join(log)
````

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
