import json, os
os.makedirs("events", exist_ok=True)
event = {"발생시각": "09:05", "위치": "A구역", "유형": "헬멧미착용",
"신뢰도": 0.92, "확인": True, "담당자": None}

with open("events/one.json", "w", encoding="utf-8") as f:
    json.dump(event, f, ensure_ascii=False, indent=2)   # 파이썬 → JSON 파일

with open("events/one.json", "r", encoding="utf-8") as f:
    loaded = json.load(f)                                # JSON 파일 → 파이썬
print(type(loaded))
print(loaded["유형"], loaded["신뢰도"], loaded["확인"], loaded["담당자"])
print(loaded == event)                                   # 그대로 돌아온다