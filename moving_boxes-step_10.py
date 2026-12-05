# === Stage 10: Избранное ===
# Project: MovingBoxes
"""Модуль избранных коробок для MovingBoxes.

Содержит пометку избранного для сущности Box, снятие пометки и
функцию получения списка избранных коробок. Работает с любыми объектами,
имеющими атрибуты number, room, weight, fragile.
"""

from typing import Iterable, List, Set, TypeVar

T = TypeVar("T")


def is_favorite(box: T, favorites: Set[T]) -> bool:
    """Проверить, помечена ли коробка как избранная."""
    return box in favorites


def mark_favorite(box: T, favorites: Set[T]) -> None:
    """Пометить коробку как избранную."""
    favorites.add(box)


def unmark_favorite(box: T, favorites: Set[T]) -> None:
    """Снять пометку избранного с коробки."""
    favorites.discard(box)


def get_favorites(favorites: Iterable[T]) -> List[T]:
    """Вернуть список избранных коробок в порядке добавления."""
    return list(favorites)
