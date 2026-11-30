#!/usr/bin/env python3
"""Zero-dependency LLM client for the facilitator agent.

Talks to any OpenAI-compatible chat completions endpoint via urllib.
Default backend: local llama.cpp server running Ling-3.0-tiny
(see AttentiveSupport reproduction; server start command in
01-reading/06-attentive-support-reproduction-attempt.md).

The client is used ONLY for drafting intervention utterances. It NEVER
decides whether the robot may act -- that is PermissionChecker's job.
"""
from __future__ import annotations

import json
import os
import urllib.error
import urllib.request

DEFAULT_BASE_URL = os.environ.get(
    "LLM_BASE_URL", "http://127.0.0.1:18080/v1/chat/completions"
)
DEFAULT_MODEL = os.environ.get("LLM_MODEL", "Ling-3.0-tiny")


class LLMClient:
    def __init__(
        self,
        base_url: str | None = None,
        model: str | None = None,
        temperature: float = 0.2,
        timeout: int = 60,
        max_tokens: int = 200,
    ) -> None:
        self.base_url = base_url or DEFAULT_BASE_URL
        self.model = model or DEFAULT_MODEL
        self.temperature = temperature
        self.timeout = timeout
        self.max_tokens = max_tokens
        self.last_error: str | None = None

    def chat(
        self,
        messages: list[dict],
        retries: int = 2,
        force_json: bool = False,
    ) -> str | None:
        """Return assistant text, or None on failure (caller must fall back)."""
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": self.temperature,
            "max_tokens": self.max_tokens,
        }
        # Ling hybrid reasoning: keep thinking off for latency & determinism.
        payload["chat_template_kwargs"] = {"enable_thinking": False}
        if force_json:
            payload["response_format"] = {"type": "json_object"}
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        for attempt in range(1, retries + 1):
            req = urllib.request.Request(
                self.base_url,
                data=data,
                headers={"Content-Type": "application/json"},
                method="POST",
            )
            try:
                with urllib.request.urlopen(req, timeout=self.timeout) as resp:
                    body = json.loads(resp.read().decode("utf-8"))
                content = body["choices"][0]["message"].get("content")
                if content and content.strip():
                    return content.strip()
                self.last_error = "empty completion"
            except (urllib.error.URLError, KeyError, TimeoutError, OSError) as exc:
                self.last_error = f"attempt {attempt}: {exc}"
        return None


def extract_json(text: str) -> dict | None:
    """Best-effort extraction of a JSON object from a model response."""
    text = text.strip()
    # strip markdown fences if present
    if text.startswith("```"):
        text = text.split("```", 2)[1]
        if text.startswith("json"):
            text = text[4:]
    start, end = text.find("{"), text.rfind("}")
    if start == -1 or end <= start:
        return None
    try:
        return json.loads(text[start : end + 1])
    except json.JSONDecodeError:
        return None
