---
name: "rar-cat-agent-skills-financial-statement-spreading"
description: "Points to \"Financial Statement Spreading & Analysis\" in \"CAT Agent Skills\" and doesn't do it itself: Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/financial_statement_spreading", "rar_sha256": "31f6b97e36dd27c528aaf48e7b4e448ce634a54cf9534040c4ef7ecf8f6a0586", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "sgshaji", "tags": ["finance", "financial_statements", "spreading", "credit_analysis", "annual_report", "ratios", "excel", "xlsx"]}
---

# Financial Statement Spreading & Analysis

Points to "Financial Statement Spreading & Analysis" in "CAT Agent Skills" and doesn't do it itself: Spread and analyse published annual or interim financial statements (PDF, OCR text, XLSX or CSV) for any entity type, including banks and insurers: map the three statements into a standard spread, run accounting tie-outs, compute auditable ratios and trends, and deliver a formula-driven Excel workbook and HTML report with source page citations.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/financial-statement-spreading/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `financial_statement_spreading_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "data_source": {
      "description": "Optional. Where the evidence comes from.",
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
      "description": "The question to answer, stated as a question.",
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

`financial_statement_spreading_agent.py` is `@cat-agent-skills/financial_statement_spreading` 3.0.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
