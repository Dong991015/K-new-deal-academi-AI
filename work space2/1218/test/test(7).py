# Canny로 경계 찾기
# 밝기가 급하게 바뀌는 곳만 흰선으로 남긴다. - 블러를 먼저하지 않으면 점마다 경계가 생긴다.

import cv2

gray = cv2.imread("data/cctv_noise.png", cv2.IMREAD_GRAYSCALE)
blur = cv2.medianBlur(gray, 5)

edge_raw = cv2.Canny(gray, 100, 200)             # 잡음이 있는 채로
edge = cv2.Canny(blur, 100, 200)                 # 블러를 먼저 하고
print("결과:", edge.shape, edge.dtype, "값", edge.min(), edge.max())
print("블러 없이:", cv2.countNonZero(edge_raw))
print("블러 먼저:", cv2.countNonZero(edge))

for low, high in [(30, 80), (100, 200), (400, 800)]:
    e = cv2.Canny(blur, low, high)
    print((low, high), "경계 픽셀", cv2.countNonZero(e))
    cv2.imwrite(f"edge_{low}_{high}.png", e)