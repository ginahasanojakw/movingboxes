# === Stage 13: Общая сводка ===
# Project: MovingBoxes
def summarize_boxes(boxes):
    """Сводка по всем коробкам: общее количество, распределение по комнатам и самые свежие записи.

    Возвращает словарь со структурой:
        {
            "total": int,
            "by_room": {room_name: count, ...},
            "latest": [ ... до 5 самых свежих по номеру ... ],
        }

    Функция не изменяет входной список и устойчива к пустому входу.
    """
    by_room = {}
    for box in boxes:
        room = box.get("room", "unknown")
        by_room[room] = by_room.get(room, 0) + 1

    latest = sorted(
        sorted(boxes, key=lambda b: b.get("number", 0)),
        key=lambda b: b.get("number", 0),
        reverse=True,
    )[:5]

    return {
        "total": len(boxes),
        "by_room": by_room,
        "latest": latest,
    }


if __name__ == "__main__":
    demo = [
        {"number": 101, "room": "кухня", "weight": 5.2, "fragile": True},
        {"number": 102, "room": "гостиная", "weight": 3.0, "fragile": False},
        {"number": 103, "room": "кухня", "weight": 8.7, "fragile": False},
        {"number": 104, "room": "спальня", "weight": 4.1, "fragile": True},
        {"number": 105, "room": "гостиная", "weight": 2.5, "fragile": True},
    ]
    print(summarize_boxes(demo))
