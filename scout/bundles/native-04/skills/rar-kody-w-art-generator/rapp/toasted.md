---
name: "rar-kody-w-art-generator"
description: "Generates original PNG artwork with Azure GPT Image 2, falls back to GPT Image 1.5 on failure, saves it locally, and optionally opens it."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/art_generator_agent", "rar_sha256": "bc54973a21c902f273d1340391840ab8b1025232dadcd17175d0c1a2a77fd34c", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "RAPP Community", "tags": ["art", "image-generation", "azure-openai", "creative"]}
---

Generate Azure GPT Image artwork, save it locally, and open it.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "description": {
      "description": "A detailed text prompt describing the original image to generate.",
      "maxLength": 4000,
      "type": "string"
    },
    "open_in_browser": {
      "default": true,
      "description": "Open the saved image in the local default browser.",
      "type": "boolean"
    },
    "quality": {
      "default": "medium",
      "description": "Generation quality and cost level.",
      "type": "string"
    },
    "size": {
      "default": "1024x1024",
      "description": "Dimensions of the generated image.",
      "type": "string"
    }
  },
  "required": [
    "description"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `art_generator_agent.py` and embedded as the fenced Python below (sha256 bc54973a21c902f2…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `art_generator_agent.py` first:

```bash
python3 art_generator_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 art_generator_agent.py   # or on stdin
python3 art_generator_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/art_generator_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/art_generator_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/art_generator_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Generate Azure GPT Image artwork, save it locally, and open it."""

import base64
import json
import os
import webbrowser
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote, urlencode, urlparse

import requests

try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    class BasicAgent:
        def __init__(self, name, metadata):
            self.name = name
            self.metadata = metadata


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/art_generator_agent",
    "version": "1.0.0",
    "display_name": "Art Generator",
    "description": (
        "Generates original PNG artwork with Azure GPT Image 2, falls back "
        "to GPT Image 1.5 on failure, saves it locally, and optionally opens it."
    ),
    "author": "RAPP Community",
    "tags": ["art", "image-generation", "azure-openai", "creative"],
    "category": "creative",
    "quality_tier": "community",
    "requires_env": ["AZURE_OPENAI_ENDPOINT"],
    "dependencies": ["@rapp/basic_agent"],
    "external_prereqs": [
        "Azure CLI login or managed identity",
        "Azure OpenAI GPT Image deployments",
    ],
    "example_call": {
        "args": {
            "description": "A detailed original illustration",
            "quality": "medium",
        }
    },
}


_TOKEN_SCOPE = "https://cognitiveservices.azure.com/.default"
_DEFAULT_API_VERSION = "2025-04-01-preview"
_DEFAULT_DEPLOYMENT = "gpt-image-2"
_DEFAULT_FALLBACK_DEPLOYMENT = "gpt-image"
_ART_DIR = (
    Path(__file__).resolve().parents[1]
    / ".brainstem_data"
    / "art"
)
_PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
_SUPPORTED_SIZES = frozenset({
    "1024x1024",
    "1024x1536",
    "1536x1024",
})
_SUPPORTED_QUALITIES = frozenset({"low", "medium", "high"})


def _get_access_token():
    try:
        from azure.identity import AzureCliCredential, ManagedIdentityCredential
    except ImportError as exc:
        raise RuntimeError(
            "Azure authentication requires the azure-identity package."
        ) from exc

    if os.getenv("WEBSITE_INSTANCE_ID"):
        credential = ManagedIdentityCredential()
    else:
        credential = AzureCliCredential()
    return credential.get_token(_TOKEN_SCOPE).token


def _get_api_config():
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "").strip().rstrip("/")
    if not endpoint:
        raise RuntimeError(
            "Set AZURE_OPENAI_ENDPOINT before using ArtGenerator."
        )

    parsed = urlparse(endpoint)
    if parsed.scheme != "https" or not parsed.netloc:
        raise RuntimeError(
            "AZURE_OPENAI_ENDPOINT must be a valid HTTPS endpoint."
        )

    primary_deployment = os.getenv(
        "AZURE_OPENAI_IMAGE_DEPLOYMENT",
        _DEFAULT_DEPLOYMENT,
    ).strip()
    if not primary_deployment:
        raise RuntimeError(
            "AZURE_OPENAI_IMAGE_DEPLOYMENT cannot be empty."
        )

    fallback_deployment = os.getenv(
        "AZURE_OPENAI_IMAGE_FALLBACK_DEPLOYMENT",
        _DEFAULT_FALLBACK_DEPLOYMENT,
    ).strip()
    if not fallback_deployment:
        raise RuntimeError(
            "AZURE_OPENAI_IMAGE_FALLBACK_DEPLOYMENT cannot be empty."
        )

    deployments = tuple(dict.fromkeys((
        primary_deployment,
        fallback_deployment,
    )))

    api_version = (
        os.getenv("AZURE_OPENAI_IMAGE_API_VERSION")
        or os.getenv("AZURE_OPENAI_API_VERSION")
        or _DEFAULT_API_VERSION
    ).strip()
    if not api_version:
        raise RuntimeError(
            "AZURE_OPENAI_IMAGE_API_VERSION cannot be empty."
        )

    return endpoint, deployments, api_version


def _azure_error_message(response):
    try:
        payload = response.json()
    except requests.exceptions.JSONDecodeError:
        return response.text[:500].strip() or response.reason

    error = payload.get("error") if isinstance(payload, dict) else None
    if isinstance(error, dict):
        return str(error.get("message") or error.get("code") or error)
    return str(error or payload)[:500]


def _request_image_from_deployment(
    endpoint,
    deployment,
    api_version,
    access_token,
    prompt,
    size,
    quality,
):
    url = (
        f"{endpoint}/openai/deployments/{quote(deployment, safe='')}"
        f"/images/generations?{urlencode({'api-version': api_version})}"
    )
    try:
        response = requests.post(
            url,
            headers={
                "Authorization": f"Bearer {access_token}",
                "Content-Type": "application/json",
            },
            json={
                "prompt": prompt,
                "n": 1,
                "size": size,
                "quality": quality,
                "output_format": "png",
            },
            timeout=180,
        )
    except requests.exceptions.RequestException as exc:
        raise RuntimeError(
            f"Azure image generation request failed on {deployment}: {exc}"
        ) from exc

    try:
        response.raise_for_status()
    except requests.exceptions.HTTPError as exc:
        message = _azure_error_message(response)
        raise RuntimeError(
            f"Azure image generation failed on {deployment} "
            f"({response.status_code}): {message}"
        ) from exc

    try:
        payload = response.json()
    except requests.exceptions.JSONDecodeError as exc:
        raise RuntimeError(
            f"Azure image generation on {deployment} returned invalid JSON."
        ) from exc

    data = payload.get("data") if isinstance(payload, dict) else None
    encoded_image = (
        data[0].get("b64_json")
        if isinstance(data, list)
        and data
        and isinstance(data[0], dict)
        else None
    )
    if not encoded_image:
        raise RuntimeError(
            f"Azure image generation on {deployment} returned no image data."
        )

    try:
        image_bytes = base64.b64decode(encoded_image, validate=True)
    except (ValueError, TypeError) as exc:
        raise RuntimeError(
            f"Azure image generation on {deployment} returned invalid "
            "base64 image data."
        ) from exc
    if not image_bytes.startswith(_PNG_SIGNATURE):
        raise RuntimeError(
            f"Azure image generation on {deployment} returned an "
            "unexpected image format."
        )

    return image_bytes


def _request_image(prompt, size, quality):
    endpoint, deployments, api_version = _get_api_config()
    access_token = _get_access_token()
    failures = []
    last_error = None

    for deployment in deployments:
        try:
            image_bytes = _request_image_from_deployment(
                endpoint,
                deployment,
                api_version,
                access_token,
                prompt,
                size,
                quality,
            )
        except RuntimeError as exc:
            failures.append(str(exc))
            last_error = exc
            continue
        return image_bytes, deployment

    raise RuntimeError(
        "Azure image generation failed for all configured deployments: "
        + " | ".join(failures)
    ) from last_error


def _save_image(image_bytes):
    _ART_DIR.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S_%f")
    image_path = _ART_DIR / f"generated_art_{timestamp}.png"
    temp_path = image_path.with_name(
        f".{image_path.name}.{os.getpid()}.tmp"
    )

    try:
        with temp_path.open("wb") as output:
            output.write(image_bytes)
            output.flush()
            os.fsync(output.fileno())
        os.replace(temp_path, image_path)
    finally:
        if temp_path.exists():
            temp_path.unlink()

    return image_path


class ArtGeneratorAgent(BasicAgent):
    def __init__(self):
        self.name = "ArtGenerator"
        self.metadata = {
            "name": self.name,
            "description": (
                "Generate original art with Azure GPT Image 2, falling back "
                "to GPT Image 1.5 only if generation fails, and save it "
                "locally. Use this tool when the user asks to create, draw, "
                "illustrate, or generate an image. A message beginning with "
                "'art:' is an explicit trigger."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "description": {
                        "type": "string",
                        "maxLength": 4000,
                        "description": (
                            "A detailed text prompt describing the original "
                            "image to generate."
                        ),
                    },
                    "size": {
                        "type": "string",
                        "enum": sorted(_SUPPORTED_SIZES),
                        "default": "1024x1024",
                        "description": "Dimensions of the generated image.",
                    },
                    "quality": {
                        "type": "string",
                        "enum": sorted(_SUPPORTED_QUALITIES),
                        "default": "medium",
                        "description": "Generation quality and cost level.",
                    },
                    "open_in_browser": {
                        "type": "boolean",
                        "default": True,
                        "description": (
                            "Open the saved image in the local default browser."
                        ),
                    },
                },
                "required": ["description"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(
        self,
        description="",
        size="1024x1024",
        quality="medium",
        open_in_browser=True,
        **kwargs,
    ):
        if not isinstance(description, str) or not description.strip():
            return json.dumps({
                "status": "error",
                "message": "A non-empty art description is required.",
            })
        prompt = description.strip()
        if len(prompt) > 4000:
            raise ValueError(
                "The art description must be 4000 characters or fewer."
            )
        if size not in _SUPPORTED_SIZES:
            raise ValueError(f"Unsupported image size: {size}")
        if quality not in _SUPPORTED_QUALITIES:
            raise ValueError(f"Unsupported image quality: {quality}")
        if not isinstance(open_in_browser, bool):
            raise ValueError("open_in_browser must be a boolean.")

        try:
            image_bytes, deployment = _request_image(prompt, size, quality)
        except RuntimeError as exc:
            return json.dumps({
                "status": "error",
                "message": str(exc),
            })
        image_path = _save_image(image_bytes)
        browser_opened = (
            webbrowser.open_new_tab(image_path.as_uri())
            if open_in_browser
            else False
        )

        return json.dumps({
            "status": "saved",
            "file_path": str(image_path),
            "deployment": deployment,
            "browser_opened": browser_opened,
            "message": "Generated art was saved locally.",
        })


if __name__ == "__main__":
    print(ArtGeneratorAgent().perform())
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
