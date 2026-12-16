#크기를 바꾸면 좌표도 같은 배율로
#키운화면으로 갈 때는 곱하고, 원본으로 돌아올 때는 나눈다
import cv2
img = cv2.imread("data/cctv_day.png")
h, w = img.shape[:2]
x, y = 70, 140
                               # 원본의 조끼 좌표
big = cv2.resize(img, (640, 480))
scale = 640 / w
bx, by = round(x * scale), round(y * scale)  # 원본 → 큰 화면
print("큰 화면 좌표:", (bx, by), big[by, bx])
print("좌표를 안 바꾸면:", big[y, x])          # 엉뚱한 위치

ox, oy = round(bx / scale), round(by / scale)   # 큰 화면 → 원본 (복원)
print("복원:", (ox, oy), img[oy, ox])

print("작은 화면을 거치면:", end=" ")
sx = round(181 * 0.25)                       # 181 → 45 (45.25에서 반올림)
print(181, "→", sx, "→", round(sx / 0.25))   # 181로 돌아오지 않는다