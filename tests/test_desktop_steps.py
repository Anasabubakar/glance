"""Offline checks and repeatable desktop latency fixture."""
import asyncio
import json
import operator
import statistics
import sys
from pathlib import Path
from unittest.mock import AsyncMock

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "glance" / "shell"))
import desktop_steps as ds
from ai import gemini_provider as gp


def test_partial_and_navigation():
    assert not ds.parse_action('{"action":"sequence","steps":[{"action":"key","content":"x"}')
    assert not ds.parse_action('{"action":"click","x":15}')
    assert not ds.parse_action('{"action":"sequence","steps":[{"action":"key","content":"ctrl+t"},'
                               '{"action":"type","content":"x"}]}')


@pytest.mark.parametrize("reason", ["focus", "cancel", "deny", "success"])
def test_sequence(reason):
    ran = []
    steps = [{"action": "key"}, {"action": "type"}]
    ok = asyncio.run(ds.select_and_type(
        steps, 1, lambda: 2 if ran and reason == "focus" else 1,
        lambda: ran and reason == "cancel",
        lambda *_: not ran or reason != "deny", ran.append))
    assert ok == (reason == "success")
    assert ran == (steps if ok else steps[:1])


def test_cancel_model():
    async def run():
        task = asyncio.Event()
        assert not await ds.cancellable(task.wait(), lambda: True)
        assert not task.is_set()
    asyncio.run(run())


def test_timeout_and_cancel():
    async def run():
        loop = asyncio.get_running_loop()
        start = loop.time()
        assert await ds.ready_frame(lambda: (1, "old"), "old", operator.ne,
                                    lambda: False) == (1, "old")
        assert 0.79 <= loop.time() - start < 1.5
        assert await ds.ready_frame(lambda: pytest.fail(), "old", operator.ne,
                                    lambda: True) == (None, None)
    asyncio.run(run())


def test_offline_latency(monkeypatch):
    """Run real provider scheduling against synthetic responses. No network."""
    monkeypatch.setattr(gp, "_candidates", AsyncMock(return_value=["a", "b"]))
    monkeypatch.setattr(gp, "_order", lambda models, vision: models)
    monkeypatch.setattr(gp, "_record_latency", lambda *args: None)
    monkeypatch.setattr(gp, "_sticky", {})
    monkeypatch.delenv("GLANCE_ACTION_HEDGE", raising=False)

    async def trial(mode, i):
        provider = object.__new__(gp.GeminiProvider)
        provider._keys = [str(i)]
        provider._api_key = "fake"
        calls = []
        cancelled = []
        navigation = i % 4 == 3
        action = [{"action": "click", "x": 10, "y": 20}, {"action": "key", "content": "down"},
                  {"action": "type", "content": "hello"}, {"action": "open_url", "target": "example.org"}][i % 4]
        reply = json.dumps(action)

        async def respond(model):
            calls.append(model)
            try:
                await asyncio.sleep(0.2 if model == "b" else 4 if i >= 18 else 0.1)
            except asyncio.CancelledError:
                cancelled.append(model)
                raise
            return gp.httpx.Response(200, json={"candidates": [{"content": {"parts": [{"text": reply}]}}]})

        async def stream(*args, **kwargs):
            await respond("a")
            yield reply[:5]
            yield reply[5:]

        async def post(url, **kwargs):
            return await respond(url.split("/")[-1].split(":")[0])

        provider.stream_response = stream
        loop = asyncio.get_running_loop()
        start = loop.time()
        args = ("task", ["frame"], [], "system")
        if mode == "single":
            result = await provider.desktop_reply(*args)
        else:
            # Bind each concurrent trial to its own fake transport.
            provider._keys = [str((mode, i))]
            handlers[provider._keys[0]] = post
            result = await provider.complete(*args, hedge_delay=3 if mode == "hedge" else 0)
            assert len(cancelled) == len(calls) - 1
        assert ds.parse_action(result) == action
        dispatched = loop.time()

        def grab():
            return 1, "ready" if loop.time() - dispatched >= (0.4 if navigation else 0.08) else "old"

        if mode == "baseline":
            await asyncio.sleep(1.8 if navigation else 0.8)
            frame = grab()
        else:
            frame = await ds.ready_frame(grab, "old", operator.ne, lambda: False, navigation)
        return loop.time() - start, len(calls), frame[1] == "ready"

    handlers = {}
    monkeypatch.setattr(gp, "_pairs", lambda models, keys: [(m, keys[0]) for m in models])
    monkeypatch.setattr(gp, "_hdr", lambda key: key)

    class Client:
        def __init__(self, **kwargs):
            pass

        async def __aenter__(self):
            return self

        async def __aexit__(self, *args):
            pass

        async def post(self, url, headers, **kwargs):
            return await handlers[headers](url)

    monkeypatch.setattr(gp.httpx, "AsyncClient", Client)

    async def run():
        modes = ["baseline", "single", "hedge"]
        rows = await asyncio.gather(*(trial(mode, i) for mode in modes for i in range(20)))
        for j, mode in enumerate(modes):
            times, calls, successes = zip(*rows[j*20:(j+1)*20])
            print(mode, statistics.median(times), sorted(times)[18], sum(calls), sum(successes))
            assert all(successes)
            assert sum(calls) == [40, 20, 22][j]
    asyncio.run(run())
