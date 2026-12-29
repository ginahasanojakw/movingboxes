# === Stage 18: Ключевые метрики ===
# Project: MovingBoxes
from typing import Dict, List, Tuple


class Metrics:
    """Расчёт ключевых метрик проекта MovingBoxes."""

    def __init__(self, boxes: List[dict], rooms: List[dict]):
        self.boxes = boxes
        self.rooms = rooms

    def total_boxes(self) -> int:
        return len(self.boxes)

    def total_weight(self) -> float:
        return sum(box.get("weight", 0.0) for box in self.boxes)

    def fragile_count(self) -> int:
        return sum(1 for box in self.boxes if box.get("fragile", False))

    def room_distribution(self) -> Dict[str, int]:
        return {room: sum(1 for box in self.boxes if box.get("room") == room)
                for room in self.rooms}

    def average_weight(self) -> float:
        count = self.total_boxes()
        return self.total_weight() / count if count else 0.0


def print_metrics(metrics: Metrics) -> None:
    """Вывод ключевых метрик проекта в аккуратном виде."""
    print("=" * 40)
    print("ОБЗОР ПРОЕКТА: ПЕРЕЕЗД")
    print("=" * 40)
    print(f"Всего коробок:          {metrics.total_boxes()}")
    print(f"Общий вес (кг):         {metrics.total_weight():.1f}")
    print(f"Средний вес коробки:    {metrics.average_weight():.1f} кг")
    print(f"Хрупких коробок:        {metrics.fragile_count()}")
    print("-" * 40)
    print("Распределение по комнатам:")
    for room in metrics.rooms:
        count = metrics.room_distribution().get(room, 0)
        print(f"  {room:<12}: {count} коробок")
    print("=" * 40)
