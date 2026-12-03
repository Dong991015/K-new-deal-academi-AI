events = ["정상 09:00", "정상 09:15", "치명적 위험 09:30", "정상 09:45"]

# (1) 이벤트 검사 + break
for event in events:
    print(f"검사: {event}")
    if "치명적" in event:
        print("🚨 즉시 중단 - 관제실 호출")
        break

# (2) 임계값을 넘는 첫 점수에서 멈추기
scores = [30, 45, 82, 50, 95]
for s in scores:
    if s >= 80:
        print(f"첫 위험 점수 {s} 발견")
        break
    print(f"{s}점 정상")