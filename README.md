# Genshin Impact Dialogue Automation

Windows automation utility for automatically progressing Genshin Impact dialogue using screen detection and keyboard/mouse input.

## Quick Start

### 1. Open Administrator Command Prompt

**Command Prompt must be run as Administrator** for reliable keyboard/mouse input.

Start Menu → search `cmd` → right-click **Command Prompt** → **Run as administrator**.

### 2. Navigate to the Project

```cmd
cd C:\path\to\genshin-dialogue-automation
```

### 3. Create the Virtual Environment

```cmd
python -m venv .venv
```

### 4. Activate the Virtual Environment

```cmd
.venv\Scripts\activate
```

You should see:

```text
(.venv) C:\...\genshin-dialogue-automation>
```

### 5. Install Dependencies

```cmd
pip install -r requirements.txt
```

### 6. Run the Script

```cmd
python main.py
```

You should see:

```text
Genshin Dialogue Automation
---------------------------
F10 = Start / Stop
F11 = Exit
```

Press **F10** to start/stop the automation.

Press **F11** to exit.

---

## How It Works

The automation follows this decision tree:

```text
                    ┌──────────────────┐
                    │ Automation ON?   │
                    └────────┬─────────┘
                             │
                       No ───┴─── Yes
                       │           │
                       ↓           ↓
                    Wait      Genshin Active?
                                   │
                              No ───┴─── Yes
                              │           │
                              ↓           ↓
                           Wait       Check prompts
                                           │
                     ┌─────────────────────┼─────────────────────┐
                     │                     │                     │
                     ↓                     ↓                     ↓
                F detected?         Playing detected?    Click detected?
                     │                     │                     │
                    Yes                   Yes                   Yes
                     │                     │                     │
                     ↓                     ↓                     ↓
                  Press F              Press F             Left Click
                     │                     │                     │
                     └─────────────────────┼─────────────────────┘
                                           │
                                      Action Delay
                                           │
                                           ↓
                                    Check prompts again
                                           │
                                           ↓
                                   Nothing detected?
                                           │
                                      Yes ──┴── No
                                       │         │
                                       ↓         └── Check again
                                  Cooldown
                                      │
                                      ↓
                                 Check again
```

---

## Requirements

- Windows
- Python 3.14+
- Genshin Impact
- Windowed or Borderless Windowed mode
- Administrator privileges

The script uses:

- OpenCV
- NumPy
- PyAutoGUI
- Keyboard
- PyWin32

---

## Project Structure

```text
genshin-dialogue-automation/
│
├── main.py
├── config.json
├── requirements.txt
├── README.md
│
└── templates/
    ├── f_prompt.png
    ├── playing.png
    └── click_to_continue.png
```

---

## Configuration

Detection regions and timing are controlled through `config.json`.

Example:

```json
{
    "f_region": {
        "left": 850,
        "top": 850,
        "width": 250,
        "height": 150
    },
    "playing_region": {
        "left": 850,
        "top": 850,
        "width": 250,
        "height": 150
    },
    "click_to_continue_region": {
        "left": 850,
        "top": 850,
        "width": 250,
        "height": 150
    },
    "threshold": 0.8,
    "check_interval": 0.15,
    "action_delay": 0.3,
    "cooldown": 3.0
}
```

### Detection Settings

| Setting | Purpose |
|---|---|
| `f_region` | Area searched for the F prompt |
| `playing_region` | Area searched for the Playing indicator |
| `click_to_continue_region` | Area searched for Click to Continue |
| `threshold` | Required template-match confidence |
| `check_interval` | Detection polling interval |
| `action_delay` | Delay after pressing/clicking |
| `cooldown` | Wait time when no prompt is detected |

### Threshold

Higher values require a closer image match.

```json
"threshold": 0.8
```

If detection is unreliable, try:

```json
"threshold": 0.75
```

Avoid setting the threshold unnecessarily low because this can cause false detections.

---

## Templates

Templates are stored in:

```text
templates/
```

### `f_prompt.png`

Image of the F interaction prompt.

Crop the image tightly around the prompt and avoid unnecessary UI.

### `playing.png`

Image of the Playing indicator.

Crop tightly around the indicator.

### `click_to_continue.png`

Image of the Click to Continue prompt.

Crop tightly around the prompt.

For reliable detection, templates should closely match the appearance and scale of the elements in-game.

---

## Controls

| Key | Action |
|---|---|
| **F10** | Start / Stop automation |
| **F11** | Exit |

---

## Troubleshooting

### Script does not detect Genshin

Make sure:

- Genshin is running.
- Genshin is in Windowed or Borderless Windowed mode.
- The Genshin window title contains `Genshin Impact`.

### F prompt isn't detected

Check:

- `templates/f_prompt.png` exists.
- `f_region` covers the F prompt.
- The template matches the in-game prompt.
- `threshold` isn't too high.

### Playing isn't detected

Check:

- `templates/playing.png` exists.
- `playing_region` covers the indicator.
- The template is tightly cropped.
- `threshold` isn't too high.

### Click to Continue isn't detected

Check:

- `templates/click_to_continue.png` exists.
- `click_to_continue_region` covers the prompt.
- The template matches the in-game appearance.

### Keyboard/mouse input doesn't work

Make sure **Command Prompt is running as Administrator**.

Then restart the script:

```cmd
python main.py
```

Also make sure Genshin is the active window.

### EXE version crashes

Run the EXE from Command Prompt instead of double-clicking it:

```cmd
GenshinAutomation.exe
```

This keeps the error output visible and makes Python/PyInstaller errors easier to diagnose.

---

## Building the EXE

Once the Python version is working, create a standalone executable with PyInstaller:

```cmd
python -m PyInstaller --clean --noconfirm --onefile --console --uac-admin --name GenshinAutomation --hidden-import=pyscreeze --hidden-import=PIL --hidden-import=PIL.Image --hidden-import=PIL.ImageGrab --add-data "config.json;." --add-data "templates;templates" main.py
```

The executable will be created at:

```text
dist/GenshinAutomation.exe
```

Because this uses `--onefile`, the EXE can be moved and run independently without the project folder, virtual environment, or Python installation.

---

## Usage

Start Genshin, run the automation, and press **F10** when you want it active.

The script should only be enabled when you intend for it to control your keyboard and mouse.

Third-party automation may conflict with the rules or terms of service of games or other software. Use at your own discretion.

## License

Add your preferred license here if publishing the project publicly.
