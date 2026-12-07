names = ["김안전", "이작업", "박관리", "정안전"]
scores = [78, 85, 65, 92]

# (1) 두 리스트 → 딕셔너리
name_score = {n: s for n, s in zip(names, scores)}
print(name_score)

# (2) 변환 : 모두 +5
bonus = {n: s+5 for n, s in name_score.items()}
print(bonus)

# (3) 고르기 : 80점 이상
high = {n: s for n, s in name_score.items() if s >= 80}
print(high)

# (4) 뒤집기 : 점수 → 이름
by_score = {s: n for n, s in name_score.items()}
print(by_score[92])