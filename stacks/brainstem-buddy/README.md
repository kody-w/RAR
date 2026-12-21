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

Clean room: nothing of Claude Code's is opened, read or copied (not its program, its files or its art).
`buddy.py import-claude` brings yours in from what its card shows, typed in by you (`--species ghost --rarity common
--eye ✦ --stats 25,22,73,8,14 --card april-2026`), drawn with our own art. The other way, Claude Code's buddy cannot be
replaced; the mod shows ours beside its prompt instead.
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

## Living in rapp/1 (0.10)

Claude Code's `/buddy` has no API, and you can hatch one only from Dec 15 to Jan 3 UTC. This buddy lives in rapp/1
and RAR instead, using only what they already have:

- **Its life is a rapp/1 stream** on its own rappid, with registered kinds only: `memory.save` for its card
  (`what: "card"`) and for another host's record of it (`what: "record"`), `memory.chat-turn` for what it says
  (`role: assistant`) and what its twin says (`role: user`). Built and checked with the `rapp.py` RAR carries.
- **suck**: `buddy.py suck` carries Claude Code's buddy record (your own file) into the stream verbatim. Nothing is
  decoded from it: traits come from the card you see, and the Rar is RAR's own species.
- **sync**: `buddy.py sync` keeps the twins in step: Claude's record and the card are carried again only when they
  changed, and the stream's health is checked. The mod runs it at every session start.
- **travel / arrive**: `buddy.py travel` puts the buddy on its own RAR made card carrying a rapp/1 `organism` egg
  (its stream, card and soul); `buddy.py arrive <card> [home]` hatches it anywhere, same rappid, stream continuing.
- **hear**: `buddy.py hear <line>` (or `/brainstem-buddy hear`): its twin said something; ours answers. Both lines
  land in the stream. `buddy.py events` shows the conversation.
- **ear**: Claude Code keeps its buddy's lines nowhere but on screen, so `ear/ear.py` reads the screen (macOS
  `screencapture` + Vision, on the Mac only) beside the prompt, and each new line of the twin goes to `hear
  --observed screen`. The mod starts it at session start (one copy, while Claude Code runs); only the twin's words
  are kept, never a screenshot. Failures count too, on every screen: when the same failure (a stop hook, a denied action, a failed command,
  a Python error) newly shows 3 times within 30 minutes, the claude-code world's buddy says so aloud. Failures
  already on screen when the ear starts are not counted, and text that only scrolls is not counted again. The ear
  listens for the twin only where the twin itself is (its name label beside the prompt), never another chat box.
- **The herd on a phone is a RAR agent (0.14):** `buddy.py sync` and the healer send every Rar's card, and the
  rapp/1 egg inside it, to the AI Raptr app's iCloud folder `Herd/rars/` (`worlds.send_rars`, only bytes that
  changed; memory stays on the Mac). On the phone, nothing is built in: the person brings in the `pocket-herd`
  stack's one agent, `buddy_herd_agent.py`, from RAR, and it hatches the eggs it finds there.
- **Healed in OpenRappter's homeostasis loop (0.13):** the herd's pack index names its healer (`herd/heal.py`).
  OpenRappter's Heal runs it hourly in its sandbox: every Rar's stream must verify and it must have its card (made
  if missing); the Ghost's room is refreshed from a new card when its stream moved on; the phone is re-sent when
  anything changed. Open issues wait in Heal until a later pass finds them mended.
- **Every Rar goes to Pip (0.13):** each card and its egg go to the AI Raptr app's iCloud folder (memory stays on
  the Mac), and Pip runs the herd as the Herd program on its Rapple computer.
- **The herd in OpenRappter (0.12):** every room is a Rar the same way: its own rappid, its own rapp/1 stream and
  its own RAR card, so any of them can travel (`buddy.py arrive <card> <folder>`). Claude Code's Ghost is one more
  species with its own world, claude-code, beside the brontosaurus, triceratops and T. rex; it arrives in its room
  on its card, and `sync` refreshes the room whenever its stream moves on.
- Petting counts too: a click on Claude Code's buddy flashes marks above its head, which
  the ear sees in the pixels (every 0.4 s) and puts in the conversation as the twin's turn. For testing it plays a sound when it hears: a chime, then our buddy's answer read aloud
  (`BUDDY_EAR_SOUND=0` silences it). `ear.py --once` shows what it would hear; `ear.py --stop` stops it.
- **chat**: the twins' conversation is also an ordinary Brainstem chat file (`kept/chats/kept/Twins - <name>.json`),
  rendered from the stream after every line: Claude Code's twin is `user` (it speaks in), ours is `assistant` (the
  chat lives in our buddy's memory).
- **The Brainstem takes over**: `buddy.py voice brainstem`; your local Brainstem writes the buddy's lines.
- **Wire**: no endpoint of its own (rapp/1 §8). The Buddy agent behind the Brainstem's `/chat` does all of it.
