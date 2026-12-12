# RAPP Frames

`basic_frame.py` is to whole Brainstems what `basic_agent.py` is to agents.

- **Frame** = frozen code + a few text `SLOTS` (the only thing a model may change).
- **Rails**: code builds, runs in a temp sandbox, and judges by exit code; every verdict carries a receipt.
- **Locked data**: `TASKS`, including a planted-lie probe a frame must never "pass".
- **Evolve**: `generation()` mutates the whole frame into children, runs an A/A copy for the noise floor, and keeps a child only if it beats the noise with zero false accepts.

```bash
python basic_frame.py --offline   # proves the rails with a stand-in model
python basic_frame.py             # one live generation (Copilot CLI)
```
Extend it: subclass `BasicFrame`, override `SLOTS`, `TASKS` or `build()`.
