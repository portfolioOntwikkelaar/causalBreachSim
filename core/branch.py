from core.timeline import Timeline
from core.event import Event
from core.action import Action

class Branch:
    def __init__(self, name: str, base_actions: list):
        self.name = name
        self.actions = list(base_actions)

    def add_action(self, action: Action):
        self.actions.append(action)

    def build_timeline(self) -> Timeline:
        timeline = Timeline()
        for action in self.actions:
            if action.type == "add":
                timeline.add_event(Event(
                    id=action.id,
                    year=action.year,
                    requires=action.requires or []
                ))
            elif action.type == "remove":
                timeline.remove_event(action.id)
        timeline.replay()
        return timeline