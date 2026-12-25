# === Stage 16: Серии по дням ===
# Project: MovingBoxes
from collections import Counter


def find_runs(records, min_length=1):
    """Нашли серии подряд идущих дней с действиями над коробкой.

    records - последовательность записей, у каждой из которых есть поле
    'day'. Возвращает список кортежей вида (start_day, end_day, count),
    где серии длиной меньше min_length отбрасываются.
    """
    days = [record['day'] for record in records if record.get('day') is not None]
    days.sort()

    runs = []
    current_start = days[0]
    current_end = days[0]
    current_count = 1

    for day in days[1:]:
        if day == current_end + 1:
            current_end = day
            current_count += 1
        else:
            if current_end - current_start + 1 >= min_length:
                runs.append((current_start, current_end, current_count))
            current_start = day
            current_end = day
            current_count = 1

    if current_end - current_start + 1 >= min_length:
        runs.append((current_start, current_end, current_count))

    return runs


def summarize_days(records):
    """Сводка по дням: сколько действий в каждый день и их серийность.

    records - последовательность записей с полем 'day'. Возвращает
    словарь, где ключ - день, а значение - кортеж (count, is_part_of_run).
    """
    days = sorted({record['day'] for record in records if record.get('day') is not None})
    counts = Counter(days)

    result = {}
    for day in days:
        count = counts[day]
        is_part_of_run = False
        for start, end, _ in find_runs(records, min_length=1):
            if start <= day <= end:
                is_part_of_run = True
                break
        result[day] = (count, is_part_of_run)

    return result


class DaySeriesTracker:
    """Трекер серий подряд идущих дней с действиями над коробкой.

    Используется в MovingBoxes для анализа активности с коробками по дням.
    """

    def __init__(self):
        self.records = []

    def add_record(self, record):
        self.records.append(record)

    def get_runs(self, min_length=1):
        return find_runs(self.records, min_length=min_length)

    def get_summary(self):
        return summarize_days(self.records)
