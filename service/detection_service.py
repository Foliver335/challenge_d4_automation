import time
from dataclasses import dataclass
from datetime import datetime, timedelta

from bot_diablo.dto.settings import BotSettings
from bot_diablo.repository.pyautogui_adapter import PyAutoGuiAdapter
from bot_diablo.entity.state import CooldownsState

@dataclass
class DetectionService:
    screen: PyAutoGuiAdapter
    cfg: BotSettings
    state: CooldownsState

    def click_revive_if_found(self) -> bool:
        now = datetime.now()
        if now - self.state.last_revive_click < timedelta(seconds=self.cfg.timings.revive_click_cooldown_seconds):
            return False

        box = self.screen.locate_on_screen(
            self.cfg.images.img_revive,
            confidence=self.cfg.confidence.revive,
            region=self.cfg.regions.revive,
            grayscale=self.cfg.vision.grayscale_search,
        )
        if box:
            cx, cy = self.screen.center_of_box(box)
            self.screen.click(cx, cy)
            self.state.last_revive_click = now
            time.sleep(0.3)
            return True
        return False

    def click_arrow_if_found(self) -> bool:
        now = datetime.now()
        if now - self.state.last_arrow_click < timedelta(seconds=self.cfg.timings.arrow_click_cooldown_seconds):
            return False

        box = self.screen.locate_on_screen(
            self.cfg.images.img_arrow,
            confidence=self.cfg.confidence.arrow,
            region=self.cfg.regions.arrow,
            grayscale=self.cfg.vision.grayscale_search,
        )
        if box:
            cx, cy = self.screen.center_of_box(box)
            self.screen.click(cx, cy)
            self.state.last_arrow_click = now
            return True
        return False