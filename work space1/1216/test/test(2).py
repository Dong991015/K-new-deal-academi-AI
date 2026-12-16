#Opnecv는 BGR순서이다.
import numpy as np
import cv2
from PIL import Image

rgb = np.array(Image.open("data/cctv_day.png"))  # 12일차 방식 : R, G, B
bgr = cv2.imread("data/cctv_day.png")            # 오늘 방식 : B, G, R

print("PIL 조끼 픽셀:", rgb[140, 70])
print("cv2 조끼 픽셀:", bgr[140, 70])

b, g, r = bgr[140, 70]                           # 숫자 3개를 변수 3개에
print("파랑", b, "초록", g, "빨강", r)
print("빨강 채널만:", bgr[:, :, 2].shape)         # 채널 번호 0=B, 1=G, 2=R

fixed = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)     # matplotlib에 넘길 때 순서 바꾸기
print("변환 후 PIL과 같은가:", (fixed == rgb).all())