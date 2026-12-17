# === Stage 14: Недельный отчёт ===
# Project: MovingBoxes
def report_row(header):
    return "  ".join(str(value).upper() for value in header)


def report_cell(value):
    return str(value).upper()


def format_report(box, item):
    lines = []
    lines.append(report_row([
        "НОМЕР КОРОБКИ",
        "КОМНАТА",
        "ВЕС",
        "ХРУПКОСТЬ",
        "СОДЕРЖИМОЕ",
        "ВЯЗКУЙ",
    ]))
    lines.append(report_row([
        report_cell(box.number),
        report_cell(box.room),
        report_cell(box.weight),
        report_cell(box.fragile),
        report_cell(item.content),
        report_cell(item.is_fragile),
    ]))
    return "\n".join(lines)


def generate_weekly_report(boxes, items):
    output = []
    output.append("=== НЕДЕЛЬНЫЙ ОТЧЁТ ===")
    output.append("")
    for index, box in enumerate(boxes):
        item = items[index]
        output.append(format_report(box, item))
        output.append("")
    return "\n".join(output)


def print_report(boxes, items):
    report = generate_weekly_report(boxes, items)
    print(report)
