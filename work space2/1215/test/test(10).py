# 여러조건 -&|~와괄호
# 그리고& , 또는 |, 아니다 조건마다괄호를치고, and·or는배열에쓰면에러
import numpy as np
gas = np.array([12, 18, 25, 31, 22, 40, 15])
hours = np.arange(9, 16)
caution = (gas >= 20) & (gas < 30)    # 그리고 : 주의 구간
print(hours[caution])                 # [11 13]
alert = (gas >= 30) | (hours == 9)    # 또는 : 경보 또는 9시 점검
print(hours[alert])                   # [ 9 12 14]
print(gas[~(gas >= 20)])              # 아니다 : 정상만

try:
    print(gas[(gas >= 20) and (gas < 30)])   # and는 배열에 못 쓴다
except ValueError as e:
    print("ValueError:", e)
