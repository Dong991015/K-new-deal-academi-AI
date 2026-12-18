# ■ 문제  4구역 × 7일 위반표를 행·열·부분 표로 잘라 구역별·요일별 특징을 찾아 보고한다
#
# ■ 사용할 것
#   - 2차원 인덱싱·슬라이싱
#   - sum / argmax
#   - 리스트.index, for문
#
# ■ 할 일
#   ① 표 크기와 주간 합계
#   ② B구역 한 주와 합
#   ③ 수요일 전 구역
#   ④ 주중(월–금) 부분 표의 크기와 합, 주말 합
#   ⑤ 구역별 합계 배열과 가장 많은 구역
#   ⑥ C구역의 주말 / 주중 건수
#   ⑦ [관리자 보고] 최다 구역, C구역 주말 문제 두 줄

import numpy as np

# 주어진 데이터
zones = ["A구역", "B구역", "C구역", "D구역"]
days = ["월", "화", "수", "목", "금", "토", "일"]
week = np.array([[3, 1, 4, 2, 0, 1, 0],     # A구역
                 [2, 2, 1, 5, 3, 0, 0],     # B구역
                 [0, 1, 0, 1, 2, 4, 3],     # C구역
                 [1, 0, 2, 1, 1, 0, 1]])    # D구역

# 여기에 코드를 작성하세요

print(f"표 크기: {week.shape} 주간 합계: {np.sum(week)}")  # 행·열 개수와 표 전체를 더해 한 주 규모를 먼저 보여 준다

b_row = zones.index("B구역")  # B구역이 몇 번째 행인지 알아야 그 구역 한 주만 자를 수 있다
b_week = week[b_row]  # 그 행 전체가 B구역의 월~일 위반이다
b_sum = np.sum(b_week)  # 그 일곱 칸을 더해야 B구역 주간 합이 된다
print(f"B구역 주간: {b_week} 합 {b_sum}")  # 요일별 칸과 합을 한 줄로 보여 준다

wed_col = days.index("수")  # 수요일이 몇 번째 열인지 알아야 그 요일만 뽑을 수 있다
wed = week[:, wed_col]  # 모든 구역의 수요일 열을 세로로 자른다
print(f"수요일 전 구역: {wed}")  # 수요일 네 구역 건수를 한 줄로 보여 준다

weekday = week[:, :5]  # 월~금은 앞에서 다섯 열이라 5 앞에서 끊는다
weekend = week[:, 5:]  # 토·일은 다섯 번째 열부터 끝까지다
print(f"주중 표 크기: {weekday.shape} 주중 합: {np.sum(weekday)} 주말 합: {np.sum(weekend)}")  # 주중 칸 수와 주중·주말 합을 한 줄에 붙인다

zone_sums = []  # 구역 합을 위쪽 행부터 담을 빈 리스트를 만든다
for i in range(week.shape[0]):  # 행 수만큼 돌면 네 구역을 한 구역씩 볼 수 있다
    zone_sums.append(np.sum(week[i]))  # 그 행 합을 뒤에 붙여 구역 순서를 유지한다
zone_sums = np.array(zone_sums)  # 리스트를 배열로 바꿔야 쉼표 없이 한 줄로 찍힌다
top = np.argmax(zone_sums)  # 합이 가장 큰 칸의 번호가 위반이 제일 많은 구역이다
print(f"구역별 합계: {zone_sums} → 최다 {zones[top]}")  # 네 합 옆에 최다 구역 이름을 붙인다

c_row = zones.index("C구역")  # C구역이 몇 번째 행인지 알아야 그 구역만 나눌 수 있다
c_weekend = np.sum(week[c_row, 5:])  # C구역의 토·일 두 칸이 주말 건수다
c_weekday = np.sum(week[c_row, :5])  # C구역의 월~금 다섯 칸이 주중 건수다
print(f"C구역 주말 {c_weekend}건 / 주중 {c_weekday}건")  # 주말과 주중을 비교할 수 있게 한 줄로 적는다

print("[관리자 보고]")  # 조치 문장 앞에 관리자 보고 제목을 둔다
print(f"  이번 주 위반이 가장 많은 구역은 {zones[top]}({zone_sums[top]}건)입니다.")  # 최다 구역 이름과 건수를 첫 보고 줄로 적는다
print(f"  C구역은 주말에 {c_weekend}건이 몰려 주말 특근 관리가 필요합니다.")  # 주말에 몰린 C구역 건수로 특근 조치를 적는다
