# === Stage 12: История изменений ===
# Project: MovingBoxes
box_history = []


def record_box_change(box_number, change_description, timestamp=None):
    if timestamp is None:
        timestamp = datetime.datetime.now().isoformat()
    box_history.append({
        "box_number": box_number,
        "change": change_description,
        "timestamp": timestamp,
    })


def get_box_history(box_number):
    return [entry for entry in box_history if entry["box_number"] == box_number]


def clear_box_history():
    box_history.clear()


record_box_change(1, "Создана коробка")
record_box_change(1, "Перемещена в комнату кухня")
record_box_change(1, "Отмечена как хрупкая")
record_box_change(2, "Создана коробка")
record_box_change(2, "Перемещена в комнату спальня")

print("История изменений коробки 1:")
for entry in get_box_history(1):
    print(" -", entry["change"], "(", entry["timestamp"], ")")

print()
print("История изменений коробки 2:")
for entry in get_box_history(2):
    print(" -", entry["change"], "(", entry["timestamp"], ")")

print()
print("Полная история изменений:")
for entry in box_history:
    print(entry)
