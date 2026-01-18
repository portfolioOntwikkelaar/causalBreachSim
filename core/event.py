from dataclasses import dataclass, field
from typing import List

@dataclass
class Event:
    id: str
    year: int
    requires: List[str] = field(default_factory=list)
    exists: bool = True
    paradox: str | None = None

    def __repr__(self):
        status = "✓" if self.exists else "✖"
        if self.paradox:
            return f"{status} {self.id} ({self.year}) PARADOX: {self.paradox}"
        return f"{status} {self.id} ({self.year}) requires={self.requires}"
