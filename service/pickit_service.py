# bot_diablo/service/pickit_service.py
import time
import random
from dataclasses import dataclass
from typing import Optional

from bot_diablo.dto.settings import BotSettings
from bot_diablo.repository.screen_repository import ScreenRepository

@dataclass
class PickitService:
    screen: ScreenRepository
    cfg: BotSettings

    # ---------- helpers ----------
    def _pixel_match(self, x: int, y: int, r: int, g: int, b: int, tol: int) -> bool:
        pr, pg, pb = self.screen.get_pixel(x, y)
        return (abs(pr - r) <= tol and abs(pg - g) <= tol and abs(pb - b) <= tol)

    def _random_click(self, base_x: int, base_y: int) -> None:
        offx, offy = self.cfg.pickit.click_offset_xy
        jx_min, jx_max = self.cfg.pickit.jitter_x
        jy_min, jy_max = self.cfg.pickit.jitter_y
        x = base_x + offx + random.randint(jx_min, jx_max)
        y = base_y + offy + random.randint(jy_min, jy_max)
        self.screen.click(x, y)

    # ---------- strategy by COLOR (no images) ----------
    def try_pick_by_color(self) -> bool:
        if not getattr(self.cfg.pickit, "enabled", True):
            return False
        region = getattr(self.cfg.pickit, "search_region", None)
        if not region:
            return False

        # validates and “clamps” region within screen
        sw, sh = self.screen.size()
        rx, ry, rw, rh = region
        if rw <= 0 or rh <= 0:
            return False
        rx = max(0, min(rx, sw - 1))
        ry = max(0, min(ry, sh - 1))
        rw = max(0, min(rw, sw - rx))
        rh = max(0, min(rh, sh - ry))
        if rw <= 0 or rh <= 0:
            return False

        step = max(2, int(getattr(self.cfg.pickit, "scan_step", 6)))
        palette = getattr(self.cfg.pickit, "label_colors", ())
        if not palette:
            return False

        # pixel budget per call (do not lock the loop)
        budget = 2000
        checked = 0

        y = ry
        while y < ry + rh:
            x = rx
            while x < rx + rw:
                for (r, g, b, tol) in palette:
                    if self._pixel_match(x, y, r, g, b, tol):
                        self._random_click(x, y)
                        lo, hi = self.cfg.pickit.pick_delay_range_s
                        time.sleep(random.uniform(lo, hi))
                        return True
                checked += 1
                if checked >= budget:
                    return False 
                x += step
            y += step

        return False

    # ---------- TEMPLATE strategy (stub; use if you have images) ----------
    def try_pick_by_template(self) -> bool:
        return False
    def try_pick_once(self) -> bool:
        mode = getattr(self.cfg.pickit, "mode", "color")
        if mode == "template":
            return self.try_pick_by_template()
        return self.try_pick_by_color()
