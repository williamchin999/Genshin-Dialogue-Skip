# Genshin Impact Dialogue Automation

A lightweight Python automation script that detects the **F prompt** in Genshin Impact, presses `F`, waits for the **Playing** indicator, then presses `F` and left-clicks. Once the Playing indicator disappears, the script waits 5 seconds before starting the process again.

## How It Works

The automation continuously follows this sequence:

```text
Detect F Prompt
      ↓
Press F
      ↓
Wait for Playing Indicator
      ↓
Playing Detected
      ↓
Press F + Left Click
      ↓
Wait for Playing to Disappear
      ↓
Wait 5 Seconds
      ↓
Detect F Prompt Again
      ↓
Repeat
```

## Requirements

* Windows
* Python 3.10+
* Genshin Impact
* Genshin Impact running in Borderless Windowed or Windowed mode
* Command Prompt
* Administrator privileges

### Administrator Command Prompt

The script uses keyboard/mouse input through Python libraries. For the most reliable input detection and key presses, **Command Prompt must be run as Administrator**.

To do this:

1. Open the Windows Start menu.
2. Search for `cmd`.
3. Right-click **Command Prompt**.
4. Select **Run as administrator**.
5. Navigate to the project directory.
6. Run the script from that Administrator Command Prompt.

Example:

```cmd
cd C:\path\to\genshin-dialogue-automation
python main.py
```

If you are using a virtual environment:

```cmd
cd C:\path\to\genshin-dialogue-automation
venv\Scripts\activate
python main.py
```

---

## Installation

### 1. Install Python

Install Python 3.10 or newer.

During installation, make sure:

```text
Add Python to PATH
```

is checked.

Verify the installation:

```cmd
python --version
```

---

### 2. Clone or Download the Project

Clone the repository:

```cmd
git clone <YOUR_REPOSITORY_URL>
cd genshin-dialogue-automation
```

Or download the repository as a ZIP and extract it.

---

### 3. Create a Virtual Environment

It is recommended to use a virtual environment:

```cmd
python -m venv .venv && .venv\Scripts\activate
```

You should see something similar to:

```text
(venv) C:\...\genshin-dialogue-automation>
```

---

### 4. Install Dependencies

Install the required packages:

```cmd
pip install -r requirements.txt
```

The project uses:

* OpenCV
* NumPy
* PyAutoGUI
* Keyboard
* PyWin32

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
    └── playing.png
```

There is **no longer a `diamond.png` template**.

---

# Configuration

The script uses `config.json` to determine where it searches for the F prompt and Playing indicator.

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
    "threshold": 0.8,
    "check_interval": 0.15,
    "action_delay": 0.3,
    "playing_cooldown": 5.0
}
```

## `f_region`

The area of the Genshin window where the script searches for:

```text
f_prompt.png
```

## `playing_region`

The area where the script searches for:

```text
playing.png
```

## `threshold`

Controls how closely the screenshot must match the template.

Example:

```json
"threshold": 0.8
```

Higher values require a closer match.

If detection is unreliable, you can try:

```json
"threshold": 0.75
```

or:

```json
"threshold": 0.70
```

Avoid setting this unnecessarily low because it can cause false detections.

## `check_interval`

How frequently the screen is checked.

```json
"check_interval": 0.15
```

Lower values check more frequently but may use more CPU.

## `action_delay`

Delay after an action.

```json
"action_delay": 0.3
```

## `playing_cooldown`

How long the script waits after the Playing indicator disappears before searching for the next F prompt.

```json
"playing_cooldown": 5.0
```

---

# Templates

The automation relies on two image templates.

## `f_prompt.png`

This should be a screenshot containing the F interaction prompt.

The template should be cropped tightly around the F prompt.

Avoid including large amounts of unrelated UI.

---

## `playing.png`

This should be a screenshot of the Playing indicator that appears after the F prompt sequence.

Again, crop the template as tightly as possible around the indicator.

The more consistent the template is with what actually appears on screen, the more reliable OpenCV template matching will be.

---

# Running the Script

## 1. Start Genshin Impact

Launch Genshin Impact and enter the area where you want the automation to run.

For best results, use:

```text
Borderless Windowed
```

or:

```text
Windowed
```

---

## 2. Open Administrator Command Prompt

**This is important.**

Open Command Prompt using:

```text
Run as administrator
```

Then navigate to the project:

```cmd
cd C:\path\to\genshin-dialogue-automation
```

If using a virtual environment:

```cmd
venv\Scripts\activate
```

---

## 3. Start the Script

Run:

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

---

# Controls

### F10

Starts or stops the automation.

```text
F10 = Start / Stop
```

### F11

Exits the program.

```text
F11 = Exit
```

---

# Automation States

The program works as a simple state machine.

## State 1 — Find F Prompt

The script continuously searches the configured `f_region`.

When `f_prompt.png` is detected:

```text
Press F
```

The script then moves to the Playing detection state.

---

## State 2 — Wait for Playing

The script searches for:

```text
playing.png
```

It does **not** press F repeatedly while waiting.

Once Playing is detected:

```text
Press F
Left Click
```

---

## State 3 — Wait for Playing to Disappear

After pressing F and clicking, the script waits for `playing.png` to disappear.

It does not immediately start looking for another F prompt.

---

## State 4 — Cooldown

Once Playing disappears, the script waits:

```text
5 seconds
```

by default.

This prevents the script from immediately detecting stale UI elements from the previous interaction.

---

## State 5 — Start Again

After the cooldown completes, the script goes back to:

```text
Detect F Prompt
```

The entire sequence repeats.

---

# Troubleshooting

## F is detected but nothing happens

Make sure Command Prompt was started with:

```text
Run as administrator
```

Then run:

```cmd
python main.py
```

Also verify that Genshin is the active window.

---

## F prompt is not detected

Check:

1. `f_prompt.png` is inside `templates/`.
2. `f_region` covers the location of the F prompt.
3. The template looks similar to the actual F prompt.
4. The threshold isn't too high.

Try:

```json
"threshold": 0.75
```

---

## Playing is not detected

Check:

1. `playing.png` exists in `templates/`.
2. `playing_region` covers the Playing indicator.
3. The template is tightly cropped.
4. The threshold isn't too high.

---

## Script detects Playing but doesn't click

Make sure:

* Command Prompt is running as Administrator.
* Genshin is the foreground window.
* Genshin is running in Windowed or Borderless Windowed mode.

---

## Script repeatedly presses F

The script is designed to avoid repeatedly pressing F during the same Playing detection.

The sequence is:

```text
F detected
    ↓
Press F once
    ↓
Wait for Playing
    ↓
Playing detected
    ↓
Press F + Click once
    ↓
Wait for Playing to disappear
    ↓
5 second cooldown
    ↓
Search for F again
```

---

# Removing the Old Diamond Feature

The current version no longer uses diamond detection.

You can delete:

```text
templates/diamond.png
```

You should also remove this from `config.json` if it exists:

```json
"diamond_region": {
    ...
}
```

The program only requires:

```text
f_region
playing_region
```

---

# Safety / Usage

This project is intended as a personal desktop automation utility.

Use it responsibly and be aware that third-party automation may conflict with the rules or terms of service of games or other software.

The script should only be active when you intend for it to control your keyboard and mouse.

---

# License

Add your preferred license here if publishing the project publicly.
