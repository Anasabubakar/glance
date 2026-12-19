# Generic desktop action latency

Set `GLANCE_ACTION_TIMINGS=1` to record elapsed milliseconds for initial capture,
capture/encoding, model response, action, readiness and closing speech. Readiness
includes its capture/encoding samples. Timing events contain only stage and
duration. Existing session logs may contain other information. Share only
filtered TIMING events.

The default Gemini path streams one model at a time and awaits the entire
response before parsing. Failed requests can still trigger provider retries.
Set `GLANCE_ACTION_HEDGE=1` to try a second model after three seconds without
a complete answer. This uses the existing non-streaming race with delayed
dispatch. Cancellation cannot guarantee a refund for a started request.

## Offline comparison

Run `python -m pytest -qs tests/test_desktop_steps.py`. The fixture runs 20
concurrent synthetic steps per mode, five each for click, key, type and open
URL. The first model takes 100 ms except for two 4 s stalls. The backup takes
200 ms. The simulated screen changes after 80 ms locally or 400 ms for URLs.
Success requires the expected parsed action and final frame. Counts include
cancelled requests. p95 uses nearest rank.

| Mode | p50 (s) | p95 (s) | Success | Simulated calls |
| --- | ---: | ---: | ---: | ---: |
| Immediate race and fixed waits | 0.904 | 1.905 | 20/20 | 40 |
| Single stream and readiness checks | 0.403 | 4.302 | 20/20 | 20 |
| Delayed race and readiness checks | 0.404 | 3.504 | 20/20 | 22 |

No paid requests were made ($0). The single stream saves calls and improves
the median here but exposes more tail latency on stalls. The fixture excludes
real inference, speech, image encoding and desktop input. It does not establish
live task success, billing or latency. A stable intermediate loading screen
can still look ready. Window and title checks cannot detect every change of
focused control within a window.
