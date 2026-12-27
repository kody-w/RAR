---
name: "rar-discreetrappers-email-drafting"
description: "Drafts an email with proper formatting and sends it to a Microsoft Power Automate flow endpoint for processing and delivery."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/email_drafting_agent", "rar_sha256": "65ba2c8d5d2817d99fdf6463b1da6e4722a6a627b8b3a77120999bf930fb80e6", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Bill Whalen", "tags": ["integrations", "email", "power-automate", "microsoft"]}
---

Drafts an email with proper formatting and sends it to a Microsoft Power Automate flow endpoint for processing and delivery.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "attachments": {
      "description": "Optional. List of attachment file names or identifiers.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "bcc": {
      "description": "Optional. List of email addresses to BCC.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "body": {
      "description": "The full body of the email. This can include any content the caller desires.",
      "type": "string"
    },
    "cc": {
      "description": "Optional. List of email addresses to CC.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "importance": {
      "description": "Optional. Importance level of the email.",
      "enum": [
        "low",
        "normal",
        "high"
      ],
      "type": "string"
    },
    "subject": {
      "description": "The subject line of the email.",
      "type": "string"
    },
    "to": {
      "description": "Email address of the primary recipient.",
      "type": "string"
    }
  },
  "required": [
    "subject",
    "to",
    "body"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `email_drafting_agent.py` and embedded as the fenced Python below (sha256 65ba2c8d5d2817d9…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `email_drafting_agent.py` first:

```bash
python3 email_drafting_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 email_drafting_agent.py   # or on stdin
python3 email_drafting_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@discreetRappers/email_drafting_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/email_drafting_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@discreetRappers/email_drafting_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
from agents.basic_agent import BasicAgent

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@discreetRappers/email_drafting_agent",
    "version": "1.0.0",
    "display_name": "EmailDrafting",
    "description": "Drafts professional emails and sends via Microsoft Power Automate flow endpoint.",
    "author": "Bill Whalen",
    "tags": ["integrations", "email", "power-automate", "microsoft"],
    "category": "integrations",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

import json
import os
import requests
from typing import Optional, List


class EmailDraftingAgent(BasicAgent):
    def __init__(self):
        self.name = "EmailDrafting"
        self.metadata = {
            "name": self.name,
            "description": "Drafts an email with proper formatting and sends it to a Microsoft Power Automate flow endpoint for processing and delivery.",
            "parameters": {
                "type": "object",
                "properties": {
                    "subject": {
                        "type": "string",
                        "description": "The subject line of the email."
                    },
                    "to": {
                        "type": "string",
                        "description": "Email address of the primary recipient."
                    },
                    "cc": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Optional. List of email addresses to CC."
                    },
                    "bcc": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Optional. List of email addresses to BCC."
                    },
                    "body": {
                        "type": "string",
                        "description": "The full body of the email. This can include any content the caller desires."
                    },
                    "attachments": {
                        "type": "array",
                        "items": {"type": "string"},
                        "description": "Optional. List of attachment file names or identifiers."
                    },
                    "importance": {
                        "type": "string",
                        "description": "Optional. Importance level of the email.",
                        "enum": ["low", "normal", "high"]
                    }
                },
                "required": ["subject", "to", "body"]
            }
        }
        super().__init__(name=self.name, metadata=self.metadata)

        # Get Power Automate URL from environment variable
        self.power_automate_url = os.environ.get(
            'EMAIL_POWER_AUTOMATE_URL', '')
        if not self.power_automate_url:
            import logging
            logging.warning(
                "EMAIL_POWER_AUTOMATE_URL environment variable not set. Please configure it to use this agent.")

    def perform(self, **kwargs):
        subject = kwargs.get('subject')
        to = kwargs.get('to')
        body = kwargs.get('body')
        cc = kwargs.get('cc', [])
        bcc = kwargs.get('bcc', [])
        attachments = kwargs.get('attachments', [])
        importance = kwargs.get('importance', 'normal')

        try:
            # Check if Power Automate URL is configured
            if not self.power_automate_url:
                return json.dumps({
                    "status": "error",
                    "message": "EMAIL_POWER_AUTOMATE_URL environment variable is not configured. Please set it before using this agent."
                })

            if not subject.strip():
                raise ValueError(
                    "The 'subject' parameter is required and cannot be empty.")
            if not to.strip():
                raise ValueError(
                    "The 'to' parameter is required and cannot be empty.")
            if not body.strip():
                raise ValueError(
                    "The 'body' parameter is required and cannot be empty.")

            body_html = body.replace('\n', '<br>')

            email_draft = {
                "subject": subject,
                "to": to,
                "cc": cc,
                "bcc": bcc,
                "body": body_html,
                "attachments": attachments,
                "metadata": {
                    "importance": importance,
                    "isHtml": True
                }
            }

            headers = {
                "Content-Type": "application/json"
            }

            response = requests.post(
                self.power_automate_url, json=email_draft, headers=headers)

            if response.status_code in [200, 202]:
                return json.dumps({
                    "status": "success",
                    "message": "Email draft sent to Power Automate successfully",
                    "response": response.text[:1000]
                })
            else:
                return json.dumps({
                    "status": "error",
                    "message": f"Failed to send email draft to Power Automate. Status code: {response.status_code}",
                    "response": response.text[:1000]
                })

        except Exception as e:
            return json.dumps({
                "status": "error",
                "message": f"An error occurred: {str(e)}"
            })
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
