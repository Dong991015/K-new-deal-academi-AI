# 찾은 색만 남기고 개수 세기
import numpy as np
import cv2
img = cv2.imread("data/cctv_day.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))
only = cv2.bitwise_and(img, img, mask=mask)      # 마스크가 255인 곳만 남긴다
print("조끼 픽셀", only[140, 70], "/ 바닥 픽셀", only[220, 100])
count = cv2.countNonZero(mask)                   # 0이 아닌 픽셀 수
print("찾은 픽셀:", count, "개")
print("화면 비율:", round(count / mask.size * 100, 2), "%")
cv2.imwrite("vest_mask.png", mask)
cv2.imwrite("vest_only.png", only)