# 비교연산 -> True, False 배열 반환
import numpy as np
gas = np.array([12, 18, 25, 31, 22, 40, 15])    # 시간별 가스 농도(ppm)
mask = gas >= 25                                 # 칸마다 비교
print(mask)            # [False False  True  True False  True False]
print(mask.dtype)      # bool
print(mask.sum())      # 3      True는 1, False는 0 → True 개수
print(mask.mean())     # 0.428… True 비율
print((gas >= 50).any(), (gas >= 10).all())      # 하나라도? 전부?