# 면적기준으로 걸러 사각형 그리기
# 찾은 24 개 중 넓이 100 이상은 2개 - 작은 잡음은 건너뛰고 남은 영역에만 사각형을 그린다.
import numpy as np
import cv2

MIN_AREA = 100                                   # 이보다 작은 영역은 버린다
img = cv2.imread("data/cctv_noise.png")
view = img.copy()
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
mask = cv2.inRange(hsv, np.array([5, 120, 120]), np.array([20, 255, 255]))
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

kept = 0
for c in contours:
    area = cv2.contourArea(c)
    if area < MIN_AREA:
        continue                                 # 작은 잡음은 건너뛴다
    kept += 1
    x, y, w, h = cv2.boundingRect(c)
    cv2.rectangle(view, (x, y), (x + w, y + h), (0, 255, 0), 2)
    print(f"통과: 넓이 {area} 위치 {(x, y)} 크기 {w}×{h}")
print(f"전체 {len(contours)}개 중 {kept}개 통과")
cv2.imwrite("boxes.png", view)