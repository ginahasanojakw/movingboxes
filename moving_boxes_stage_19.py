# === Stage 19: Активность по дням недели ===
# Project: MovingBoxes
from collections import defaultdict


def build_activity_map(boxes):
    """Собрать карту активности по дням недели из списка коробок.

    Каждая коробка привязана к комнате и имеет номер. Предположим, что
    активность в комнате на день недели задаётся парой (комната, день),
    где день — строка из набора 'Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'.

    Возвращает словарь вида {день: {комната: [нумеры коробок]}},
    сгруппированный по дням в порядке недели.
    """
    days = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
    raw = defaultdict(lambda: defaultdict(list))
    for box in boxes:
        room = getattr(box, 'room', None)
        day = getattr(box, 'activity_day', None)
        if room is not None and day is not None:
            raw[day][room].append(getattr(box, 'number', '?'))
    return {day: dict(raw[day]) for day in days if day in raw}


def format_activity_map(activity_map):
    """Сформировать текстовое представление карты активности.

    Возвращает строку, где каждый день выровнен по ширине, а под ним
    перечислены комнаты с коробками, отсортированные по номеру.
    """
    lines = []
    for day, rooms in activity_map.items():
        lines.append(f'{day}:')
        if not rooms:
            lines.append('  (нет активности)')
            continue
        for room in sorted(rooms):
            boxes = sorted(rooms[room])
            box_str = ', '.join(str(b) for b in boxes)
            lines.append(f'  {room}: {box_str}')
    return '\n'.join(lines)


def print_activity_map(boxes):
    """Вывести карту активности по дням недели в консоль."""
    activity_map = build_activity_map(boxes)
    print(format_activity_map(activity_map))
