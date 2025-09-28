from dataclasses import dataclass
from pathlib import Path

@dataclass(frozen=True)
class ImageAsset:
    path: Path