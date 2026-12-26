# First run in local mode

Local mode runs Glance with a model on your own machine through Ollama, and transcribes speech with a local Whisper model. Your screen and audio do not leave the machine, and no API key is needed. This guide goes from a fresh install to a first answer you can check.

## Before you start

- Install Glance using the steps in the [README](../README.md).
- Install [Ollama](https://ollama.com/download) and make sure it is running.
- Use a vision capable model. A text only model cannot read the screen region Glance sends it, so answers will be empty or unrelated.

## 1. Pull a vision model

Pull a vision model before opening Glance, so the first question is not spent waiting on a download:

```bash
ollama pull llama3.2-vision
```

Confirm Ollama can see it:

```bash
ollama list
```

The model you pulled should appear in the list. If `ollama` is not found, Ollama is not installed or not on your `PATH` yet. Restart your terminal after installing it and try again.

## 2. Pick Ollama in Glance settings

1. Start Glance.
2. Open Settings and set the provider to Ollama (local mode).
3. Choose the vision model you pulled in step 1.
4. Leave the Ollama address at its default unless you run Ollama on another port or machine.
5. Save the settings.

You do not need to enter an API key in local mode. If Glance asks for one, the provider is probably still set to a cloud provider.

## 3. Ask one question about a blank editor

Use a screen you can predict, so you can tell a correct answer from a plausible one:

1. Open a blank text editor window and make it fill most of the screen.
2. Select a region covering the empty editor.
3. Ask: "What is on my screen?"

### Expected response

Glance should describe an empty editor window, in words to that effect. It should not invent code, text or error messages that are not there. A short answer such as "an empty text editor" means local mode is working end to end: capture, the local model, and the reply path.

Local models are slower than cloud providers, especially on the first question while the model loads into memory. Give the first answer longer than you would expect, then ask again. The second answer should arrive noticeably faster.

## If the local model is unavailable

Work through these checks in order:

1. **Is Ollama running?** Run `ollama list`. If that fails, start Ollama and try the question again.
2. **Is the model pulled?** The model selected in Glance settings must match a name in `ollama list` exactly. Pull it if it is missing.
3. **Is it a vision model?** If answers ignore the screen, you may have selected a text only model. Pull a vision model and select that instead.
4. **Is the address right?** If you changed the Ollama port or run it on another machine, update the address in Glance settings to match.
5. **Is the machine out of memory?** Vision models are large. Close other heavy applications, or pull a smaller vision model and select it in settings.
6. **Still stuck?** Switch the provider in settings to a cloud provider with an API key to confirm Glance itself works, then switch back to Ollama. That separates a Glance problem from a local model problem.

## Next steps

- See [USAGE.md](USAGE.md) for everyday use.
- See the [README](../README.md) for the full provider list and the privacy model.
