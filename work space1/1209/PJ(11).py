import csv, os, random
from datetime import datetime, timedelta
random.seed(2026)
ZONES = ["A구역", "B구역", "C구역"]
TYPES = ["헬멧미착용", "조끼미착용", "위험구역침범", "정상"]
FIELDS = ["발생시각", "위치", "유형", "점수"]
start = datetime(2026, 12, 3, 9, 0)

def make_event(t):
    kind = random.choice(TYPES)
    if kind == "정상":
        score = random.randint(0, 40)
    else:
        score = random.randint(50, 100)
    return {"발생시각": t.strftime("%Y-%m-%d %H:%M"),
            "위치": random.choice(ZONES),
            "유형": kind,
            "점수": score
            }

def generate(n, start):
    events = []
    t = start
    for _ in range(n):
        t = t + timedelta(minutes=random.randint(3, 20))
        events.append(make_event(t))
    return events

events = generate(10, start)
os.makedirs("events", exist_ok=True)
path = os.path.join("events", "sim_" + start.strftime("%Y%m%d") + ".csv")

with open(path, "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(events)

with open(path, "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

shown = "events/sim_" + start.strftime("%Y%m%d") + ".csv"
print(f"{len(rows)}건 저장 → {shown}")
for r in rows[:3]:
    print(f"  {r['발생시각']} {r['위치']} {r['유형']} {r['점수']}")
print("마지막 이벤트:", rows[-1]["발생시각"])
