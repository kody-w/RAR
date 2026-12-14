# For AI assistants working in this RAR

This RAR is someone's own collection of agents (and their cards). **RarKeeper** keeps it whole: it files every
agent it finds on their computer into this RAR, copied exactly as found, with an undo for every change.
RarKeeper is a separate program (https://github.com/kody-w/rar-keeper); `agents/@yourname/rar_keeper_agent.py` is a
thin agent that calls it, so a Brainstem can use it too.

## Use it from the shell or MCP
Every command takes `--json` (`{"schema":"rar-keeper/1","command","ok","exit","data"}`); `rar-keeper mcp` is an MCP
server with the same commands as tools.

| Ask | Command |
|---|---|
| What agents are here, what changed | `rar-keeper summary` |
| Is everything filed? | `rar-keeper orphans` |
| File what isn't | `rar-keeper adopt` |
| What did it do / put it back | `rar-keeper log`, `rar-keeper undo --last` |
| Cards and decks | `rar-keeper deck list`, `rar-keeper deck use <Deck>`, `rar-keeper summon <seven words>` |
| Move this AI to another computer | `rar-keeper carry export`, then `rar-keeper carry restore <bundle or this RAR>` |

## Words
- **Orphan:** an agent on the computer that isn't in any RAR yet. Filing it into `orphans/` keeps it safe.
  `orphans/index.json` lists each one with where it came from and its sha256.
- **Card:** an agent plus its `__card__` shell (`*.py.card`); a deck is `*.py.card.<Deck>`.

## Rules RarKeeper keeps
- Files are copied unchanged; originals are never moved or deleted. Secrets are never copied.
- Filing into a RAR the person doesn't own only ever opens a **draft pull request** for them to merge.
- It never publishes to a public RAR.
