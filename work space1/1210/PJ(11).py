import csv, json, os
CONFIG = "data/config.json"
EVENTS = "data/standard_events.csv"
OUT = "events/decisions.csv"
LABELS = ["설정없음", "보류", "즉시경보", "기록"]


def load_config():
    with open(CONFIG, "r", encoding="utf-8") as f:
        return json.load(f)


def load_events():
    with open(EVENTS, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for row in rows:
        row["신뢰도"] = float(row["신뢰도"])
    return rows


def decide(event, config):
    zone = config["zones"].get(event["위치"])
    if zone is None:
        return "설정없음"
    if event["신뢰도"] < zone["min_confidence"]:
        return "보류"
    if zone["risk"] == "상" and event["심각도"] == "상":
        return "즉시경보"
    return "기록"


def run(events, config):
    counts = {label: 0 for label in LABELS}
    for event in events:
        event["판정"] = decide(event, config)
        counts[event["판정"]] += 1
    return counts


def save_decisions(events, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(events[0].keys()))
        writer.writeheader()
        writer.writerows(events)


config = load_config()
events = load_events()
before = run(events, config)
save_decisions(events, OUT)

config["zones"]["A구역"]["min_confidence"] = 0.7
config["zones"]["D구역"]["min_confidence"] = 0.75
after = run(events, config)

show = ["즉시경보", "보류", "기록", "설정없음"]
print(" / ".join(f"{label}: {before[label]}건 → {after[label]}건" for label in show))

# 기준을 낮추면 보류가 줄고 즉시경보와 기록이 늘어, 더 많은 이벤트가 경보·기록으로 넘어간다.
# 신뢰도가 낮은 탐지까지 경보가 되어 오탐(잘못된 경보)이 늘고, 실제 위험이 경보에 묻힐 수 있다.
