import time
from dataclasses import dataclass
from typing import List, Tuple

from bot_diablo.dto.settings import BotSettings
from bot_diablo.repository.pyautogui_adapter import PyAutoGuiAdapter

@dataclass
class CombatService:
    screen: PyAutoGuiAdapter
    cfg: BotSettings

    def press_key_times(self, key: str, times: int, interval: float) -> None:
        t = int(times)
        if t < 1:
            return
        for _ in range(t):
            self.screen.press_key(key)
            time.sleep(interval)

    def hold_key(self, key: str, duration: float) -> None:
        self.screen.hold_key(key, duration)

    def do_combat_combo(self) -> None:
        k = self.cfg.keys
        t = self.cfg.timings
        self.press_key_times(k.combat_3, 1, t.key_press_interval)
        self.press_key_times(k.combat_4, 1, t.key_press_interval)
        self.hold_key(k.combat_1, t.hold_ability_seconds)
        self.press_key_times(k.combat_2, 2, t.key_press_interval)

    def scan_positions_and_attack(self, positions: List[Tuple[int, int]]) -> None:
        for pos in positions:
            self.screen.click(*pos)
            time.sleep(0.5)
            self.do_combat_combo()
            self.do_combat_combo()
            self.do_combat_combo()
            self.press_key_times(self.cfg.keys.heal, 2, self.cfg.timings.key_press_interval)