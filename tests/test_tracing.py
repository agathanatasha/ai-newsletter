from __future__ import annotations

from typing import Any

import pytest


class FakeGeneration:
    def __init__(self, **kwargs: Any) -> None:
        self.kwargs = kwargs
        self.updated: dict[str, Any] = {}

    def __enter__(self) -> "FakeGeneration":
        return self

    def __exit__(self, exc_type: Any, exc: Any, tb: Any) -> bool:
        return False

    def update(self, **kwargs: Any) -> None:
        self.updated.update(kwargs)


class FakeLangfuseClient:
    def __init__(self) -> None:
        self.generations: list[FakeGeneration] = []
        self.flushed = False

    def start_as_current_observation(self, **kwargs: Any) -> FakeGeneration:
        generation = FakeGeneration(**kwargs)
        self.generations.append(generation)
        return generation

    def flush(self) -> None:
        self.flushed = True


def test_langfuse_tracer_records_generation_and_flushes() -> None:
    from src.tracing import LangfuseTracer

    client = FakeLangfuseClient()
    tracer = LangfuseTracer(client=client)
    messages = [{"role": "user", "content": "Write a newsletter"}]

    with tracer.generation(
        name="newsletter-generation",
        model="openai/gpt-5.2",
        messages=messages,
        metadata={"article_count": 3},
    ) as generation:
        generation.update(output="newsletter markdown", usage_details={"total": 42})

    tracer.flush()

    assert client.flushed is True
    assert len(client.generations) == 1
    recorded = client.generations[0]
    assert recorded.kwargs == {
        "as_type": "generation",
        "name": "newsletter-generation",
        "model": "openai/gpt-5.2",
        "input": messages,
        "metadata": {"article_count": 3},
    }
    assert recorded.updated == {
        "output": "newsletter markdown",
        "usage_details": {"total": 42},
    }


def test_noop_tracer_keeps_call_site_simple() -> None:
    from src.tracing import NoopTracer

    tracer = NoopTracer()

    with tracer.generation(
        name="newsletter-generation",
        model="openai/gpt-5.2",
        messages=[],
        metadata={},
    ) as generation:
        generation.update(output="ignored")

    tracer.flush()


def test_build_tracer_returns_noop_without_langfuse_credentials(monkeypatch: pytest.MonkeyPatch) -> None:
    from src.tracing import NoopTracer, build_tracer

    monkeypatch.delenv("LANGFUSE_PUBLIC_KEY", raising=False)
    monkeypatch.delenv("LANGFUSE_SECRET_KEY", raising=False)

    tracer = build_tracer()

    assert isinstance(tracer, NoopTracer)


def test_usage_details_from_litellm_response() -> None:
    from src.tracing import usage_details_from_response

    response = {
        "usage": {
            "prompt_tokens": 10,
            "completion_tokens": 20,
            "total_tokens": 30,
        }
    }

    assert usage_details_from_response(response) == {
        "input": 10,
        "output": 20,
        "total": 30,
    }


def test_usage_details_supports_model_dump_response() -> None:
    from src.tracing import usage_details_from_response

    class Response:
        def model_dump(self) -> dict[str, Any]:
            return {
                "usage": {
                    "input_tokens": 11,
                    "output_tokens": 22,
                }
            }

    assert usage_details_from_response(Response()) == {
        "input": 11,
        "output": 22,
        "total": 33,
    }
