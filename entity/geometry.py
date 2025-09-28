from dataclasses import dataclass

@dataclass(frozen=True)
class Point:
    x: int
    y: int

@dataclass(frozen=True)
class Box:
    left: int
    top: int
    width: int
    height: int

    def center(self) -> Point:
        return Point(self.left + self.width // 2, self.top + self.height // 2)