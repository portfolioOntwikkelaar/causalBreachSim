from dataclasses import dataclass
from typing import List

@dataclass
class Action:
    type: str           # "add" | "remove"
    id: str
    year: int | None = None
    requires: List[str] | None = None