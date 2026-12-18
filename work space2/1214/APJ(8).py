# ■ 문제  작업자 5명 × 점검 4항목 점수표에서 사람별·항목별 숫자를 뽑아 재교육 대상을 찾는다
#
# ■ 사용할 것
#   - 2차원 인덱싱·슬라이싱
#   - sum / mean / min / argmax / argmin
#   - for문, if문, 리스트
#
# ■ 할 일
#   ① 표 크기, 박민수의 4항목 점수와 평균
#   ② '보호구' 항목 전원 점수와 가장 낮은 사람
#   ③ for문으로 사람별 평균을 구해 배열로 → 가장 높은 사람·낮은 사람
#   ④ 어느 항목이든 60점 미만이 하나라도 있는 사람 = 재교육 대상 (min 사용)
#   ⑤ [관리자 보고] 재교육 대상 명단과 인원 한 줄

import numpy as np

# 주어진 데이터
names = ["김민준", "이서연", "박민수", "최지우", "정하늘"]
items = ["보호구", "작업절차", "위험인지", "비상대응"]
scores = np.array([[90, 85, 78, 88],
                   [72, 95, 80, 66],
                   [55, 70, 82, 75],
                   [88, 58, 91, 84],
                   [95, 92, 89, 97]])

# 여기에 코드를 작성하세요

print(f"표 크기: {scores.shape}")  # 행은 사람 수, 열은 항목 수라서 표가 몇 칸인지 먼저 확인한다

park = names.index("박민수")  # 박민수가 몇 번째 행인지 알아야 그 사람 점수만 자를 수 있다
park_scores = scores[park]  # 한 사람 행 전체가 그 사람의 4항목 점수다
park_mean = park_scores.mean()  # 네 칸의 평균이 박민수 평균 점수다
print(f"박민수: {park_scores} 평균 {park_mean}")  # 네 점수와 평균을 한 줄로 보여 준다

gear_col = items.index("보호구")  # 보호구가 몇 번째 열인지 알아야 그 항목만 뽑을 수 있다
gear_scores = scores[:, gear_col]  # 모든 사람의 보호구 열을 세로로 자른다
low_gear = np.argmin(gear_scores)  # 가장 작은 칸의 위치가 보호구 점수가 제일 낮은 사람이다
print(f"보호구 점수: {gear_scores} → 최저 {names[low_gear]}")  # 전원 점수 옆에 최저 이름을 붙인다

person_means = []  # 사람마다 평균을 이름 순서대로 담을 빈 리스트를 만든다
for i in range(scores.shape[0]):  # 행 수만큼 돌면 다섯 명을 한 명씩 볼 수 있다
    person_means.append(scores[i].mean())  # 그 행 평균을 뒤에 붙여 사람 순서를 유지한다
person_means = np.array(person_means)  # 리스트를 배열로 바꿔야 쉼표 없이 한 줄로 찍힌다
print(f"사람별 평균: {person_means}")  # 다섯 명의 평균을 한 줄로 보여 준다

best = np.argmax(person_means)  # 평균이 가장 큰 칸의 번호가 최고 사람이다
worst = np.argmin(person_means)  # 평균이 가장 작은 칸의 번호가 최저 사람이다
print(f"최고: {names[best]} / 최저: {names[worst]}")  # 번호로 이름을 찾아 최고와 최저를 적는다

retrain = []  # 60점 미만 항목이 있는 사람 이름을 모을 리스트다
for i in range(scores.shape[0]):  # 사람마다 가장 낮은 항목이 60 아래인지 본다
    if scores[i].min() < 60:  # 한 항목이라도 60 미만이면 그 행의 최소가 60보다 작다
        retrain.append(names[i])  # 조건에 걸린 사람 이름만 재교육 명단에 넣는다
print(f"재교육 대상: {retrain}")  # 모은 이름 리스트를 그대로 보여 준다

count = len(retrain)  # 리스트 길이가 재교육 인원이다
who = ", ".join(retrain)  # 이름들을 쉼표로 이어 보고 문장에 넣는다
print("[관리자 보고]")  # 조치 문장 앞에 관리자 보고 제목을 둔다
print(f"60점 미만 항목이 있는 {count}명({who})을 다음 주 재교육에 배정합니다.")  # 인원과 이름을 한 줄 조치로 적는다
