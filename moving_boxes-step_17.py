# === Stage 17: Текстовая гистограмма ===
# Project: MovingBoxes
boxes = {
    "box1": 5,
    "box2": 3,
    "box3": 8,
    "box4": 2,
    "box5": 6,
    "box6": 4,
    "box7": 7,
    "box8": 1,
    "box9": 9,
    "box10": 3,
    "box11": 5,
    "box12": 2,
}

max_value = max(boxes.values())
min_value = min(boxes.values())
width = 10
bar_width = 20
bars = {value: 0 for value in range(min_value, max_value + 1)}
for value in boxes.values():
    bars[value] += 1

for value in range(min_value, max_value + 1):
    count = bars[value]
    bar = "#" * (count * bar_width // max(count, 1))
    print(f"{value:>3} | {bar:<{bar_width}} | {count:>3}")

print(f"{'вес':>3} | {'частота':>3} | {'среднее':>5}")
print(f"{'-'*3:>3} | {'-'*3:>3} | {'-'*5:>5}")
print(f"{'max':>3} | {max_value:>3} | {sum(boxes.values()) / len(boxes):.1f}")
