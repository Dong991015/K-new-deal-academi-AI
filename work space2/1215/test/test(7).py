# 브로드캐스팅
import numpy as np
week = np.array([[3, 1, 4, 2, 0],
[2, 2, 1, 5, 3],
[0, 1, 0, 1, 2]])               # (3, 5)
day_weight = np.array([1, 1, 1, 1, 2])           # (5,)   금요일은 2배로 집계
print(week * day_weight)                         # 각 행에 똑같이 곱해진다
zone_weight = np.array([3, 2, 1]).reshape(3, 1)  # (3, 1) 구역 위험도
print(zone_weight)
print(week * zone_weight)                        # 각 열에 똑같이 곱해진다
10
print((week * zone_weight).shape)                # (3, 5)
