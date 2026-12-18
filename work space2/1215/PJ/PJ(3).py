import numpy as np  # 배열 연산을 쓰려고 넘파이를 np라는 별칭으로 불러와요

# 주어진 데이터
zones = ["A구역", "B구역", "C구역", "D구역"]  # 구역 이름을 순서대로 담은 리스트예요
days = ["월", "화", "수", "목", "금", "토", "일"]  # 요일 이름을 월요일부터 일요일까지 담은 리스트예요
week = np.array([[3, 1, 4, 2, 0, 1, 0],  # A구역의 일주일치 위반 건수예요
                 [2, 2, 1, 5, 3, 0, 0],  # B구역의 일주일치 위반 건수예요
                 [0, 1, 0, 1, 2, 4, 3],  # C구역의 일주일치 위반 건수예요
                 [1, 1, 2, 1, 1, 1, 1]])  # D구역의 일주일치 위반 건수예요
np.random.seed(3)  # 매번 같은 난수가 나오도록 시드를 3으로 고정해요
screen = np.random.randint(40, 80, size=(6, 8))  # 40 이상 80 미만 정수로 6행 8열 화면 밝기 배열을 만들어요
screen[4, :] += 120                     # 4행 전체에 120을 더해 형광등 빛을 반영해요

# ① 구역별 합계(행마다)와 요일별 합계(열마다), 각 shape
zone_sum = week.sum(axis=1)  # 가로 방향(행마다)으로 더해서 구역별 총합을 구해요
day_sum = week.sum(axis=0)  # 세로 방향(열마다)으로 더해서 요일별 총합을 구해요

# ② 구역별 하루 최대 건수, 요일별 평균(소수 첫째 자리)
zone_max = week.max(axis=1)  # 각 구역(행)에서 하루에 가장 많이 나온 건수를 찾아요
day_mean = np.round(week.mean(axis=0), 1)  # 요일별(열별) 평균을 구한 뒤 소수 첫째 자리까지 반올림해요

# ③ 위반이 가장 많은 요일 이름과 구역 이름
top_day = days[day_sum.argmax()]  # 요일별 합계가 가장 큰 위치 번호로 요일 이름을 꺼내요
top_zone = zones[zone_sum.argmax()]  # 구역별 합계가 가장 큰 위치 번호로 구역 이름을 꺼내요

# ④ 구역별 표준편차(소수 첫째 자리) → 요일마다 들쭉날쭉한 구역 이름
zone_std = np.round(week.std(axis=1), 1)  # 구역별(행별) 표준편차를 구해 소수 첫째 자리로 반올림해요
swing_zone = zones[zone_std.argmax()]  # 표준편차가 가장 큰 구역 번호로 변동이 심한 구역을 찾아요

# ⑤ 6×8 화면의 행별 평균 밝기 → 가장 밝은 행 번호, 열별 평균 → 가장 밝은 열 번호
row_mean = screen.mean(axis=1)  # 화면의 각 행(가로줄) 평균 밝기를 계산해요
col_mean = screen.mean(axis=0)  # 화면의 각 열(세로줄) 평균 밝기를 계산해요
brightest_row = row_mean.argmax()  # 행 평균 밝기가 가장 높은 행 번호를 찾아요
brightest_col = col_mean.argmax()  # 열 평균 밝기가 가장 높은 열 번호를 찾아요

# 결과 출력
print(f"구역별: {zone_sum} {zone_sum.shape}")  # 구역별 합계와 배열 형태(shape)를 출력해요
print(f"요일별: {day_sum} {day_sum.shape}")  # 요일별 합계와 배열 형태(shape)를 출력해요
print(f"구역별 최대: {zone_max}")  # 구역별 하루 최대 위반 건수를 출력해요
print(f"요일별 평균: {day_mean}")  # 소수 첫째 자리까지 반올림한 요일별 평균을 출력해요
print(f"최다 요일: {top_day} / 최다 구역: {top_zone}")  # 위반 건수가 가장 많은 요일과 구역을 함께 출력해요
print(f"구역별 표준편차: {zone_std} → 들쭉날쭉: {swing_zone}")  # 구역별 표준편차와 가장 편차가 큰 구역을 출력해요
print(f"가장 밝은 행: {brightest_row} / 가장 밝은 열: {brightest_col}")  # 가장 밝은 행 번호와 열 번호를 출력해요