# 범위를 바꾸면 결과가 달라진다.
import numpy as np
import cv2

tests = {"좁게": ([13, 225, 240], [13, 255, 255]),
         "알맞게": ([5, 120, 120], [20, 255, 255]),
         "H 넓게": ([5, 120, 120], [30, 255, 255]),
         "S·V 낮게": ([5, 50, 50], [30, 255, 255])}

img = cv2.imread("data/cctv_day.png")
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
for name, (low, high) in tests.items():
    mask = cv2.inRange(hsv, np.array(low), np.array(high))
    vest = cv2.countNonZero(mask[120:170, 60:80])     # 작업자 1 조끼 (1000칸)
    vest += cv2.countNonZero(mask[160:195, 190:206])  # 작업자 2 조끼 (560칸)
    total = cv2.countNonZero(mask)
    print(f"{name}: 조끼 {vest} / 1560, 조끼 밖 {total - vest}")