import time
from pathlib import Path
from typing import Optional, Any, Tuple

import pyautogui

try:
    import cv2 
    _has_cv2 = True
except Exception:
    _has_cv2 = False

from bot_diablo.repository.screen_repository import ScreenRepository

class PyAutoGuiAdapter(ScreenRepository):
    """Adapter (Adapter): implementação do Port usando pyautogui (e opcionalmente OpenCV)."""

    def __init__(self) -> None:
        pyautogui.FAILSAFE = True
        pyautogui.PAUSE = 0.01

    def set_failsafe(self, enabled: bool) -> None:
        pyautogui.FAILSAFE = enabled

    def set_pause(self, seconds: float) -> None:
        pyautogui.PAUSE = seconds

    def size(self) -> Tuple[int, int]:
        return pyautogui.size()

    def click(self, x: int, y: int) -> None:
        pyautogui.click(x, y)

    def press_key(self, key: str) -> None:
        pyautogui.press(key)

    def key_down(self, key: str) -> None:
        pyautogui.keyDown(key)

    def key_up(self, key: str) -> None:
        pyautogui.keyUp(key)

    def locate_on_screen(self, image_path: Path, confidence: Optional[float], region=None, grayscale: bool=False) -> Optional[Any]:
        kwargs = dict(region=region, grayscale=grayscale)
        if _has_cv2 and confidence is not None:
            kwargs["confidence"] = confidence
        try:
            return pyautogui.locateOnScreen(str(image_path), **kwargs)
        except Exception:
            return None

    def center_of_box(self, box: Any) -> Tuple[int, int]:
        c = pyautogui.center(box)
        return (c.x, c.y)

    @staticmethod
    def has_cv2() -> bool:
        return _has_cv2

    @staticmethod
    def hold_key(key: str, duration_seconds: float) -> None:
        pyautogui.keyDown(key)
        time.sleep(duration_seconds)
        pyautogui.keyUp(key)
    
    def get_pixel(self, x: int, y: int) -> Tuple[int, int, int]:
        r, g, b = pyautogui.pixel(x, y)
        return (r, g, b)