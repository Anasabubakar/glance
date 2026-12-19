<div align="center">

<img src="glance.png" alt="Glance" height="110">
<h1>Glance</h1>

<h3>Ask about what’s on your screen. See where to click.</h3>

<p>Hold a shortcut and ask a question. Glance can answer out loud and point to the control you need on Windows or Linux.</p>

<p><a href="https://github.com/Anasabubakar/glance/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/Anasabubakar/glance/ci.yml?branch=main&style=for-the-badge"></a> <a href="https://github.com/Anasabubakar/glance/issues"><img alt="Open issues" src="https://img.shields.io/github/issues/Anasabubakar/glance?style=for-the-badge&color=26756b"></a> <a href="LICENSE"><img alt="MIT" src="https://img.shields.io/badge/license-MIT-7357bf?style=for-the-badge"></a></p>

<p>Python 3.10+ · Windows and Linux</p>

<p><a href="https://github.com/Anasabubakar/glance/releases/latest"><b>Download</b></a> · <a href="#quickstart">Quickstart</a> · <a href="#features">Features</a> · <a href="#providers">Providers</a> · <a href="#building-from-source">Build from source</a></p>

<p align="center"><a href="CONTRIBUTING.md"><b>Contribute</b></a> · <a href="https://github.com/Anasabubakar/glance/issues?q=is%3Aopen+is%3Aissue+label%3A%22good+first+issue%22"><b>Good first issues</b></a> · <a href="ROADMAP.md"><b>Contributor roadmap</b></a> · <a href="SECURITY.md"><b>Security</b></a></p>

</div>

<br>

<p align="center">
  <a href="https://github.com/Anasabubakar/glance/releases/download/v0.3.20/Setup-Glance.exe">⬇ Windows (.exe)</a>&nbsp;&nbsp;&nbsp;
  <a href="https://github.com/Anasabubakar/glance/releases/download/v0.3.20/glance_0.3.20_amd64.deb">⬇ Linux (.deb)</a>&nbsp;&nbsp;&nbsp;
  <a href="https://github.com/Anasabubakar/glance/releases/download/v0.3.20/Glance-0.3.20-x86_64.AppImage">⬇ Linux (AppImage)</a>
</p>

<p align="center">
  <a href="https://github.com/Anasabubakar/glance/releases">All releases &amp; formats →</a>
</p>

---

Hold a hotkey, talk to your computer, let go. Glance captures your screen, listens to what you said, and responds with voice and a pointing cursor that flies to exactly what you asked about.

It works with **Claude**, **OpenAI**, **Gemini**, **GitHub Copilot**, or fully offline with **Ollama** — no API keys required for local mode.

---

## 🔥 New in v0.3.20

- **Understands you the way you actually speak:** the wake word is stripped however it was heard ("Glans", "Glenn", "Heyglow") and common mis-hearings are repaired, so automations catch the request instead of the AI.
- **Faster, bounded AI answers:** the whole chain gives up after 28 seconds and Gemini chat answers race the two best models.
- **Updates need only one login:** the .deb installs the GNOME extension system-wide.

[Earlier release notes](CHANGELOG.md)

## 🤝 Pick your first contribution

Desktop controls should behave predictably across microphones, displays and keyboard layouts.

| Experience | A place to start |
| --- | --- |
| Beginner | [Write a first-run guide for local mode](https://github.com/Anasabubakar/glance/issues/4) |
| Intermediate | [Cover missing and empty preference values](https://github.com/Anasabubakar/glance/issues/8) |
| Advanced | [Check pointer placement across mixed display scales](https://github.com/Anasabubakar/glance/issues/13) |

Check the issue is open, leave a comment and follow the [contributor guide](CONTRIBUTING.md). See [all ten starting points](ROADMAP.md) or [browse open issues](https://github.com/Anasabubakar/glance/issues).

## Quickstart

### Windows

1. Download [**Setup-Glance.exe**](https://github.com/Anasabubakar/glance/releases/download/v0.3.20/Setup-Glance.exe)
2. Run the installer
3. Launch Glance from the Start menu or desktop shortcut
4. The **Dashboard** opens — review your setup, then click **"Start Glance"**
5. Hold **Ctrl+Alt+M**, speak, release

> The Windows installer is unsigned. Verify its source and follow your device’s security guidance before installing.

### Linux

Choose your format:

**Debian / Ubuntu (recommended):**

```bash
wget https://github.com/Anasabubakar/glance/releases/download/v0.3.20/glance_0.3.20_amd64.deb
sudo apt install ./glance_0.3.20_amd64.deb
glance-companion
```

The .deb integrates with your system — adds a desktop entry, icons, and file associations. It also appears in GNOME Software / KDE Discover with screenshots.

**Any distro (AppImage):**

```bash
wget https://github.com/Anasabubakar/glance/releases/download/v0.3.20/Glance-0.3.20-x86_64.AppImage
chmod +x Glance-0.3.20-x86_64.AppImage
./Glance-0.3.20-x86_64.AppImage
```

No installation required. Just download, make executable, and run. Works on any Linux distribution.

### From source

```bash
git clone https://github.com/Anasabubakar/glance.git && cd glance
pip install -e ".[shell,claude,openai,gemini]"

# Linux only — system libraries for Qt and audio
sudo apt install libportaudio2 libgl1-mesa-dev libegl1-mesa-dev libxkbcommon-dev

glance run
```

---

## Features

**🎛️ Desktop Launcher Dashboard** — The new control center opens before Glance starts. Manage providers, keys, settings, models, logs, diagnostics, and more from a premium desktop interface.

**🎤 Voice interaction** — Hold Ctrl+Alt+M (configurable), speak naturally, release. Glance transcribes your speech locally with Whisper or via Deepgram, captures your screen, sends both to your chosen LLM, and speaks the response back.

**👆 Screen-aware pointing** — The cursor overlay flies to whatever you asked about. It snaps to real UI elements using the accessibility tree (UIA on Windows, AT-SPI2 on Linux), not just pixel coordinates.

**⚡ Direct action** — Glance can open applications, click buttons, type text, and run multi-step workflows on your behalf. It asks for confirmation before destructive actions like sending messages or deleting files.

**🔄 Provider switching** — Right-click the tray icon to switch between Claude, OpenAI, Gemini, Ollama, or GitHub Copilot. Each provider's available models are fetched and listed in a submenu. No restart needed.

**🔊 Wake word** — Say "Glance" hands-free to activate without the hotkey.

**📄 Document context** — Drag and drop a PDF, DOCX, or text file onto the panel. Glance reads it and uses it as context for your next question.

**🎬 Lesson recording** — Record your screen and Glance's responses as a video walkthrough.

**📋 Workflow capture** — Let Glance watch your clicks and keystrokes, then ask "what did I just do?" to get a summary or replay instructions.

**🔧 Setup wizard** — First launch walks you through provider keys, Ollama installation, and model selection. Detects what you already have installed and skips unnecessary steps.

**📁 File organizer** — A separate CLI tool that sorts messy folders using AI or heuristics, fully reversible with `glance undo`.

---

## Providers

| Provider | Key required | Notes |
|----------|-------------|-------|
| Ollama | No | Free, local, private. Glance auto-detects and installs it for you. |
| Claude | Yes | Highest quality vision and computer use. |
| OpenAI | Yes | GPT-4o and later models with vision. |
| Gemini | Yes | Google AI Studio. Free tier available. |
| GitHub Copilot | Copilot seat | Uses your existing subscription. Free models included. |
| Glance Cloud | No | Free hosted text model, the default when no key is set. No download. Text only (no screenshots), shared and rate-limited. |
| Custom (BYOK) | Yours | Any OpenAI-compatible endpoint: OpenRouter, Groq, Together, LM Studio, vLLM. Set it up under API Keys. |

One key is enough. Pick whichever provider you prefer, or use Ollama for a completely free and offline experience.

### Bring your own endpoint

Open **API Keys → Custom endpoint**, or set these in your `.env`:

```bash
GLANCE_CUSTOM_BASE_URL=https://openrouter.ai/api/v1
GLANCE_CUSTOM_API_KEY=sk-...
GLANCE_CUSTOM_MODEL=anthropic/claude-sonnet-4.5   # pick a vision model to keep screen features
```

Set `GLANCE_NO_CLOUD=1` to stop Glance falling back to the hosted free tier.

### Cursor overlay on GNOME

On GNOME, Glance installs a small shell extension so the buddy cursor stays above every window and workspace and follows your pointer smoothly. Log out and back in once after the first launch to enable it. Other desktops use a plain overlay window. Set `GLANCE_OVERLAY=qt` to force that.

### Ollama setup

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull llama3.2-vision
```

Set `GLANCE_ACTIVE_LLM=ollama` in your `.env`, or select Ollama from the Dashboard.

---

## Configuration

The Dashboard handles configuration on first launch. For manual setup:

| Context | Path |
|---------|------|
| Running from source | `glance/shell/.env` |
| Windows installer | `%LOCALAPPDATA%\Glance\.env` |
| Linux .deb / AppImage | `~/.local/share/Glance/.env` |

Key variables:

```
ANTHROPIC_API_KEY=sk-ant-...        # or OPENAI_API_KEY, or GOOGLE_API_KEY
DEEPGRAM_API_KEY=...                # optional: faster speech-to-text
GLANCE_ACTIVE_LLM=claude            # claude | openai | gemini | ollama | copilot
GLANCE_HOTKEY=ctrl+alt+m            # push-to-talk hotkey
```

---

## File organizer

Standalone CLI for sorting cluttered directories. Works independently from the voice companion.

```bash
glance organize ~/Desktop --dry-run    # preview moves (no API key needed in heuristic mode)
glance organize ~/Desktop              # execute
glance undo                            # reverse everything
```

---

## Platform support

| | Windows | Linux |
|---|---------|-------|
| Voice companion | Yes | Yes |
| Desktop Launcher Dashboard | Yes | Yes |
| Screen capture and vision | Yes | Yes |
| Cursor pointing overlay | Yes | Yes |
| UI element snapping | UIA | AT-SPI2 |
| Click, type, launch apps | Yes | Yes |
| System tray | Yes | Yes |
| Installer | .exe | .deb, AppImage |

---

## Download & install

All release assets are available on the [GitHub Releases page](https://github.com/Anasabubakar/glance/releases).

| Format | Platform | Description |
|--------|----------|-------------|
| `Setup-Glance.exe` | Windows | Inno Setup installer — desktop shortcut, start menu, uninstaller |
| `glance_VERSION_ARCH.deb` | Debian/Ubuntu | System package — integrates with GNOME/KDE software centers, adds desktop entry |
| `Glance-VERSION-x86_64.AppImage` | Any Linux | Portable — no install needed, works on any distro |

### Which Linux format should I choose?

- **.deb** — Best for Debian, Ubuntu, and derivatives. Integrates with your system: shows in the app menu, has screenshots in the software center, and supports auto-updates via apt.
- **AppImage** — Best for non-Debian distros (Fedora, Arch, etc.) or if you want portability. Download, `chmod +x`, run. No installation required.

### Windows notes

> The Windows installer is unsigned. Verify its source and follow your device’s security guidance before installing.

---

## Building from source

### Linux

```bash
make install-deps       # pip install all extras + PyInstaller
make all-linux          # portable + AppImage + .deb in dist/
```

Individual targets: `make build-linux`, `make appimage`, `make deb`.

Requires Python 3.10+, pip, dpkg-deb (for .deb), FUSE and wget (for AppImage).

### Windows

```powershell
build.bat               # portable build in dist\Glance\
build.bat installer     # also builds Setup-Glance.exe (requires Inno Setup 6)
```

Requires Python 3.10+, pip. Inno Setup is optional and only needed for the .exe installer.

---

## Project structure

```
glance/
  shell/           Voice and screen companion (the main application)
    ui/
      launcher/    Desktop Launcher Dashboard (17 management pages)
  agent/           Computer-use actuation and permission model
  providers/       LLM provider abstraction (Claude, OpenAI, Gemini, Ollama, heuristic)
  platform/        OS-specific backends (Windows UIA, Linux AT-SPI2)
  cli.py           Entry point for organize, undo, run
packaging/
  linux/           Linux build scripts and specs
  generate_icons.py
  glance_app.py    PyInstaller entry point
frontend/          Landing page and documentation site (Next.js)
```

---

## Safety

The file organizer is move-only and fully reversible.

The voice companion acts directly on your machine. It stops before irreversible, high-stakes actions (sending messages, deleting files, making purchases) and asks for confirmation. Press **Esc** at any time to cancel. This is an early release operating on your real desktop — keep an eye on it.

---

## Roadmap

- Teachable skills — show Glance a routine once, recall it by name
- MCP server — expose screen vision and pointer as a tool for other agents
- Multi-monitor improvements
- Mobile companion app for remote status and control

---

## Credits and license

Built by [Anas Abubakar](https://github.com/Anasabubakar).

Glance builds on the work of several open-source projects:

- [Clicky](https://github.com/farzaa/clicky) by @farzaa — the original macOS screen companion concept
- [Clicky for Windows](https://github.com/Bitshank-2338/clicky-windows) by Bitshank-2338 — the PyQt6 Windows port that Glance's voice and pointing pipeline derives from
- [OpenClicky](https://github.com/jasonkneen/openclicky) by @jasonkneen — the actively maintained open-source Clicky fork

Released under the [MIT License](LICENSE).
