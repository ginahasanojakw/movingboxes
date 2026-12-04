# === Stage 9: Слияние записей ===
# Project: MovingBoxes
def merge_boxes(box_a, box_b):
    """Объединяет две записи коробки, выбирая победителя для каждого поля.

    Правило выбора:
    - номер: берётся из box_a
    - комната: берётся из box_a
    - вес: берётся из box_a + box_b
    - хрупкость: берётся из box_a, если True, иначе из box_b
    """
    winner_number = box_a["номер"]
    winner_room = box_a["комната"]
    winner_weight = box_a["вес"] + box_b["вес"]
    winner_fragile = box_a["хрупкость"] or box_b["хрупкость"]
    return {
        "номер": winner_number,
        "комната": winner_room,
        "вес": winner_weight,
        "хрупкость": winner_fragile,
    }


if __name__ == "__main__":
    a = {"номер": 1, "комната": "кухня", "вес": 5, "хрупкость": False}
    b = {"номер": 2, "комната": "гостиная", "вес": 3, "хрупкость": True}
    print(merge_boxes(a, b))
