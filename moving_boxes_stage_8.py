# === Stage 8: Быстрые фильтры ===
# Project: MovingBoxes
import datetime


def _parse_box(box):
    if not isinstance(box, dict):
        return None
    try:
        due = box["due"]
        weight = box["weight"]
        if not isinstance(due, datetime.datetime):
            return None
        if not isinstance(weight, (int, float)):
            return None
        return due, weight
    except (KeyError, TypeError):
        return None


def _days_until(due):
    delta = due - datetime.datetime.now()
    return delta.days


def _is_today(due):
    return _days_until(due) == 0


def _is_this_week(due):
    today = datetime.datetime.now()
    return (today - datetime.timedelta(days=7) <= due <= today)


def _is_overdue(due):
    return _days_until(due) > 0


def filter_boxes_today(boxes):
    return [box for box in boxes if _is_today(_parse_box(box)[0])]


def filter_boxes_this_week(boxes):
    return [box for box in boxes if _is_this_week(_parse_box(box)[0])]


def filter_boxes_overdue(boxes):
    return [box for box in boxes if _is_overdue(_parse_box(box)[0])]
