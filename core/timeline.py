from typing import Dict, List
from core.event import Event

class Timeline:
    def __init__(self):
        self.events: Dict[str, Event] = {}
        self.removed: set[str] = set()

    def add_event(self, event: Event):
        self.events[event.id] = event

    def remove_event(self, event_id: str):
        self.removed.add(event_id)
        if event_id in self.events:
            self.events[event_id].exists = False

    def replay(self):
        self.detect_time_paradoxes()
        self.detect_cycles()

        ordered = sorted(self.events.values(), key=lambda e: e.year)
        existing = set()

        for event in ordered:
            if event.id in self.removed:
                event.exists = False
                continue

            if event.paradox:
                event.exists = False
                continue
            if all(req in existing for req in event.requires):
                event.exists = True
                existing.add(event.id)
                
            else:
                event.exists = False

    def snapshot(self) -> List[Event]:
        return sorted(self.events.values(), key=lambda e: e.year)

    def to_dict(self):
        return [
            {
                "id": e.id,
                "year": e.year,
                "requires": e.requires,
                "exists": e.exists
            } for e in self.snapshot()
        ]

    def detect_time_paradoxes(self):
        for event in self.events.values():
            event.paradox = None
            for req_id in event.requires:
                req = self.events.get(req_id)
                if req and req.year > event.year:
                    event.paradox = f"requires future event '{req_id}'"
                    event.exists = False

    def detect_cycles(self):
        visited = set()
        stack = set()

        def visit(event_id):
            if event_id in stack:
                self.events[event_id].paradox = "causal loop detected"
                self.events[event_id].exists = False
                return True
            if event_id in visited:
                return False

            visited.add(event_id)
            stack.add(event_id)
            event = self.events.get(event_id)
            if event:
                for req in event.requires:
                    if visit(req):
                        event.paradox = "causal loop detected"
                        event.exists = False
                        return True
            stack.remove(event_id)
            return False

        for eid in self.events:
            visit(eid)