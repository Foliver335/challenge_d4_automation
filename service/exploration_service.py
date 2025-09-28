import math
import random
import time
from dataclasses import dataclass
from datetime import datetime, timedelta
from typing import Tuple

from bot_diablo.dto.settings import BotSettings
from bot_diablo.repository.pyautogui_adapter import PyAutoGuiAdapter
from bot_diablo.entity.state import CooldownsState, ExplorationState

@dataclass
class ExplorationService:
    screen: PyAutoGuiAdapter
    cfg: BotSettings
    cooldowns: CooldownsState
    exp_state: ExplorationState

    def _point_in_avoid_rects(self, x: int, y: int) -> bool:
        for ax, ay, aw, ah in self.cfg.exploration.avoid_rects:
            if ax <= x <= ax + aw and ay <= y <= ay + ah:
                return True
        return False

    def _next_exploration_point(self, cx: int, cy: int) -> Tuple[int, int]:
        ex = self.cfg.exploration
        self.exp_state.angle_deg = (self.exp_state.angle_deg + ex.angle_step_deg) % 360.0
        angle = self.exp_state.angle_deg + (random.uniform(-8, 8) if ex.extra_random else 0.0)
        angle_rad = math.radians(angle)
        radius = ex.base_radius + (random.randint(-ex.radius_jitter, ex.radius_jitter) if ex.extra_random else 0)
        x = int(cx + radius * math.cos(angle_rad))
        y = int(cy + radius * math.sin(angle_rad))
        return x, y

    def explore(self) -> None:
        if not self.cfg.exploration.enabled:
            return

        w, h = self.screen.size()
        cx, cy = w // 2, h // 2
        ex = self.cfg.exploration

        n_clicks = random.randint(ex.burst_min, ex.burst_max)
        for _ in range(n_clicks):
            if datetime.now() - self.cooldowns.last_explore_click < timedelta(seconds=ex.click_interval):
                time.sleep(ex.click_interval)

            px, py = self._next_exploration_point(cx, cy)
            px = max(5, min(w - 3, px))
            py = max(5, min(h - 3, py))

            if self._point_in_avoid_rects(px, py):
                px += random.randint(-60, 60)
                py += random.randint(-60, 60)

            self.screen.click(px, py)
            self.cooldowns.last_explore_click = datetime.now()
            time.sleep(ex.click_interval * 3.0)