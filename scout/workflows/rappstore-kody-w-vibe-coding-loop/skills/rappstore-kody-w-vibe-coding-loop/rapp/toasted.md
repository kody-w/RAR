---
name: "rappstore-kody-w-vibe-coding-loop"
description: "Returns prompt templates for the kody-w.github.io/learnwithkody publishing loop. Provider-agnostic \u2014 feed the returned templates to whatever LLM you have. Actions: ideate, worker, wrapper, ship, loop."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/vibe-coding-loop", "rar_sha256": "fcbba7d2b73f340e1bdcf27a263e9f7a50b9d5ae117af80496cfcda287847b1d", "source_kind": "federated-rapplication", "source_commit": null, "author": "kody-w", "tags": ["publishing", "orchestration", "vibe-coding", "single-file-html", "loop"]}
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `vibe_coding_loop_agent.py` and embedded as the fenced Python below (sha256 fcbba7d2b73f340e…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `vibe_coding_loop_agent.py` first:

```bash
python3 vibe_coding_loop_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 vibe_coding_loop_agent.py   # or on stdin
python3 vibe_coding_loop_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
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
    "name": "@kody-w/vibe-coding-loop",
    "version": "1.0.0",
    "display_name": "Vibe Coding Demo Loop",
    "description": (
        "Ship batches of 10 single-file HTML demos to a Jekyll site via parallel sub-agents. "
        "The orchestrator never writes demo code; it dispatches workers, wraps results, ships. "
        "This agent returns the templates you feed to your LLM/sub-agents — provider-agnostic."
    ),
    "author": "kody-w",
    "tags": ["publishing", "orchestration", "vibe-coding", "single-file-html", "loop"],
    "category": "workflow",
    "quality_tier": "core",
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

<!-- rci-capsule:v1:H4sIAAAAAAAC/717eXebyLbvV9HzP51cJUYCgUTey1uPSQIxiFFIOumVxSgQoxgFffq7v0KyHTu2u3PuOudmJTYUxd679vjbVeSPO6uugqy4+3IXZW73ub37dOd6pVOEeRVmKRhWvaou0nKUF1mSV6PKS/LYqrxy5GfFqAq80e29+2NYBbV9H2ZQ7FlF2oLb4ckor+04LIMwPY7iLMvvR3KRNaHrFZ+tY5qVVeiMvtXwZDob+Z7nXikWV5bDzROzKhu1AbhqvGIkCOKoy+pRYDXe/YhwBkHLLyNAE0z4NGqzIvIK8Luw8ny4AMzzTzfmYHXexQJEvfLuyz9+/3QXguu7L3/cObFVgqG7bWh7VOYCaQUwnzh6aQXeia30CB7mHVBVCu4BWbD6BAy5nj96uPtQerH/afRf/xW1VnEsP375lo4e/lhXGUdfR7dH90ev+vDt7jb67e7T6Nvdt7uP93HWesWHj9/SHy+G/tO7X8Gs2xK/3T0jPfxxs8QKX5G/jQLCI2Cob3clWFPsffbD2BuxuiiMXC/JSsD5Bamb6kenMkvv3TrJyw9/vJww/AHEKquqwctfhuvacbwS3Hx6a+bjIr88E//NiWFaVkX9bPby0R38LAaqGRzo0Qezwf5XR7gfcdWoDeP4UfLp5LqwkZOljpdX5f077G6kBk7fOZohdG4jfZfVjSjr94MxrerDTX9fb78+/kTkz78y080DX5npQfqfzPQoyIOZ/gH04BXVyCmArsLGG9lF6Pm//2ynrK7yuvqeW1XwM8Fnj15Rtewyi+vKG11fhO7v719GK3R1CkiSPpdxfbwPqiR+xToO7Z9ZgqEnVlVQeN796ZVnAYMAAwNVViV4/Tu1kTRdJThJ1x4VDqh8Bf8+/g965KOlfsUjP7yec5tHhyVQpxMAZw3Lm71GVjmyRmVtgyQHUsjoQ24VVhx78eC7GXDq4iFNlR/vRz9r6hnlzUja6NdEd42E2zsjwK5NRyFQZAZ+Ay5XJoOrvyb08c2lXYW8Or+5UXlG/U6qHLN8NMQzU319dv3pwYO/3n59eu6EX59d/2uxcsvS7wTL98q7/G3EgJpgg1hJHtXzdsSEqQuUBFLKwPUbkOju/pSFKaA3KGQ0Bn6deteidr0A+fSZCPdlHofV8KD88PEnB62sY/mziMPYk4B+DlR3DYvPJ3B1tBLvZ+GA9zrRz0Sug09Uhpz9abS2Gku7VucHkm9E2n82Yh7t9YtJfEjNQJeD94JS7nhBFoPaf1WIl4IaHYJkBGLi+2NZhv4YMs+f19TzDpNHVHDzX5WQZeDAOiPKAqEzjz78dkhVwIje15emGoZ+OJM+3P7+JueroYBwL98fRn68Pty9/3ZWgLW/fP069PA+jr/zHnCnwfe+/uxjw+Az0W8Dj3DqXGdAtyDcwgpkkBIk4BjE8vvCOUClx6zoXnJ5HH1ic3Pfd2i4oe+HTh1XP1H5Mf5Ex3IbC5Ro911aQwx9HX68Z4ohPL5ef74nDShm3wfAkwKZfxLo+aMnmZ7XvXflCsJjEIN/1UuKT8PPnCE8piDGCuDhnhOkoWOB/O8Vyfs2eEg5j7nq6+PFO9NBvIAgn74U5GHwhxjCdWA0fXSMDPhImXtOCEzyTLJy4AQs8r50N8rwW+zgV+zgv6ODvEUHeUUHeZ/O0BF8H4ru97B8Sez5kx8UTTB6K9Lg7zNlDMX5CPJa8OkKG0H+9P6Kafc9AXb5bt9A6c+MXz59zrx74j3M+Pww41EQL3WBMAA15HXqBEMgvy3Dv1Rdh9bnVWkdXPxVxboOPkk7hMf0Gj/w9SfyqmCB6d/tAiT0az3941pBB3kfquqV3K1qgoJ5ffbn/2iduq3814qUWqc305SBFw+BcK6HQBjqUmPFoXttK50sSUJQdfO6BH5iAWsB3BH63XsNxpXWtURpLCd/1xjFYCTqqT5dFfT1hxr/JbMOvex/rwv8h/Uj9B9eePS/++P96Dc/LMrqMyjwQ+gVWeZXWT4qHQ8An99+/x814G2Nv2ZA5uI5Q1cDMEUJclvl5eUAOq619X7EWACbD4OjI2ioyuveQXtNBRnQwYiQ6Kfb6xbEU2/5XusYW1e+/3g7Qfzx9vCjLrzBcqPpp7+a9YBJhqVx7/fMP+bf0l323c3+olH5MX35fJVXaHbtzAf3uhWga1ddPGz8vOqo321YfnCQC28oJwPtZNDrwCOoEyu9Bk5rAUgyIG0AJYsMhNj9X1H8+JdLB5XrGmV/vLPVMPoRAl8ePP7Pdwi+N/5LBoV/1aCP3eK/2aRAm97g55l/VTYw2qO9QMcBwrcA6gDF5XmLdLWF+9i8/r1Rrz3tUyP71Nzej6Q6sQHRq5cMmKocPQdSow/p0MT9Av3GCmPLjj3wOmiLtaEiAl5XB3yQ0rvG9UZiRgnIIoD9Y/YC+cD7BRaP0odlcj+iVE7nKEL4Amg6ce16o98eGu5bg/3UWP82MB22Hrub4v797vq0D/FiZ+rb3f8Z4MmTSf/vbcKLDZ7rrOESPPyPODbyq45tAgT173Vqc2gRr1794LaFl2dFVY7sAfM/NI/WaO1FHXCThw5ylGdlNRjs773hzaZzVA87pbftlluv+7QNfT9Srj2VlXaPLdkvcBn21kYeiBDXBWn31oU9uu2D6HtCFECFKkKnGiUZcMSHHc2TBwbq9NrJDejQK/8DrvfU0I9etUVfXvdEYOT+/v726HrxH3G62a86nfYezPtvO932AfFdjfJpVAzY0CuHNOp7Q54sgIpe48H2mkMp7tMDKhwZqvAfMNYDqh094fUvD5fTKyKHrz+R0b9smN/fBDqF53vFgIRvfIKqyssvEPT6wAdANeg9GBwBV/6euA8ec3sJuo6WUBPa3mfnetzyeXC9z1dKGs8Jwn3yemfgJSb+W/T5Enl6RZG93rb6dvdQSIZJ/rc7I43SYVP1pnSg/9vF/yr+vB/pRfdrp0wvuPz5EVjiOWQdjpmGhX+/Lfz78Mr3WyXNu8fEMOxqjW57x9WATYEblv+d07ZBYXQBMHyYAhg2JK4rZXvY0QXBlvxW3riUEKixBUg3WdHdjx7P/J6dvwEhvqVXGDek1wE3fhgAXHrbzL7S+AhS8BWHA4iog5k38Ye2CpjBG/r7AXF8S/P3DgABKnSzAT2AEpxYkXdlM0RCOWx2e7H/v4cpj2jmqo9vAFsAEz3g1hu2v50jPpwRDekUgJXrHaCV3gIaSDeoZ3TNzUAr39KhpAyA48MqrNjaHlFZHsZZNdJo/tOI6IdNnE3upQSIcALoAag0dD6NNnFsJdanEcgM9x+vyh6ODcEqnDq57TZb1ZfR3wQOeOvxEHNwm5uHPRw/ffwpnmp4isM/w/Urln7C8x/eA+7Xfeub33543MKPQ/vT9TDo4w/qLzDi0CM9nW9kzw81rtRu3v/hWjcGMo9nBB+fqL2szp+v1fnRr64t122HeKA2hNCtMf74OiXeqN069CH3DuD1qVMfFHBLyNCQj6FbEh5oDip+W5dPNP16aPpB5flsd5+vfeLQ4V1pDvCryOrUHQ6BQ9AGl97dlxTM/3Q3VMhXB8bD2TCAmIlXgQ56OFcG2gD6qULvendLJsPVyzN2MwgH9T7TyqOTX0+s0zq5+/KPh54GDNwMNFzc1A+uBtUNMg4y/P7pruryQbgBUqTHIf88buO+5l2GSQ24ZsU/h53df1ZZFv/zZsO7N+i8AAiviS0fnjxi1qv/fbhtLczgz36WXXHEbwDeGyWIDrt7dKH7N7k9bRu/ZmV7xzAFSvonyGxekXhuCJb4z8dd5TepXb3gNSX6tg8y2PspsD7cTPX1pvNh72RQLRCbeb1NgtAjL23CIkuTa7fw5lKetodf89eebRMX13b5afKPY6iRHWdO9Cbphw3fgfA7z+C/eIa8/Sy0XwtKXNt1YDbQz3lFasVD+igs0BY9fgty88z7Ee35FjDbl9Fvj4dUb2vlukPzhkYAyr/t3gwKAL5rxdnxGYHB5Efw4kDhRzP0hsAvjrtbUKlenKNeG4hbWX36IuLJ8rc5H98U+yE+XvGjXhza37Y4Hpn9Ct0h972mynu2ZX92rPK6T5NWoR++Ey/X3PmGOnPL8T6X3pCahpp02wB+FGhIHe+IM5ytvLHKIfs+J3c9vATpNwfpcjiHfovWQ7/0prMNhzx/z2aY9TbpoR14k/DzY4B3Jrzcrn9jEphVgDIDwJE7JOGHFP4jx2b20KVdvQKk0dtnQX8AVFlZoIuwHmrAMOW2KhAun0sHeC00vZ+A1YD7G/gDz/7fDSC8gMXxraoM08rAglEMzPMd27bmLmzPER+ZTbyp7To+PLdgDPFwf26hExt3UcubTueWv5jMcMzxHdeCF/PFbG5Ph+RYArTgDBB0qJmPJe1hMAIKGbh47rUEuZ+HDA2q3zUzXhWSD9t7RTNoBBS1m/R/3NnYDLzGzkqOuP2hoPnWRnaC3Qmr8WUqi8puzaPcnhC0Gg0pLucnVVcspwcnVNGdljRha1AKwpSMSIaEmIg9n/ex4sxcq9iMx7CObmqPUAIlo7aVLXk1bZIg5ebYuPaL9MwWdYlJq7JSE2Z/rtViaR3O0jGsD0t2Bi/n0LiHxusFNEHsVoUYx5jwjOqtg1w24i6duN0ct3BD1BC2ic5sqfQdSlrNlOI7J2gLWdmqiqHilz4VJ5Muy5lgGYmthOwY78woO6ewgl69YDzFb7s5yS3mUdMnWxU9aW662l4M5iQJ9HEy7vVtoB9RT5tiloJivD2Pg0j1O2bRCRJrL1E/s3bBzqyP1HrF5+LW0DbbxEPOAYfGaBvvKZNKk+k5INUwjTd9N18KQmjKjLG/CMtVhNoXlIIMUlVju0nUU9MaAWcQzTY2LXopa/1KFYP1fo2ivWiUp5XSSHZHbSNCPRwpxVR8LvT004kTOlPTVMyfysszwpV0tRYvZhQIRxRiuRPuoxa6XHkHXbbkxWFvGItACxTpsix9UiCPnLlXx2zPjblDrq7yfS+QuUiKJpyQhyXwH7aFSjsoUfqCRzKFGiBgSpU4CmSZ5uqm3IxxZlf0GASNY0g/lShcmRw188XQ09yunsJ2P1GiAxZxk04zIiby4xWkQ8sikXWp5lbclM2OJc8fcA1PJkq3MtI1nXHnncoy83yjUhjL1ovTRMnpOSfmq5BnDszeXM2xoOLkRZp5lylFEUx2avatkW+5Y3Y6qNbSWPMMMy9RbNN1NV7GuhChKO8SiA4rLc/N9UV+UPcMNbbkcx4m6y22KTq1PhSisociWJvMFRjXjkE3kX155cyg8dIkzvtdnnOR6cUVKSwvdr6UE6eKNhy1PSSCI/rk9LzksGZTdr1EQStKruF+v1HSqNjOUuMQCwykz8KtulkUvUR7hpVzU1iD9AyeyRNLgfZqT2T5no47ZLJerOtTtD8bzjabUvJ8tT9GiZiQiRiFIceF2GohjOvOLqDLXtqnbmxjmz2eLs6SzDiHXqXI+rSOeXpDF/7C6Wr67HbL4mS34XYpmlmPyJpfK7Kun7Qc31UneiJ1Pope/Mu82kuGDGPnAKuUbYb6J02XT3saO2My8H6bNFfhYqN5U3kVKeHZkRzgVsGUr+LZFCXwOUFPWHIW7VRKOkskoWQCdNDDqbcrmH4f2kpP8MXWnGwYe+mQE+d0jBdhvT04tF0bTYfKJy3ljjtnqSolo4ayTbjqdi6YiRPBh2qbZ/vVfrbFWsZKVA2drlR3tjaqQ2qQh7ibnMvO86tGN3CoPe5Ete206RxGyjFMOz3OI5Njwe/zU7SGvct27RphLQmzcYW6ZBAjnNTHxyh1xhK9N9O8oqTQXhabfdOsNv6cnCgIOQ6cgBZRLlunS6uHYmHlaOeEW/DrQ3ISxWk8Pdi0pJFn7LAU7SxsaGhXt7DEOmTOr1IMWqOGIx27Jq3O2PnCLlephpuTDKN4BK4JpAJN9WG6pQV1Y2KLDbHdq6eWGyeRQp4UzuGN6iiaBOyS61Rq3TS/eDYK+WyOEocNWcLxGKO2+Sw0FMVaUY7Wz+HZLO0jTD7Rlgaz3YXuJotaOO6hlCDZy7lQ5SIrUUjVE75BLZdCo0iJEJA6Ghppm9A6LiR9t6BokcSU0jsEOZbufUQsi9pw+NyK2uxA+PnsmEXTue/yXnIOzfEepGzXueCpma/2JdcecdIoNYLqF3nhUPBqvfZTV+Q3QndWV5dQ4Nequt6b+WTJLIm5rK811ov6hGYiMaTpouKnSzME2cLUzR1MFFWbHFLbwPDK34CVtZYMdePNZYJv7MVcNm2tk21/QayIo1pf1itxGWCcpSS7tTXvcHLf0L5ZtrmxUsKQ2gjTjmEmqXj2iAVmcEimOu181kCJpVJ+omdcRxm8GbunDNcusMcZPLyzpA1DLuH+dKH3LUbQRE5Z3pGFrGwVmZbDXATmSJDqZo4s0ewYrtZNlaekyS+mGKmsxMgVoPOqdPe6tmNcC41N2booAum4NkQjylKZ4tyYXC1nyyonEHY3PfqweqaimVNwjkiaSiQjB1heepwXCO2Smo0PdSz0Sy812uV4djnaZ0nJLnGxIaOJMpdDGbfEjNo0osorjLIyqCDTj5g76fTVEo7ENRbxy0o9cCe445sgrtelItIeviymdlJM0ALVrEDmQr2Ui90iM8agTBuEM6OgMKfymWtfyLLVORrDI5ZMFpoFS6J2CbidtiUVlWsOdCAt5VZOG/5g6uxyI0jhJD9KYdDqJCtnFroqFlJ+OUW0oyxPREILSEfXvMyE9WTvmPgkdyOjNI3pdlasPdxcIoJHzPmIySKYZVTpzMYNUXQhfZa1RWjt180mIiJmr0bsxhufpCzUBcrTeK9fMKm4y9fmpTtnnhjm9OlI7jVjrlWBjc3rfnHB5H6yb/oZttnZvujEXZ5wnYb2S0XzTHHmN4Vi66dju4uO426Ji8d9vT3Czv4UKuMYnlVUv4c9s+CQ5QyXc3G3xtZLeCzrLYaket2HcLBwEXTh7RVztTpYyzg+iBt02UJYVC4Z12i7dscd2ANZRQlBFpaELCa9bEFG0FA4d7I3/EzKgiPNFkq1Z+i245QVU/Es0a9OLTXfEpeewxdcyzQlv5rS467jDpvdHImZmsSXHltMx86ck/U4wdLaQQvJ4nTEX5Qs4SpVtSd9uHdEyuhXsYRvICoxAvNCBGNOG8fHjpTjkjr1mgyQEmNlWMEGisjKMatEGTcWpguTTraLtbt3z5c6CRY+ojJtI8ek7TFIA3GEXAk7e1+asXhUbCRd1co2B6tctpqICgV8mRIk39HN2UsRKxE5cQ9dPOewS8OiwVpHbGt71sjT/Z4WIs9ptInTxYfKqg8kXR+mzngFI/kYpGsoSPd6Mxfp9cKYdWqFT2d4VfQI2uE9GR2gfDFHpxfB6zo3s2eKNO4bvdJidYmzXYLDZJx4i/lmws1dr+tjz5sIycTepokxzgpLtb16T22PeVRO0RnVLjZqI3Ria5wPDYCAizOBi8tUpSbRGPUcBcBrD3MVRt7XNIOMqzwIJY9ri6beozql+jpYt3bBYO7icERd0KznqtJRyoq13fiT6eZUG+ZaJvOGM2dY0EDzAkK8FaHhTSjvLke0iBLGzmS2nciw2tforiqNmj/DJsbK+6OjEwbEyjWXK/FEP+HVpqR8zELSMraOMi2t2gCzLKzmpaKPu26JtOs2b+loXk9EeudNQHD7Hr7vd0KL+acNtpGLOYzJOjEuTT90x0qiCTx5ULQTt4PwAPI9XjHRsUIx1ja9dF2EE0KK0tiuJTccpy1YcbyMF2Pa1NoFv20trJIoL1ysK5G11TksIZMFPK7HrMhRvj9BMSh1gf4kvyGmKTFn0cxbYIzdLWbQZbOj1nuL8mxuseWqTEGO8zra8xzKKbmu5c6CP8FBDBFdaSzlbAwtbAEls3acMNHcjAleK8VL32WquN0TjkCeo2yTEeqmJ+hLKHLnVjy0qw5CwV+IWxHqWPfiWbluQw0l9ZYJha1QakUGTWkE8qUSVLygSuQ1TGgsK1C6TxhOu9p701kdbUFInjrKEeBjtz7vRL60i4RiJqEMjyO9IsKZatl24JdkKcI4uaR3sIIoOes7PTEB1j03chXGebiUzeYAU4yeEGEZFxBOM2ymJDg5J3Vz7Ef9fH85lgrMswbIYafE8gB+WukZtRJQHLfz8pTOi2Rj2ri3BLADz1BBI3y2r0wjao0C0xmFKlB7YdBd2Jz8Cyltl0d9u4pC8XJZ4mNjW443Y9/3qd2u95m+x+lVPxb0OTnjRe9SC5UtcJo7Q+0Upcbeul+Q4/WxVWWQV3kjPLasn+aQcfbl/rCA9iRzijvlXM7jetoj3B6eaABpIzh2iMwiDqcQchb8CKID0LBka+ZythZsTOrrBGYpLGWEVeoiS8HLkLDcUehx1dGTrrGPCL1NNHGn6iS/5kMqYQwiYc6TFX4wV5nd5TTe5RRk7pZnfsZEVpUZiGynajbNispsreg87zrQ+iKJq5iHOpK2znyveHGqZDKC0rtdo1arKK0l6TBGDlumBPCG4cFzs9mKK3vaM9k2A0WCzB1KnHdbZ7nbNhtW68mmS9wkLTatTO/YCvcZ1QeSkgVoqkzDWtfCeH9YLlhtYXiMzbpt0/pRSEWC0a5QHVu6szqo7cWEERZ2nMoGftgKm1rKwzjCt2woEv6JC2cspwQCaRE1qI3S/oDjU8PYwpix5ev+KC8ks63q06Kh+sA/uJPCJjHLXc+NKpzb+KyL3Nk0mlH4gYTO443MN77AqnwoVay2lprtEk1iks9oz6tPwUmR8MxRQA1RwqAn233C90oaLo2w1xrI8jvECdsmYPsxvHEv4S7SEZkoQP+hSCGOugvT8lJBrP0FfXG2Z2iFmNFlZ2mOTGzacwDHe7w0g5TQuW6+J3Ozd9FFhE33/AyBA1LoEPR8VsMLBR0UeT5D1nXEG7JGb0+SOZtOCXRt5ZAAIAOxz40daOEMT+8X1DSD8Yin3Ky6KLqqStVs1nLQrO6Skk0Ifc4bolX5a1ZgqMJUU11x9JSfnWAHXSUL0y84ya7dA8KBBokvFR0+XqBxv07XOrPnWXa2yYLqKGuasJuGmF+1DIkoSkhru33Iu4UrcPiuIQ77na/mIeuAxERwoC6tKny53W7MXFZmZ1z0l/UB3a95pe8Iht9XIrZId1snYwtvFU72bmSd2bN1XE9YxdT3k3w3baEcmzYyY0g2aDcxYwOnJz4ylSkKFwHseyLo7KPlmNmP5yEnRAQBS9w8OSeiSFibVF2HGx03VVNUiX7Dz5f7frsSDvusqbW+sed+PgkjqvFstVW3iwCqUIPluHEVHWsxnwxIsVggO39XoVos2ZzYtpOOxOVwt0jC7ZzhLjt7Lp8sIWHpM2fm2mmyTvYpG3dRghy3VXUO7COuxHntImkNIwvbIiAWoeeGngouv6DddbWITt6YZqTMufj1LpjZ2xM984MFthlvrCM3XWwVgNJMySb4cZdtjEMRjjcUyA5udywLrEZkv52ae4I8YiV78DHmNNmV1T52PaQK1S1rzjN9iXuwW9Id4i64bs/aoawC5TAaI6g6mtmTLa12M+VcrxmpZI4Xq1uBGEGmyXnTI9Nuw+1VrBephpqIQUVKvSSQh8biLkVKkaeDvKGqA1HyNRRC0GIyLYxzz1b8ZFf47AbrG2hJg8xOzxXaa6BZ4Pk+Q/JJurHGsBvs0B2f9FySSbaWe7YolQ665FEASnxMwk6TGt8zrMSOq3axPWcMWJKGOIfe3S7zap4tp1sqQhy7n+E7f11I7vgEMIoYQhahIGKA05DpVfXUKbD4CHptkkRrn8H1ccLXCWoK0Ow4JnvtKKBoSXSWMS+xrl1RjEnPm50dRl5r7Y3mklCr8yRaifYq9C7QRV2Fl/7AkOoYuZBJeSBq9UCOeXZGWbMZd0QYaZosJsik6bJa3lzOvWZMpqVTqifKy1OWkWCoBUGVc3w6006psxU3c2zpx9TSXsf+ZqaFk3nvbBymUOHjXGTPnbbD5XVAq/tjHOf0xtpcuHGMIga1yixYJcu0m9AQVO9qRd+u4W2vsQzq8SYk86iu9sIRow1lW+4Wknw50UtXvWwxoxO8HDmtZL48SQgdL2I+nBCnoGciLFWjuSpMhQaeqhUWofNmgV8yOGniS4JKJpp0e2tvBZLSbzkBBVJH9patcTSwyU2SNCyrg74Bchtzak1WfKAFBtCuDzDLAUWheKx2B/ogxsGxW0rGhJ5haNidDZ2VRHyXp+n4oK5tVtPgbRSUhSarOr213GWGhtTOlAW4iiezYHE8exadH3XiwK5xV56WqLwND462nZ81u5TdPCLrBNYmOXwsmJ7i1fg0xTv5lJJOBsOshG6KglCIPjdEH9PzBG7XPZQ2gu97C4kBDOo4YQ/s0WldWKRXB6bPlEoL49JE6Ms5oeXp8UKfUnMsTU6HabMG0RapTGTXHWk1JXcao5Uqrh29njMo03GzaFfEwp5fhp2AWOYE9CrxjkEhK5lP5Diwig0iwakGCRI8RuzTZeZWzUQ8TzvEsN2VOnYNgtwx9RgtYWTWh+3Y47kTaOX6xtkyR7QPFgcHm5wve2EJeXEILU6xkpro9BBLF2W5Gc/nei7gimCxmAhDFyqziDNrFyw2F1axteY2WaFVB2o8b+qu1g4rWSuhtUdNnGoiUxJw74VFJpWeLLuzZk2gBXVZja0ogh2yzDxkJVr4lpzzi3QKQdTxXM9rFUZdTywvU8z1l1w+3jC4B2F72Sq1Mz+GLZQ4pNOdbZxOcO6eNWWHZJV+mZVqZK+Xc8irN6TvyeW8QV03HjtxIV74dVG42bnu9R0Z1iAUpHahym1i0Ky/0Y+4ujvMWtUJZnq+rtHDDklWoStuUfLkEbWbFhPZ7INZsNOpEl8sduTYZ+OFw4473cqCHXPQbBaglmp2xPb9dIruzSUuMwcnTVkzv7gT0OiTDaKifmQuXLuI5rhAp34yjZHdWSyLGa3KsRU2500U2iaAJDwaWhF6rhUCrTYk0CetCgtQPcqOkGzkkNDhVuilbXheo2FZ9DMVL3f+xjePFirCMhJnAK9SXe9TXBOsIyxp+fi8wSweYN68MWW66ayMYkkYC3sh2HJuG+Oqb1gbcz02iws8K5K91PruOO0hXZ7iViz36CruMEx01WZy3mFekK19kxwXhrdrCRumY2ezd3vWLHw4r1iCCzEMacSthG2w85RwqYam15l8QKEeidPQWtD4ZFr3ldAOO0EQZBWErk9Rmje8PqR3JE5CnYQj2Ek1cgaCFCsFfg2x61DHbX1v2ROZC2TJJ5x8PY7nB6ortjXrTXQcnnbplsr7yXG7OBkyhBqNzy7X21nmu1s4ccyT6kIzSeRgVDst5gRBfL37dPfjm4D3P266fqfw7zrDup1DZQ3gmjrecDRXeJb75crry/si/P7prnBCIMDt+O124no3nHCVVVZ4n29HcJ/fOIIru+GDKUA1Hf5H6OOZ2e3s8h93Pz68uhuOtYdPlavidmL26e4ZtYHQj/+J/3n4GuLZdxuNV5S3c0IgHhDwz/8P6N/BgqBBAAA= -->
