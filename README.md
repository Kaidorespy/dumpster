# Dumpster

Phone-to-PC file transfer with a BIG RED BUTTON.

![Status](https://img.shields.io/badge/status-abandoned-lightgrey)
![Platform](https://img.shields.io/badge/platform-cross--platform-blue)
![License](https://img.shields.io/badge/license-MIT-green)

> **Note:** This project is abandoned. Tailscale does the same thing better. Keeping this around for reference, but it won't be maintained.

## What It Does

Run a Flask server on your PC, open the URL on your phone, dump files through a satisfying interface.

**Features:**
- Text area for quick notes
- File drop zone (up to 100MB each)
- BIG RED BUTTON (very satisfying)
- Confetti celebration
- Vibration feedback on mobile
- Works on Chrome/Safari

## Installation

```bash
pip install -r requirements.txt
python app.py
```

Then point your phone browser to the address shown (e.g., `http://192.168.1.100:5050`).

## Configuration

### Dump Folder

Default: `~/Dumpster`

```bash
# Windows
set DUMPSTER_FOLDER=C:\Users\YourName\MyDumpFolder
python app.py
```

### Port

Default: 5050

```bash
set DUMPSTER_PORT=8080
python app.py
```

## Remote Access with ngrok

```bash
# Terminal 1: Run Dumpster
python app.py

# Terminal 2: Start ngrok tunnel
python ngrok_sync.py
```

## Why Abandoned

Tailscale exists. It does file sharing, it does network access, it does everything this was trying to do but better and with zero config.

Use Tailscale.

## License

MIT - Do whatever you want with it.
