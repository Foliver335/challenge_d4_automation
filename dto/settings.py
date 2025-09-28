from dataclasses import dataclass, field
from pathlib import Path
from typing import Optional, Tuple, List, Sequence 

@dataclass(frozen=True)
class ImagePaths:
    base_dir: Path
    img_life: Path
    img_arrow: Path
    img_revive: Path

@dataclass(frozen=True)
class ConfidenceCfg:
    life: float = 0.85
    arrow: float = 0.85
    revive: float = 0.85

@dataclass(frozen=True)
class RegionsCfg:
    # (x, y, w, h)
    life: Optional[Tuple[int, int, int, int]] = (139, 913, 600, 120)
    arrow: Optional[Tuple[int, int, int, int]] = (797, 417, 600, 120)
    revive: Optional[Tuple[int, int, int, int]] = (974, 974, 600, 120)

@dataclass(frozen=True)
class PositionsCfg:
    revival_button: Tuple[int, int] = (974, 959)
    up: Tuple[int, int] = (911, 13)
    left_up: Tuple[int, int] = (123, 94)
    left: Tuple[int, int] = (0, 456)
    down_left: Tuple[int, int] = (35, 985)
    down: Tuple[int, int] = (966, 1037)
    down_right: Tuple[int, int] = (1864, 1046)
    right: Tuple[int, int] = (1912, 513)
    up_right: Tuple[int, int] = (1612, 23)
    char_mid_screen: Tuple[int, int] = (955, 450)

    def scan_order(self) -> List[Tuple[int, int]]:
        return [
            self.up, self.char_mid_screen,
            self.left_up, self.char_mid_screen,
            self.left, self.char_mid_screen,
            self.down_left, self.char_mid_screen,
            self.down, self.char_mid_screen,
            self.down_right, self.char_mid_screen,
            self.right, self.char_mid_screen,
            self.up_right
        ]

@dataclass(frozen=True)
class TimingsCfg:
    combat_interval_seconds: float = 3.0
    heal_cooldown_seconds: float = 2.0
    arrow_click_cooldown_seconds: float = 0.20
    revive_click_cooldown_seconds: float = 1.5
    main_loop_sleep_seconds: float = 0.05
    start_delay_seconds: float = 3.0
    key_press_interval: float = 0.9
    hold_ability_seconds: float = 3.0

@dataclass(frozen=True)
class KeysCfg:
    heal: str = "q"
    combat_1: str = "1"
    combat_2: str = "2"
    combat_3: str = "3"
    combat_4: str = "4"

@dataclass(frozen=True)
class ExplorationCfg:
    enabled: bool = True
    click_interval: float = 3.0
    base_radius: int = 150
    radius_jitter: int = 80
    angle_step_deg: float = 55.0
    burst_min: int = 3
    burst_max: int = 10
    extra_random: bool = True
    avoid_rects: List[Tuple[int, int, int, int]] = field(default_factory=list)

@dataclass(frozen=True)
class VisionCfg:
    grayscale_search: bool = False
    has_cv2: bool = True  

class PickitCfg:
    enabled: bool = True
    mode: str = "color"
    search_region = (700, 250, 520, 520)
    scan_step = 10   
    images_dir: Path = Path(__file__).resolve().parents[2] / "static" / "src" / "images" / "pickit"
    item_images: Sequence[str] = ("a.png", "e.png", "i.png", "o.png", "u.png", "ancestral.png", "cinder.png")
    label_colors: Sequence[Tuple[int, int, int, int]] = (
        (248, 128, 5, 55), # orange (legendary)
        (234, 236, 10, 55), # yellow (rare)
        (215, 164, 198, 55), # purple (e.g., consumables/unique in some UIs)
        (216, 166, 120, 55), # alternative gold/ochre
)
    click_offset_xy: Tuple[int, int] = (12, 3)
    jitter_x: Tuple[int, int] = (-2, 18) 
    jitter_y: Tuple[int, int] = (-2, 2)  
    pick_delay_range_s: Tuple[float, float] = (1.5, 2.5)

    images_dir: Path = Path(__file__).resolve().parents[2] / "static" / "src" / "images" / "pickit"
    item_images: Sequence[str] = ("a.png", "e.png", "i.png", "o.png", "u.png", "ancestral.png", "cinder.png")


@dataclass(frozen=True)
class BotSettings:
    images: ImagePaths
    confidence: ConfidenceCfg = ConfidenceCfg()
    regions: RegionsCfg = RegionsCfg()
    positions: PositionsCfg = PositionsCfg()
    timings: TimingsCfg = TimingsCfg()
    keys: KeysCfg = KeysCfg()
    exploration: ExplorationCfg = ExplorationCfg()
    vision: VisionCfg = VisionCfg()
    pickit: PickitCfg = PickitCfg()