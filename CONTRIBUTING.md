# Contributing to Glance

## Start here

Desktop controls should behave predictably across microphones, displays and keyboard layouts. [Pick a task](ROADMAP.md) and leave a short comment describing your approach. [@Anasabubakar](https://github.com/Anasabubakar) maintains this repository, reviews proposals and handles releases. For a larger change, agree on scope in an issue before writing code.

Fork [Glance](https://github.com/Anasabubakar/glance), clone your fork and create a branch from the latest `main`. Open a focused pull request against `Anasabubakar/glance:main`. Include the issue number, what changed, test results and any checks you couldn't run. Documentation changes can be verified by following the instructions and checking the links.

Use a blank desktop. Crop out notifications and never include provider keys, real conversations or microphone recordings. Follow [SECURITY.md](SECURITY.md) for private reports.

## Local checks

These tests run without screen capture, audio or provider keys. On Windows use `.venv\Scripts\Activate.ps1` in PowerShell. For live testing use a blank desktop and the setup in [Quickstart](README.md#quickstart).

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install pytest python-dotenv
python -m compileall -q glance organizer
python -m pytest -q tests/test_shapes.py tests/test_redact.py tests/test_prefs.py
```

## Review

Use a small reproducible example. For a fix, show what failed before and what passes now. Include the os, scale factor, provider and input method where relevant. For UI changes, describe keyboard or assistive technology behavior. Address review comments on the same branch and wait for CI before merging.

[Community expectations](CODE_OF_CONDUCT.md) · [Release process](ROADMAP.md#how-changes-ship)
