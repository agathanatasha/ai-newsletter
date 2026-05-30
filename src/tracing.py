from __future__ import annotations

from contextlib import nullcontext
import os
from typing import Any, Dict, List, Optional, Protocol


LANGFUSE_REQUIRED_ENV_VARS = ("LANGFUSE_PUBLIC_KEY", "LANGFUSE_SECRET_KEY")


class GenerationRecorder(Protocol):
    def update(self, **kwargs: Any) -> None: ...


class Tracer(Protocol):
    def generation(
        self,
        *,
        name: str,
        model: str,
        messages: List[Dict[str, Any]],
        metadata: Dict[str, Any],
    ) -> Any: ...

    def flush(self) -> None: ...

    def trace_url(self) -> Optional[str]: ...


class _NoopGeneration:
    def update(self, **kwargs: Any) -> None:
        return None


class NoopTracer:
    def generation(
        self,
        *,
        name: str,
        model: str,
        messages: List[Dict[str, Any]],
        metadata: Dict[str, Any],
    ) -> Any:
        return nullcontext(_NoopGeneration())

    def flush(self) -> None:
        return None

    def trace_url(self) -> Optional[str]:
        return None


class LangfuseTracer:
    def __init__(self, *, client: Any) -> None:
        self._client = client

    def generation(
        self,
        *,
        name: str,
        model: str,
        messages: List[Dict[str, Any]],
        metadata: Dict[str, Any],
    ) -> Any:
        return self._client.start_as_current_observation(
            as_type="generation",
            name=name,
            model=model,
            input=messages,
            metadata=metadata,
        )

    def flush(self) -> None:
        flush = getattr(self._client, "flush", None)
        if callable(flush):
            flush()

    def trace_url(self) -> Optional[str]:
        get_trace_url = getattr(self._client, "get_trace_url", None)
        if not callable(get_trace_url):
            return None
        try:
            value = get_trace_url()
        except Exception:
            return None
        return value if isinstance(value, str) and value else None


def _env(name: str) -> Optional[str]:
    value = os.environ.get(name)
    return value.strip() if value and value.strip() else None


def build_tracer() -> Tracer:
    if not all(_env(name) for name in LANGFUSE_REQUIRED_ENV_VARS):
        return NoopTracer()

    try:
        from langfuse import get_client
    except ImportError:
        print(
            "WARNING: Langfuse credentials are set but the `langfuse` package is not installed; tracing disabled."
        )
        return NoopTracer()

    try:
        client = get_client()
        auth_check = getattr(client, "auth_check", None)
        if callable(auth_check):
            auth_check()
        return LangfuseTracer(client=client)
    except Exception as exc:
        print(f"WARNING: Could not initialize Langfuse tracing; tracing disabled: {exc}")
        return NoopTracer()


def _to_dict(obj: Any) -> Any:
    if isinstance(obj, dict):
        return obj
    model_dump = getattr(obj, "model_dump", None)
    if callable(model_dump):
        return model_dump()
    as_dict = getattr(obj, "dict", None)
    if callable(as_dict):
        return as_dict()
    return obj


def usage_details_from_response(response: Any) -> Optional[Dict[str, int]]:
    data = _to_dict(response)
    usage = _to_dict(data.get("usage")) if isinstance(data, dict) else None
    if not isinstance(usage, dict):
        return None

    input_tokens = usage.get("prompt_tokens", usage.get("input_tokens"))
    output_tokens = usage.get("completion_tokens", usage.get("output_tokens"))
    total_tokens = usage.get("total_tokens")
    if total_tokens is None and isinstance(input_tokens, (int, float)) and isinstance(
        output_tokens, (int, float)
    ):
        total_tokens = input_tokens + output_tokens

    details = {
        "input": input_tokens,
        "output": output_tokens,
        "total": total_tokens,
    }
    cleaned = {k: int(v) for k, v in details.items() if isinstance(v, (int, float))}
    return cleaned or None
