# 윤곽선으로 영역 하나하나 다루기
# findContours는 흰덩어리마다 윤곽선을 하나씩 준다 - 개수, 넓이, 위치를 알 수 있다.
import cv2

gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)
blur = cv2.medianBlur(gray, 5)
_, bright = cv2.threshold(blur, 200, 255, cv2.THRESH_BINARY)

contours, _ = cv2.findContours(bright, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
print("영역 수:", len(contours))
for i, c in enumerate(contours, 1):
    area = cv2.contourArea(c)                    # 윤곽선이 둘러싼 넓이
    x, y, w, h = cv2.boundingRect(c)             # 똑바르게 직선으로 감싸는 사각형
    print(f"{i}번 넓이 {area} 사각형 {(x, y, w, h)} 윤곽선 점 {len(c)}개")

view = cv2.imread("data/cctv_noise.png")
cv2.drawContours(view, contours, -1, (0, 0, 255), 2)    # 모든 윤곽선 그리기
cv2.imwrite("contours.png", view)