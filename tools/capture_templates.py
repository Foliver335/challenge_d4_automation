import time
from pathlib import Path
import pyautogui, keyboard

OUT_DIR = Path(__file__).resolve().parents[2] / "static" / "src" / "images" / "pickit"
OUT_DIR.mkdir(parents=True, exist_ok=True)

def snap(name: str, size= (120, 40)):
    x, y = pyautogui.position()
    w, h = size
    left = max(0, x - w//2)
    top  = max(0, y - h//2)
    img = pyautogui.screenshot(region=(left, top, w, h))
    p = OUT_DIR / f"{name}.png"
    img.save(p)
    print("saved:", p)

print("F8 = capture small | F9 = capture large | ESC = exit")
while True:
    if keyboard.is_pressed('esc'):
        break
    if keyboard.is_pressed('f8'):
        snap(f"tpl_{int(time.time())}", (120, 40))
        time.sleep(0.5)
    if keyboard.is_pressed('f9'):
        snap(f"tpl_{int(time.time())}", (180, 60))
        time.sleep(0.5)
    time.sleep(0.05)
