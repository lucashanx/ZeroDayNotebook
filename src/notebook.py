from dataclasses import dataclass, field
from datetime import datetime
from typing import Dict, List, Optional


@dataclass
class Note:
    title: str
    body: str
    tags: List[str]
    stack: str
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    def as_dict(self) -> Dict[str, str]:
        return {
            "title": self.title,
            "body": self.body,
            "tags": ",".join(self.tags),
            "stack": self.stack,
            "created_at": self.created_at,
        }


class Notebook:
    def __init__(self, entries: Optional[List[Dict]] = None) -> None:
        self.entries: List[Dict] = entries or []

    def add(self, note: Note) -> None:
        self.entries.append(note.as_dict())

    def summary(self) -> Dict[str, int]:
        stacks = {}
        for entry in self.entries:
            stacks.setdefault(entry["stack"], 0)
            stacks[entry["stack"]] += 1
        return stacks

    def export(self) -> List[Dict]:
        return [entry.copy() for entry in self.entries]
