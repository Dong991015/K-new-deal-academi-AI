#uint8 넘침과 np.clip(배열, 최솟값, 최댓값)
#np.clip(배열, 최솟값, 최댓값) : 배열의 값을 최솟값과 최댓값 사이에 채우고 가둔다.
import numpy as np
pixel = np.array([100, 200, 250], dtype=np.uint8)
print(pixel + 60)                    # [160   4  54]  255를 넘으면 0부터 다시
big = pixel.astype(np.int64) + 60    # ① 큰 자료형으로 바꿔서 계산
print(big)                           # [160 260 310]
safe = np.clip(big, 0, 255)          # ② 0 미만은 0, 255 초과는 255로 자르기
print(safe)                          # [160 255 255]
result = safe.astype(np.uint8)       # ③ 다시 이미지 자료형으로
print(result, result.dtype)
3
print(np.clip(np.array([-30, 120, 300]), 0, 255))   # [  0 120 255]