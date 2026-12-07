worker = {"name": "김안전", "score": 78}

# (1) 없는 키는 기본값으로
print(f"연락처: {worker.get('phone', None)}")
print(f"점수: {worker.get('score', 0)}")

# (2) 카메라별 이벤트 수 : 카운터 패턴
events = ["CAM01", "CAM03", "CAM01", "CAM02", "CAM01"]
counts = {}
for cam in events:
    counts[cam] = counts.get(cam, 0) + 1
print(counts)

# (3) 작업자별 점수 합계와 횟수 → 평균
records = [("김안전", 78), ("이작업", 92), ("김안전", 84)]
total, cnt = {}, {}
for name, s in records:
    total[name] = total.get(name, 0) + s
    cnt[name] = cnt.get(name, 0) + 1
print(f"김안전 평균 {total['김안전'] / cnt['김안전']:.1f}")
