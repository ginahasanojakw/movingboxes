# === Stage 15: Месячный отчёт ===
# Project: MovingBoxes
from datetime import datetime

MonthReport = dict()


def _safe_value(item, field, default=0):
    if item is None:
        return default
    value = getattr(item, field, default)
    try:
        return int(value)
    except (TypeError, ValueError):
        return default


def total_boxes(items):
    return sum(1 for item in items if item is not None)


def total_weight(items):
    return sum(_safe_value(item, "weight") for item in items)


def total_fragile(items):
    return sum(1 for item in items if getattr(item, "fragile", False))


def build_month_report(items, month):
    report = MonthReport.get(month)
    if report is None:
        report = {
            "month": month,
            "total_boxes": 0,
            "total_weight": 0,
            "total_fragile": 0,
            "weight_per_box": 0.0,
            "fragile_share": 0.0,
        }
    report["total_boxes"] = total_boxes(items)
    report["total_weight"] = total_weight(items)
    report["total_fragile"] = total_fragile(items)
    boxes = report["total_boxes"]
    report["weight_per_box"] = round(
        report["total_weight"] / boxes, 2) if boxes else 0.0
    report["fragile_share"] = round(
        report["total_fragile"] / boxes * 100, 2) if boxes else 0.0
    MonthReport[month] = report
    return report


def compare_with_previous(items, month):
    current = build_month_report(items, month)
    previous_month = month - datetime.timedelta(days=30)
    previous = MonthReport.get(previous_month)
    if previous is None:
        return current, None
    delta_boxes = current["total_boxes"] - previous["total_boxes"]
    delta_weight = current["total_weight"] - previous["total_weight"]
    delta_fragile = current["total_fragile"] - previous["total_fragile"]
    return current, {
        "delta_boxes": delta_boxes,
        "delta_weight": delta_weight,
        "delta_fragile": delta_fragile,
    }
