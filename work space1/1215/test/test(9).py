# Boolean Indexing
import numpy as np
gas = np.array([12, 18, 25, 31, 22, 40, 15])
hours = np.arange(9, 16)                 # 9시 ~ 15시
over = gas >= 25
print(gas[over])         # [25 31 40]   
print(hours[over])       # [11 12 14]   
print(gas[gas < 20])     # [12 18 15]   
frame = np.array([[90, 240, 95],
[235, 92, 88]])
# 기준 넘은 값만
# 같은 마스크로 시각을 꺼낸다
# 비교를 바로 넣어도 된다
print(frame[frame >= 200])    # [240 235]  2차원도 결과는 1차원
