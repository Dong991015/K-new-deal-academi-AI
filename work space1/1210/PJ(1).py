import json, os
os.makedirs("events", exist_ok=True)
events = [
    {"발생시각": "2026-12-03 09:05", "위치": "A구역", "유형": "헬멧미착용", "심각도": "상", "신뢰도": 0.92, "스냅샷경로": "snap_001.jpg"},
    {"발생시각": "2026-12-03 09:40", "위치": "B구역", "유형": "지게차근접", "심각도": "상", "신뢰도": 0.88, "스냅샷경로": "snap_002.jpg"},
    {"발생시각": "2026-12-03 10:15", "위치": "A구역", "유형": "통로점유", "심각도": "하", "신뢰도": 0.75, "스냅샷경로": "snap_003.jpg"},
    {"발생시각": "2026-12-03 11:02", "위치": "C구역", "유형": "조끼미착용", "심각도": "중", "신뢰도": 0.81, "스냅샷경로": "snap_004.jpg"},
    {"발생시각": "2026-12-03 11:30", "위치": "A구역", "유형": "끼임위험접근", "심각도": "상", "신뢰도": 0.95, "스냅샷경로": "snap_005.jpg"},
]

# (1) 한글이 보이게, 들여쓰기 2로 저장
with open("events/today.json", "w", encoding="utf-8") as f:
    json.dump(events, f, ensure_ascii=False, indent=2)

# (2) 다시 읽기
with open("events/today.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)
print(type(loaded), len(loaded), "건")

# (3) 첫 이벤트의 위치·유형, 마지막 이벤트 신뢰도와 자료형
print(loaded[0]["위치"], loaded[0]["유형"])
print(loaded[-1]["신뢰도"], type(loaded[-1]["신뢰도"]))

# (4) 하루 묶음으로 저장 : {"date", "count", "events"}
day = {"date": "2026-12-03", "count": len(loaded), "events": loaded}
with open("events/day_20261203.json", "w", encoding="utf-8") as f:
    json.dump(day, f, ensure_ascii=False, indent=2)
print("저장:", list(day.keys()))