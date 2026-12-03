times = ["09:00", "10:00", "11:00", "12:00", "13:00"]
scores = [25, 35, 78, 45, 82]

total = 0
max_score = scores[0]
max_time = times[0]

for t, s in zip(times, scores):
    total += s
    if s > max_score:
        max_score = s
        max_time = t

print(f"합계 {total}, 평균 {total / len(scores):.1f}")
print(f"최고 {max_score}점 ({max_time})")

for t, s in zip(times, scores):
    if s >= 70:
        print(f"▲ {t} {s}점")
