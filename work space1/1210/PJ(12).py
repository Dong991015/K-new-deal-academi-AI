import csv, json
from datetime import datetime
ACCESS = "data/access_log.csv"
CONFIG = "data/config.json"

BASE = datetime(2026, 12, 3)


def to_time(hhmm):
    hour, minute = map(int, hhmm.split(":"))
    return BASE.replace(hour=hour, minute=minute)


def calc_stays(rows):
    inside = {}
    stays = []
    for row in rows:
        key = (row["사번"], row["구역"])
        if row["방향"] == "IN":
            inside[key] = row["시각"]
        elif row["방향"] == "OUT" and key in inside:
            enter = inside.pop(key)
            minutes = int((to_time(row["시각"]) - to_time(enter)).total_seconds() // 60)
            stays.append({
                "사번": row["사번"],
                "구역": row["구역"],
                "입장": enter,
                "퇴장": row["시각"],
                "분": minutes,
            })
    still_inside = [
        {"사번": emp, "구역": zone, "입장": enter}
        for (emp, zone), enter in inside.items()
    ]
    return stays, still_inside


with open(ACCESS, "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
with open(CONFIG, "r", encoding="utf-8") as f:
    config = json.load(f)

stays, still_inside = calc_stays(rows)
over = 0
for stay in stays:
    limit = config["zones"][stay["구역"]]["max_stay_min"]
    if stay["분"] > limit:
        over += 1
        print(f"{stay['사번']} {stay['구역']} {stay['입장']}~{stay['퇴장']} {stay['분']}분  ← 초과 (기준 {limit}분)")

print(f"체류 초과: {over} 건")
print(f"퇴장 기록 없음: {still_inside}")
