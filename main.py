import sys
from pathlib import Path
pkg_root = Path(__file__).resolve().parent.parent
if str(pkg_root) not in sys.path:
    sys.path.insert(0, str(pkg_root))
__package__ = "bot_diablo"

import logging

from bot_diablo.dto.settings import (
    BotSettings, ImagePaths, ConfidenceCfg, RegionsCfg, PositionsCfg,
    TimingsCfg, KeysCfg, ExplorationCfg, VisionCfg
)
from bot_diablo.controller.bot_controller import BotController
from bot_diablo.utils.images.constants import DEFAULT_BASE_DIR, IMG_LIFE, IMG_ARROW, IMG_REVIVE

def build_settings() -> BotSettings:
    base_dir = DEFAULT_BASE_DIR
    images = ImagePaths(
        base_dir=base_dir,
        img_life=base_dir / IMG_LIFE,
        img_arrow=base_dir / IMG_ARROW,
        img_revive=base_dir / IMG_REVIVE,
    )
    return BotSettings(
        images=images,
        confidence=ConfidenceCfg(),
        regions=RegionsCfg(),
        positions=PositionsCfg(),
        timings=TimingsCfg(),
        keys=KeysCfg(),
        exploration=ExplorationCfg(
            enabled=True,
            click_interval=3.0,
            base_radius=150,
            radius_jitter=80,
            angle_step_deg=55.0,
            burst_min=3,
            burst_max=10,
            extra_random=True,
            avoid_rects=[],
        ),
        vision=VisionCfg(grayscale_search=False, has_cv2=True),
    )

def setup_logging() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s.%(msecs)03d | %(levelname)s | %(message)s",
        datefmt="%H:%M:%S",
    )

if __name__ == "__main__":
    setup_logging()
    settings = build_settings()
    controller = BotController(settings)
    controller.run()
