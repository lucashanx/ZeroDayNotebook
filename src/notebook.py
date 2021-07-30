import json

from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Union


@dataclass
class Note:
    title: str
    body: str
    tags: List[str]
    stack: str
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())

    def as_dict(self) -> Dict[str, Any]:
        return {
            "title": self.title,
            "body": self.body,
            "tags": self.tags,
            "stack": self.stack,
            "created_at": self.created_at,
        }


class Notebook:
    def __init__(
        self,
        entries: Optional[List[Dict[str, Any]]] = None,
        storage_path: Optional[Union[str, Path]] = None,
    ) -> None:
        self.entries: List[Dict[str, Any]] = entries or []
        self.storage_path = Path(storage_path) if storage_path else None

    @classmethod
    def load(cls, path: Union[str, Path]) -> "Notebook":
        path_obj = Path(path)
        if not path_obj.exists():
            return cls(storage_path=path_obj)
        with path_obj.open() as handle:
            entries = json.load(handle)
        return cls(entries=entries, storage_path=path_obj)

    def save(self) -> None:
        if not self.storage_path:
            return
        if not self.storage_path.parent.exists():
            self.storage_path.parent.mkdir(parents=True)
        with self.storage_path.open(\"w\") as handle:
            json.dump(self.entries, handle, indent=2)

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
