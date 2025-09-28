import threading
import time
import logging

from dataclasses import dataclass
from bot_diablo.service.pickit_service import PickitService

from bot_diablo.dto.settings import BotSettings
from bot_diablo.repository.pyautogui_adapter import PyAutoGuiAdapter
from bot_diablo.service.combat_service import CombatService
from bot_diablo.service.health_service import HealthService
from bot_diablo.service.exploration_service import ExplorationService
from bot_diablo.service.detection_service import DetectionService

log = logging.getLogger("auto-bot")

@dataclass
class BotService:
    screen: PyAutoGuiAdapter
    cfg: BotSettings
    combat: CombatService
    health: HealthService
    explore: ExplorationService
    detect: DetectionService
    pickit: PickitService  

    def _combat_worker(self, stop_event: threading.Event) -> None:
        log.info("Combat thread started (tick=%.1fs).", self.cfg.timings.combat_interval_seconds)
        next_tick = time.perf_counter()
        positions = self.cfg.positions.scan_order()
        while not stop_event.is_set():
            now = time.perf_counter()
            if now >= next_tick:
                self.screen.click(*self.cfg.positions.revival_button)
                self.combat.scan_positions_and_attack(positions)
                next_tick += self.cfg.timings.combat_interval_seconds
            stop_event.wait(0.01)

    def run(self) -> None:
        w, h = self.screen.size()
        log.info("Detected resolution: %dx%d", w, h)
        if not self.cfg.exploration.avoid_rects:
            log.info("Tip: configure avoid_rects para evitar cliques em áreas de UI (rodapé/chat/etc.).")

        stop_event = threading.Event()
        t = threading.Thread(target=self._combat_worker, args=(stop_event,), daemon=True)
        t.start()

        try:
            log.info("Main loop started. FAILSAFE (mouse no canto sup-esq) ou Ctrl+C para encerrar.")
            while True:
                self.detect.click_revive_if_found()
                self.health.heal_if_needed()
                found = self.detect.click_arrow_if_found()
                got_item = self.pickit.try_pick_once()
                if got_item:
                    time.sleep(self.cfg.timings.main_loop_sleep_seconds)
                    continue
                if not found:
                    self.explore.explore()
                time.sleep(self.cfg.timings.main_loop_sleep_seconds)

        except KeyboardInterrupt:
            log.info("Interrupted by the user. Finishing...")
        finally:
            stop_event.set()
            t.join(timeout=1.0)
            log.info("Safely closed.")