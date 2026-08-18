import time
import pyautogui

print("Switch to Genshin...")
time.sleep(5)

print("Sending F")
pyautogui.keyDown("f")
time.sleep(0.2)
pyautogui.keyUp("f")

print("Done")