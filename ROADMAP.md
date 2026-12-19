# Glance contributor roadmap

Desktop controls should behave predictably across microphones, displays and keyboard layouts. These are open work proposals. Check the linked issue for current status before starting.

## Beginner

- [Write a first-run guide for local mode](https://github.com/Anasabubakar/glance/issues/4) · [docs/USAGE.md](docs/USAGE.md)
- [Document the press-to-talk controls on each desktop](https://github.com/Anasabubakar/glance/issues/5) · [docs/USAGE.md](docs/USAGE.md)
- [Add a checklist for testing with two monitors](https://github.com/Anasabubakar/glance/issues/6) · [docs/WINDOWS_BUILD_CHECKLIST.md](docs/WINDOWS_BUILD_CHECKLIST.md)
- [Expand the shape tests for translated coordinates](https://github.com/Anasabubakar/glance/issues/7) · [tests/test_shapes.py](tests/test_shapes.py)

## Intermediate

- [Cover missing and empty preference values](https://github.com/Anasabubakar/glance/issues/8) · [tests/test_prefs.py](tests/test_prefs.py)
- [Exercise secret masking in multiline diagnostic messages](https://github.com/Anasabubakar/glance/issues/9) · [tests/test_redact.py](tests/test_redact.py)
- [Add wake word examples with punctuation and pauses](https://github.com/Anasabubakar/glance/issues/10) · [tests/test_wake_match.py](tests/test_wake_match.py)
- [Make the launcher easier to navigate by keyboard](https://github.com/Anasabubakar/glance/issues/11) · [tests/test_launcher_ui.py](tests/test_launcher_ui.py)

## Advanced

- [Test cancellation between two desktop actions](https://github.com/Anasabubakar/glance/issues/12) · [tests/test_desktop_steps.py](tests/test_desktop_steps.py)
- [Check pointer placement across mixed display scales](https://github.com/Anasabubakar/glance/issues/13) · [glance/shell](glance/shell)

## How changes ship

A version tag starts Linux and Windows packaging. Check both artifacts against the tagged version before recommending a download.

[Contributing](CONTRIBUTING.md) · [Release history](https://github.com/Anasabubakar/glance/releases) · [Current work](https://github.com/Anasabubakar/glance/issues)
