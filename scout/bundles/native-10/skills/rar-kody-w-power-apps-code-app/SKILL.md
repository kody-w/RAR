---
name: "rar-kody-w-power-apps-code-app"
description: "Generates a complete Power Apps code app (vite + React + @microsoft/power-apps) from a structured spec, deploys it via the PAC CLI (pac code init / npm build / pac code push), and packages it for team sharing - a portable source zip with one-command deploy scripts, plus an ALM solution zip where the environment supports code-app solution components."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/power_apps_code_app_agent", "rar_sha256": "b080f45c3105b46c5b049ae7678e0b2844ec67ee52da6ed6a025f6ce1c45f074", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.1", "author": "kody-w", "tags": ["power-apps", "code-apps", "pac", "power-platform", "codegen", "deploy", "package", "alm", "vite", "react"]}
---

# PowerAppsCodeApp

Builds a demo record-keeping app for Microsoft Power Apps, with made-up data, and publishes it.

- **Needs:** nothing to make the app's files; to publish it: Node.js, Microsoft's PAC program and a Power Platform account with Code Apps on
- **Sends:** the app, to your Power Platform account: on deploy, on package with solution_name, or with no operation given
- **Keeps:** the apps, in .brainstem_data/code_apps next to this skill's folder; zips on your Desktop

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "generate", "app_name": "Corner Bakery Orders", "description": "Who ordered which cake, and when it is ready", "data_entities": [{"name": "Orders", "fields": [{"name": "customer"}, {"name": "cake"}, {"name": "pickup", "type": "date"}, {"name": "paid", "type": "boolean"}]}]}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `power_apps_code_app_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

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

## From its maker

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

## In this folder

`power_apps_code_app_agent.py` is `@kody-w/power_apps_code_app_agent` 1.1.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
