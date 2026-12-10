import csv, json, os
os.makedirs("events", exist_ok=True)

# (1) CSV → 딕셔너리 리스트 → JSON (신뢰도는 숫자로)
with open("data/standard_events.csv", "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
for r in rows:
    r["신뢰도"] = float(r["신뢰도"])
with open("events/standard_events.json", "w", encoding="utf-8") as f:
    json.dump(rows, f, ensure_ascii=False, indent=2)

# (2) JSON → CSV (다시 표로)
with open("events/standard_events.json", "r", encoding="utf-8") as f:
    data = json.load(f)
with open("events/back_to.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=data[0].keys())
    writer.writeheader()
    writer.writerows(data)

# (3) 비교 : 건수, 첫 행, 신뢰도 자료형
with open("events/back_to.csv", "r", encoding="utf-8") as f:
    back = list(csv.DictReader(f))
print("CSV", len(rows), "→ JSON", len(data), "→ CSV", len(back))
print("첫 행 같은가?", back[0]["발생시각"] == rows[0]["발생시각"])
print("신뢰도 자료형: JSON", type(data[0]["신뢰도"]), "/ CSV", type(back[0]["신뢰도"]))

# (4) 파일 크기 비교 (바이트)
print("크기: CSV", os.path.getsize("data/standard_events.csv"), "/ JSON", os.path.getsize("events/standard_events.json"))