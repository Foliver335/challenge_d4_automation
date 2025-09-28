from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class CooldownsState:
    last_heal: datetime = field(default_factory=lambda: datetime.min)
    last_arrow_click: datetime = field(default_factory=lambda: datetime.min)
    last_revive_click: datetime = field(default_factory=lambda: datetime.min)
    last_explore_click: datetime = field(default_factory=lambda: datetime.min)

@dataclass
class ExplorationState:
    angle_deg: float = 0.0