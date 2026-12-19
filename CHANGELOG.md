# Glance release archive

[Latest releases](https://github.com/Anasabubakar/glance/releases) · [Back to Glance](README.md)

## New in v0.3.19

- **Automations: fast, exact, no AI needed for almost everything.** Windows (minimize, tile, workspaces), apps and sites, system settings, the right keys for the app you're in, files, local answers (math, units, battery, clipboard), web helpers (search, directions, translate, calendar), and your own **routines, timers, reminders and schedules**. Chains like "minimize the terminal and then tile the browser left" run every part or none. Only requests that truly need understanding go to the AI.
- A new **Automations** page lists your routines and schedule and shows 100+ example phrases.
- Macros (record once, replay without AI) and a fix so the first click or stroke is never lost.

## New in v0.3.18

- **Typing fixed** (the first text typed used to be lost).
- **Drag and drop, draw and sketch** (shapes or freehand), **annotate** (circle, underline, arrow, label) and more click types (triple, middle, hover, ctrl/shift/alt-click).

## New in v0.3.17

- **Instant everyday commands with no AI:** minimize/close/switch windows, open apps, volume, keys, time, web search. The cursor still shows what it does.
- **Verified actions:** Glance checks that a click changed the screen, and stops honestly if it did not. **Esc stops it**, and it asks before sending, deleting, paying or posting.
- **Measured click accuracy** picks the best vision model; a one-click **checkup** on the Diagnostics page; **Lesson Recording** and **Workflow Capture** now work on GNOME Wayland; API keys are masked everywhere.

## New in v0.3.16

- **Opens any installed app by name** (Text Editor for "notepad", Files, Calculator, Brave...).
- **No more multi-minute waits:** Gemini gives up after 45 seconds and hands over to your next provider, and Glance says so out loud if every provider is busy.

## New in v0.3.15

- **Choose all your providers and put them in priority order:** #1 answers first, #2 takes over if it is busy or out of quota, and so on.
- **Several keys for every provider** (Gemini, Claude, OpenAI, Groq, OpenRouter), spread automatically.
- The Glance icon now shows in the dock on Wayland.

## New in v0.3.14

- **Several Gemini keys:** add as many as you like; Glance spreads requests across them and skips a key when it hits its limit.
- **Groq and OpenRouter,** with the free models listed on the Models page so you can pick one for text and one for vision.
- **Automatic fallback** to your other providers when the chosen one is busy or out of quota.

## New in v0.3.13

- **About 2-3 seconds per step with Gemini:** two models are asked at once and the first good answer wins.
- **You see the mouse do it:** Glance clicks the visible button, so the cursor flies there and clicks, instead of using a hidden shortcut.

## New in v0.3.12

- **Clicks and pointing land on the target with Gemini:** Glance now speaks Gemini's coordinate grid instead of treating it as pixels.
- **No more spoken code,** keyboard shortcuts are preferred, and Glance stops honestly when it is stuck.

## New in v0.3.11

- **Much faster with Gemini:** Glance remembers which models are fast and healthy and tries the best one first. Actions that took minutes now take seconds.
- **You can watch every step:** the cursor flies to the target and hovers before it clicks, and keys, typing and launches show a caption.

## New in v0.3.10

- **Screen capture, clicks and typing now work in the installed app.** The app's bundled libraries were breaking the system tool Glance uses to talk to GNOME; that is fixed.
- "Minimize", "switch to", "copy", "save" and similar requests go straight to the action path, and Glance no longer claims to see your screen when it can't.

## New in v0.3.9

- **Choose a text model and a vision model separately** on the Models page; choices apply immediately.
- A new default ElevenLabs voice.

## New in v0.3.8

- **Much faster answers** with Gemini, Ollama or a custom endpoint: requests are sorted locally instead of with an extra model call.
- Wake-word listening pauses while Glance works, and a clear "log out and back in once" message appears when the GNOME extension is out of date.

## New in v0.3.7

- **Glance Cloud is paused.** Glance runs on your own key (Gemini, Claude, OpenAI or any OpenAI-compatible endpoint) or on local Ollama.
- **Faster default models:** Claude Haiku 4.5, GPT-4o mini, the newest Gemini Flash, and Qwen2.5-VL 3B for local vision.

## New in v0.3.6

- **A completely redesigned app.** New design system, a grouped sidebar and **9 pages instead of 17**. Providers, keys and the custom endpoint are one **AI & Keys** page. The floating panel has clear listening / thinking / speaking states and a working **Hold to talk** button.
- **Settings now tell the truth:** toggles show real defaults, apply immediately, are remembered and match the tray menu. Secrets are always masked.
- **Glance can see and act on GNOME/Wayland.** Screen capture, clicks, typing and scrolling go through the GNOME extension (log out and back in once). It never clicks from a blank screenshot, and the free tier never clicks blindly.
- **Gemini works again.** Google retired the model names Glance used; Glance now asks Google which models your key can use and falls back when one is busy.
- **Voice:** the words after "Glance" are used as the command, and listening ends when you stop talking.

## New in v0.3.5

- **Glance Cloud no longer gets stuck.** The free-tier key is saved reliably and you get a clear message if the free tier is full or you're offline (it used to fail silently with `HTTP Error 429`).
- **Much faster free-tier replies:** about 6 s to the first word, then about 1 s (was about 40 s). The free tier is text-only and can't see your screen; use Ollama or your own vision model for that.
- Wake word ignores steady room noise and text whisper invents.

## New in v0.3.4

- **Hotkey works on GNOME/Wayland.** Apps can't see keys typed in other windows on Wayland, so the global hotkey never fired. The GNOME extension now grabs it in the compositor. Release Ctrl or Alt to send, or press the combo again to stop. **Log out and back in once** after updating.
- **Wake word is more forgiving.** Mishearings like "k-lax", "glans" and "clance" now match, unrelated words don't, and wake-word activity is logged to `~/.glance/logs/session.log`.
- The Esc "stop talking" key still doesn't work on Wayland.

## New in v0.3.3

- **Fix (Linux):** the .deb and AppImage exited at startup with `shell import failed`. The hotkey library's Linux backends were missing from the package; they are now bundled, and the release build smoke-tests the packaged app. If a v0.3.x Linux install would not launch, update to this version.

## New in v0.3.2

- **Fix:** the dashboard now opens. v0.3.0 and v0.3.1 hit a crash on startup (`name 'Qt' is not defined`) and fell back to the bare companion, which also hid the new Custom endpoint form. If you installed either, update.

## New in v0.3.1

### 🖱️ Always-on-top cursor on GNOME

The buddy cursor now stays **above every window and workspace**, follows your pointer smoothly, and no longer shows up in the taskbar or alt-tab. On GNOME, Glance installs a small shell extension on first launch; **log out and back in once** to turn it on. Other desktops use an improved overlay window (on X11 it is now pinned to every desktop and re-raised). Set `GLANCE_OVERLAY=qt` to force the old window.

## New in v0.3.0

### ☁️ Free Glance Cloud: no download, no key

Glance now works out of the box. With no API key set, it uses **Glance Cloud**, a free hosted text model, so you no longer need to install Ollama or pull a multi-GB model first. A personal rate-limited key is created automatically on first use.

- Text only: screenshots are not uploaded. For screen-aware features use local Ollama or your own vision model.
- Shared and rate-limited (about 6 requests/minute per user). Set `GLANCE_NO_CLOUD=1` to opt out.

### 🔌 Bring your own endpoint

Point Glance at **any OpenAI-compatible server** (OpenRouter, Groq, Together, LM Studio, vLLM, your own) from **API Keys → Custom endpoint**, or via `GLANCE_CUSTOM_BASE_URL`, `GLANCE_CUSTOM_API_KEY` and `GLANCE_CUSTOM_MODEL`.

---

## New in v0.2.0

### 🎛️ Desktop Launcher Dashboard

Glance now opens a **premium control dashboard** before launching the companion. Manage everything from one place:

- **Dashboard** — Launch Glance, view provider status, system health, recent activity
- **API Keys** — Add, test (HTTP validation), save, and remove keys for all providers
- **AI Providers** — Switch between Claude, OpenAI, Gemini, Copilot, and Ollama
- **Settings** — Configure hotkey, wake word, privacy guard, code mode, and more
- **Models** — Browse and select default models per provider
- **Ollama** — Check status, select vision/text models, pull new models with progress
- **Updates** — Check for new releases via GitHub API
- **Logs** — View, filter, search, export, and clear session logs
- **Diagnostics** — System info, provider health, cache analysis
- **Cache** — Manage model cache files
- **Memory** — Manage facts and skills Glance has learned
- **Security** — Credential inventory with masked values
- **And more** — Extensions, Workspace, Downloads, About, Advanced

> The launcher is the first thing you see when Glance starts — it's your control center.

### Other improvements

- Enhanced sidebar with Glance brand logo
- Smooth fade-in window transitions
- Keyboard navigation (Ctrl+[1-9] for pages)
- Premium card-based UI consistent with Glance's brand design system
- All 17 pages connect to real functionality — no mock data

---
