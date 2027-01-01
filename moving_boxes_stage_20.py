# === Stage 20: Что требует внимания ===
# Project: MovingBoxes
def summarize_attention(items, boxes):
    """Сводка: что требует внимания — просроченные, застрявшие и неполные записи.

    items — список «вещи» со свойствами:
        name, moved (bool), moved_at (str или None), fragile (bool)
    boxes — список «коробка» со свойствами:
        number, room, weight, fragile, moved (bool)

    Возвращает словареобразную структуру со сводкой.
    """
    attention = {
        'overdue': [],
        'stuck': [],
        'incomplete': [],
        'fragile': [],
    }

    for item in items:
        if item.get('moved_at') is None and item.get('moved'):
            attention['overdue'].append(item.get('name'))
        if not item.get('moved'):
            attention['stuck'].append(item.get('name'))
        if not item.get('name') or not item.get('moved_at'):
            attention['incomplete'].append(item.get('name'))
        if item.get('fragile'):
            attention['fragile'].append(item.get('name'))

    for box in boxes:
        if box.get('moved') is None:
            attention['stuck'].append('box-' + str(box.get('number')))
        if box.get('weight') is None:
            attention['incomplete'].append('box-' + str(box.get('number')))
        if box.get('fragile'):
            attention['fragile'].append('box-' + str(box.get('number')))

    return attention


def format_attention(attention):
    """Форматирует сводку для чтения."""
    lines = []
    for section, entries in attention.items():
        if entries:
            lines.append(section + ':')
            for entry in entries:
                lines.append('  - ' + entry)
    return '\n'.join(lines) if lines else 'Всё в порядке.'
