# === Stage 7: Теги ===
# Project: MovingBoxes
from typing import Dict, List, Optional


class Tag:
    def __init__(self, name: str, value: str):
        self.name = name
        self.value = value

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Tag):
            return NotImplemented
        return self.name == other.name and self.value == other.value

    def __hash__(self) -> int:
        return hash((self.name, self.value))

    def __repr__(self) -> str:
        return f"Tag(name={self.name!r}, value={self.value!r})"


class TagManager:
    def __init__(self):
        self._tags: List[Tag] = []
        self._index: Dict[str, Dict[str, Tag]] = {}

    def add(self, box_name: str, name: str, value: str) -> Tag:
        tag = Tag(name, value)
        self._tags.append(tag)
        self._index.setdefault(name, {})[value] = tag
        return tag

    def remove(self, tag: Tag) -> bool:
        if not any(t == tag for t in self._tags):
            return False
        self._tags = [t for t in self._tags if t != tag]
        if tag.name in self._index:
            self._index[tag.name].pop(tag.value, None)
            if not self._index[tag.name]:
                del self._index[tag.name]
        return True

    def remove_by_name_and_value(self, name: str, value: str) -> bool:
        tag = self.search(name, value)
        return self.remove(tag) if tag else False

    def search(self, name: str, value: str) -> Optional[Tag]:
        return self._index.get(name, {}).get(value)

    def search_by_name(self, name: str) -> List[Tag]:
        return list(self._index.get(name, {}).values())

    def all(self) -> List[Tag]:
        return list(self._tags)
