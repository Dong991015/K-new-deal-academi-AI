# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
# ① 명단 workers의 전체 인원을 "전체: ○명"으로 출력
# ② 인덱싱으로 첫 번째와 마지막 작업자를 "첫: ○, 마지막: ○"으로 출력
# (마지막은 길이를 몰라도 꺼낼 수 있는 번호로)
# ③ for로 모든 작업자를 " - 이름" 형식으로 출력
# ④ 2번 자리 작업자를 "김관리"로 바꾼 뒤 명단 전체 출력
#
# 확인: 2번 자리는 세 번째 사람이다 (번호는 0부터)

# workers = ["김안전", "이작업", "박관리", "정안전"]
# print(f"전체: {len(workers)}명")

# # (2) 인덱싱으로 한 명씩
# print(f"첫: {workers[0]}, 마지막: {workers[-1]}")
# print(f"두 번째: {workers[1]}")

# # (3) for로 전체 출력
# for w in workers:
#     print(f" - {w}")

# # (4) 값 수정 : 2번 자리 작업자 교체
# workers[2] = "김관리"
# print(workers)

worker = {"name": "김안전", "score": 78}

print("name" in worker)
print("age" in worker)
print(78 in worker.values())

print(worker.get("age", 0))