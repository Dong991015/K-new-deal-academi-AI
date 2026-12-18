# threshold로 흑백 나누기
# 임계값보다 크면 255, 같거나 작으면 0 - 어두운 것을 찾을 때는 반대로 뒤집는 INV를 쓴다.

import numpy as np
import cv2

row = np.array([[60, 145, 199, 200, 201, 250]], dtype=np.uint8)
t, result = cv2.threshold(row, 200, 255, cv2.THRESH_BINARY)
print("쓴 임계값:", t)
print("원본:", row[0])
print("결과:", result[0])                        # 200보다 큰 값만 255

gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)
gray = cv2.medianBlur(gray, 5)                   # 잡음부터 줄이고
_, bright = cv2.threshold(gray, 200, 255, cv2.THRESH_BINARY)      # 밝은 곳
# _: 값을 사용하지 않는다는 의미.
_, dark = cv2.threshold(gray, 80, 255, cv2.THRESH_BINARY_INV)     # 어두운 곳
print("밝은 픽셀:", cv2.countNonZero(bright))
print("어두운 픽셀:", cv2.countNonZero(dark))