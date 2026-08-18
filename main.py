import json
import time
from pathlib import Path

import cv2
import keyboard
import numpy as np
import pyautogui
import win32gui


BASE_DIR = Path(__file__).parent

with open(BASE_DIR / "config.json", "r") as f:
    config = json.load(f)


# ------------------------------------------------------------
# Settings
# ------------------------------------------------------------

F_REGION = config["f_region"]
PLAYING_REGION = config["playing_region"]

THRESHOLD = config.get("threshold", 0.80)
CHECK_INTERVAL = config.get("check_interval", 0.15)
ACTION_DELAY = config.get("action_delay", 0.3)
COOLDOWN = config.get("cooldown", 3.0)


# ------------------------------------------------------------
# Load templates
# ------------------------------------------------------------

F_TEMPLATE = cv2.imread(
    str(BASE_DIR / "templates" / "f_prompt.png"),
    cv2.IMREAD_GRAYSCALE
)

PLAYING_TEMPLATE = cv2.imread(
    str(BASE_DIR / "templates" / "playing.png"),
    cv2.IMREAD_GRAYSCALE
)


if F_TEMPLATE is None:
    raise FileNotFoundError(
        "templates/f_prompt.png was not found"
    )

if PLAYING_TEMPLATE is None:
    raise FileNotFoundError(
        "templates/playing.png was not found"
    )


# ------------------------------------------------------------
# Find Genshin
# ------------------------------------------------------------

def get_genshin_window():

    result = []

    def callback(hwnd, _):

        if not win32gui.IsWindowVisible(hwnd):
            return

        title = win32gui.GetWindowText(hwnd)

        if "Genshin Impact" in title:
            result.append(hwnd)

    win32gui.EnumWindows(callback, None)

    return result[0] if result else None


# ------------------------------------------------------------
# Is Genshin active?
# ------------------------------------------------------------

def genshin_active():

    hwnd = get_genshin_window()

    if hwnd is None:
        return False

    return win32gui.GetForegroundWindow() == hwnd


# ------------------------------------------------------------
# Capture region
# ------------------------------------------------------------

def capture_region(region):

    hwnd = get_genshin_window()

    if hwnd is None:
        return None

    left, top, _, _ = win32gui.GetWindowRect(hwnd)

    screenshot = pyautogui.screenshot(
        region=(
            left + region["left"],
            top + region["top"],
            region["width"],
            region["height"]
        )
    )

    return cv2.cvtColor(
        np.array(screenshot),
        cv2.COLOR_RGB2GRAY
    )


# ------------------------------------------------------------
# Template matching
# ------------------------------------------------------------

def template_detected(screen, template):

    if screen is None:
        return False, 0

    if template.shape[0] > screen.shape[0]:
        return False, 0

    if template.shape[1] > screen.shape[1]:
        return False, 0

    result = cv2.matchTemplate(
        screen,
        template,
        cv2.TM_CCOEFF_NORMED
    )

    _, confidence, _, _ = cv2.minMaxLoc(result)

    return confidence >= THRESHOLD, confidence


# ------------------------------------------------------------
# Detect F
# ------------------------------------------------------------

def f_detected():

    screen = capture_region(F_REGION)

    return template_detected(
        screen,
        F_TEMPLATE
    )


# ------------------------------------------------------------
# Detect Playing
# ------------------------------------------------------------

def playing_detected():

    screen = capture_region(PLAYING_REGION)

    return template_detected(
        screen,
        PLAYING_TEMPLATE
    )


# ------------------------------------------------------------
# Actions
# ------------------------------------------------------------

def press_f():

    print("\nF detected -> pressing F")

    pyautogui.press("f")


def press_f_and_click():

    print("\nPlaying detected -> pressing F + clicking")

    pyautogui.press("f")

    time.sleep(0.1)

    pyautogui.click()


# ------------------------------------------------------------
# Automation
# ------------------------------------------------------------

running = False


def toggle():

    global running

    running = not running

    print(
        "\nAutomation:",
        "STARTED" if running else "STOPPED"
    )


keyboard.add_hotkey("f10", toggle)
keyboard.add_hotkey("f11", lambda: exit())


print("Genshin Dialogue Automation")
print("---------------------------")
print("F10 = Start / Stop")
print("F11 = Exit")
print()


# ------------------------------------------------------------
# Main loop
# ------------------------------------------------------------

while True:

    # --------------------------------------------------------
    # Automation disabled
    # --------------------------------------------------------

    if not running:

        time.sleep(0.1)
        continue


    # --------------------------------------------------------
    # Make sure Genshin is active
    # --------------------------------------------------------

    if not genshin_active():

        print(
            "\rWaiting for Genshin...",
            end="",
            flush=True
        )

        time.sleep(0.5)
        continue


    # --------------------------------------------------------
    # Check F prompt
    # --------------------------------------------------------

    f_found, f_confidence = f_detected()

    print(
        f"\rF: {f_confidence:.2f}",
        end="",
        flush=True
    )


    # ========================================================
    # Priority 1: F prompt
    # ========================================================

    if f_found:

        press_f()

        time.sleep(0.5)

        # ----------------------------------------------------
        # Check Playing AFTER 0.5 second buffer
        # ----------------------------------------------------

        playing_found, playing_confidence = playing_detected()

        print(
            f"\rF: {f_confidence:.2f} | "
            f"Playing: {playing_confidence:.2f}",
            end="",
            flush=True
        )

        if playing_found:

            press_f_and_click()

            time.sleep(ACTION_DELAY)

        continue


    # ========================================================
    # Priority 2: Playing
    #
    # This catches Playing if it appears without an F prompt.
    # ========================================================

    playing_found, playing_confidence = playing_detected()

    print(
        f"\rF: {f_confidence:.2f} | "
        f"Playing: {playing_confidence:.2f}",
        end="",
        flush=True
    )

    if playing_found:

        press_f_and_click()

        time.sleep(ACTION_DELAY)

        continue


    # ========================================================
    # Neither detected
    # ========================================================

    print(
        f"\nNeither F nor Playing detected -> "
        f"{COOLDOWN:.1f}s cooldown"
    )

    cooldown_end = time.time() + COOLDOWN

    while running and time.time() < cooldown_end:

        remaining = cooldown_end - time.time()

        print(
            f"\rCooldown: {remaining:.1f}s",
            end="",
            flush=True
        )

        time.sleep(0.1)

    print(
        "\nCooldown complete -> checking again"
    )