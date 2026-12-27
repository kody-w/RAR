---
name: "rar-kody-w-transcript2prototype"
description: "Turns a business transcript into a working prototype \u2014 demo script, injected M365 demo iframe, generated agents, twin test runs, factory export."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/transcript2prototype", "rar_sha256": "8a6a12130be0fdac137a316a07076b917304e15242b8b81c609efcb1c6a4a3d1", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.4", "author": "Kody Wildfeuer", "tags": ["rapplication", "pipeline", "prototype", "demo", "cubby", "factory", "twin", "m365"]}
---

# Transcript2Prototype

Turns the text of a business meeting into a clickable demo assistant filled with invented data.

- **Needs:** nothing for the clickable page; a Brainstem on this computer for a live version; its step into Copilot Studio can't work with RAR's files
- **Sends:** nothing for the clickable page; the live version sends your chat to the Brainstem's AI model
- **Keeps:** each demo and its transcript, in ~/.brainstem/cubbies; a live version, in ~/.rapp/twins

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "start", "name": "corner-bakery-cake-line", "customer_name": "Corner Bakery", "agent_name": "Cake Line", "transcript": "Owner: People call all day to ask if their cake is ready. It takes us hours every week. We need a phone line that says when a cake is ready. Baker: We also need to know which cakes to finish first each morning, from the order book. Owner: And customers forget to pay the rest. We want a friendly reminder the day before pickup."}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `transcript2prototype_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "what to do (help for the map)",
      "enum": [
        "help",
        "spec",
        "start",
        "list",
        "search",
        "focus",
        "status",
        "show_demo",
        "adjust",
        "build",
        "test",
        "drive",
        "twin",
        "export",
        "deploy",
        "mcp_app",
        "credentials",
        "capability",
        "template",
        "new_prototype",
        "egg",
        "open",
        "hpa",
        "declarative"
      ],
      "type": "string"
    },
    "add": {
      "description": "adjust: append a new turn (user= and assistant=)",
      "type": "boolean"
    },
    "agent_name": {
      "description": "start: display name of the demoed copilot, e.g. 'Northwind Onboarding Assistant'. Default: '<customer> Assistant'.",
      "type": "string"
    },
    "artifact_markers": {
      "description": "build: comma-separated words that mark a capability as document-producing (default: pdf,document,report,letter,proposal,quote,invoice,contract,...). Matching capabilities deliver a real generated PDF as an attachment card in every reply. Per-capability override: produces_file in capabilities=.",
      "type": "string"
    },
    "assistant": {
      "description": "adjust: replacement scripted response",
      "type": "string"
    },
    "brainstem_url": {
      "description": "start: /chat URL of the PROTOTYPING brainstem that the rapplication's built-in feedback chat talks to (the brainstem hosting this agent). Default http://localhost:7071/chat.",
      "type": "string"
    },
    "capabilities": {
      "description": "start (STRONGLY PREFERRED): YOU are the analyst. Read the transcript yourself, identify the 3-5 concrete things the customer needs an agent to do, and pass them here as a JSON array string. capabilities must be a JSON array of 1-8 objects: [{\"name\": \"2-3 word capability name\", \"description\": \"one sentence on what it does for the customer\", \"triggers\": [\"4-6\", \"lowercase\", \"routing\", \"keywords\"], \"knowledge\": [\"2-3 short facts quoted or derived from the transcript\"], \"response\": \"the ideal assistant reply for the demo (markdown ok, no emojis); SHOULD contain every trigger keyword - any missing ones are appended automatically\", \"demo_user\": \"what the user types in the demo to invoke this capability - SELF-CONTAINED, with any example details inline (name a specific letter/record/id) so the agent never has to ask for missing input\", \"synthetic_records\": [2-4 flat JSON objects of realistic INVENTED demo data this capability operates over (ids, names, statuses, dates, amounts) - synthetic data fills the gaps, NEVER real customer data; auto-generated if omitted], \"produces_file\": optional - true or \"filename.pdf\" makes every reply DELIVER a real PDF as an M365-style attachment card, false suppresses it; omitted = document-sounding capabilities (pdf/report/letter/proposal...) get one automatically}] If you omit this, a deterministic keyword heuristic analyzes the transcript instead - it works but your analysis is better.",
      "type": "string"
    },
    "capability": {
      "description": "capability op=add/update: ONE JSON object you author from the user's NEW requirement - same shape as a capabilities[] item (name, description, triggers, knowledge, response, demo_user, synthetic_records). Invent synthetic_records that SIMULATE the requested artifact (e.g. a generated PDF proposal as records with file_name, pages, status, deal). One call regenerates demo + agents.",
      "type": "string"
    },
    "capability_vocabulary": {
      "description": "start, fallback analyzer only: comma-separated domain words (prefixes ok) that make good capability names for this customer (e.g. 'triage,claims,drafting'). Only used when capabilities= is omitted; defaults exist.",
      "type": "string"
    },
    "credentials": {
      "description": "deploy / credentials op=import: a local.settings.json object (or its Values) with the user's app registration + Power Platform details: DYNAMICS_365_CLIENT_ID, DYNAMICS_365_CLIENT_SECRET, DYNAMICS_365_TENANT_ID, DYNAMICS_365_RESOURCE. Saved creds are used automatically when omitted; never echo the secret back.",
      "type": "object"
    },
    "credentials_path": {
      "description": "deploy / credentials op=import: path to a local.settings.json holding the DYNAMICS_365_* values.",
      "type": "string"
    },
    "cubby": {
      "description": "focus/status/...: prototype cubby slug",
      "type": "string"
    },
    "customer_name": {
      "description": "start: the customer/company the prototype is for; appears in the demo UI. Extract it from the transcript if you can.",
      "type": "string"
    },
    "deploy_agent_path": {
      "description": "deploy: path to copilot_studio_deploy_agent.py if it is not already next to this agent in the brainstem.",
      "type": "string"
    },
    "egg_b64": {
      "description": "egg op=import: the .egg bytes as base64 - the rapplication's static upload path (alternative to path=).",
      "type": "string"
    },
    "expect": {
      "description": "adjust: comma-separated expected keywords",
      "type": "string"
    },
    "force": {
      "description": "start: overwrite an existing prototype cubby",
      "type": "boolean"
    },
    "hpa_source": {
      "description": "start: HPA template lineage as 'owner/repo:Template Name' (e.g. 'kody-w/m365-agent-templates:Know My Customer'). Recorded on the prototype so action=hpa op=export can inject the prototype's mutations back into that template (updated README + instructions in exports/hpa_update/).",
      "type": "string"
    },
    "inject": {
      "description": "test target=twin with explicit twin_url only: copy the built agent.pys into twin_dir first (default true)",
      "type": "boolean"
    },
    "instruction": {
      "description": "adjust: free-text change request. The agent does NOT interpret it - it returns the current demo script so YOU can decide the new wording and re-call adjust with the structured fields (turn=, user=, assistant=, expect=, remove=, add=). Prefer the structured fields directly.",
      "type": "string"
    },
    "max_capabilities": {
      "description": "start, fallback analyzer only: cap on how many capabilities to extract (default 5).",
      "type": "integer"
    },
    "merge": {
      "description": "template op=use: fold the template INTO the existing prototype (capability union, transcripts concatenate, identity and HPA lineage survive) instead of replacing it - how a transcript, an HPA and an industry template compose into ONE prototype.",
      "type": "boolean"
    },
    "name": {
      "description": "start: short prototype name; becomes the cubby slug, e.g. 'contoso-claims'. Defaults from customer/transcript. capability op=remove: the capability name to remove.",
      "type": "string"
    },
    "op": {
      "description": "declarative: export (package the prototype as a Microsoft 365 DECLARATIVE AGENT - a Teams-sideloadable app zip in the HPA reference shape; use when asked to output for Teams / sideload / declarative agent). twin: up (provision/refresh + start + repoint the iframe; allowed past the gate) | down | status | provision. credentials: import (save the user's app registration + Power Platform details from a local.settings.json) | export (write them back out as a file to move machines) | download (return the raw values for a client-side file save - used by the rapplication's static export button, not for chat) | status. capability: add | update | remove (evolve the prototype from new requirements). template: search | use | oneclick (agent stacks from the template library as pipeline inputs; oneclick = prototype + build + tests + export + autonomous Copilot Studio deploy in one call).",
      "enum": [
        "up",
        "down",
        "status",
        "provision",
        "import",
        "export",
        "download",
        "add",
        "update",
        "remove",
        "search",
        "use",
        "oneclick"
      ],
      "type": "string"
    },
    "packager_path": {
      "description": "deploy: dir containing wrapper_generator/solution_packager.py (the the work distro utility). Default discovery: T2P_PACKAGER env, then the known repo locations. 'off' disables it (skeleton fallback).",
      "type": "string"
    },
    "pain_markers": {
      "description": "start, fallback analyzer only: comma-separated phrases that mark a pain/need sentence in this transcript (e.g. 'we need,takes hours,no way to'). Only used when capabilities= is omitted; sensible defaults exist.",
      "type": "string"
    },
    "path": {
      "description": "credentials op=import: path to the settings file to read. op=export: where to write it (default ~/Desktop/rapp_deploy.local.settings.json). egg op=import: the .egg file to reload. egg op=export: where to write the .egg (default ~/Desktop/t2p-<slug>-<date>.egg).",
      "type": "string"
    },
    "pattern_from": {
      "description": "deploy: EXPLICITLY borrow a BUILT HPA's solution anatomy ('owner/repo:Template Name') - topics, actions, workflows, Dataverse/connector wiring - filled with this prototype's content. When omitted the the work distro mcs_solution packager builds the solution natively (the default).",
      "type": "string"
    },
    "pattern_zip_path": {
      "description": "deploy: local path to an HPA solution zip to borrow (offline override of pattern_from).",
      "type": "string"
    },
    "publisher": {
      "description": "deploy: solution publisher display name (default: Microsoft Research and Development, the the work distro library publisher - NEVER the pattern HPA's)",
      "type": "string"
    },
    "publisher_prefix": {
      "description": "deploy: schema customization prefix, 2-8 lowercase alnum (default msrnd)",
      "type": "string"
    },
    "query": {
      "description": "search: term to find across prototype cubbies",
      "type": "string"
    },
    "remove": {
      "description": "adjust: remove the turn instead",
      "type": "boolean"
    },
    "return_b64": {
      "description": "egg op=export: include the .egg bytes as base64 in the result so a browser can save the file itself (static download).",
      "type": "boolean"
    },
    "serve": {
      "description": "new_prototype: start the prototype's own twin and return its URL (default true) - that twin serves another full rapplication so prototypes run side by side.",
      "type": "boolean"
    },
    "skip_twin": {
      "description": "export: allow exporting with only the local run passed",
      "type": "boolean"
    },
    "target": {
      "description": "test: local in-process twin or live twin over HTTP",
      "enum": [
        "local",
        "twin"
      ],
      "type": "string"
    },
    "template_id": {
      "description": "template op=use/oneclick: the stack id from the AI-Agent-Templates library (op=search lists them, e.g. proposal_generation_stack).",
      "type": "string"
    },
    "templates_source": {
      "description": "template: base of the library - a raw-GitHub URL or local mirror dir. Default https://raw.githubusercontent.com/kody-w/AI-Agent-Templates/main (the public site's data).",
      "type": "string"
    },
    "threshold": {
      "description": "test: pass threshold for keyword score (local 0.6, twin 0.35)",
      "type": "number"
    },
    "transcript": {
      "description": "start (REQUIRED): the full transcript text, verbatim, exactly as the user pasted it. Do not summarize it - pass the whole thing.",
      "type": "string"
    },
    "turn": {
      "description": "adjust: 1-based demo turn number",
      "type": "integer"
    },
    "turns": {
      "description": "drive: play the first N demo-script turns against the twin (default: all). The open rapplication shows each exchange live.",
      "type": "integer"
    },
    "twin_dir": {
      "description": "test target=twin with explicit twin_url only: agents dir to inject into. Ignored for the dedicated-twin default.",
      "type": "string"
    },
    "twin_source": {
      "description": "twin: brainstem kernel dir to copy from (default: the brainstem hosting this agent, else ~/.brainstem/src/rapp_brainstem)",
      "type": "string"
    },
    "twin_url": {
      "description": "test target=twin: EXPLICIT twin /chat base url. Omit it (default) and the prototype's OWN dedicated twin is provisioned and started automatically - a completely separate process, port, memory and agent set per prototype. Only pass this to target some other twin.",
      "type": "string"
    },
    "user": {
      "description": "adjust: replacement user message for the turn",
      "type": "string"
    },
    "user_input": {
      "description": "drive: a single message to send to the twin and play in the UI - use this to SHOW the user something in their open rapplication instead of describing it.",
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

Transcript2PrototypeAgent - transcript in, working prototype out, one cubby per prototype.

A single-file rapplication for the RAPP brainstem. Paste a business transcript
and this agent walks the full prototyping pipeline conversationally, keeping
every prototype isolated in its own cubby (~/.brainstem/cubbies/<slug>/, the
same rapp-cubby/1.0 anatomy RappAgent uses, so cubby_list / super_rar /
cubby_egg all see it).

THE PIPELINE (one prototype, one cubby, one state machine):

  1. start      transcript -> analysis -> turn-by-turn demo script ->
                the static M365 Copilot demo template is generated with the
                script injected, base64-encoded ("bytecode"), and surfaced in
                an iframe inside the rapplication shell HTML. Scripted mode:
                every send is answered from the embedded script. Drive it
                with the Up arrow + Enter, exactly like the house demos.
  2. adjust     conversational edits to any turn, at any stage, regenerate
                the injected bytecode in place. The iframe always reflects
                the current demo script.
  3. build      the ACTUAL agent.py files are generated into the cubby's
                agents/ folder, grounded in the same analysis the demo used.
  4. test local the generated agent.pys are loaded in-process (a local twin)
                and the demo script is replayed against them turn by turn,
                scored, and reported.
  5. test twin  the agent.pys are injected into a live twin/brainstem
                (hot-reload, git-invisible to the twin) and the SAME demo is
                replayed over HTTP against /chat. The same rapplication
                iframe is regenerated in live mode pointed at the twin, so
                the demo you rehearsed now drives the real agents.
  6. export     everything is bundled into ONE factory singleton
                <slug>_factory_agent.py in the cubby's exports/ folder.
                THIS IS A GATE: the pipeline stops here. The singleton is
                the handoff artifact for the next stage of the process.

Browse prototypes with list / search (super-rar style, metadata + file
content) and pick one with focus. Everything runs fully local.

THE CALLER CONTRACT (nothing hardcoded): the LLM hosting this agent is the
intelligence; this file is the plumbing. Every input arrives as a parameter
and every parameter description tells the caller exactly what to provide -
that metadata is ALL the caller has. The preferred start path is the caller
analyzing the transcript itself and passing capabilities= (see the parameter
description for the exact JSON shape); the built-in keyword heuristic is only
the documented floor, and even its knobs (pain_markers, capability_vocabulary,
max_capabilities) are parameters. Free-text adjust instructions are returned
to the caller with the current script so the CALLER decides the wording and
re-calls with structured edits.

MIT (c) Kody Wildfeuer.

## In this folder

`transcript2prototype_agent.py` is `@kody-w/transcript2prototype` 1.0.4 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
