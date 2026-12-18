# 조건으로 값 바꾸기 - 마스크 대입과 np.where(조건, 참, 거짓)
import numpy as np
gas = np.array([12, 18, 25, 31, 22, 40, 15])
fixed = gas.copy()
fixed[fixed > 35] = 35               # 35 초과는 35로 (센서 상한)
print(fixed)
state = np.where(gas >= 25, "경보", "정상")    # 조건, 참일 때, 거짓일 때
print(state)
frame = np.array([[90, 240, 95],
[235, 92, 88]])
print(np.where(frame >= 200, 255, 0))          # 이진화 : 밝으면 흰색, 아니면 검정
