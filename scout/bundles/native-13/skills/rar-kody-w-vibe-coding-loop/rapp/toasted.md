---
name: "rar-kody-w-vibe-coding-loop"
description: "Returns prompt templates for the kody-w.github.io/learnwithkody publishing loop. Provider-agnostic \u2014 feed the returned templates to whatever LLM you have. Actions: ideate, worker, wrapper, ship, loop."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/vibe_coding_loop", "rar_sha256": "c0329a49a1dccb8873b83964d0fa8ce231a24ede94051343162b37bef7149b1f", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["publishing", "orchestration", "vibe-coding", "single-file-html", "loop"]}
---

vibe_coding_loop_agent.py — RAPP agent that runs the kody-w.github.io/learnwithkody publishing loop.

Drop into any RAPP brainstem's agents/ directory. Returns templates that
the host LLM (or another agent) executes. The agent is stateless and
provider-agnostic — it does NOT make LLM calls itself; it generates the
exact prompts you feed to your model so you can run the loop with any
backend (GitHub Copilot SDK, Azure OpenAI, Anthropic, Ollama, etc.).

Loop documented at: https://kody-w.github.io/loop/

Actions:
  ideate(domain)              → ideation prompt for your LLM (returns 10 demo concepts)
  worker(prompt, lib, path)   → worker brief to dispatch to a sub-agent
  wrapper(demo_path, prompt)  → Jekyll example-post template to fill in
  ship(slugs)                 → shell command sequence for commit/push/verify
  loop(domain)                → full step-by-step plan for one round

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "Which template to generate.",
      "enum": [
        "ideate",
        "worker",
        "wrapper",
        "ship",
        "loop"
      ],
      "type": "string"
    },
    "category": {
      "description": "simulator|game|tool|prompt",
      "type": "string"
    },
    "demo_filename": {
      "description": "Filename of the demo (e.g. '42-foo.html'). Used by wrapper.",
      "type": "string"
    },
    "difficulty": {
      "description": "beginner|intermediate|advanced",
      "type": "string"
    },
    "domain": {
      "description": "Domain for ideation (action=ideate or loop). E.g. 'first-person 3D environments'.",
      "type": "string"
    },
    "highlight": {
      "description": "Signature term to highlight in prompt block.",
      "type": "string"
    },
    "lesson1": {
      "type": "string"
    },
    "lesson2": {
      "type": "string"
    },
    "lesson3": {
      "type": "string"
    },
    "lib": {
      "description": "Approved external library for the worker. Default: 'three.js'.",
      "type": "string"
    },
    "order": {
      "description": "Sort order in catalog.",
      "type": "integer"
    },
    "output_path": {
      "description": "Absolute path where the worker writes the HTML demo (action=worker).",
      "type": "string"
    },
    "prompt": {
      "description": "Creative brief for a worker (action=worker).",
      "type": "string"
    },
    "slug": {
      "description": "Kebab-case identifier.",
      "type": "string"
    },
    "slugs": {
      "description": "Space-separated slugs (action=ship).",
      "type": "string"
    },
    "stack": {
      "description": "Comma-separated stack components.",
      "type": "string"
    },
    "tagline": {
      "type": "string"
    },
    "tags": {
      "description": "Comma-separated tags.",
      "type": "string"
    },
    "title": {
      "type": "string"
    },
    "what_this_is": {
      "type": "string"
    },
    "why_mind_blowing": {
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `vibe_coding_loop_agent.py` and embedded as the fenced Python below (sha256 c0329a49a1dccb88…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `vibe_coding_loop_agent.py` first:

```bash
python3 vibe_coding_loop_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 vibe_coding_loop_agent.py   # or on stdin
python3 vibe_coding_loop_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/vibe_coding_loop_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/vibe_coding_loop_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/vibe_coding_loop/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
vibe_coding_loop_agent.py — RAPP agent that runs the kody-w.github.io/learnwithkody publishing loop.

Drop into any RAPP brainstem's agents/ directory. Returns templates that
the host LLM (or another agent) executes. The agent is stateless and
provider-agnostic — it does NOT make LLM calls itself; it generates the
exact prompts you feed to your model so you can run the loop with any
backend (GitHub Copilot SDK, Azure OpenAI, Anthropic, Ollama, etc.).

Loop documented at: https://kody-w.github.io/loop/

Actions:
  ideate(domain)              → ideation prompt for your LLM (returns 10 demo concepts)
  worker(prompt, lib, path)   → worker brief to dispatch to a sub-agent
  wrapper(demo_path, prompt)  → Jekyll example-post template to fill in
  ship(slugs)                 → shell command sequence for commit/push/verify
  loop(domain)                → full step-by-step plan for one round
"""

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    try:
        from basic_agent import BasicAgent
    except ModuleNotFoundError:
        class BasicAgent:
            def __init__(self, name, metadata): self.name, self.metadata = name, metadata

import json


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/vibe_coding_loop",
    "version": "1.0.1",
    "display_name": "Vibe Coding Demo Loop",
    "description": (
        "Returns prompt and shell-command templates for shipping batches of single-file HTML demos to a Jekyll site; makes no LLM or network calls itself."
    ),
    "author": "kody-w",
    "tags": ["publishing", "orchestration", "vibe-coding", "single-file-html", "loop"],
    "category": "workflow",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {
        "action": "loop",
        "domain": "first-person rooftop scenes",
    },
}


_CONSTRAINTS = """CONSTRAINTS (non-negotiable):
- ONE HTML file. All CSS/JS inline.
- Approved external lib: {lib} from CDN. Nothing else.
- No API keys, no backend, no fetch() to external services.
- Must run instantly. Visible / playable within 1 second of load.
- DO NOT modify any other file. DO NOT touch git. DO NOT spawn subagents."""


_IDEATION_PROMPT = """You are helping a human grow a vibe-coding examples catalog
(reference: https://kody-w.github.io/learnwithkody/). Generate 10 audacious
single-file HTML demo concepts in the domain of: {domain}

Constraints per concept:
- Runs in a browser tab from one HTML file
- Approved external lib: three.js from CDN (or pure web platform)
- No API keys, no backend, no fetch() to external services
- Beautiful within one second of load — no setup screens
- Ambition that makes the viewer say "I can't believe this is one HTML file"

Format each entry as:
- Bold title
- One-line italic hook (what the viewer sees)
- Blockquote of the actual prompt I'd send a worker, with one bold
  signature technical term that names the demo's defining trick

End with a four-tier ranking:
- Highest hit-rate (likely nailed first try)
- Hardest but most spectacular
- Best for a video / Twitter clip
- Best educational reach"""


_WORKER_BRIEF = """You are building one mind-blowing single-file HTML demo for
kody-w.github.io/learnwithkody — a vibe coding examples site.

{constraints}

THE DEMO TO BUILD:
{prompt}

WRITE TO: {output_path}

After writing, report back in under 150 words: what's beautiful about it,
key implementation details, any compromises you made."""


_WRAPPER_TEMPLATE = """---
title: "{title}"
slug: {slug}
order: {order}
featured: true
tagline: "{tagline}"
category: {category}
difficulty: {difficulty}
status: live
tags: [{tags}]
stack: [{stack}]
demo: /learnwithkody/demos/{demo_filename}
repo: https://github.com/kody-w/kody-w.github.io
highlights:
  - {highlight}
prompt: |
{prompt_indented}
lessons:
  - "{lesson1}"
  - "{lesson2}"
  - "{lesson3}"
---

<section class="lwk-section">
  <h2>What this is</h2>
  <p>{what_this_is}</p>
</section>

<section class="lwk-section">
  <h2>Why this is mind-blowing</h2>
  <p>{why_mind_blowing}</p>
</section>

<aside class="lwk-try-embed">
  <div class="lwk-try-embed-head">
    <span class="lwk-try-embed-label">Live demo</span>
    <a href="/learnwithkody/demos/{demo_filename}" target="_blank" rel="noopener" class="lwk-try-embed-open">Open in new tab ↗</a>
  </div>
  <iframe src="/learnwithkody/demos/{demo_filename}" title="{title} — live demo" loading="lazy" sandbox="allow-scripts allow-same-origin allow-pointer-lock"></iframe>
</aside>"""


_SHIP_SEQUENCE = """# Validate every YAML
for f in _examples/{slugs}.html; do
  ruby -ryaml -e "YAML.load(File.read('$f')[/---\\n(.*?)\\n---/m, 1])"
done

# Tests
python3 -m unittest discover -s tests -p 'test_*.py'

# Check for concurrent commits before pushing
git fetch origin master
git rev-list --left-right --count HEAD...origin/master

# If divergent: git pull --rebase origin master  (no destructive force-push)

# Stage, commit, push
git add _examples/ learnwithkody/demos/
git commit -m "learnwithkody: round N — <table of demos + signature tricks>

Co-Authored-By: <your-llm-id> <noreply@example.com>"
git push origin master

# Watch CI
gh run list --branch master --limit 1 --json databaseId --jq '.[0].databaseId' \\
  | xargs -I {{}} gh run watch {{}} --exit-status

# Verify each URL returns 200
for slug in {slugs}; do
  printf "%-50s " "/learnwithkody/examples/$slug/"
  curl -s -o /dev/null -w "%{{http_code}}\\n" "https://kody-w.github.io/learnwithkody/examples/$slug/"
done"""


class VibeCodingLoopAgent(BasicAgent):
    def __init__(self):
        self.name = "VibeCodingLoop"
        self.metadata = {
            "name": self.name,
            "description": (
                "Returns prompt templates for the kody-w.github.io/learnwithkody publishing loop. "
                "Provider-agnostic — feed the returned templates to whatever LLM you have. "
                "Actions: ideate, worker, wrapper, ship, loop."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {
                        "type": "string",
                        "enum": ["ideate", "worker", "wrapper", "ship", "loop"],
                        "description": "Which template to generate.",
                    },
                    "domain": {
                        "type": "string",
                        "description": "Domain for ideation (action=ideate or loop). E.g. 'first-person 3D environments'.",
                    },
                    "prompt": {
                        "type": "string",
                        "description": "Creative brief for a worker (action=worker).",
                    },
                    "output_path": {
                        "type": "string",
                        "description": "Absolute path where the worker writes the HTML demo (action=worker).",
                    },
                    "lib": {
                        "type": "string",
                        "description": "Approved external library for the worker. Default: 'three.js'.",
                    },
                    "demo_filename": {
                        "type": "string",
                        "description": "Filename of the demo (e.g. '42-foo.html'). Used by wrapper.",
                    },
                    "slug": {"type": "string", "description": "Kebab-case identifier."},
                    "title": {"type": "string"},
                    "tagline": {"type": "string"},
                    "category": {"type": "string", "description": "simulator|game|tool|prompt"},
                    "difficulty": {"type": "string", "description": "beginner|intermediate|advanced"},
                    "tags": {"type": "string", "description": "Comma-separated tags."},
                    "stack": {"type": "string", "description": "Comma-separated stack components."},
                    "order": {"type": "integer", "description": "Sort order in catalog."},
                    "highlight": {"type": "string", "description": "Signature term to highlight in prompt block."},
                    "lesson1": {"type": "string"},
                    "lesson2": {"type": "string"},
                    "lesson3": {"type": "string"},
                    "what_this_is": {"type": "string"},
                    "why_mind_blowing": {"type": "string"},
                    "slugs": {
                        "type": "string",
                        "description": "Space-separated slugs (action=ship).",
                    },
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kwargs):
        action = kwargs.get("action", "").lower()

        if action == "ideate":
            domain = kwargs.get("domain") or "single-file HTML demos"
            return json.dumps({
                "status": "success",
                "action": "ideate",
                "instruction": "Feed the following prompt to your LLM. It will return 10 demo concepts.",
                "prompt": _IDEATION_PROMPT.format(domain=domain),
            })

        if action == "worker":
            prompt = kwargs.get("prompt") or "[insert creative brief]"
            output_path = kwargs.get("output_path") or "[insert absolute path /.../learnwithkody/demos/NN-slug.html]"
            lib = kwargs.get("lib") or "three.js"
            constraints = _CONSTRAINTS.format(lib=lib)
            return json.dumps({
                "status": "success",
                "action": "worker",
                "instruction": (
                    "Dispatch this brief as a sub-agent (parallel to other workers). "
                    "DO NOT have the worker spawn its own subagents."
                ),
                "brief": _WORKER_BRIEF.format(constraints=constraints, prompt=prompt, output_path=output_path),
            })

        if action == "wrapper":
            prompt_text = kwargs.get("prompt") or "[verbatim worker brief]"
            indented = "\n".join("  " + line for line in prompt_text.splitlines())
            tags = kwargs.get("tags") or "fps, three-js, game"
            stack = kwargs.get("stack") or "HTML, JavaScript, three.js"
            return json.dumps({
                "status": "success",
                "action": "wrapper",
                "instruction": "Fill in the placeholders, then write to _examples/{slug}.html",
                "template": _WRAPPER_TEMPLATE.format(
                    title=kwargs.get("title") or "[Title]",
                    slug=kwargs.get("slug") or "[slug]",
                    order=kwargs.get("order") or 99,
                    tagline=kwargs.get("tagline") or "[Tagline — quote if it has colons]",
                    category=kwargs.get("category") or "game",
                    difficulty=kwargs.get("difficulty") or "advanced",
                    tags=tags,
                    stack=stack,
                    demo_filename=kwargs.get("demo_filename") or "NN-slug.html",
                    highlight=kwargs.get("highlight") or "[signature technical term]",
                    prompt_indented=indented,
                    lesson1=kwargs.get("lesson1") or "[Lesson 1 — one specific technical sentence]",
                    lesson2=kwargs.get("lesson2") or "[Lesson 2]",
                    lesson3=kwargs.get("lesson3") or "[Lesson 3]",
                    what_this_is=kwargs.get("what_this_is") or "[What this is — one paragraph, concrete]",
                    why_mind_blowing=kwargs.get("why_mind_blowing") or "[Why this is mind-blowing — end on a punchline]",
                ),
            })

        if action == "ship":
            slugs = kwargs.get("slugs") or "demo1 demo2 demo3"
            slug_brace = "{" + ",".join(slugs.split()) + "}"
            return json.dumps({
                "status": "success",
                "action": "ship",
                "instruction": "Run this shell sequence to validate, commit, push, and verify.",
                "shell": _SHIP_SEQUENCE.format(slugs=slug_brace),
            })

        if action == "loop":
            domain = kwargs.get("domain") or "[a specific domain — e.g. 'first-person rooftop scenes']"
            return json.dumps({
                "status": "success",
                "action": "loop",
                "instruction": "Execute these steps in order. Each step gives you what to do AND what to feed your LLM.",
                "plan": [
                    {
                        "step": 1,
                        "title": "Ideate",
                        "what_to_do": (
                            "Feed your LLM the ideation prompt. It returns 10 demo concepts. "
                            "Present them to the human and wait for approval."
                        ),
                        "call": {"action": "ideate", "domain": domain},
                    },
                    {
                        "step": 2,
                        "title": "Dispatch",
                        "what_to_do": (
                            "For each of the 10 concepts, generate a worker brief and dispatch "
                            "as a parallel sub-agent. Number demo files NN-slug.html (next "
                            "available NN). Send all 10 dispatches in ONE message — true "
                            "parallelism. CRITICAL: include 'DO NOT spawn subagents' in every brief."
                        ),
                        "call": {"action": "worker", "prompt": "<one of the 10>", "output_path": "<path>"},
                    },
                    {
                        "step": 3,
                        "title": "Wrap",
                        "what_to_do": (
                            "When each worker reports back, write a Jekyll example post in "
                            "_examples/{slug}.html using the wrapper template. Quote any tagline "
                            "with embedded colons — Jekyll YAML strict mode will reject unquoted ones."
                        ),
                        "call": {"action": "wrapper", "demo_filename": "NN-slug.html", "...": "..."},
                    },
                    {
                        "step": 4,
                        "title": "Ship",
                        "what_to_do": (
                            "Validate YAML, run tests, fetch remote, commit, push, watch CI, verify URLs."
                        ),
                        "call": {"action": "ship", "slugs": "slug1 slug2 slug3 ..."},
                    },
                ],
                "reference": "https://kody-w.github.io/loop/",
                "skill_md": ".github/skills/vibe-coding-demo-loop/SKILL.md",
            })

        return json.dumps({
            "status": "error",
            "message": f"Unknown action: {action!r}. Try: ideate, worker, wrapper, ship, loop.",
        })
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
