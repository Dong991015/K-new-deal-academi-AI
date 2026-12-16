# 반전하면 점은 어디로 갈까
# 좌우 반전 : 좌표 x는 -x로 바뀐다.
# 상하 반전 : 좌표 y는 -y로 바뀐다.
import cv2
img = cv2.imread("data/cctv_day.png")
h, w = img.shape[:2]                     # 240, 320
x, y = 70, 140                           # 조끼
mirror = cv2.flip(img, 1)
mx = w - 1 - x                           # 좌우 반전 : 가로만 바뀐다
print("좌우 반전:", (mx, y), mirror[y, mx])
r180 = cv2.rotate(img, cv2.ROTATE_180)
rx, ry = w - 1 - x, h - 1 - y            # 180도 : 가로·세로 모두
print("180도 회전:", (rx, ry), r180[ry, rx])
print("원본 픽셀:", img[y, x])
print("한 번 더 계산하면:", w - 1 - mx)    # 제자리로 복원