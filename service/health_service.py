import time
from dataclasses import dataclass
from datetime import datetime, timedelta

from bot_diablo.dto.settings import BotSettings
from bot_diablo.repository.pyautogui_adapter import PyAutoGuiAdapter
from bot_diablo.entity.state import CooldownsState

@dataclass
class HealthService:
    screen: PyAutoGuiAdapter
    cfg: BotSettings
    state: CooldownsState

    def life_differs_from_reference(self) -> bool:
        b = self.screen.locate_on_screen(
            self.cfg.images.img_life,
            confidence=self.cfg.confidence.life,
            region=self.cfg.regions.life,
            grayscale=self.cfg.vision.grayscale_search,
        )
        return b is None

    def heal_if_needed(self) -> None:
        now = datetime.now()
        if now - self.state.last_heal < timedelta(seconds=self.cfg.timings.heal_cooldown_seconds):
            return
        if self.life_differs_from_reference():
            self.screen.press_key(self.cfg.keys.heal)
            self.state.last_heal = now
            time.sleep(0.2)