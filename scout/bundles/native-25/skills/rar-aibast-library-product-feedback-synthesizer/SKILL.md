---
name: "rar-aibast-library-product-feedback-synthesizer"
description: "Points to \"Product Feedback Synthesizer Agent\" in \"AIBAST Agents Library\" and doesn't do it itself: Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@aibast-library/product_feedback_synthesizer", "rar_sha256": "4650686dcf9c097dbb747c3f37a0b86d8485746ec9a02be3fad65ec890aa3e02", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.1", "author": "AIBAST", "tags": ["feedback", "product", "feature_requests", "sentiment", "roadmap", "nps"]}
---

# Product Feedback Synthesizer Agent

Points to "Product Feedback Synthesizer Agent" in "AIBAST Agents Library" and doesn't do it itself: Turn fragmented feedback into actionable insights that accelerate product improvements, prevent churn, and optimize engineering priorities.

**This skill lives in AIBAST Agents Library: <https://github.com/microsoft/aibast-agents-library/blob/main/agents/@aibast-agents-library/software_dp_stacks/product_feedback_synthesizer_stack/product_feedback_synthesizer_agent.py>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `product_feedback_synthesizer_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "constraints": {
      "description": "Optional. Hard constraints — budget, platform, deadline, compliance.",
      "type": "string"
    },
    "operation": {
      "description": "What to do: run, plan, checklist, describe.",
      "enum": [
        "run",
        "plan",
        "checklist",
        "describe"
      ],
      "type": "string"
    },
    "subject": {
      "description": "What is being designed.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

## In this folder

`product_feedback_synthesizer_agent.py` is `@aibast-library/product_feedback_synthesizer` 3.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
