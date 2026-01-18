from core.timeline import Timeline
from core.branch import Branch
from core.action import Action
from core.event import Event
import json

class CausalSimulator:
    def __init__(self):
        self.timeline = Timeline()
        self.branches = {}
        self.current_branch = "main"
        self.branches["main"] = Branch("main", [])

    def branch(self, name: str):
        if name in self.branches:
            print("Branch already exists")
            return
        current = self.branches[self.current_branch]
        self.branches[name] = Branch(name, current.actions)

    def switch(self, name: str):
        if name not in self.branches:
            print("Unknown branch")
            return
        self.current_branch = name

    def add(self, id: str, year: int, requires=None):
        if requires is None:
            requires = []
        action = Action("add", id, year, requires)
        self.branches[self.current_branch].add_action(action)

    def remove(self, id: str):
        action = Action("remove", id)
        self.branches[self.current_branch].add_action(action)

    def show(self):
        branch = self.branches[self.current_branch]
        timeline = branch.build_timeline()
        print(f"--- Branch: {branch.name} ---")
        for event in timeline.snapshot():
            print(event)

    def export_json(self, path="timeline.json"):
        branch = self.branches[self.current_branch]
        timeline = branch.build_timeline()
        with open(path, "w", encoding="utf-8") as f:
            json.dump(timeline.to_dict(), f, indent=2)
