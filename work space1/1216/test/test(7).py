#resize() 함수로 크기 조절하기 ->
#가로를 정했으면 세로도 같은 비율로 조절된다.
import cv2
img = cv2.imread("data/cctv_day.png")
h, w = img.shape[:2]
print("원본 가로", w, "세로", h)

big = cv2.resize(img, (640, 480))    # (가로, 세로) ← shape와 반대
print("2배:", big.shape)

new_w = 500                          # 가로를 정하고
scale = new_w / w                    # 배율을 구해
new_h = round(h * scale)             # 세로도 같은 배율로
keep = cv2.resize(img, (new_w, new_h))
print("배율", scale, "→", keep.shape)

small = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA)
print("절반:", small.shape)
wrong = cv2.resize(img, (480, 640))  # 순서를 바꿔 쓰면
print("순서 실수:", wrong.shape)