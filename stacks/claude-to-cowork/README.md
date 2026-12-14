# Claude to Cowork

[Download the three-agent pack](https://github.com/kody-w/RAR/releases/latest/download/rar-stack-claude-to-cowork.zip) | [Instructions for other AIs and Brainstem](skill.md)

Unzip and copy just the three `*_agent.py` files into Grail's active agents folder.
For local Python without Brainstem, follow `skill.md` from this directory instead.

1. Ask `Use ClaudeExtract action account once and return the run ID`. Sign in directly in the new Chrome window, open Projects and click **Start local archive**. Alternatively, save your own Claude export as `~/Downloads/claude-export.zip` and ask `Use ClaudeExtract action export_zip`.
2. Ask `Use ClaudeExtract action status for run <ID>`. Once finished, review the files and gaps in `~/.grail-claude/<ID>/`. Ask `Use ClaudeToAgents for run <ID>` to generate the Python snapshots.
3. Ask `Use AgentsToCowork for run <ID>`. Review each ZIP in `cowork/` before importing it. The pack itself is not a Cowork skill.

**Staging:** Browser capture needs installed Chrome, Python 3.11 with venv, and internet for first-use Playwright setup. Sign-in may be blocked. Capture is best-effort text, not a backup of all chats or original attachments. A full live workspace crawl and Cowork installation have not been verified.

Only process content you are authorized to move. Outputs are unencrypted and may include private chats. Keep them out of public repositories. Using an installed snapshot can send retrieved text to your model.
