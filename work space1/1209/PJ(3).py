from datetime import datetime, timedelta

# (1) 근무 시작과 8시간 뒤 교대 시각
start = datetime(2026, 12, 3, 8, 30)
end = start + timedelta(hours=8)
print("근무:", start.strftime("%H:%M"), "~", end.strftime("%H:%M"))

# (2) 이벤트 시각 문자열 → 근무 시작 후 몇 분째?
logs = ["2026-12-03 09:15", "2026-12-03 11:40", "2026-12-03 16:05"]
for text in logs:
    t = datetime.strptime(text, "%Y-%m-%d %H:%M")
    minutes = int((t - start).total_seconds() // 60)
    print(f"{text} → 근무 {minutes}분째")

# (3) 파일 이름용 날짜 문자열
# print("events_" + start.strftime(____) + ".csv")