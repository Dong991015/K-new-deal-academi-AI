# 마우스로 꼭짓점 찍기
# setMouseCallback에 함수를 연결하면 클릭할 때마다 그 함수가 좌표를 받는다.
import cv2
SCALE = 2
img = cv2.imread("data/cctv_day.png")
big = cv2.resize(img, None, fx=SCALE, fy=SCALE)
points = []                                      # 찍은 꼭짓점을 모을 리스트
def on_mouse(event, x, y, flags, param):         # 마우스가 움직일 때마다 불린다
    if event == cv2.EVENT_LBUTTONDOWN:           # 왼쪽 버튼을 눌렀을 때만
        points.append([x // SCALE, y // SCALE])  # 원본 좌표로 바꿔 저장
        cv2.circle(big, (x, y), 5, (0, 255, 255), -1)
        cv2.imshow("click points", big)                  # 창을 먼저 띄우고
cv2.imshow("click points", big)
cv2.setMouseCallback("click points", on_mouse)   # 그 창에 함수를 연결한다
cv2.waitKey(0)                                   # 다 찍으면 아무 키나 누른다
cv2.destroyAllWindows()
print("꼭짓점", len(points), "개:", points)
if len(points) < 3:
    print("다각형은 점이 3개 이상 필요합니다.")