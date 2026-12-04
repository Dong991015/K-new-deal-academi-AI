# 슬라이드 19. 실습 - 70점 이상 작업자 추출
# 아래 [조건]을 읽고 ____ 자리를 채우세요.
#
# [조건]
#   ① 70점 이상만 고르기: 반복문 버전과 컴프리헨션 버전 결과가 같아야 한다
#   ② 모든 점수에 +5 보너스를 더한 새 리스트
#   ③ 이름 중 "김"으로 시작하는 사람만 고르기 (첫 글자 인덱싱)
#
#   확인: 70점 이상 5개, 김씨 2명

scores = [78, 85, 65, 92, 70, 60, 95, 55]

# (2) 반복문 vs 컴프리헨션 : 같은 결과
high_loop = []
for s in scores:
    if s >= 70:
        high_loop.append(s)
high = [s for s in scores if s >= 70]
print(high_loop)
print(high)

# (3) 변환 : 모두 +5 보너스
bonus = [s + 5 for s in scores]
print(bonus)

# (4) 이름 처리 : 김씨만
workers = ["김안전", "박관리", "김작업", "이점검"]
kim = [w for w in workers if w[0] == "김"]
print(kim)

# (5) 스코어 바꾸기
# scores 에서 70점이 넘으면 '합격', 미만이면 '불합격'으로 값을 변경