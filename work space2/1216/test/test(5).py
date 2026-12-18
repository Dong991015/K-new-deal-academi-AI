#좌표 x,y를 배열 y,x로 변환하기
import cv2
img = cv2.imread("data/cctv_day.png")
h, w = img.shape[:2]                 # shape는 (세로, 가로)
print("가로", w, "세로", h)

x, y = 70, 140                       # 조끼 위치 : 왼쪽에서 70, 위에서 140
print("바르게 [y, x]:", img[y, x])    # 주황
print("거꾸로 [x, y]:", img[x, y])    # 에러 없이 엉뚱한 픽셀

x, y = 250, 30                       # 창문 위치
print("창문 [y, x]:", img[y, x])
try:
    print(img[x, y])                 # 세로는 0~239인데 250번째 줄을 찾는다
except IndexError as e:
    print("IndexError:", e)