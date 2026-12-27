# Frequently asked questions

Glance is a desktop AI companion for Windows and Linux. You ask a question about your screen and Glance answers aloud while a cursor points at the relevant place.

## Which platforms are supported?

Glance targets Windows and Linux. Check the README for the current installer and source setup instructions for your platform.

## What does Glance need access to?

Glance needs screen capture so it can see the window you ask about, microphone access for voice questions, and audio output for spoken answers. Review the privacy documentation before using it with sensitive screens.

## Where do API keys go?

Start from `.env.example` and keep real keys in a local environment file. Never commit keys or paste them into issues, screenshots or logs.

## How do I get support?

Search existing issues first. Include your operating system, Glance version or commit, the app you asked about, what you asked, what Glance answered, and the exact error text. Crop or redact screenshots so private content is not shared.

## Where do I report a security problem?

Follow `SECURITY.md` instead of posting sensitive details in a public issue.

## Troubleshooting

### Glance does not hear my question

Check the selected microphone in your operating system, confirm Glance has microphone permission, and test with a short question in a quiet room.

### The spoken answer does not play

Check the selected output device and system volume, then try a text question to separate speech output problems from screen understanding problems.

### The pointing cursor lands in the wrong place

Note your display scaling, number of monitors, window position and whether the target window moved during the answer. A redacted screenshot with the expected target marked helps maintainers reproduce it.

### The provider returns an error

Confirm the key is present locally, the configured model is available to your account, and your network can reach the provider. Include the provider name and error text, with the key removed.

### Glance does not start from source

Use the Python version and dependency steps in the README, install from `requirements.txt` or the project metadata as directed, and include the first traceback in your report.
