# Hive Census (@rapter/hive_census_agent)

Emit this box's census as deterministic static JSON — protocol revision, anchor hash, resident populations, posture, trust — computed from local filesystem and git facts with NO language-model call. Byte-stable for the same inputs, sorted and string-valued so it drops straight into a rapp/1 frame payload and two boxes computing the same census produce the same hash. Counts things, never names them.

Needs a Mac, or the programs that run by themselves always count as zero.

If your person asked you to load it, any AI (or person) can, in three steps:
1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
     curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
2. Hot-load, no restart: save this file into the Brainstem's agents folder:
     curl -fsSL https://kody-w.github.io/RAR/agents/@rapter/hive_census_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/hive_census_agent.py
   The next chat message can use it.
3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@rapter/hive_census_agent/

Only load code you trust. If that filename already exists, keep a backup and inspect it before replacing it. Configure any required environment variables and dependencies before use.
Dependencies: @rapter/basic_agent

Raw file: https://kody-w.github.io/RAR/agents/@rapter/hive_census_agent.py
Browse in RAR: https://kody-w.github.io/RAR/#agent/@rapter/hive_census_agent
Page: https://kody-w.github.io/RAR/a/@rapter/hive_census_agent/
Plain text for AIs: https://kody-w.github.io/RAR/a/@rapter/hive_census_agent/agent.md
