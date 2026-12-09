import csv, os
os.makedirs("events", exist_ok=True)
fields = ["시각", "구역", "유형", "심각도"]
events = [{"시각": "14:23", "구역": "A구역", "유형": "헬멧미착용", "심각도": "상"},
{"시각": "14:25", "구역": "B구역", "유형": "위험구역침범", "심각도": "중"}]
with open("events/today.csv", "w", encoding="utf-8", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=fields)
    writer.writeheader()                   # 헤더 한 줄
    writer.writerows(events)               # 딕셔너리 리스트 → 여러 줄
with open("events/today.csv", "r", encoding="utf-8") as f:
    for row in csv.DictReader(f):          # 한 줄 = 딕셔너리 하나
        print(row["구역"], row["유형"])     # 번호 대신 열 이름