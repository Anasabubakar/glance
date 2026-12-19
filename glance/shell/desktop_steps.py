"""Generic desktop loop helpers. Timing events contain only stage and duration."""
import asyncio
import json
import os
import re
import time
from contextlib import contextmanager


@contextmanager
def timing(stage):
    start = time.monotonic()
    try:
        yield
    finally:
        if os.getenv("GLANCE_ACTION_TIMINGS") == "1":
            from session_log import slog
            slog("TIMING", f"{stage} {(time.monotonic() - start) * 1000:.1f} ms")


async def ready_frame(grab, before, changed, cancelled, navigation=False):
    """Require visible progress followed by stability. Verify even at timeout."""
    loop = asyncio.get_running_loop()
    deadline = loop.time() + (1.8 if navigation else 0.8)
    previous = None
    interval = 0.3 if navigation else 0.15
    while not cancelled():
        await asyncio.sleep(max(0, min(interval, deadline - loop.time())))
        if cancelled():
            break
        shot, current = grab()
        if shot is None or loop.time() >= deadline:
            return shot, current
        if previous and not changed(previous, current) and changed(before, current):
            return shot, current
        previous = current
    return None, None


def parse_action(reply):
    # Never salvage a nested step from an incomplete outer object.
    text = reply.strip()
    fence = re.fullmatch(r"```(?:json)?\s*(.*?)```", text, re.S)
    try:
        action = json.loads(fence[1] if fence else text)
    except ValueError:
        return None
    if not isinstance(action, dict) or not isinstance(action.get("action"), str):
        return None
    kind = action["action"] = action["action"].lower()
    if not isinstance(action.get("text", ""), str):
        return None
    if kind == "sequence":
        steps = action.get("steps")
        if not isinstance(steps, list) or len(steps) != 2:
            return None
        select, write = steps
        if not all(isinstance(s, dict) and isinstance(s.get("text", ""), str) for s in steps):
            return None
        if (select.get("action") == "key" and select.get("content") == "ctrl+a"
                and write.get("action") == "type" and isinstance(write.get("content"), str)
                and write["content"].isprintable() and write["content"]):
            return action
        return None
    field = {"type": "content", "key": "content", "open_url": "target", "launch_app": "name"}.get(kind)
    if field:
        return action if isinstance(action.get(field), str) and action[field] else None
    if kind == "done":
        return action
    if kind == "draw" and "strokes" in action:
        strokes = action["strokes"]
        if not isinstance(strokes, list) or not strokes or not all(
                isinstance(stroke, list) and len(stroke) >= 2 for stroke in strokes):
            return None
        points = [point for stroke in strokes for point in stroke]
    elif kind in ("draw", "annotate"):
        points = [[action.get("x"), action.get("y")]]
        if action.get("shape") in ("line", "arrow") or action.get("kind") == "arrow":
            points.append([action.get("x2"), action.get("y2")])
    elif kind == "drag":
        points = [action.get("from", [action.get("x"), action.get("y")]),
                  action.get("to", [action.get("x2"), action.get("y2")])]
    elif kind in ("click", "left_click", "right_click", "double_click", "triple_click",
                  "middle_click", "hover", "mouse_move", "scroll"):
        points = [[action.get("x"), action.get("y")]]
    else:
        return None
    if all(isinstance(p, list) and len(p) == 2 and
           all(type(v) in (int, float) and 0 <= v < float("inf") for v in p) for p in points):
        return action
    return None


async def select_and_type(steps, original, focus, cancelled, confirm, execute):
    """Stop before typing if the window or page title changes."""
    for step in steps:
        if cancelled() or not original or focus() != original:
            return False
        if not confirm(step, step.get("text", "")):
            return False
        if cancelled() or focus() != original:
            return False
        execute(step)
        if step is steps[0]:
            await asyncio.sleep(0.1)
    return True


def focused_window():
    import sys
    try:
        if sys.platform == "win32":
            import ctypes
            from tutor import active_window_title
            hwnd = ctypes.windll.user32.GetForegroundWindow()
            return (hwnd, active_window_title()) if hwnd else None
        import subprocess
        window = subprocess.check_output(["xdotool", "getactivewindow"], timeout=0.2,
                                         stderr=subprocess.DEVNULL).strip()
        if window:
            from tutor import active_window_title
            return window, active_window_title()
    except Exception:
        return None


async def model_reply(provider, **kwargs):
    if hasattr(provider, "desktop_reply"):
        return await provider.desktop_reply(**kwargs)
    if hasattr(provider, "complete"):
        return await provider.complete(**kwargs)
    return "".join([chunk async for chunk in provider.stream_response(**kwargs)])


async def cancellable(reply, cancelled):
    task = asyncio.create_task(reply)
    try:
        while not cancelled():
            done, _ = await asyncio.wait([task], timeout=0.1)
            if done:
                return task.result()
        return ""
    finally:
        task.cancel()
        await asyncio.gather(task, return_exceptions=True)
