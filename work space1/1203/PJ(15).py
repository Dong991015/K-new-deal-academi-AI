detections = "OOOXOOXXXOOOOXXOOOOO"
violations = 0
streak = 0

for i, d in enumerate(detections, start=1):
    if d == "X":
        violations += 1
        streak += 1
        print(f"프레임 {i:02d}: 안전모 미착용")
        if streak == 3:
            print(f"🔴 프레임 {i:02d}: 3프레임 연속 미착용 - 알림")
    else:
        streak = 0

rate = violations / len(detections) * 100
print(f"전체 {len(detections)}프레임 중 위반 {violations}회 ({rate:.0f}%)")
