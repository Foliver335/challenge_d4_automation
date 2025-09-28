import logging
import time

from bot_diablo.dto.settings import (
    BotSettings, ImagePaths
)
from bot_diablo.repository.image_repository import ImageRepository
from bot_diablo.repository.pyautogui_adapter import PyAutoGuiAdapter
from bot_diablo.service.combat_service import CombatService
from bot_diablo.service.health_service import HealthService
from bot_diablo.service.exploration_service import ExplorationService
from bot_diablo.service.detection_service import DetectionService
from bot_diablo.service.bot_service import BotService
from bot_diablo.service.pickit_service import PickitService
from bot_diablo.entity.state import CooldownsState, ExplorationState

log = logging.getLogger("auto-bot")

class BotController:
    """Orchestra wiring/DI and start of the bot (Application Layer).."""
    def __init__(self, settings: BotSettings) -> None:
        self.settings = settings
    def run(self) -> None:
        ImageRepository.assert_exists([
            self.settings.images.img_life,
            self.settings.images.img_arrow,
            self.settings.images.img_revive,
        ])
        log.info("Images OK in: %s", self.settings.images.base_dir)

        screen = PyAutoGuiAdapter()

        has_cv2 = PyAutoGuiAdapter.has_cv2()
        try:
            object.__setattr__(self.settings.vision, "has_cv2", has_cv2)
        except Exception:
            pass

        cooldowns = CooldownsState()
        exp_state = ExplorationState()

        combat = CombatService(screen, self.settings)
        health = HealthService(screen, self.settings, cooldowns)
        exploration = ExplorationService(screen, self.settings, cooldowns, exp_state)
        detection = DetectionService(screen, self.settings, cooldowns)
        pickit = PickitService(screen, self.settings) 

        bot = BotService(screen, self.settings, combat, health, exploration, detection, pickit)

        time.sleep(self.settings.timings.start_delay_seconds)
        bot.run()