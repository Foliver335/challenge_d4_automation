from pathlib import Path
from typing import Iterable

class ImageRepository:
    """Validates and manages image assets."""
    @staticmethod
    def assert_exists(paths: Iterable[Path]) -> None:
        missing = [p for p in paths if not p.exists()]
        if missing:
            msg = "Imagens ausentes:\\n" + "\\n".join(f"- {p}" for p in missing)
            raise FileNotFoundError(msg)