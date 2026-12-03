workers = ["김안전", "이작업", "박관리", "정안전"]
scores = [78, 65, 92, 45]

# (1) 명단을 하나씩 순회
for worker in workers:
    print(f"{worker} 점검 중...")

# (2) 번호(i)로 두 명단을 함께 : 같은 번호 = 같은 사람
for i in range(0, 4):
#for i in range(len(workers)): <--- 이렇게 해도 됨
    print(f"{workers[i]}: {scores[i]}점")

# (3) range로 N명 시뮬레이션
for n in range(1, 5):
    print(f"작업자 {n}번 입장")

# (4) 문자열 순회 : 카메라 ID를 한 글자씩
for ch in "CAM07":
    print(ch, end=" ")
print()