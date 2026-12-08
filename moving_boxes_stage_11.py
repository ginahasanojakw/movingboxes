# === Stage 11: Смена статуса ===
# Project: MovingBoxes
from typing import List, Optional, Dict


STATUS_OK = "ok"
STATUS_REJECTED = "rejected"

ALLOWED_TRANSITIONS = {
    "pending": [STATUS_OK, STATUS_REJECTED],
    "packed": ["pending", STATUS_OK, STATUS_REJECTED],
    "loaded": ["pending", STATUS_OK, STATUS_REJECTED],
    "in_transit": [STATUS_OK, STATUS_REJECTED],
    "delivered": [STATUS_OK, STATUS_REJECTED],
}


class BoxStatusError(Exception):
    def __init__(self, message: str, box_number: str,
                 from_status: str, to_status: str):
        super().__init__(message)
        self.box_number = box_number
        self.from_status = from_status
        self.to_status = to_status


def is_status_allowed(current_status: str, new_status: str) -> bool:
    return current_status in ALLOWED_TRANSITIONS and new_status in \
        ALLOWED_TRANSITIONS[current_status]


def change_box_status(box_number: str, new_status: str,
                      reason: str = "") -> Dict:
    box = _find_box(box_number)
    if box is None:
        raise BoxStatusError(
            f"Коробка {box_number} не найдена",
            box_number, box.get("status", ""), new_status)

    from_status = box["status"]
    if not is_status_allowed(from_status, new_status):
        raise BoxStatusError(
            f"Переход из статуса {from_status} в {new_status} "
            f"для коробки {box_number} запрещён",
            box_number, from_status, new_status)

    if reason.strip() == "":
        raise BoxStatusError(
            f"Причина смены статуса обязательна для коробки {box_number}",
            box_number, from_status, new_status)

    box["status"] = new_status
    box["reason"] = reason
    return box


def _find_box(box_number: str) -> Optional[Dict]:
    for box in _get_boxes():
        if box["number"] == box_number:
            return box
    return None


def _get_boxes() -> List[Dict]:
    return _BOXES


_BOXES: Dict[str, Dict] = {}


def register_box(box: Dict) -> None:
    _BOXES[box["number"]] = box


if __name__ == "__main__":
    register_box({"number": "B1", "room": "living", "weight": 3.5,
                  "fragile": True, "status": "packed"})

    try:
        change_box_status("B1", "in_transit", "Перевезли в машину")
        print("Статус B1:", _BOXES["B1"]["status"])
        print("Причина B1:", _BOXES["B1"]["reason"])
    except BoxStatusError as exc:
        print("Ошибка:", exc)
