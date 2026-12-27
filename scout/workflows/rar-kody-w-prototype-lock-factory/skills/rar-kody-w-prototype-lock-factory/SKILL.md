---
name: "rar-kody-w-prototype-lock-factory"
description: "Locks an accepted prototype into a canonical project, enforces local-before-cloud causal evidence, prevents post-acceptance scope drift, and exports a hash-verified no-PII handoff."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/prototype_lock_factory_agent", "rar_sha256": "eb9308df4af313ea90fd0ef432c2b69d04635135c0c1d368e1886f775eedb2b0", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "RAPP Community", "tags": ["prototype", "factory", "local_first", "acceptance", "handoff", "no_pii"]}
---

# Prototype Lock Factory

Writes down how an approved AI helper must behave, and packs it only after you report passing tests.

- **Needs:** your own test results before it packs anything, since it doesn't run the tests
- **Keeps:** a folder for each project, where you run it or in output_dir

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "scaffold", "contract_json": "{\"schema\": \"rapp-prototype-process/1.0\", \"project_slug\": \"cake-ready-line\", \"display_name\": \"Cake Ready Line\", \"business_workflow\": \"A customer asks if their cake is ready\", \"adapter_boundary\": \"Reads the order book, never changes it\", \"invariants\": {\"immutable_transport\": true, \"local_first\": true, \"one_specialist_per_turn\": true, \"user_guid_partition_only\": true, \"human_approval\": true, \"artifact_delta\": true, \"reset_supported\": true, \"canonical_project_source\": true}, \"specialists\": [{\"file\": \"cake_status_agent.py\"}], \"approved_transcript\": [{\"prompt\": \"Is my cake ready?\", \"expected_agent\": \"CakeStatus\", \"assertions\": [\"Says when to pick it up\", \"Never guesses\"]}], \"transport_contract\": {\"immutable\": true}}"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `prototype_lock_factory_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "contract_json": {
      "type": "string"
    },
    "evidence_json": {
      "type": "string"
    },
    "operation": {
      "enum": [
        "describe",
        "plan",
        "scaffold",
        "gate",
        "export",
        "run"
      ],
      "type": "string"
    },
    "output_dir": {
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

## From its maker

Prototype Lock Factory — freeze an accepted prototype into a public handoff.

Use this after a prototype finally behaves correctly and before anyone adds
"one more impressive feature." The accepted transcript becomes authority.

Process:
1. Capture the business workflow, adapter boundary, specialist roster, human
   decisions, immutable transport, and exact approved transcript.
2. Create one canonical `rapp_projects/<slug>/` source with `agents/`,
   `inputs/`, `outputs/`, `exports/`, `PROCESS_CONTRACT.json`, and
   `APPROVED_TRANSCRIPT.md`.
3. Keep transport dumb. The function/agents own routing and business logic.
   `user_guid` may partition memory and workflow state; it never selects agents.
4. Test T1 local/direct first. Require the real natural prompts, truthful
   specialist trace, editable artifacts, downloaded hashes, visual inspection,
   reset, and a causal input -> calculation -> output delta.
5. Only after T1 passes, run the identical T2 cloud gate. Test an immutable T3
   harness last and never debug business logic through it.
6. Once the transcript is accepted, treat later scope as a new version. Do not
   silently replace the approved ending, prompts, artifacts, or human boundary.
7. Export only canonical agents, contracts, evidence receipts, and hashes.
   Public export refuses obvious secrets and requires no customer, employee,
   tenant, subscription, endpoint, phone, or email identifiers.
8. Promote the sanitized public derivative only after export:
   - validate/test the single-file agent against the public registry SDK;
   - project agent.py -> SKILL.md with the shared converter and prove a
     byte-identical round trip;
   - run the complete public skill validation suite;
   - submit the exact bytes through the registry mutation/receipt path;
   - verify the notarized registry hash and the public skills-repo hash.
9. Commit the canonical private/project source and public derivative with
   provenance. A public receipt is not proof of the private project, and a
   private green suite is not permission to publish customer context.

The agent is offline and standard-library only. It scaffolds and gates files;
the host executes the commands named by the contract and supplies measured
evidence back to operation=gate or operation=run.

## In this folder

`prototype_lock_factory_agent.py` is `@kody-w/prototype_lock_factory_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
