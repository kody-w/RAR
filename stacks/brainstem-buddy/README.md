# Brainstem buddy

**Your buddy, and everything you put into Claude Code, owned by you.** The buddy carries your Claude Code data
home to your Brainstem (`buddy.py carry`), where any AI can search it (`buddy.py recall <words>`). It grows as you
work (xp, levels, stats that rise with what it lives through), remembers its last moments, and can speak in its own
model-written voice (`buddy.py voice model`) or in built-in lines that never leave the machine (the default).

A small pet that sits beside any AI's chat and sometimes chimes in. Pick it in a starfield picker
(`python3 buddy.py pick`): your buddy's card, an egg to hatch, or no buddy. Twenty-two species, five rarities,
five stats (debugging, patience, chaos, wisdom, snark) that decide how often it talks and what it says.

- `buddy.py`: the picker, the card, the status-bar line, `say`, growth, persona and voice, import-claude.
- `digest.py`: as you work the buddy **swallows** each turn (kept and searchable at once), **eats** what you hand
  it (`buddy.py eat <file|folder|text>`, secrets files refused), **digests** every 6 turns into lasting facts
  (decisions, preferences, project facts, open threads) and **absorbs** them into the Brainstem's own memory
  (`shared_memories/memory.json`, the records its ManageMemory agent writes). `buddy.py diet` turns either off.
- **Backfill** (`/brainstem-buddy backfill [n]` in Claude Code): digests your past sessions (two or more prompts,
  newest first; automated runs and excluded folders left out, `buddy.py diet exclude <word>` for more) into the
  Brainstem's memory, tagged by project. `buddy.py pages` then writes one living page per project.
- **Seen before:** when a tool fails, the buddy looks for the same error in your history and shows when you met it
  and what was said then (`buddy.py seen <error>`).
- `handson.py` (**remote first**): the person is assumed away from every device. A step that needs their hands
  (a click, a password, a dialog) waits in `~/.brainstem/hands-on-queue.md`, written so doing it finishes the job.
  The buddy's row shows waiting jobs; `buddy.py queue [add|done N]`, `/brainstem-buddy queue`, the Buddy agent's
  `queue`. The backfill starts by itself (`buddy.py diet backfill off` to stop it).
- `carry.py`: carries your Claude Code data home and indexes it (sqlite full-text search). Left behind: login
  tokens, Claude Code's own program, plugins other people wrote, caches. Each run copies only what changed.
- `buddy_agent.py`: the Buddy agent for a Brainstem (install with `buddy.py` into `agents/`).
- `SKILL.md`: hand it to any AI so it lets the buddy speak after a turn.
- `claude-code-mod/`: a Claude Code mod that shows the buddy above the prompt and lets it chime in after tool
  calls (no model call). It runs `buddy.py` from its own folder: copy `buddy.py` in beside it, then
  `claude --plugin-dir claude-code-mod`.

## Claude Code's own buddy

Claude Code keeps only a seed per account (`~/.claude/cc-plugin-buddy/buddies.json`) and redraws its buddy from
that seed with code of its own, so there is nothing to copy across. `buddy.py import-claude` brings yours in from
what its card shows (`--species ghost --rarity common --eye ✦ --stats 25,22,73,8,14`), drawn with our own art,
and notes which account and season card it came from (the account only as a short fingerprint; login tokens are
never read). The other way, Claude Code's buddy cannot be replaced; the mod shows ours beside its prompt instead.
Pick "no buddy" in Claude Code's /buddy if you want just one.

Off switch: `python3 buddy.py off`, or delete `buddy.json`.

## The herd (0.7): one buddy per world, living in OpenRappter

`buddy.py herd install` installs `herd/` as an OpenRappter pack (`openrappter-pack/1.0`) into OpenRappter's Synapse
root (`~/.openrappter/synapse`), the way OpenRappter's own `pack.py install` does: one GUID room per world, each with
its soul, its own memory, the Brainstem's memory agents and its `buddy.json`. Synapse's rule "the GUID is the
address" keeps them apart: a chat with one room's `user_guid` loads only that room's agents and memory.

| World | Buddy | For |
|---|---|---|
| personal | brontosaurus | your life: home, family, the things you build for fun |
| work | triceratops | the day job: guards what belongs to the employer |
| venture | T. rex | the side business: hunts, ships, sells |

Which folder is in which world is the Two Worlds stack's map (`~/.two-worlds/map.json`): `buddy.py place <folder>
<world>` (moving a placed folder needs `--yes`). Digested facts from a placed folder go into that world's room;
facts from unplaced folders stay in your Brainstem until you place the folder (`sort` re-files them). In Claude Code
the row shows the dinosaur of the session folder's world; elsewhere your main buddy. Folders on the diet's exclude list
(`buddy.py diet exclude <word>`) are never digested.

**Contract with the AI Raptr iOS app (keep stable; tell the ai-raptr session before changing):** it reads
`~/.openrappter/synapse/packs/buddy-herd.json` (`rooms`: world -> GUID) and, from each room's `buddy.json`, only
`name`, `species`, `world` and `color`. It never reads a soul or memory. It shows one colored Pip per world.
