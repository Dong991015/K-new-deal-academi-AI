import numpy as np

# 주어진 데이터
zones = ["A구역", "B구역", "C구역", "D구역"]
week = np.array([[3, 1, 4, 2, 0, 1, 0],
                 [2, 2, 1, 5, 3, 0, 0],
                 [0, 1, 0, 1, 2, 4, 3],
                 [1, 0, 2, 1, 1, 0, 1]])
day_w = np.array([1, 1, 1, 1, 1, 2, 2])
zone_risk = np.array([3, 2, 1, 1])

# ① 주말(토·일) 2배 요일 가중치 (7,) 를 곱한 표와 shape
w_table = week * day_w  # (4, 7) 위반표의 각 열에 (7,) 요일 가중치를 브로드캐스팅으로 한 번에 곱함
print(w_table, w_table.shape)  # 요일 가중치가 반영된 표와 배열의 형태(4, 7)를 출력함

# ② 구역 위험도 [3, 2, 1, 1] 을 (4, 1)로 바꾼 shape 출력
z_col = zone_risk.reshape(4, 1)  # 1차원 (4,) 위험도 배열을 세로 방향 연산이 가능한 (4, 1) 형태로 바꿈
print("구역 위험도 shape:", z_col.shape)  # 변환된 구역 위험도 배열의 형태 (4, 1)을 출력함

# ③ 위반표 × 요일 가중치 × 구역 위험도 → 위험 점수표
risk_table = w_table * z_col  # (4, 7) 표의 각 행에 (4, 1) 구역 위험도를 곱해 최종 위험 점수표를 만듦
print(risk_table)  # 계산된 전체 위험 점수표를 출력함

# ④ 구역별 위험 점수와 가장 높은 구역 이름
zone_scores = risk_table.sum(axis=1)  # axis=1(가로 방향)으로 더해 구역(행)별 총 위험 점수를 구함
top_idx = zone_scores.argmax()  # 구역별 위험 점수 중 가장 큰 값의 위치(인덱스)를 찾음
print(f"위험 점수: {zone_scores} → 최고 {zones[top_idx]}")  # 구역별 점수 배열과 최고 위험 구역 이름을 출력함

# ⑤ 구역 위험도를 (4,) 그대로 곱하면 나는 에러 메시지 출력 (try/except)
try:  # 에러가 발생할 수 있는 연산을 시도하는 블록 시작
    _ = w_table * zone_risk  # (4, 7) 배열과 (4,) 배열을 그대로 곱해 브로드캐스팅 에러를 유발함
except ValueError as e:  # 배열 크기가 맞지 않아 발생하는 ValueError를 잡아 변수 e에 담음
    print(f"ValueError: {e}")  # 잡힌 ValueError 메시지를 출력함